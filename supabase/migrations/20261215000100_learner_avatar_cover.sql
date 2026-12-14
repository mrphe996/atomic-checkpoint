-- Profile: the avatar and cover a learner picked from Camday's drawings (web/avatars.js). Only short ids are stored, never a picture.
alter table public.learners
  add column if not exists avatar text check (avatar ~ '^[a-z0-9-]{1,24}$'),
  add column if not exists cover text check (cover ~ '^[a-z0-9-]{1,24}$');
grant update (avatar, cover) on public.learners to authenticated;
