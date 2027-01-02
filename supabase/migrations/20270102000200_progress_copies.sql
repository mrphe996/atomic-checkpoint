-- Every save of a learner's record names in state._v the copies that are part of it, [page, number], itself at the end (web/core.js, "saving"; SAVE-ORDER-02, NONUNIT-SAVE-01, 2 Jan 2027).
-- It is taken when it knows the newest copy in the table, and dropped when it is part of the table already. Else another tab or device saved meanwhile: 409 progress_conflict; the page reads, joins both and saves again.
-- Where one side has no such list (a page or a record from before), the rule of 20270102000100 stays: a lower state.ts never goes over a higher one.
create or replace function public.progress_newer() returns trigger language plpgsql set search_path = '' as $$
declare o jsonb := old.state -> '_v' -> -1; n jsonb := new.state -> '_v' -> -1;
begin
  if jsonb_typeof(o) = 'array' and jsonb_typeof(n) = 'array' then
    if exists (select 1 from jsonb_array_elements(new.state -> '_v') x where x -> 0 = o -> 0 and x -> 1 >= o -> 1) then return new; end if;
    if exists (select 1 from jsonb_array_elements(old.state -> '_v') x where x -> 0 = n -> 0 and x -> 1 >= n -> 1) then return null; end if;
    raise exception 'progress_conflict' using errcode = 'PT409';
  end if;
  if jsonb_typeof(old.state -> 'ts') = 'number' and jsonb_typeof(new.state -> 'ts') = 'number' and (new.state ->> 'ts')::numeric < (old.state ->> 'ts')::numeric then return null; end if;
  return new;
end $$;
