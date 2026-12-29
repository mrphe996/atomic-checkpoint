-- Forgotten password (api/signup.js, 'reset' and 'newpass'): the account behind an address. Asked by the sign-up function only; the page never learns whether an address has an account before its code was typed.
create or replace function public.email_account(p_email text) returns jsonb language sql stable security definer set search_path = public, auth as $$
  select jsonb_build_object('id', id, 'at', created_at) from auth.users where lower(email) = lower(p_email) $$;
revoke all on function public.email_account(text) from public, anon, authenticated;
grant execute on function public.email_account(text) to service_role;
