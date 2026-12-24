-- Family rules (24 Dec 2026). A child under 16 learns on an account a parent made with their own details.
-- Every permission is a row of public.consents: who, when, for which text, how they were checked. The last row of a purpose decides; no row means no.
-- A child from 7 says yes too, and nothing is saved for them before it (consent_status 'pending' is left out by owns_learner).
-- An order keeps what the buyer saw and agreed to. A closed account leaves only its paid orders and permissions, until erase_at.

-- ---------- 1. permissions ----------
alter table public.consents
  add column if not exists actor text not null default 'account' check (actor in ('account', 'parent', 'learner', 'school')),
  add column if not exists who text check (char_length(who) <= 300),   -- "Name <address>" of the person who decided
  add column if not exists method text;                                -- code (six digits sent to that address), screen, settings, school, mail link
alter table public.consents drop constraint if exists consents_kind_check;
alter table public.consents add constraint consents_kind_check check (kind in ('terms', 'privacy', 'parental_consent', 'leaderboard', 'marketing', 'product_analytics',
  'ai_text', 'ai_photo', 'voice', 'weekly_report', 'child_yes', 'child_board', 'age16'));
create index if not exists consents_learner on public.consents (learner_id, kind, id desc);
drop policy if exists consents_insert on public.consents;   -- a row is evidence: written by the functions below and the sign-up function, never by the browser
revoke insert on public.consents from authenticated;

create or replace function public.may(p_learner uuid, p_kind text) returns boolean language sql stable security definer set search_path = public as $$
  select coalesce((select given from public.consents where learner_id = p_learner and kind = p_kind order by id desc limit 1), false)
$$;

-- under 16 and no parent behind the account yet (made before these rules). Only the year of birth is kept, so the whole year someone turns 16 counts as under 16 until they say otherwise (age16).
create or replace function public.needs_parent(l public.learners) returns boolean language sql stable security definer set search_path = public as $$
  select l.org_id is null and l.consent_status = 'not_required'
     and coalesce(extract(year from now() at time zone 'Asia/Ho_Chi_Minh') - l.birth_year <= 16, true) and not public.may(l.id, 'age16')
$$;

-- what a permission switches: reports go to the parent's address only while they are wanted; no permission to show a nickname = hidden everywhere
create or replace function public.consents_apply() returns trigger language plpgsql security definer set search_path = public as $$
begin
  if new.kind = 'weekly_report' then
    update public.learners set report_weekly = new.given, report_token = case when new.given then gen_random_uuid() else report_token end, parent_email = case when new.given then coalesce(parent_email,
        (select substring(who from '<([^<>]+)>$') from public.consents where learner_id = new.learner_id and kind = 'parental_consent' and given order by id desc limit 1)) end
      where id = new.learner_id;
    if not new.given then delete from public.email_outbox where learner_id = new.learner_id and status = 'queued' and kind in ('weekly_report', 'study_nudge', 'unit_complete'); end if;
  elsif new.kind = 'leaderboard' then   -- a parent's yes only allows it; the child then has a switch of their own (child_board). From 16 it is one decision
    update public.learners set leaderboard_opt_in = new.given and new.actor = 'learner' where id = new.learner_id;
    if not new.given then delete from public.study_friends where new.learner_id in (a, b); end if;
  elsif new.kind = 'child_board' then
    update public.learners set leaderboard_opt_in = new.given where id = new.learner_id;
  end if;
  return null;
end $$;
drop trigger if exists consents_apply on public.consents;
create trigger consents_apply after insert on public.consents for each row when (new.learner_id is not null) execute function public.consents_apply();

