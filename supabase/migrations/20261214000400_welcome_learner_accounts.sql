-- Fix: every sign-up on the site carries role 'student', so the first version sent no welcome at all. Skip only school-made accounts (login@slug.students.camday.academy).
create or replace function public.queue_welcome_email() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.email is not null and new.email not ilike '%.students.camday.academy' then
    insert into public.email_outbox (to_email, kind, subject, body)
    values (new.email, 'welcome', 'Chào mừng đến với Camday / Welcome to Camday',
      'Xin chào,' || E'\n\n' || 'Cảm ơn bạn đã tạo tài khoản Camday. Đăng nhập tại https://camday.academy để chọn khoá học và bắt đầu học.'
      || E'\n' || 'Nếu cần hỗ trợ, hãy viết tới support@camday.academy.'
      || E'\n\n' || 'Hello,' || E'\n\n' || 'Thank you for creating a Camday account. Sign in at https://camday.academy to choose a course and start learning.'
      || E'\n' || 'For help, write to support@camday.academy.' || E'\n\n' || 'Camday');
  end if;
  return new;
exception when others then
  return new;   -- a mail hiccup must never block a sign-up
end $$;
revoke all on function public.queue_welcome_email() from public, anon, authenticated;

