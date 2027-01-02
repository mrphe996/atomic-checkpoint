-- Every letter goes out in English, also to a family in Vietnam (owner, 3 Jan 2027).
-- The designed letters follow report_lang; their Vietnamese words stay in shared/mail-core.js for the report page of the site. Letters that carried both languages keep their English half.
create or replace function public.report_lang(l public.learners) returns text language sql stable security definer set search_path = public as $$ select 'en' $$;

do $do$
declare f text; v_def text; v_new text;
begin
  foreach f in array array['admin_confirm_payment', 'bank_auto_confirm', 'card_grant', 'keep_on_close', 'plan_reminders', 'queue_welcome_email', 'turned_16'] loop
    v_def := pg_get_functiondef(('public.' || f)::regproc);
    v_new := regexp_replace(v_def, $r$'Xin chào,'.*?('Hello,')$r$, '\1');                                            -- Vietnamese stood first
    v_new := regexp_replace(v_new, $r$\|\| E'\\n\\n' \|\| 'Xin chào,'.*?(\|\| E'\\n\\n' \|\| 'Camday')$r$, '\1');    -- or second
    v_new := replace(v_new, 'tài khoản đã được xoá / ', ''); v_new := replace(v_new, ' đã đủ 16 tuổi / is 16 now', ' is 16 now'); v_new := replace(v_new, 'Chào mừng đến với Camday / ', '');
    v_new := replace(v_new, 'khoá học đã được mở / ', ''); v_new := replace(v_new, ' / khoá học đã được mở', ''); v_new := replace(v_new, $r$ || ' / gói học sắp hết hạn'$r$, '');
    v_new := replace(v_new, $r$'The Camday account with this address has been deleted, together$r$, $r$'The Camday account with this address was deleted at ' || to_char(now() at time zone 'Asia/Ho_Chi_Minh', 'HH24:MI" on "DD Mon YYYY') || ', together$r$);   -- the time stood in the Vietnamese half only
    if v_new ~ 'Xin chào|Chào mừng|khoá học|tài khoản|gói học|tuổi' or v_new !~ 'Hello,' then raise exception 'letters in English: public.% is not the function this change was written for', f; end if;
    if v_new <> v_def then execute v_new; end if;
  end loop;
end $do$;