-- Settings: off always works, for either of them. On is the parent's decision, with a code sent to their address (edge function signup, action 'choose'); from 16 the learner decides
create or replace function public.set_choice(p_learner uuid, p_kind text, p_given boolean, p_version text, p_email text default null) returns void
language plpgsql security definer set search_path = public, auth as $$
declare l public.learners%rowtype; v_self boolean; v_mail text := lower(btrim(coalesce(p_email, '')));
begin
  select * into l from public.learners where id = p_learner and auth.uid() in (user_id, parent_id);
  if not found then raise exception 'not_your_learner' using errcode = '42501'; end if;
  if p_given is null or p_kind not in ('ai_text', 'ai_photo', 'voice', 'weekly_report', 'leaderboard', 'child_board') then raise exception 'bad_request' using errcode = '22023'; end if;
  v_self := l.org_id is null and l.consent_status = 'not_required' and not public.needs_parent(l);
  if p_given and (case when p_kind = 'child_board' then not public.may(l.id, 'leaderboard') else not v_self end) then raise exception 'parent_first' using errcode = '42501'; end if;
  if p_given and p_kind = 'weekly_report' then
    if v_mail !~ '^[^\s@]+@[^\s@]+\.[^\s@]{2,}$' or char_length(v_mail) > 200 then raise exception 'bad_parent_email' using errcode = '22023'; end if;
    update public.learners set parent_email = v_mail where id = l.id;
  end if;
  insert into public.consents (parent_id, learner_id, kind, version, given, actor, who, method)
  values (coalesce(l.user_id, l.parent_id), l.id, p_kind, left(coalesce(p_version, ''), 40), p_given, case when v_self or p_kind = 'child_board' then 'learner' else 'account' end,
    (select left(email, 300) from auth.users where id = auth.uid()), 'settings');
end $$;

-- the child's own answer on the first visit
create or replace function public.child_says(p_learner uuid, p_yes boolean, p_version text) returns boolean
language plpgsql security definer set search_path = public as $$
declare l public.learners%rowtype;
begin
  select * into l from public.learners where id = p_learner and auth.uid() in (user_id, parent_id) for update;
  if not found then raise exception 'not_your_learner' using errcode = '42501'; end if;
  if p_yes is null or l.consent_status <> 'pending' or not public.may(l.id, 'parental_consent') then raise exception 'bad_request' using errcode = '22023'; end if;
  insert into public.consents (parent_id, learner_id, kind, version, given, actor, who, method)
  values (coalesce(l.user_id, l.parent_id), l.id, 'child_yes', left(coalesce(p_version, ''), 40), p_yes, 'learner', l.nickname, 'screen');
  if p_yes then update public.learners set consent_status = 'approved' where id = l.id; end if;
  return p_yes;
end $$;

-- 16: the learner takes over the choices about their own data; the parent's address and the account's hear about it
create or replace function public.turned_16(p_learner uuid, p_on text[], p_version text) returns void
language plpgsql security definer set search_path = public, auth as $$
declare l public.learners%rowtype; v_uid uuid; v_own text; v_parent text;
begin
  select * into l from public.learners where id = p_learner and auth.uid() in (user_id, parent_id) for update;
  if not found then raise exception 'not_your_learner' using errcode = '42501'; end if;
  if l.org_id is not null or l.birth_year is null or extract(year from now() at time zone 'Asia/Ho_Chi_Minh') - l.birth_year < 16 or public.may(l.id, 'age16') then
    raise exception 'bad_request' using errcode = '22023'; end if;
  v_uid := coalesce(l.user_id, l.parent_id);
  select email into v_own from auth.users where id = v_uid;
  select substring(who from '<([^<>]+)>$') into v_parent from public.consents where learner_id = l.id and kind = 'parental_consent' and given order by id desc limit 1;
  update public.learners set consent_status = 'not_required' where id = l.id;
  insert into public.consents (parent_id, learner_id, kind, version, given, actor, who, method)
  select v_uid, l.id, k, left(coalesce(p_version, ''), 40), k in ('age16', 'terms', 'privacy') or k = any (coalesce(p_on, '{}')), 'learner', left(l.nickname || ' <' || v_own || '>', 300), 'screen'
  from unnest(array['age16', 'terms', 'privacy', 'ai_text', 'ai_photo', 'voice', 'weekly_report', 'leaderboard']) k;
  insert into public.email_outbox (learner_id, to_email, kind, subject, body)
  select l.id, m, 'age16', 'Camday: ' || l.nickname || ' đã đủ 16 tuổi / is 16 now',
    'Xin chào,' || E'\n\n' || l.nickname || ' vừa xác nhận đã đủ 16 tuổi trên Camday. Từ nay ' || l.nickname || ' tự quyết định việc dùng dữ liệu của mình, gồm cả việc có gửi báo cáo cho cha mẹ hay không.'
    || E'\n' || 'Nếu điều này không đúng, hãy trả lời email này hoặc viết tới privacy@camday.academy.'
    || E'\n\n' || 'Hello,' || E'\n\n' || l.nickname || ' has just confirmed on Camday that they are 16 or over. From now on they decide how their own data is used, including whether reports go to a parent.'
    || E'\n' || 'If this is not right, write to privacy@camday.academy.' || E'\n\n' || 'Camday'
  from (select distinct lower(x) m from unnest(array[v_own, v_parent]) x where x is not null) t;
