-- Bank transfer (VietQR): when the money has arrived, an admin confirms the learner's "I have paid" report. The courses open
-- (method 'bank', the amount seen in the bank, the report as the transaction), the report is closed, the account gets an
-- e-mail (sent once the mailer has its key), and the audit log records it. Also: ESL Stage 1 (21) can now be opened by an admin.
create or replace function public.admin_confirm_payment(p_report bigint, p_stages int[], p_amount text) returns jsonb
language plpgsql security definer set search_path = public, auth as $$
declare r public.reports; v_email text; v_nick text; g int;
begin
  perform public.admin_guard();
  select * into r from public.reports where id = p_report for update;
  if r.id is null or r.kind <> 'billing' or r.learner_id is null then raise exception 'not a payment report' using errcode = '22023'; end if;
  if r.status <> 'open' then raise exception 'already handled' using errcode = '22023'; end if;
  if p_stages is null or cardinality(p_stages) = 0 or cardinality(p_stages) > 3 then raise exception 'choose 1 to 3 courses' using errcode = '22023'; end if;
  foreach g in array p_stages loop
    if g not in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29) then raise exception 'bad stage %', g using errcode = '22023'; end if;
    insert into public.enrolments (learner_id, stage, method, amount, provider_txn_id) values (r.learner_id, g, 'bank', left(p_amount, 40), 'report:' || r.id)
      on conflict (learner_id, stage) do update set status = 'active', method = 'bank', amount = excluded.amount, provider_txn_id = excluded.provider_txn_id, expired_at = null, updated_at = now();
  end loop;
  update public.reports set status = 'fixed' where id = r.id;
  select l.nickname, u.email into v_nick, v_email from public.learners l left join auth.users u on u.id = coalesce(l.user_id, l.parent_id) where l.id = r.learner_id;
  if v_email is not null then
    insert into public.email_outbox (learner_id, to_email, kind, subject, body)
    values (r.learner_id, v_email, 'payment_confirmed', 'Camday: khoá học đã được mở / your course is open',
      'Xin chào,' || E'\n\n' || 'Camday đã nhận được chuyển khoản ' || coalesce(p_amount, '') || ' và đã mở khoá học cho ' || coalesce(v_nick, 'học viên') || '. Đăng nhập tại https://camday.academy để bắt đầu học.'
      || E'\n\n' || 'Hello,' || E'\n\n' || 'We have received your bank transfer and opened the course for ' || coalesce(v_nick, 'your learner') || '. Sign in at https://camday.academy to start.' || E'\n\n' || 'Camday');
  end if;
  perform public.admin_log('confirm_payment', r.learner_id::text, jsonb_build_object('report', r.id, 'stages', to_jsonb(p_stages), 'amount', p_amount));
  return jsonb_build_object('learner', r.learner_id, 'stages', to_jsonb(p_stages));
end $$;
revoke all on function public.admin_confirm_payment(bigint, int[], text) from public, anon;
grant execute on function public.admin_confirm_payment(bigint, int[], text) to authenticated;

create or replace function public.admin_set_enrolment(p_learner uuid, p_stage int, p_on boolean) returns void
language plpgsql security definer set search_path = public as $$
begin
  perform public.admin_guard();
  if p_stage not in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29) then raise exception 'bad stage' using errcode = '22023'; end if;
  if p_on then insert into public.enrolments (learner_id, stage, method, amount) values (p_learner, p_stage, 'admin', null) on conflict (learner_id, stage) do update set status = 'active';
  else delete from public.enrolments where learner_id = p_learner and stage = p_stage; end if;
  perform public.admin_log(case when p_on then 'enrol' else 'unenrol' end, p_learner::text, jsonb_build_object('stage', p_stage));
end $$;
