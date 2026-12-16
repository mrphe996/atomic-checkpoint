-- Progress Check papers: one row per paper, read from the Atomic Paper Format by tools/import-paper.mjs.
-- body holds the answer keys, so only the service role reads it (edge function `paper`); no policies = no access for anyone else.
create table if not exists public.pc_papers (
  id text primary key check (id ~ '^[a-z0-9-]{3,40}$'),
  subject text not null,
  stage int not null check (stage between 1 and 29),
  number int not null default 1,
  title text not null,
  minutes int not null check (minutes between 5 and 180),
  max int not null check (max > 0),
  live boolean not null default false,
  body jsonb not null,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.pc_papers enable row level security;
revoke all on public.pc_papers from anon, authenticated;
grant select, insert, update, delete on public.pc_papers to service_role;
create index if not exists pc_papers_stage_idx on public.pc_papers (stage) where live;
