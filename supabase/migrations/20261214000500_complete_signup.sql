-- Google / Microsoft log-in: an account made by the provider has no learner yet. The signed-in user finishes the sign-up here,
-- with the same checks as the sign-up function (api/signup.js). One learner per account; school staff never get one.
create or replace function public.complete_signup(p_name text, p_birth_year int, p_grade text, p_stage int, p_school_other text, p_parent_email text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare u uuid := auth.uid(); n text := regexp_replace(btrim(coalesce(p_name, '')), '\s+', ' ', 'g'); pe text := nullif(lower(btrim(coalesce(p_parent_email, ''))), '');
  y int := extract(year from now())::int; me text;
begin
  if u is null then raise exception 'sign_in'; end if;
  if exists (select 1 from learners where user_id = u) then return jsonb_build_object('exists', true); end if;
  if exists (select 1 from org_members where user_id = u) then raise exception 'forbidden'; end if;
  if char_length(n) < 2 or char_length(n) > 80 then raise exception 'bad_name'; end if;
  if p_birth_year is null or p_birth_year < 2005 or p_birth_year > y - 5 then raise exception 'bad_birth_year'; end if;
  if p_stage is null or p_stage not between 1 and 9 then raise exception 'bad_stage'; end if;
  select lower(email) into me from auth.users where id = u;
  if pe is not null and (pe !~ '^[^\s@]+@[^\s@]+\.[^\s@]{2,}$' or char_length(pe) > 200) then raise exception 'bad_parent_email'; end if;
  if pe is not null and pe = me then raise exception 'parent_email_same'; end if;
  insert into learners (user_id, nickname, certificate_name, birth_year, grade, country, school_other, parent_email, consent_status, stage)
  values (u, rpad(left(split_part(n, ' ', 1), 24), greatest(2, char_length(left(split_part(n, ' ', 1), 24))), '.'), n, p_birth_year, left(nullif(btrim(coalesce(p_grade, '')), ''), 40), 'XX',
    left(nullif(btrim(coalesce(p_school_other, '')), ''), 120), pe, 'not_required', p_stage);
  insert into consents (parent_id, kind, version) values (u, 'terms', 'signup'), (u, 'privacy', 'signup');
  update profiles set display_name = n where id = u and coalesce(display_name, '') = '';
  return jsonb_build_object('created', true);
end $$;
revoke all on function public.complete_signup(text, int, text, int, text, text) from public, anon;
grant execute on function public.complete_signup(text, int, text, int, text, text) to authenticated;
