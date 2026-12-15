-- Homework for school classes: a teacher (or the manager) sets a unit of the class's stage with a due date; students see it on
-- their Today list; the class page shows who passed the Unit Test, who started, and the class's weakest units (first-try practice
-- accuracy and Unit Test average). Only through these functions (row level security on, no grants).
create table if not exists public.org_homework (
  id bigint generated always as identity primary key,
  class_id bigint not null references public.org_classes (id) on delete cascade,
  course int not null check (course between 1 and 29),          -- course code: Science n, Maths 10+n, English 20+n
  unit int not null check (unit between 1 and 40),
  due date not null,
  note text check (note is null or char_length(note) <= 200),
  created_by uuid references auth.users (id) on delete set null,
  created_at timestamptz not null default now()
);
create index if not exists org_homework_class on public.org_homework (class_id, due);
alter table public.org_homework enable row level security;
revoke all on public.org_homework from anon, authenticated;
grant all on public.org_homework to service_role;

-- the class's teacher or the org's manager
create or replace function public.org_can_teach(p_class bigint) returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.org_classes c join public.org_members m on m.org_id = c.org_id and m.user_id = auth.uid()
                 where c.id = p_class and (m.role = 'manager' or c.teacher_id = auth.uid()))
$$;
revoke all on function public.org_can_teach(bigint) from public, anon, authenticated;

create or replace function public.org_set_homework(p_class bigint, p_course int, p_unit int, p_due date, p_note text) returns bigint
language plpgsql security definer set search_path = public as $$
declare c public.org_classes; v bigint;
begin
  if not public.org_can_teach(p_class) then raise exception 'forbidden' using errcode = '42501'; end if;
  select * into c from public.org_classes where id = p_class;
  if p_course % 10 <> c.stage or p_course not in (c.stage, c.stage + 10, c.stage + 20) then raise exception 'bad_course'; end if;
  if p_due < current_date or p_due > current_date + 120 then raise exception 'bad_due'; end if;
  if (select count(*) from public.org_homework where class_id = p_class and due >= current_date) >= 20 then raise exception 'too_many'; end if;
  insert into public.org_homework (class_id, course, unit, due, note, created_by)
    values (p_class, p_course, p_unit, p_due, nullif(trim(coalesce(p_note, '')), ''), auth.uid()) returning id into v;
  return v;
end $$;

create or replace function public.org_delete_homework(p_id bigint) returns void language plpgsql security definer set search_path = public as $$
declare v bigint;
begin
  select class_id into v from public.org_homework where id = p_id;
  if v is null or not public.org_can_teach(v) then raise exception 'forbidden' using errcode = '42501'; end if;
  delete from public.org_homework where id = p_id;
end $$;

-- the unit key used by progress, attempts and unit_results: stage7-unit03
create or replace function public.unit_key(p_course int, p_unit int) returns text language sql immutable set search_path = public as $$
  select 'stage' || p_course || '-unit' || lpad(p_unit::text, 2, '0')
$$;

-- class page: homework with each student's state, and the class's units weakest first
create or replace function public.org_class_work(p_class bigint) returns jsonb language plpgsql stable security definer set search_path = public as $$
begin
  if not public.org_can_teach(p_class) then raise exception 'forbidden' using errcode = '42501'; end if;
  return jsonb_build_object(
    'homework', (select coalesce(jsonb_agg(jsonb_build_object('id', h.id, 'course', h.course, 'unit', h.unit, 'due', h.due, 'note', h.note,
        'students', (select coalesce(jsonb_agg(jsonb_build_object('learner_id', l.id, 'name', l.certificate_name,
            'passed', exists (select 1 from public.unit_results r where r.learner_id = l.id and r.unit = public.unit_key(h.course, h.unit)),
            'started', exists (select 1 from public.progress p where p.learner_id = l.id and p.unit = public.unit_key(h.course, h.unit)
                               and exists (select 1 from jsonb_each(coalesce(p.state -> 'items', '{}')) i where (i.value ->> 'done')::boolean)))
          order by l.certificate_name), '[]') from public.learners l where l.class_id = p_class))
        order by h.due, h.id), '[]')
      from public.org_homework h where h.class_id = p_class and h.due >= current_date - 14),
    'units', (select coalesce(jsonb_agg(u order by (u ->> 'first')::numeric nulls last), '[]') from (
      select jsonb_build_object('unit', x.unit, 'started', x.started,
               'first', case when x.done >= 5 then round(100.0 * x.first / x.done) end,
               'test', t.avg, 'tested', coalesce(t.n, 0)) u
      from (select p.unit, count(distinct p.learner_id) started,
                   sum((select count(*) from jsonb_each(coalesce(p.state -> 'items', '{}')) i where (i.value ->> 'done')::boolean)) done,
                   sum((select count(*) from jsonb_each(coalesce(p.state -> 'items', '{}')) i where (i.value ->> 'done')::boolean and (i.value ->> 'ok')::boolean
                        and coalesce((i.value ->> 'tries')::int, 1) <= 1)) first
            from public.progress p join public.learners l on l.id = p.learner_id
            where l.class_id = p_class and p.unit ~ '^stage[0-9]+-unit[0-9]{2}$'
              and substring(p.unit from '^stage([0-9]+)')::int % 10 = (select stage from public.org_classes where id = p_class) group by p.unit) x
      left join (select b.unit, round(avg(b.best)) avg, count(*) n from (
                   select a.learner_id, a.unit, max(a.pct) best from public.attempts a join public.learners l on l.id = a.learner_id
                   where l.class_id = p_class and a.status = 'final' group by 1, 2) b group by b.unit) t on t.unit = x.unit) s));
end $$;

-- a student's homework (their own class only): open items and the last week's, with their own state
create or replace function public.my_homework(p_learner uuid) returns jsonb language plpgsql stable security definer set search_path = public as $$
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden' using errcode = '42501'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', h.id, 'course', h.course, 'unit', h.unit, 'due', h.due, 'note', h.note,
      'passed', exists (select 1 from public.unit_results r where r.learner_id = p_learner and r.unit = public.unit_key(h.course, h.unit))) order by h.due, h.id), '[]')
    from public.org_homework h join public.learners l on l.class_id = h.class_id and l.id = p_learner
    where h.due >= current_date - 7);
end $$;

revoke all on function public.org_set_homework(bigint, int, int, date, text), public.org_delete_homework(bigint), public.org_class_work(bigint), public.my_homework(uuid) from public, anon;
grant execute on function public.org_set_homework(bigint, int, int, date, text), public.org_delete_homework(bigint), public.org_class_work(bigint), public.my_homework(uuid) to authenticated;
