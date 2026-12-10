-- New rows in email_outbox wake the mailer edge function (pg_net, async), which sends them through Resend.
-- The project's URL is read from the vault secret 'project_url'; without it nothing is called and the rows stay queued.
create extension if not exists pg_net;

create or replace function public.email_outbox_kick() returns trigger
language plpgsql security definer set search_path = public, extensions as $$
declare v_url text;
begin
  select decrypted_secret into v_url from vault.decrypted_secrets where name = 'project_url';
  if v_url is not null then
    perform net.http_post(url := v_url || '/functions/v1/mailer', body := '{}'::jsonb);
  end if;
  return null;
exception when others then
  return null;   -- a mail hiccup must never block the insert that queued it
end $$;
revoke all on function public.email_outbox_kick() from public, anon, authenticated;

drop trigger if exists email_outbox_kick on public.email_outbox;
create trigger email_outbox_kick after insert on public.email_outbox
  for each statement execute function public.email_outbox_kick();

-- Per project (not secret): select vault.create_secret('https://<project-ref>.supabase.co', 'project_url');
-- Staging has it; production gets it at release.
