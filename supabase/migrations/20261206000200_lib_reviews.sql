-- CamDay Visual Library: comments and review decisions on a scene version (web/library/).
-- Staff (marker/admin) read and write; nobody edits or deletes – a new decision supersedes the old one.
create table if not exists public.lib_reviews (
  id bigint generated always as identity primary key,
  scene text not null check (scene ~ '^[a-z0-9-]{3,80}$'),
  v int not null check (v between 1 and 999),
  kind text not null check (kind in ('comment', 'approve', 'changes')),
  at_t numeric(7,2) check (at_t is null or at_t between 0 and 3600),   -- the moment in the scene the comment is about
  part text check (part is null or length(part) <= 80),                 -- the component (data-part) it is about
  body text not null default '' check (length(body) <= 2000),
  author uuid not null default auth.uid() references auth.users(id) on delete cascade,
  author_name text check (author_name is null or length(author_name) <= 80),
  created_at timestamptz not null default now());
create index if not exists lib_reviews_scene on public.lib_reviews (scene, v, created_at);
alter table public.lib_reviews enable row level security;
drop policy if exists lib_reviews_read on public.lib_reviews;
create policy lib_reviews_read on public.lib_reviews for select to authenticated using (public.is_staff());
drop policy if exists lib_reviews_add on public.lib_reviews;
create policy lib_reviews_add on public.lib_reviews for insert to authenticated with check (public.is_staff() and author = auth.uid());
revoke all on public.lib_reviews from anon;
grant select, insert on public.lib_reviews to authenticated;
