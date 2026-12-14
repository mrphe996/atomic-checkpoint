-- Plans do not renew by themselves: e-mail the family 14 days and 3 days before a plan ends (once each, one e-mail per learner and end date).
-- School learners are left out (their school renews). The e-mail is English first, Vietnamese below; sent by the mailer like the others.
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
    cross join (values (14), (3)) as w(d)
    where e.status = 'active' and e.expires_at is not null
      and e.expires_at > now() + make_interval(days => case when w.d = 14 then 3 else 0 end)   -- inside 3 days only the 3-day e-mail goes
      and e.expires_at <= now() + make_interval(days => w.d)
    group by e.learner_id, ends, w.d
  loop
    continue when r.email is null
      or exists (select 1 from public.email_outbox o where o.kind = 'plan_ending' and o.learner_id = r.learner_id
                 and o.data->>'ends' = r.ends::text and o.data->>'days' = r.d::text);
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
revoke all on function public.plan_reminders() from public, anon, authenticated;
do $$ begin
  perform cron.unschedule(jobid) from cron.job where jobname = 'plan-reminders';
  perform cron.schedule('plan-reminders', '17 2 * * *', 'select public.plan_reminders()');   -- 09:17 in Vietnam
end $$;
