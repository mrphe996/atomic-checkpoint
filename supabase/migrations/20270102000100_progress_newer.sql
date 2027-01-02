-- A save that arrives late never goes over a newer one of the same work (SAVE-ORDER-01, Codex, 2 Jan 2027).
-- The page raises state.ts with every change, starting from the copy it read, so a lower number is always an older copy, whatever the clock of the device says.
-- Records without a number (word book, review cards, plan, placement) are written as before.
create or replace function public.progress_newer() returns trigger language plpgsql set search_path = '' as $$
begin
  if jsonb_typeof(old.state -> 'ts') = 'number' and jsonb_typeof(new.state -> 'ts') = 'number' and (new.state ->> 'ts')::numeric < (old.state ->> 'ts')::numeric then return null; end if;
  return new;
end $$;
create or replace trigger progress_newer before update of state on public.progress for each row execute function public.progress_newer();
