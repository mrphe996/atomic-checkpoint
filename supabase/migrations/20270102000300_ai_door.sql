-- The key with which the functions of this project open the AI on Cloudflare (/ai in cloudflare/worker.js, AI-CF-01). It is made here at random: nobody has typed or seen it, and only the server reads it.
-- The Worker knows its SHA-256 alone, which is no secret: select encode(extensions.digest(public.ai_door(), 'sha256'), 'hex'); → AI_DOOR in wrangler.jsonc.
-- Another key, if ever needed: select vault.update_secret(id, encode(extensions.gen_random_bytes(32), 'hex')) from vault.secrets where name = 'ai_door'; then the new SHA-256.
do $$ begin
  if not exists (select 1 from vault.secrets where name = 'ai_door') then perform vault.create_secret(encode(extensions.gen_random_bytes(32), 'hex'), 'ai_door'); end if;
end $$;
create or replace function public.ai_door() returns text language sql stable security definer set search_path = '' as $$
  select decrypted_secret from vault.decrypted_secrets where name = 'ai_door'
$$;
revoke all on function public.ai_door() from public, anon, authenticated;
grant execute on function public.ai_door() to service_role;
