-- International card payments (Dodo Payments, Merchant of Record). The dodo edge function verifies Dodo's signed webhook,
-- reads the payment back from Dodo, checks the product matches the courses, then calls this once per payment.
-- Same ledger as SePay (bank_txns, txn 'dodo:<payment id>'); amount in cents of the payment currency.
create or replace function public.card_grant(p_txn text, p_learner uuid, p_stages int[], p_term text, p_cents bigint, p_amount text, p_ok boolean, p_note text)
returns jsonb language plpgsql security definer set search_path = public, auth as $$
declare v_term text := case when p_term = '12m' then '12m' else '6m' end; g int; v_end timestamptz; v_email text; v_nick text;
begin
  insert into public.bank_txns (txn, amount, status, note, learner_id, stages)
  values ('dodo:' || p_txn, coalesce(p_cents, 0), 'received', left(p_note, 300), p_learner, coalesce(p_stages, '{}'))
  on conflict do nothing;
  if not found then return jsonb_build_object('duplicate', true); end if;
  if not coalesce(p_ok, false) or p_learner is null or not exists (select 1 from public.learners where id = p_learner) then
    update public.bank_txns set status = 'needs_review', updated_at = now() where txn = 'dodo:' || p_txn;
    return jsonb_build_object('review', true);
  end if;
  foreach g in array p_stages loop
    insert into public.enrolments (learner_id, stage, method, amount, term, expires_at) values (p_learner, g, 'card', p_amount, v_term, public.plan_end(v_term, null))
      on conflict (learner_id, stage) do update set status = 'active', method = 'card', amount = excluded.amount, term = excluded.term,
        expires_at = public.plan_end(excluded.term, case when public.enrolments.status = 'active' then public.enrolments.expires_at end)
      returning expires_at into v_end;
  end loop;
  update public.bank_txns set status = 'granted', updated_at = now() where txn = 'dodo:' || p_txn;
  select l.nickname, u.email into v_nick, v_email from public.learners l left join auth.users u on u.id = coalesce(l.user_id, l.parent_id) where l.id = p_learner;
  if v_email is not null then
    insert into public.email_outbox (learner_id, to_email, kind, subject, body)
    values (p_learner, v_email, 'payment_confirmed', 'Camday: your course is open / khoá học đã được mở',
      'Hello,' || E'\n\n' || 'We have received your card payment of ' || p_amount || ' and opened the course for ' || coalesce(v_nick, 'your learner')
      || ' (' || case when v_term = '12m' then '1-year plan with Tutor Camday' else '6-month plan' end || ', until ' || to_char(v_end at time zone 'Asia/Ho_Chi_Minh', 'DD Mon YYYY') || '). Sign in at https://camday.academy to start.'
      || E'\n\n' || 'Xin chào,' || E'\n\n' || 'Camday đã nhận thanh toán thẻ ' || p_amount || ' và đã mở khoá học cho ' || coalesce(v_nick, 'học viên')
      || ' (gói ' || case when v_term = '12m' then '1 năm, có Tutor Camday' else '6 tháng' end || ', đến hết ngày ' || to_char(v_end at time zone 'Asia/Ho_Chi_Minh', 'DD/MM/YYYY') || '). Đăng nhập tại https://camday.academy để bắt đầu học.'
      || E'\n\n' || 'Camday');
  end if;
  return jsonb_build_object('granted', true, 'learner', p_learner, 'stages', to_jsonb(p_stages), 'term', v_term, 'expires_at', v_end);
end $$;
revoke all on function public.card_grant(text, uuid, int[], text, bigint, text, boolean, text) from public, anon, authenticated;
grant execute on function public.card_grant(text, uuid, int[], text, bigint, text, boolean, text) to service_role;
