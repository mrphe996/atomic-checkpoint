-- Bank transfer, automatic: the sepay edge function (service role) passes every incoming transfer whose memo carries
-- "CAMDAY <first 8 hex of the learner id> <course keys>". Once per bank transaction (bank_txns row 'sepay:<id>'):
-- the learner is found by the id prefix, the courses come from the memo (or from the family's open "I have paid" report),
-- and when the amount covers price + VAT the courses open, the report closes and the family is e-mailed, as admin_confirm_payment does.
-- Anything that does not fit (unknown code, wrong courses, too little money) is kept as 'needs_review' for an admin.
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

create or replace function public.bank_auto_confirm(p_txn text, p_code text, p_stages int[], p_amount bigint,
  p_course bigint, p_bundle bigint, p_vat int, p_memo text) returns jsonb
language plpgsql security definer set search_path = public, auth as $$
declare v_l uuid; v_n int; v_stages int[] := coalesce(p_stages, '{}'); v_due bigint; v_amt text; v_email text; v_nick text; g int; m text[];
begin
  insert into public.bank_txns (txn, amount, status, note)
  values ('sepay:' || p_txn, p_amount, 'received', left(p_memo, 300)) on conflict do nothing;
  if not found then return jsonb_build_object('duplicate', true); end if;

  select count(*), min(id::text)::uuid into v_n, v_l from public.learners where replace(id::text, '-', '') like lower(p_code) || '%';
  if v_n <> 1 then
    update public.bank_txns set status = 'needs_review', note = 'no single learner for ' || p_code || ' · ' || left(p_memo, 250), updated_at = now() where txn = 'sepay:' || p_txn;
    return jsonb_build_object('review', 'learner');
  end if;

  if cardinality(v_stages) = 0 then   -- memo had no course keys: take them from the family's open report
    select regexp_match(message, 'CAMDAY \w+((?: \d{1,2})+)') into m from public.reports
    where learner_id = v_l and kind = 'billing' and status = 'open' and message ilike '%CAMDAY ' || p_code || '%' order by id desc limit 1;
    if m is not null then v_stages := string_to_array(trim(m[1]), ' ')::int[]; end if;
  end if;

  v_due := case when cardinality(v_stages) >= 3 then p_bundle else cardinality(v_stages) * p_course end;
  v_due := v_due + round(v_due * p_vat / 100.0);
  if cardinality(v_stages) = 0 or cardinality(v_stages) > 3 or p_amount < v_due
     or exists (select 1 from unnest(v_stages) s where s not in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29) or s % 10 <> v_stages[1] % 10) then
    update public.bank_txns set status = 'needs_review', learner_id = v_l, stages = v_stages,
      note = 'paid ' || p_amount || ', due ' || v_due || ' · ' || left(p_memo, 250), updated_at = now() where txn = 'sepay:' || p_txn;
    return jsonb_build_object('review', 'amount_or_courses', 'learner', v_l, 'due', v_due);
  end if;

  v_amt := replace(to_char(p_amount, 'FM999,999,999,999'), ',', '.') || 'đ';
  foreach g in array v_stages loop
    insert into public.enrolments (learner_id, stage, method, amount) values (v_l, g, 'bank', v_amt)
      on conflict (learner_id, stage) do update set status = 'active', method = 'bank', amount = excluded.amount;
  end loop;
  update public.bank_txns set status = 'granted', learner_id = v_l, stages = v_stages, updated_at = now() where txn = 'sepay:' || p_txn;
  update public.reports set status = 'fixed' where learner_id = v_l and kind = 'billing' and status = 'open' and message ilike '%CAMDAY ' || p_code || '%';
  select l.nickname, u.email into v_nick, v_email from public.learners l left join auth.users u on u.id = coalesce(l.user_id, l.parent_id) where l.id = v_l;
  if v_email is not null then
    insert into public.email_outbox (learner_id, to_email, kind, subject, body)
    values (v_l, v_email, 'payment_confirmed', 'Camday: khoá học đã được mở / your course is open',
      'Xin chào,' || E'\n\n' || 'Camday đã nhận được chuyển khoản ' || v_amt || ' và đã mở khoá học cho ' || coalesce(v_nick, 'học viên') || '. Đăng nhập tại https://camday.academy để bắt đầu học.'
      || E'\n\n' || 'Hello,' || E'\n\n' || 'We have received your bank transfer and opened the course for ' || coalesce(v_nick, 'your learner') || '. Sign in at https://camday.academy to start.' || E'\n\n' || 'Camday');
  end if;
  return jsonb_build_object('granted', true, 'learner', v_l, 'stages', to_jsonb(v_stages));
end $$;
revoke all on function public.bank_auto_confirm(text, text, int[], bigint, bigint, bigint, int, text) from public, anon, authenticated;
grant execute on function public.bank_auto_confirm(text, text, int[], bigint, bigint, bigint, int, text) to service_role;
