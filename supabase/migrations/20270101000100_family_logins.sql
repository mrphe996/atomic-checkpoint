-- One parent, several children (the owner, 1 Jan 2027). An address opens one login of its own; every further child of the same parent logs in with a login name (FAMILY-LOGIN-01):
-- <name>@home.camday.academy in auth.users, which has no mailbox, and the parent's address in raw_app_meta_data->>'contact', which only the server can write. api/signup.js makes these accounts.

-- who logs in with this address, or gave it as the parent's. Asked by the sign-up function only, after a code from that mailbox was typed (or to find out where a letter goes)
create or replace function public.family_of(p_email text) returns jsonb language sql stable security definer set search_path = public, auth as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', u.id, 'at', u.created_at, 'login', replace(lower(u.email), '@home.camday.academy', ''), 'to', coalesce(u.raw_app_meta_data ->> 'contact', u.email), 'name', l.nickname) order by u.created_at), '[]')
  from auth.users u left join public.learners l on l.user_id = u.id
  where lower(u.email) = lower(p_email) or lower(u.raw_app_meta_data ->> 'contact') = lower(p_email) $$;
revoke all on function public.family_of(text) from public, anon, authenticated;
grant execute on function public.family_of(text) to service_role;

-- every letter passes here: one to a login name goes to the parent's address
-- shortcut: at 16 (turned_16) a child with a login name has two addresses that are one mailbox, so that letter arrives twice; join them there when that function changes next
create or replace function public.email_outbox_facts() returns trigger language plpgsql security definer set search_path = public, auth as $$
declare l public.learners%rowtype; v_mail text; v_name text; v_own boolean;
begin
  if new.to_email ilike '%@home.camday.academy' then
    new.to_email := coalesce((select u.raw_app_meta_data ->> 'contact' from auth.users u where lower(u.email) = lower(new.to_email)), new.to_email);
  end if;
  if new.learner_id is null then return new; end if;
  select * into l from public.learners where id = new.learner_id; if not found then return new; end if;
  select coalesce(u.raw_app_meta_data ->> 'contact', u.email), p.display_name into v_mail, v_name from auth.users u left join public.profiles p on p.id = u.id where u.id = coalesce(l.user_id, l.parent_id);
  v_own := lower(new.to_email) = lower(v_mail);   -- the account's own mailbox: a parent's, or that of a learner of 16 or over who signed up alone
  new.data := jsonb_strip_nulls(jsonb_build_object('lang', public.report_lang(l), 'name', l.nickname, 'stage', l.stage, 'site', public.site_url(), 'unsub', l.report_token,
      'to', case when v_own then nullif(trim(v_name), '') end,
      'self', v_own and not exists (select 1 from public.consents c where c.learner_id = l.id and c.kind = 'parental_consent' and c.given),
      'trial', not exists (select 1 from public.enrolments e where e.learner_id = l.id and e.status = 'active'))) || coalesce(new.data, '{}'::jsonb);
  return new;
exception when others then
  return new;   -- a letter without its facts keeps its plain words; what the letter is about (a payment, a test) must not fail for it
end $$;

-- the help desk finds every child of a family by the parent's address
create or replace function public.admin_users(p_q text default ''::text, p_limit integer default 50, p_offset integer default 0)
 returns table(id uuid, email text, role text, display_name text, country text, disabled boolean, created_at timestamp with time zone, last_sign_in_at timestamp with time zone, learners bigint, total bigint)
 language plpgsql stable security definer set search_path = public, auth as $$
begin
  perform public.admin_guard();
  return query
  with m as (
    select p.id, u.email::text, p.role, p.display_name, p.country, p.disabled, p.created_at, u.last_sign_in_at
    from public.profiles p left join auth.users u on u.id = p.id
    where coalesce(p_q, '') = '' or u.email ilike '%' || p_q || '%' or u.raw_app_meta_data ->> 'contact' ilike '%' || p_q || '%' or p.display_name ilike '%' || p_q || '%' or p.role = p_q
       or exists (select 1 from public.learners l where (l.user_id = p.id or l.parent_id = p.id) and l.nickname ilike '%' || p_q || '%'))
  select m.*, (select count(*) from public.learners l where l.user_id = m.id or l.parent_id = m.id), count(*) over ()
  from m order by m.created_at desc limit least(greatest(p_limit, 1), 200) offset greatest(p_offset, 0);
end $$;

-- ages 4 to 18 (AGE-STAGE-01): the year is checked at the sign-up (shared/signup-core.js); the table only refuses nonsense. Born in 2023 was refused here, and every January one more year would be
alter table public.learners drop constraint if exists learners_birth_year_check;
alter table public.learners add constraint learners_birth_year_check check (birth_year is null or birth_year between 2005 and 2100);