end $$;

-- the link at the foot of a report: also a decision, so it is logged like the others
create or replace function public.report_unsubscribe(p_token uuid) returns boolean language plpgsql security definer set search_path = public as $$
declare l public.learners%rowtype;
begin
  select * into l from public.learners where report_token = p_token; if not found then return false; end if;
  insert into public.consents (parent_id, learner_id, kind, version, given, actor, who, method)
  values (coalesce(l.user_id, l.parent_id), l.id, 'weekly_report', 'mail', false, 'parent', l.parent_email, 'mail link');
  return true;
end $$;

-- the parent's own look at the report, by the link in the letters and in Settings: no login, so the child's lesson or test goes on undisturbed. Read only; dead while the reports are off
create or replace function public.report_view(p_token uuid) returns jsonb language plpgsql security definer set search_path = public as $$
declare v_l uuid;
begin
  select id into v_l from public.learners where report_token = p_token and consent_status <> 'pending';
  if v_l is null or not public.may(v_l, 'weekly_report') then return null; end if;
  return public.weekly_report_data(v_l, false);
end $$;
revoke all on function public.report_view(uuid) from public;
grant execute on function public.report_view(uuid) to anon, authenticated;

-- swapping friend codes shows a nickname to another learner: the same permission as the leaderboards
create or replace function public.friend_code(p_learner uuid) returns text language plpgsql security definer set search_path = public as $$
declare v text;
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden'; end if;
  if not public.may(p_learner, 'leaderboard') then raise exception 'parent_first' using errcode = '42501'; end if;
  select friend_code into v from public.learners where id = p_learner;
  while v is null loop
    v := (select string_agg(substr('ABCDEFGHJKMNPQRSTUVWXYZ23456789', 1 + floor(random() * 31)::int, 1), '') from generate_series(1, 6));
    begin update public.learners set friend_code = v where id = p_learner; exception when unique_violation then v := null; end;
  end loop;
  return v;
end $$;
create or replace function public.friend_add(p_learner uuid, p_code text) returns text language plpgsql security definer set search_path = public as $$
declare f uuid;
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden'; end if;
  if not public.may(p_learner, 'leaderboard') then return 'parent_first'; end if;
  select id into f from public.learners where friend_code = upper(trim(p_code));
  if f is null or not public.may(f, 'leaderboard') then return 'not_found'; end if;
  if f = p_learner then return 'self'; end if;
  if exists (select 1 from public.study_friends where a = least(f, p_learner) and b = greatest(f, p_learner)) then return 'already'; end if;
  if (select count(*) from public.study_friends where p_learner in (a, b)) >= 5 or (select count(*) from public.study_friends where f in (a, b)) >= 5 then return 'full'; end if;
  insert into public.study_friends (a, b) values (least(f, p_learner), greatest(f, p_learner));
  return 'ok';
end $$;

-- nicknames shown before anyone could allow it go back to hidden
update public.learners l set leaderboard_opt_in = false where leaderboard_opt_in and not public.may(l.id, 'leaderboard');

-- the browser no longer makes learner profiles or edits what the rules above decide
revoke insert on public.learners from authenticated;
revoke update (birth_year, leaderboard_opt_in, parent_email, report_weekly) on public.learners from authenticated;
-- the invite codes of November let any second account say yes for a waiting child: closed
do $$ declare f text; begin
  foreach f in array array['public.approve_learner(text)', 'public.learner_invite(text)'] loop
    if to_regprocedure(f) is not null then execute format('revoke all on function %s from public, anon, authenticated', f); end if;
  end loop;
end $$;
-- a parent may buy, and see the course open, before the child's first visit
drop policy if exists enrolments_mine on public.enrolments;
create policy enrolments_mine on public.enrolments for select using (exists (select 1 from public.learners l where l.id = learner_id and l.user_id = auth.uid()));

-- ---------- 2. six-digit codes by e-mail (only a hash is kept) ----------
create table if not exists public.email_codes (
  email text primary key, code_hash text not null, expires_at timestamptz not null, tries int not null default 0,
  sent int not null default 1, first_at timestamptz not null default now(), last_at timestamptz not null default now()
);
alter table public.email_codes enable row level security;   -- the sign-up function only
grant all on public.email_codes to service_role;

