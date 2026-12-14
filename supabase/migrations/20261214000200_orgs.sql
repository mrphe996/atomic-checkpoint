-- Camday for schools, centres and tutors (docs/superpowers/specs/2026-12-14-schools-design.md)
-- An organisation (org) buys a licence of >= 50 seats; its manager runs classes, teachers and student logins.
-- Org learners get ordinary enrolments (method 'org'), so access, Tutor (1-year) and the nightly expiry work unchanged.
-- Auth users (logins) are created by the edge function `org` with the service key; everything else goes through these RPCs.

-- primary sign-ups (Stage 1-6) were refused by the old 7-9 rule
alter table public.learners drop constraint if exists learners_stage_check;
alter table public.learners add constraint learners_stage_check check (stage between 1 and 9);

create table if not exists public.orgs (
  id bigint generated always as identity primary key,
  name text not null check (char_length(name) between 2 and 120),
  kind text not null default 'school' check (kind in ('school', 'centre', 'teacher')),
  country text not null default 'VN' check (country ~ '^[A-Z]{2}$'),
  contact_email text check (contact_email is null or char_length(contact_email) <= 200),
  contact_phone text check (contact_phone is null or char_length(contact_phone) <= 40),
  seats int not null check (seats >= 50 and seats <= 5000),
  term text not null default '12m' check (term in ('6m', '12m')),
  subjects text[] not null default '{sci,maths,eng}' check (subjects <@ array['sci', 'maths', 'eng'] and cardinality(subjects) between 1 and 3),
  expires_at timestamptz not null,
  status text not null default 'active' check (status in ('active', 'expired')),
  slug text not null unique check (slug ~ '^[a-z0-9]{3,20}$'),
  note text check (note is null or char_length(note) <= 1000),
  created_at timestamptz not null default now()
);
create table if not exists public.org_members (
  org_id bigint not null references public.orgs (id) on delete cascade,
  user_id uuid not null unique references auth.users (id) on delete cascade,   -- one org per staff login
  role text not null check (role in ('manager', 'teacher')),
  created_at timestamptz not null default now(),
  primary key (org_id, user_id)
);
create table if not exists public.org_classes (
  id bigint generated always as identity primary key,
  org_id bigint not null references public.orgs (id) on delete cascade,
  name text not null check (char_length(name) between 1 and 60),
  stage int not null check (stage between 1 and 9),
  teacher_id uuid references auth.users (id) on delete set null,
  created_at timestamptz not null default now()
);
create index if not exists org_classes_org on public.org_classes (org_id);
create table if not exists public.org_requests (
  id bigint generated always as identity primary key,
  org_name text not null, kind text not null, person text not null, email text not null, phone text, seats int, message text,
  status text not null default 'open' check (status in ('open', 'done')),
  created_at timestamptz not null default now()
);
alter table public.learners add column if not exists org_id bigint references public.orgs (id) on delete set null;
alter table public.learners add column if not exists class_id bigint references public.org_classes (id) on delete set null;
alter table public.learners add column if not exists login text;
create index if not exists learners_org on public.learners (org_id);
create unique index if not exists learners_org_login on public.learners (org_id, login) where login is not null;

alter table public.orgs enable row level security;
alter table public.org_members enable row level security;
alter table public.org_classes enable row level security;
alter table public.org_requests enable row level security;
revoke all on public.orgs, public.org_members, public.org_classes, public.org_requests from anon, authenticated;
grant all on public.orgs, public.org_members, public.org_classes, public.org_requests to service_role;

-- the caller's role in an org ('manager' | 'teacher' | null)
create or replace function public.org_role(p_org bigint) returns text language sql stable security definer set search_path = public as $$
  select role from public.org_members where org_id = p_org and user_id = auth.uid()
$$;
create or replace function public.org_of_me() returns bigint language sql stable security definer set search_path = public as $$
  select org_id from public.org_members where user_id = auth.uid()
$$;

-- (re)write a learner's enrolments from their org licence and class stage
create or replace function public.org_enrol(p_learner uuid) returns void language plpgsql security definer set search_path = public as $$
declare o public.orgs; c public.org_classes; s text; codes int[] := '{}';
begin
  select o2.* into o from public.orgs o2 join public.learners l on l.org_id = o2.id where l.id = p_learner;
  select c2.* into c from public.org_classes c2 join public.learners l on l.class_id = c2.id where l.id = p_learner;
  if o.id is null or c.id is null then return; end if;
  foreach s in array o.subjects loop
    codes := codes || (c.stage + case s when 'maths' then 10 when 'eng' then 20 else 0 end);
  end loop;
  delete from public.enrolments where learner_id = p_learner and method = 'org' and not (stage = any (codes));
  insert into public.enrolments (learner_id, stage, method, amount, status, term, expires_at)
    select p_learner, x, 'org', 'org:' || o.id, case when o.status = 'active' and o.expires_at > now() then 'active' else 'expired' end, o.term, o.expires_at from unnest(codes) x
    on conflict (learner_id, stage) do update set method = 'org', status = excluded.status, term = excluded.term, expires_at = excluded.expires_at, amount = excluded.amount;
  update public.learners set stage = c.stage where id = p_learner;
