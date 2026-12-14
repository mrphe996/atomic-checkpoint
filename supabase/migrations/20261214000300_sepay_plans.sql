-- Bank transfer, automatic (SePay) for the 6-month and 1-year plans. Replaces bank_auto_confirm of 20261211000200
-- (which knew only one price and took "12" of " 12M" for a course). The 1-year price is the app's: two half-years less
-- p_off12 %, rounded to 1.000đ, plus VAT. Courses get term and expires_at like admin_confirm_payment (a renewal adds time).
-- 20261211000300_fix_confirm_payment is NOT to be applied: admin_confirm_payment of 20261214000100_plan_terms supersedes it.
create table if not exists public.bank_txns (
  txn text primary key,                 -- 'sepay:<SePay transaction id>'
  learner_id uuid references public.learners (id) on delete set null,
  stages int[] not null default '{}',
  amount bigint not null,
  status text not null,                 -- 'received' | 'granted' | 'needs_review'
  note text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.bank_txns enable row level security;   -- no policies: only the service role and security-definer functions touch it

drop function if exists public.bank_auto_confirm(text, text, int[], bigint, bigint, bigint, int, text);
create or replace function public.bank_auto_confirm(p_txn text, p_code text, p_stages int[], p_amount bigint,
  p_course bigint, p_bundle bigint, p_vat int, p_memo text, p_term text default '6m', p_off12 int default 30) returns jsonb
language plpgsql security definer set search_path = public, auth as $$
declare v_l uuid; v_n int; v_stages int[] := coalesce(p_stages, '{}'); v_term text := case when p_term = '12m' then '12m' else '6m' end;
  v_base bigint; v_due bigint; v_amt text; v_email text; v_nick text; v_end timestamptz; g int; m text[]; v_rep text;
begin
  insert into public.bank_txns (txn, amount, status, note)
  values ('sepay:' || p_txn, p_amount, 'received', left(p_memo, 300)) on conflict do nothing;
  if not found then return jsonb_build_object('duplicate', true); end if;

  select count(*), min(id::text)::uuid into v_n, v_l from public.learners where replace(id::text, '-', '') like lower(p_code) || '%';
  if v_n <> 1 then
    update public.bank_txns set status = 'needs_review', note = 'no single learner for ' || p_code || ' · ' || left(p_memo, 250), updated_at = now() where txn = 'sepay:' || p_txn;
    return jsonb_build_object('review', 'learner');
  end if;

  -- the family's open "I have paid" report says which courses and which plan, when the bank memo lost them
  select message into v_rep from public.reports
  where learner_id = v_l and kind = 'billing' and status = 'open' and message ilike '%CAMDAY ' || p_code || '%' order by id desc limit 1;
  if cardinality(v_stages) = 0 and v_rep is not null then
    m := regexp_match(v_rep, 'CAMDAY \w+((?: \d{1,2}(?![\dM]))+)');
    if m is not null then v_stages := string_to_array(trim(m[1]), ' ')::int[]; end if;
  end if;
  if v_term = '6m' and v_rep ~ 'CAMDAY \w+(?: \d{1,2})* 12M' then v_term := '12m'; end if;

  v_base := case when cardinality(v_stages) >= 3 then p_bundle else cardinality(v_stages) * p_course end;
  if v_term = '12m' then v_base := round(v_base * 2 * (100 - p_off12) / 100.0 / 1000) * 1000; end if;
  v_due := v_base + round(v_base * p_vat / 100.0);
  if cardinality(v_stages) = 0 or cardinality(v_stages) > 3 or p_amount < v_due
     or exists (select 1 from unnest(v_stages) s where s not in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29) or s % 10 <> v_stages[1] % 10) then
    update public.bank_txns set status = 'needs_review', learner_id = v_l, stages = v_stages,
      note = 'paid ' || p_amount || ', due ' || v_due || ' (' || v_term || ') · ' || left(p_memo, 250), updated_at = now() where txn = 'sepay:' || p_txn;
    return jsonb_build_object('review', 'amount_or_courses', 'learner', v_l, 'due', v_due, 'term', v_term);
  end if;

  v_amt := replace(to_char(p_amount, 'FM999,999,999,999'), ',', '.') || 'đ';
  foreach g in array v_stages loop
    insert into public.enrolments (learner_id, stage, method, amount, term, expires_at) values (v_l, g, 'bank', v_amt, v_term, public.plan_end(v_term, null))
      on conflict (learner_id, stage) do update set status = 'active', method = 'bank', amount = excluded.amount, term = excluded.term,
        expires_at = public.plan_end(excluded.term, case when public.enrolments.status = 'active' then public.enrolments.expires_at end)
      returning expires_at into v_end;
  end loop;
  update public.bank_txns set status = 'granted', learner_id = v_l, stages = v_stages, updated_at = now() where txn = 'sepay:' || p_txn;
  update public.reports set status = 'fixed' where learner_id = v_l and kind = 'billing' and status = 'open' and message ilike '%CAMDAY ' || p_code || '%';
  select l.nickname, u.email into v_nick, v_email from public.learners l left join auth.users u on u.id = coalesce(l.user_id, l.parent_id) where l.id = v_l;
  if v_email is not null then
    insert into public.email_outbox (learner_id, to_email, kind, subject, body)
    values (v_l, v_email, 'payment_confirmed', 'Camday: khoá học đã được mở / your course is open',
      'Xin chào,' || E'\n\n' || 'Camday đã nhận được chuyển khoản ' || v_amt || ' và đã mở khoá học cho ' || coalesce(v_nick, 'học viên')
      || ' (gói ' || case when v_term = '12m' then '1 năm, có Tutor Camday' else '6 tháng' end || ', đến hết ngày ' || to_char(v_end at time zone 'Asia/Ho_Chi_Minh', 'DD/MM/YYYY') || '). Đăng nhập tại https://camday.academy để bắt đầu học.'
      || E'\n\n' || 'Hello,' || E'\n\n' || 'We have received your bank transfer and opened the course for ' || coalesce(v_nick, 'your learner')
      || ' (' || case when v_term = '12m' then '1-year plan with Tutor Camday' else '6-month plan' end || ', until ' || to_char(v_end at time zone 'Asia/Ho_Chi_Minh', 'DD Mon YYYY') || '). Sign in at https://camday.academy to start.' || E'\n\n' || 'Camday');
  end if;
  return jsonb_build_object('granted', true, 'learner', v_l, 'stages', to_jsonb(v_stages), 'term', v_term, 'expires_at', v_end);
end $$;
revoke all on function public.bank_auto_confirm(text, text, int[], bigint, bigint, bigint, int, text, text, int) from public, anon, authenticated;
grant execute on function public.bank_auto_confirm(text, text, int[], bigint, bigint, bigint, int, text, text, int) to service_role;