create or replace function public.code_new(p_email text, p_hash text) returns text language plpgsql security definer set search_path = public as $$
declare r public.email_codes%rowtype;
begin
  if (select count(*) from public.email_codes where last_at > now() - interval '1 hour') >= 300 then return 'limit'; end if;   -- someone is flooding strangers with letters
  select * into r from public.email_codes where email = p_email for update;
  if found and r.first_at > now() - interval '1 day' then
    if r.last_at > now() - interval '45 seconds' then return 'wait'; end if;
    if r.sent >= 6 then return 'limit'; end if;
    update public.email_codes set code_hash = p_hash, expires_at = now() + interval '10 minutes', tries = 0, sent = sent + 1, last_at = now() where email = p_email;
  else
    insert into public.email_codes (email, code_hash, expires_at) values (p_email, p_hash, now() + interval '10 minutes')
    on conflict (email) do update set code_hash = excluded.code_hash, expires_at = excluded.expires_at, tries = 0, sent = 1, first_at = now(), last_at = now();
  end if;
  return 'ok';
end $$;
-- right once, at most five guesses
create or replace function public.code_check(p_email text, p_hash text) returns boolean language plpgsql security definer set search_path = public as $$
declare r public.email_codes%rowtype;
begin
  select * into r from public.email_codes where email = p_email for update;
  if not found or r.expires_at < now() or r.tries >= 5 then return false; end if;
  if r.code_hash = p_hash then update public.email_codes set expires_at = now() where email = p_email; return true; end if;
  update public.email_codes set tries = tries + 1 where email = p_email; return false;
end $$;

-- told only to someone who has just proved they read that mailbox
create or replace function public.email_used(p_email text) returns boolean language sql stable security definer set search_path = public, auth as $$ select exists (select 1 from auth.users where lower(email) = lower(p_email)) $$;

-- ---------- 3. orders ----------
alter table public.bank_txns add column if not exists detail jsonb;   -- an order: buyer, price before VAT, VAT, version agreed to; a payment: ends = the last day of the plan it opened
create or replace function public.bank_txns_ends() returns trigger language plpgsql security definer set search_path = public as $$
begin
  new.detail := coalesce(new.detail, '{}') || jsonb_build_object('ends', (select max(expires_at) from public.enrolments where learner_id = new.learner_id and stage = any (new.stages)));
  update public.learners set stage = new.stages[1] % 10 where id = new.learner_id;   -- a family may pick another Stage right up to paying; enrol_stage does the same
  return new;
end $$;
drop trigger if exists bank_txns_ends on public.bank_txns;
create trigger bank_txns_ends before update on public.bank_txns for each row when (new.status = 'granted' and old.status is distinct from 'granted') execute function public.bank_txns_ends();

create or replace function public.my_orders(p_learner uuid)
returns table (ord text, at timestamptz, stages int[], term text, amount bigint, detail jsonb, paid_at timestamptz, ends timestamptz)
language sql stable security definer set search_path = public as $$
  select substr(o.txn, 7), o.created_at, o.stages, o.note, o.amount, o.detail, p.updated_at, (p.detail ->> 'ends')::timestamptz
  from public.bank_txns o left join public.bank_txns p on p.txn = 'sepay:' || o.txn and p.status = 'granted'
  where o.txn like 'payos:%' and o.learner_id = p_learner and exists (select 1 from public.learners l where l.id = p_learner and auth.uid() in (l.user_id, l.parent_id))
  order by o.created_at desc
$$;