end $$;
revoke all on function public.org_enrol(uuid) from public, anon, authenticated;

create or replace function public.org_me() returns jsonb language plpgsql stable security definer set search_path = public, auth as $$
declare v_org bigint := public.org_of_me(); v_role text; o public.orgs;
begin
  if v_org is null then return null; end if;
  v_role := public.org_role(v_org); select * into o from public.orgs where id = v_org;
  return jsonb_build_object(
    'org', jsonb_build_object('id', o.id, 'name', o.name, 'kind', o.kind, 'seats', o.seats, 'term', o.term, 'subjects', to_jsonb(o.subjects), 'expires_at', o.expires_at,
      'status', case when o.status = 'active' and o.expires_at > now() then 'active' else 'expired' end, 'slug', o.slug,
      'used', (select count(*) from public.learners where org_id = o.id)),
    'role', v_role,
    'classes', (select coalesce(jsonb_agg(jsonb_build_object('id', c.id, 'name', c.name, 'stage', c.stage, 'teacher_id', c.teacher_id,
        'teacher', (select u.email from auth.users u where u.id = c.teacher_id), 'count', (select count(*) from public.learners l where l.class_id = c.id)) order by c.stage, c.name), '[]')
      from public.org_classes c where c.org_id = o.id and (v_role = 'manager' or c.teacher_id = auth.uid())),
    'teachers', case when v_role = 'manager' then (select coalesce(jsonb_agg(jsonb_build_object('user_id', m.user_id, 'email', u.email, 'role', m.role) order by m.role, u.email), '[]')
      from public.org_members m join auth.users u on u.id = m.user_id where m.org_id = o.id) else '[]'::jsonb end);
end $$;

create or replace function public.org_class(p_class bigint) returns jsonb language plpgsql stable security definer set search_path = public as $$
declare c public.org_classes; v_role text;
begin
  select * into c from public.org_classes where id = p_class;
  v_role := public.org_role(c.org_id);
  if c.id is null or v_role is null or (v_role = 'teacher' and c.teacher_id is distinct from auth.uid()) then raise exception 'forbidden' using errcode = '42501'; end if;
  return jsonb_build_object('class', jsonb_build_object('id', c.id, 'name', c.name, 'stage', c.stage, 'teacher_id', c.teacher_id),
    'students', (select coalesce(jsonb_agg(jsonb_build_object('learner_id', l.id, 'name', l.certificate_name, 'login', l.login, 'last_active_at', (select max(g.updated_at) from public.progress g where g.learner_id = l.id),
        'tests_passed', (select count(*) from public.unit_results r where r.learner_id = l.id),
        'units', (select coalesce(jsonb_agg(jsonb_build_object('unit', p ->> 'unit', 'items', (p ->> 'items')::int, 'done', (p ->> 'done')::int)), '[]')
                  from jsonb_array_elements(public.admin_progress_of(l.id)) p where p ->> 'unit' <> 'placement')) order by l.certificate_name), '[]')
      from public.learners l where l.class_id = c.id));
end $$;

create or replace function public.org_save_class(p_id bigint, p_name text, p_stage int, p_teacher uuid) returns bigint language plpgsql security definer set search_path = public as $$
declare v_org bigint := public.org_of_me(); v_id bigint; l record;
begin
  if v_org is null or public.org_role(v_org) <> 'manager' then raise exception 'forbidden' using errcode = '42501'; end if;
  if p_stage not between 1 and 9 or char_length(coalesce(trim(p_name), '')) not between 1 and 60 then raise exception 'bad_class' using errcode = '22023'; end if;
  if p_teacher is not null and not exists (select 1 from public.org_members where org_id = v_org and user_id = p_teacher) then raise exception 'bad_teacher' using errcode = '22023'; end if;
  if p_id is null then
    insert into public.org_classes (org_id, name, stage, teacher_id) values (v_org, trim(p_name), p_stage, p_teacher) returning id into v_id;
  else
    update public.org_classes set name = trim(p_name), stage = p_stage, teacher_id = p_teacher where id = p_id and org_id = v_org returning id into v_id;
    if v_id is null then raise exception 'forbidden' using errcode = '42501'; end if;
    for l in select id from public.learners where class_id = v_id loop perform public.org_enrol(l.id); end loop;   -- a stage change moves the courses
  end if;
  return v_id;
end $$;

create or replace function public.org_move_student(p_learner uuid, p_class bigint) returns void language plpgsql security definer set search_path = public as $$
declare v_org bigint := public.org_of_me();
begin
  if v_org is null or public.org_role(v_org) <> 'manager'
     or not exists (select 1 from public.learners where id = p_learner and org_id = v_org)
     or not exists (select 1 from public.org_classes where id = p_class and org_id = v_org) then raise exception 'forbidden' using errcode = '42501'; end if;
  update public.learners set class_id = p_class where id = p_learner;
  perform public.org_enrol(p_learner);
