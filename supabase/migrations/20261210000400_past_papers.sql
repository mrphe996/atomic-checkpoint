-- Past papers (e.g. Edexcel 4MA1/2H): staff upload the question paper PDF and its mark scheme; the browser reads the
-- question totals out of the PDF. Learners (staff only while visibility = 'staff') write on the pages; staff mark by question.
create table if not exists public.papers (
  id uuid primary key default gen_random_uuid(),
  title text not null check (char_length(title) between 3 and 120),
  code text,
  minutes int not null default 120 check (minutes between 5 and 300),
  total int,
  questions jsonb not null default '[]',   -- [{ n, max, page }] read from "Total for Question n is m marks"
  ms_pages jsonb not null default '{}',    -- { n: [first, last] } mark scheme pages of question n
  file text not null,
  ms_file text,
  visibility text not null default 'staff' check (visibility in ('staff', 'learners')),
  created_by uuid references public.profiles (id) on delete set null default auth.uid(),
  created_at timestamptz not null default now()
);
alter table public.papers enable row level security;
create policy papers_read on public.papers for select to authenticated using (public.is_staff() or visibility = 'learners');
create policy papers_staff on public.papers for all to authenticated using (public.is_staff()) with check (public.is_staff());

create table if not exists public.paper_attempts (
  id uuid primary key default gen_random_uuid(),
  paper_id uuid not null references public.papers (id) on delete cascade,
  user_id uuid not null default auth.uid() references auth.users (id) on delete cascade,
  strokes jsonb not null default '{}',     -- { page: [{ w, pts: [x, y, …] }] }, coordinates 0–1000 of the page width
  status text not null default 'draft' check (status in ('draft', 'submitted', 'marked')),
  started_at timestamptz not null default now(),
  submitted_at timestamptz,
  marks jsonb,                             -- { n: mark }
  score numeric,
  feedback text,
  marked_by uuid references public.profiles (id) on delete set null,
  marked_at timestamptz,
  unique (paper_id, user_id)
);
alter table public.paper_attempts enable row level security;
create policy pa_read on public.paper_attempts for select to authenticated using (user_id = auth.uid() or public.is_staff());
create policy pa_start on public.paper_attempts for insert to authenticated
  with check (user_id = auth.uid() and status = 'draft' and exists (select 1 from public.papers p where p.id = paper_id));
create policy pa_write on public.paper_attempts for update to authenticated
  using (user_id = auth.uid() and status = 'draft') with check (user_id = auth.uid() and status in ('draft', 'submitted'));
-- learners may only change their writing and hand it in; marks go through paper_mark()
revoke insert, update on public.paper_attempts from authenticated;
grant insert (paper_id) on public.paper_attempts to authenticated;
grant update (strokes, status, submitted_at) on public.paper_attempts to authenticated;

create or replace function public.paper_mark(p_id uuid, p_marks jsonb, p_feedback text) returns void
language plpgsql security definer set search_path = public as $$
declare v_q jsonb; v_total numeric := 0; k text; v numeric; v_max numeric;
begin
  if not public.is_staff() then raise exception 'staff only' using errcode = '42501'; end if;
  select p.questions into v_q from public.paper_attempts a join public.papers p on p.id = a.paper_id where a.id = p_id and a.status <> 'draft';
  if v_q is null then raise exception 'not found' using errcode = 'P0002'; end if;
  for k, v in select key, (value #>> '{}')::numeric from jsonb_each(coalesce(p_marks, '{}')) loop
    select (q ->> 'max')::numeric into v_max from jsonb_array_elements(v_q) q where q ->> 'n' = k;
    if v_max is null or v < 0 or v > v_max then raise exception 'bad mark for question %', k using errcode = '22023'; end if;
    v_total := v_total + v;
  end loop;
  update public.paper_attempts set marks = p_marks, score = v_total, feedback = nullif(left(coalesce(p_feedback, ''), 2000), ''),
    status = 'marked', marked_by = auth.uid(), marked_at = now() where id = p_id;
end $$;
revoke all on function public.paper_mark(uuid, jsonb, text) from public, anon;
grant execute on function public.paper_mark(uuid, jsonb, text) to authenticated;

-- the PDFs: a private bucket. Staff read and write; learners read a question paper only once it is shown to learners, never a mark scheme.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('papers', 'papers', false, 20971520, array['application/pdf']) on conflict (id) do nothing;
create policy papers_files_read on storage.objects for select to authenticated using (bucket_id = 'papers' and (public.is_staff()
  or exists (select 1 from public.papers p where p.file = storage.objects.name and p.visibility = 'learners')));
create policy papers_files_write on storage.objects for insert to authenticated with check (bucket_id = 'papers' and public.is_staff());
create policy papers_files_delete on storage.objects for delete to authenticated using (bucket_id = 'papers' and public.is_staff());

-- staff: the handed-in answers of one paper, with who wrote them
create or replace function public.paper_answers(p_paper uuid) returns jsonb
language plpgsql stable security definer set search_path = public, auth as $$
begin
  if not public.is_staff() then raise exception 'staff only' using errcode = '42501'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', a.id, 'status', a.status, 'submitted_at', a.submitted_at, 'score', a.score,
      'email', u.email, 'name', p.display_name) order by a.submitted_at desc), '[]')
    from public.paper_attempts a left join auth.users u on u.id = a.user_id left join public.profiles p on p.id = a.user_id
    where a.paper_id = p_paper and a.status <> 'draft');
end $$;
revoke all on function public.paper_answers(uuid) from public, anon;
grant execute on function public.paper_answers(uuid) to authenticated;