-- ---------- 4. closing an account ----------
create table if not exists public.closed_accounts (
  id uuid primary key, email text, name text, orders jsonb, consents jsonb, closed_at timestamptz not null default now(), erase_at timestamptz not null
);
alter table public.closed_accounts enable row level security;   -- nobody but the service role
grant select, delete on public.closed_accounts to service_role;
create or replace function public.keep_on_close() returns trigger language plpgsql security definer set search_path = public, auth as $$
declare v_l uuid[]; v_o jsonb; v_c jsonb;
begin
  select array_agg(id) into v_l from public.learners where old.id in (user_id, parent_id);
  select jsonb_agg(to_jsonb(b) - 'learner_id' order by b.created_at) into v_o from public.bank_txns b
   where b.learner_id = any (v_l) and (b.status = 'granted' or exists (select 1 from public.bank_txns p where p.txn = 'sepay:' || b.txn and p.status = 'granted'));
  select jsonb_agg(jsonb_build_object('kind', kind, 'given', given, 'actor', actor, 'who', who, 'method', method, 'version', version, 'at', at) order by id) into v_c from public.consents where parent_id = old.id;
  update public.bank_txns set detail = detail - 'buyer' where learner_id = any (v_l) and detail ? 'buyer';   -- the ledger stays, without the name
  if v_o is not null or v_c is not null then
    insert into public.closed_accounts (id, email, name, orders, consents, erase_at)
    values (old.id, old.email, old.raw_user_meta_data ->> 'display_name', v_o, v_c, now() + interval '3 years') on conflict (id) do nothing;
  end if;
  if old.email not ilike '%.students.camday.academy' then
    insert into public.email_outbox (to_email, kind, subject, body)
    values (old.email, 'account_closed', 'Camday: tài khoản đã được xoá / your account has been deleted',
      'Xin chào,' || E'\n\n' || 'Tài khoản Camday dùng email này đã được xoá lúc ' || to_char(now() at time zone 'Asia/Ho_Chi_Minh', 'HH24:MI DD/MM/YYYY') || ', cùng hồ sơ học sinh, bài làm, điểm và chứng nhận. Tài khoản được xoá khi bạn yêu cầu, hoặc khi con chưa đồng ý học trong 7 ngày sau khi cha mẹ đăng ký.'
      || E'\n' || 'Camday chỉ giữ riêng hợp đồng đã trả tiền (nếu có) và nhật ký đồng ý trong 3 năm.' || E'\n' || 'Nếu bạn không yêu cầu việc này, hãy viết ngay tới privacy@camday.academy.'
      || E'\n\n' || 'Hello,' || E'\n\n' || 'The Camday account with this address has been deleted, together with the learner profile, all work, marks and certificates. This happens when you ask for it, or when a child has not said yes within 7 days after a parent signed up.'
      || E'\n' || 'Camday only keeps paid contracts (if any) and the log of permissions, apart, for 3 years.' || E'\n' || 'If you did not ask for this, write to privacy@camday.academy at once.' || E'\n\n' || 'Camday');
  end if;
  -- a list of closed accounts outside this database, numbers only: tools/after_restore.sql deletes them again if an older copy is ever put back
  insert into public.email_outbox (to_email, kind, subject, body) values ('privacy@camday.academy', 'account_closed', 'closed ' || old.id, to_char(now() at time zone 'Asia/Ho_Chi_Minh', 'YYYY-MM-DD HH24:MI'));
  return old;
end $$;
drop trigger if exists keep_on_close on auth.users;
create trigger keep_on_close before delete on auth.users for each row execute function public.keep_on_close();

