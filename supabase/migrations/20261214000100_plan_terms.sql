-- Plans from 1 Jan 2027: a course is bought for 6 months (Basic) or for 1 year (30% off two half-years, plus Tutor Camday chat
-- and speaking with the Tutor). An enrolment now has a term and an end date; enrolments made before this have no end date
-- (they keep the old "stays open" promise) and count as Basic.
alter table public.enrolments add column if not exists term text not null default '6m';
alter table public.enrolments add column if not exists expires_at timestamptz;
do $$ begin
  if not exists (select 1 from pg_constraint where conname = 'enrolments_term_ck') then
    alter table public.enrolments add constraint enrolments_term_ck check (term in ('6m', '12m'));
  end if;
end $$;

-- end of a (re)newed plan: a renewal before the end adds to the time left
create or replace function public.plan_end(p_term text, p_current timestamptz) returns timestamptz language sql stable as $$
  select greatest(coalesce(p_current, now()), now()) + case when p_term = '12m' then interval '12 months' else interval '6 months' end
$$;

-- the 1-year plan opens Tutor Camday (chat) and speaking with the Tutor, for every course of the learner
create or replace function public.has_tutor(p_learner uuid) returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.enrolments e where e.learner_id = p_learner and e.status = 'active' and e.term = '12m' and (e.expires_at is null or e.expires_at > now()))
      or exists (select 1 from public.testers t where t.learner_id = p_learner)
$$;
revoke all on function public.has_tutor(uuid) from public, anon;
grant execute on function public.has_tutor(uuid) to authenticated, service_role;

-- a bank transfer confirmed by an admin: same as before, with the plan term
drop function if exists public.admin_confirm_payment(bigint, int[], text);
create or replace function public.admin_confirm_payment(p_report bigint, p_stages int[], p_amount text, p_term text default '6m') returns jsonb
language plpgsql security definer set search_path = public, auth as $$
declare r public.reports; v_email text; v_nick text; g int; v_end timestamptz;
begin
  perform public.admin_guard();
  if p_term not in ('6m', '12m') then raise exception 'bad term' using errcode = '22023'; end if;
  select * into r from public.reports where id = p_report for update;
  if r.id is null or r.kind <> 'billing' or r.learner_id is null then raise exception 'not a payment report' using errcode = '22023'; end if;
  if r.status <> 'open' then raise exception 'already handled' using errcode = '22023'; end if;
  if p_stages is null or cardinality(p_stages) = 0 or cardinality(p_stages) > 3 then raise exception 'choose 1 to 3 courses' using errcode = '22023'; end if;
  foreach g in array p_stages loop
    if g not in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29) then raise exception 'bad stage %', g using errcode = '22023'; end if;
    insert into public.enrolments (learner_id, stage, method, amount, term, expires_at) values (r.learner_id, g, 'bank', left(p_amount, 40), p_term, public.plan_end(p_term, null))
      on conflict (learner_id, stage) do update set status = 'active', method = 'bank', amount = excluded.amount, term = excluded.term,
        expires_at = public.plan_end(excluded.term, case when public.enrolments.status = 'active' then public.enrolments.expires_at end)
      returning expires_at into v_end;
  end loop;
  update public.reports set status = 'fixed' where id = r.id;
  select l.nickname, u.email into v_nick, v_email from public.learners l left join auth.users u on u.id = coalesce(l.user_id, l.parent_id) where l.id = r.learner_id;
  if v_email is not null then
    insert into public.email_outbox (learner_id, to_email, kind, subject, body)
    values (r.learner_id, v_email, 'payment_confirmed', 'Camday: khoá học đã được mở / your course is open',
      'Xin chào,' || E'\n\n' || 'Camday đã nhận được chuyển khoản ' || coalesce(p_amount, '') || ' và đã mở khoá học cho ' || coalesce(v_nick, 'học viên')
      || ' (gói ' || case when p_term = '12m' then '1 năm, có Tutor Camday' else '6 tháng' end || ', đến hết ngày ' || to_char(v_end at time zone 'Asia/Ho_Chi_Minh', 'DD/MM/YYYY') || '). Đăng nhập tại https://camday.academy để bắt đầu học.'
      || E'\n\n' || 'Hello,' || E'\n\n' || 'We have received your bank transfer and opened the course for ' || coalesce(v_nick, 'your learner')
      || ' (' || case when p_term = '12m' then '1-year plan with Tutor Camday' else '6-month plan' end || ', until ' || to_char(v_end at time zone 'Asia/Ho_Chi_Minh', 'DD Mon YYYY') || '). Sign in at https://camday.academy to start.' || E'\n\n' || 'Camday');
  end if;
  perform public.admin_log('confirm_payment', r.learner_id::text, jsonb_build_object('report', r.id, 'stages', to_jsonb(p_stages), 'amount', p_amount, 'term', p_term));
  return jsonb_build_object('learner', r.learner_id, 'stages', to_jsonb(p_stages), 'term', p_term, 'expires_at', v_end);
end $$;
revoke all on function public.admin_confirm_payment(bigint, int[], text, text) from public, anon;
grant execute on function public.admin_confirm_payment(bigint, int[], text, text) to authenticated;

-- plans that have run out close every night (03:23 UTC); the family is told a week before by the app's home page
create or replace function public.expire_plans() returns int language plpgsql security definer set search_path = public as $$
declare n int;
begin
  update public.enrolments set status = 'expired' where status = 'active' and expires_at is not null and expires_at < now();
  get diagnostics n = row_count; return n;
end $$;
revoke all on function public.expire_plans() from public, anon, authenticated;
create extension if not exists pg_cron;
do $$ begin
  perform cron.unschedule(jobid) from cron.job where jobname = 'expire-plans';
  perform cron.schedule('expire-plans', '23 3 * * *', 'select public.expire_plans()');
end $$;

-- test checkout (only where mock payments are on): the same enrolment as before, then its term and end date
create or replace function public.enrol_stage(p_learner uuid, p_stage int, p_amount text, p_term text) returns text
language plpgsql security definer set search_path = public as $$
declare v text;
begin
  if p_term not in ('6m', '12m') then raise exception 'bad term' using errcode = '22023'; end if;
  v := public.enrol_stage(p_learner, p_stage, p_amount);   -- checks ownership, mock payments and the stage lock
  update public.enrolments set term = p_term, expires_at = public.plan_end(p_term, null) where learner_id = p_learner and stage = p_stage;
  return v;
end $$;
revoke all on function public.enrol_stage(uuid, int, text, text) from public, anon;
grant execute on function public.enrol_stage(uuid, int, text, text) to authenticated;
