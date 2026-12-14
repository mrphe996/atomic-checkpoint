-- A card payment refunded in full, or a dispute lost (Dodo Payments): close the courses that payment opened, once.
-- Called by the dodo edge function after it has read the payment back from Dodo. A partial refund only adds a note (admin decides).
-- shortcut: closes the payment's courses only while they are still card courses; a course renewed by a later card payment would close too (rare: then reopen it in Admin).
create or replace function public.card_revoke(p_txn text, p_full boolean, p_note text)
returns jsonb language plpgsql security definer set search_path = public as $$
declare r public.bank_txns; n int := 0;
begin
  select * into r from public.bank_txns where txn = 'dodo:' || p_txn for update;
  if not found then return jsonb_build_object('unknown', true); end if;
  if r.status = 'refunded' then return jsonb_build_object('duplicate', true); end if;
  if not coalesce(p_full, false) then
    update public.bank_txns set note = left(coalesce(note, '') || ' · ' || p_note, 300), updated_at = now() where txn = r.txn;
    return jsonb_build_object('noted', true);
  end if;
  if r.status = 'granted' then
    update public.enrolments set status = 'refunded'
      where learner_id = r.learner_id and stage = any(r.stages) and method = 'card' and status = 'active';
    get diagnostics n = row_count;
  end if;
  update public.bank_txns set status = 'refunded', note = left(coalesce(note, '') || ' · ' || p_note, 300), updated_at = now() where txn = r.txn;
  return jsonb_build_object('revoked', true, 'courses', n);
end $$;
revoke all on function public.card_revoke(text, boolean, text) from public, anon, authenticated;
grant execute on function public.card_revoke(text, boolean, text) to service_role;