-- ---------- 5. every night ----------
create or replace function public.tidy_family() returns void language plpgsql security definer set search_path = public, auth as $$
begin
  delete from public.email_codes where last_at < now() - interval '2 days';
  delete from public.closed_accounts where erase_at < now();
  delete from public.email_outbox where created_at < now() - interval '90 days' and status <> 'queued';
  delete from public.ai_marks where at < now() - interval '90 days';
  perform public.prune_client_errors();
  delete from public.bank_txns o where o.txn like 'payos:%' and o.status = 'ordered' and o.created_at < now() - interval '90 days' and not exists (select 1 from public.bank_txns p where p.txn = 'sepay:' || o.txn);
  -- a parent signed up, the child has not said yes for 7 days, nothing was paid and nothing learned: the waiting profile goes (only profiles made under these rules: a parent's yes is on record)
  delete from auth.users u using public.learners l
   where l.user_id = u.id and l.consent_status = 'pending' and l.created_at < now() - interval '7 days'
     and public.may(l.id, 'parental_consent') and not exists (select 1 from public.consents c where c.learner_id = l.id and c.at > now() - interval '7 days')
     and not exists (select 1 from public.enrolments e where e.learner_id = l.id) and not exists (select 1 from public.bank_txns b where b.learner_id = l.id)
     and not exists (select 1 from public.progress p where p.learner_id = l.id) and not exists (select 1 from public.attempts a where a.learner_id = l.id);
end $$;
do $$ begin
  perform cron.unschedule(jobid) from cron.job where jobname = 'tidy-family';
  perform cron.schedule('tidy-family', '37 19 * * *', 'select public.tidy_family()');   -- 02:37 in Vietnam
end $$;

-- the first letter goes 21 days before the last day (the law asks for at least 7 working days), not 14; the rest is as before
create or replace function public.plan_reminders() returns int language plpgsql security definer set search_path = public, auth as $$
declare r record; n int := 0;
begin
  for r in
    select e.learner_id, (e.expires_at at time zone 'Asia/Ho_Chi_Minh')::date as ends, w.d,
           string_agg(case when e.stage >= 20 then 'English' when e.stage >= 10 then 'Mathematics' else 'Science' end || ' Stage ' || (e.stage % 10), ', ' order by e.stage) as courses_en,
           string_agg(case when e.stage >= 20 then 'Tiếng Anh' when e.stage >= 10 then 'Toán' else 'Khoa học' end || ' Stage ' || (e.stage % 10), ', ' order by e.stage) as courses_vi,
           max(l.nickname) as nick, max(coalesce(u.email, l.parent_email)) as email
    from public.enrolments e
    join public.learners l on l.id = e.learner_id and l.org_id is null
    left join auth.users u on u.id = coalesce(l.user_id, l.parent_id)
    cross join (values (21), (3)) as w(d)
    where e.status = 'active' and e.expires_at is not null
      and e.expires_at > now() + make_interval(days => case when w.d = 21 then 3 else 0 end)   -- inside 3 days only the 3-day e-mail goes
      and e.expires_at <= now() + make_interval(days => w.d)
    group by e.learner_id, ends, w.d
  loop
    continue when r.email is null
      or exists (select 1 from public.email_outbox o where o.kind = 'plan_ending' and o.learner_id = r.learner_id
                 and o.data->>'ends' = r.ends::text and (o.data->>'days' = r.d::text or (r.d = 21 and o.data->>'days' = '14')));
    insert into public.email_outbox (learner_id, to_email, kind, subject, body, data)
    values (r.learner_id, r.email, 'plan_ending', 'Camday: your plan ends on ' || to_char(r.ends, 'DD Mon YYYY') || ' / gói học sắp hết hạn',
      'Hello,' || E'\n\n' || 'The Camday plan of ' || coalesce(r.nick, 'your learner') || ' (' || r.courses_en || ') ends on ' || to_char(r.ends, 'DD Mon YYYY')
      || '. It does not renew by itself. Progress, results and certificates are kept. To keep studying, sign in at https://camday.academy and choose a plan under Plans.'
      || E'\n\n' || 'Xin chào,' || E'\n\n' || 'Gói học Camday của ' || coalesce(r.nick, 'học viên') || ' (' || r.courses_vi || ') hết hạn ngày ' || to_char(r.ends, 'DD/MM/YYYY')
      || '. Gói không tự gia hạn. Tiến độ, kết quả và chứng chỉ vẫn được giữ. Để học tiếp, đăng nhập tại https://camday.academy và chọn gói ở mục Plans.'
      || E'\n\n' || 'Camday',
      jsonb_build_object('ends', r.ends::text, 'days', r.d::text));
    n := n + 1;
  end loop;
  return n;
end $$;

-- ---------- 6. requests a family can follow by number ----------
alter table public.reports drop constraint if exists reports_kind_check;
alter table public.reports add constraint reports_kind_check check (kind in ('wrong_answer', 'typo', 'unclear', 'video', 'bug', 'billing', 'other', 'privacy', 'refund', 'complaint'));

revoke all on function public.may(uuid, text), public.needs_parent(public.learners), public.consents_apply(), public.code_new(text, text), public.code_check(text, text), public.email_used(text), public.bank_txns_ends(),
  public.keep_on_close(), public.tidy_family() from public, anon, authenticated;
grant execute on function public.may(uuid, text), public.needs_parent(public.learners), public.code_new(text, text), public.code_check(text, text), public.email_used(text) to service_role;
revoke all on function public.set_choice(uuid, text, boolean, text, text), public.child_says(uuid, boolean, text), public.turned_16(uuid, text[], text), public.my_orders(uuid) from public, anon;
grant execute on function public.set_choice(uuid, text, boolean, text, text), public.child_says(uuid, boolean, text), public.turned_16(uuid, text[], text), public.my_orders(uuid) to authenticated;