end $$;

-- public contact form ("Camday for schools")
create or replace function public.org_request(p_org text, p_kind text, p_name text, p_email text, p_phone text, p_seats int, p_message text) returns void
language plpgsql security definer set search_path = public as $$
begin
  if char_length(coalesce(trim(p_org), '')) not between 2 and 120 or char_length(coalesce(trim(p_name), '')) not between 2 and 80
     or coalesce(p_email, '') !~ '^[^@\s]+@[^@\s]+\.[^@\s]{2,}$' or char_length(p_email) > 200
     or p_kind not in ('school', 'centre', 'teacher') or char_length(coalesce(p_phone, '')) > 40 or char_length(coalesce(p_message, '')) > 2000
     or (p_seats is not null and p_seats not between 1 and 100000) then raise exception 'bad_request' using errcode = '22023'; end if;
  if (select count(*) from public.org_requests where created_at > now() - interval '1 hour') > 50 then raise exception 'busy' using errcode = '22023'; end if;   -- crude flood guard
  insert into public.org_requests (org_name, kind, person, email, phone, seats, message) values (trim(p_org), p_kind, trim(p_name), lower(trim(p_email)), nullif(trim(p_phone), ''), p_seats, nullif(trim(p_message), ''));
end $$;

-- Camday admin
create or replace function public.admin_orgs() returns jsonb language plpgsql stable security definer set search_path = public, auth as $$
begin
  perform public.admin_guard();
  return (select coalesce(jsonb_agg(jsonb_build_object('id', o.id, 'name', o.name, 'kind', o.kind, 'seats', o.seats, 'term', o.term, 'subjects', to_jsonb(o.subjects),
    'expires_at', o.expires_at, 'status', o.status, 'slug', o.slug, 'note', o.note, 'contact_email', o.contact_email, 'created_at', o.created_at,
    'used', (select count(*) from public.learners l where l.org_id = o.id),
    'managers', (select coalesce(jsonb_agg(u.email), '[]') from public.org_members m join auth.users u on u.id = m.user_id where m.org_id = o.id and m.role = 'manager')) order by o.created_at desc), '[]') from public.orgs o);
end $$;

create or replace function public.admin_org_save(p_id bigint, p_name text, p_kind text, p_seats int, p_term text, p_subjects text[], p_expires timestamptz, p_status text, p_note text)
returns bigint language plpgsql security definer set search_path = public as $$
declare l record;
begin
  perform public.admin_guard();
  if p_seats < (select count(*) from public.learners where org_id = p_id) then raise exception 'seats_below_used' using errcode = '22023'; end if;
  update public.orgs set name = p_name, kind = p_kind, seats = p_seats, term = p_term, subjects = p_subjects, expires_at = p_expires, status = p_status, note = p_note where id = p_id;
  if not found then raise exception 'not_found' using errcode = '22023'; end if;
  for l in select id from public.learners where org_id = p_id loop perform public.org_enrol(l.id); end loop;
  perform public.admin_log('org_save', p_id::text, jsonb_build_object('seats', p_seats, 'term', p_term, 'status', p_status, 'expires', p_expires));
  return p_id;
end $$;

create or replace function public.admin_org_requests() returns jsonb language plpgsql stable security definer set search_path = public as $$
begin
  perform public.admin_guard();
  return (select coalesce(jsonb_agg(to_jsonb(r) order by r.created_at desc), '[]') from (select * from public.org_requests order by created_at desc limit 200) r);
end $$;
create or replace function public.admin_org_request_done(p_id bigint) returns void language plpgsql security definer set search_path = public as $$
begin perform public.admin_guard(); update public.org_requests set status = 'done' where id = p_id; end $$;

revoke all on function public.org_role(bigint), public.org_of_me(), public.org_me(), public.org_class(bigint), public.org_save_class(bigint, text, int, uuid),
  public.org_move_student(uuid, bigint), public.admin_orgs(), public.admin_org_save(bigint, text, text, int, text, text[], timestamptz, text, text),
  public.admin_org_requests(), public.admin_org_request_done(bigint), public.org_request(text, text, text, text, text, int, text) from public, anon;
grant execute on function public.org_me(), public.org_class(bigint), public.org_save_class(bigint, text, int, uuid), public.org_move_student(uuid, bigint),
  public.admin_orgs(), public.admin_org_save(bigint, text, text, int, text, text[], timestamptz, text, text), public.admin_org_requests(), public.admin_org_request_done(bigint) to authenticated;
grant execute on function public.org_request(text, text, text, text, text, int, text) to anon, authenticated;
grant execute on function public.org_role(bigint), public.org_of_me(), public.org_enrol(uuid) to service_role;
