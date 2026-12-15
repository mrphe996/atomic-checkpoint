-- A short nudge when a learner with an open course has not studied for 3 days: the same person and the same switch as the
-- weekly report (report_to, report_weekly), at most once a week, and not after 30 quiet days. English or Vietnamese by report_lang.
create or replace function public.study_nudges() returns int language plpgsql security definer set search_path = public, auth as $$
declare l public.learners%rowtype; v_to text; v_last timestamptz; v_vi boolean; v_link text; n int := 0;
begin
  for l in select * from public.learners x where x.report_weekly and x.org_id is null
             and exists (select 1 from public.enrolments e where e.learner_id = x.id and e.status = 'active' and (e.expires_at is null or e.expires_at > now())) loop
    v_to := public.report_to(l);
    select max(p.updated_at) into v_last from public.progress p where p.learner_id = l.id;
    continue when v_to is null or v_last is null or v_last > now() - interval '3 days' or v_last < now() - interval '30 days'
      or exists (select 1 from public.email_outbox o where o.learner_id = l.id and o.kind = 'study_nudge' and o.created_at > now() - interval '7 days');
    v_vi := public.report_lang(l) = 'vi';
    v_link := public.site_url() || '/#unsub-' || l.report_token;
    insert into public.email_outbox (learner_id, to_email, kind, subject, body, data)
    values (l.id, v_to, 'study_nudge',
      case when v_vi then l.nickname || ' đã nghỉ học ' || extract(day from now() - v_last)::int || ' ngày – Camday'
           else l.nickname || ' has not studied for ' || extract(day from now() - v_last)::int || ' days – Camday' end,
      case when v_vi then 'Xin chào,' || E'\n\n' || l.nickname || ' chưa học trên Camday từ ngày ' || to_char(v_last at time zone 'Asia/Ho_Chi_Minh', 'DD/MM/YYYY')
             || '. Mỗi ngày 20 phút là đủ: mục Today trên trang chủ cho biết hôm nay nên ôn thẻ nào, học unit nào và luyện phần nào còn yếu.'
             || E'\n\n' || 'Học tiếp: ' || public.site_url() || E'\n\n' || 'Ngừng nhận email này và báo cáo tuần: ' || v_link || E'\n\n' || 'Camday'
           else 'Hello,' || E'\n\n' || l.nickname || ' has not studied on Camday since ' || to_char(v_last at time zone 'Asia/Ho_Chi_Minh', 'DD Mon YYYY')
             || '. 20 minutes a day is enough: the Today list on the dashboard shows which cards to review, which unit to study and what to practise.'
             || E'\n\n' || 'Carry on: ' || public.site_url() || E'\n\n' || 'Stop these e-mails and the weekly report: ' || v_link || E'\n\n' || 'Camday' end,
      jsonb_build_object('last', v_last));
    n := n + 1;
  end loop;
  return n;
end $$;
revoke all on function public.study_nudges() from public, anon, authenticated;
do $$ begin
  perform cron.unschedule(jobid) from cron.job where jobname = 'study-nudges';
  perform cron.schedule('study-nudges', '43 10 * * *', 'select public.study_nudges()');   -- 17:43 in Vietnam, after school
end $$;
