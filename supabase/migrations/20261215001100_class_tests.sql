-- Class tests: a teacher picks practice questions of one unit (up to 30) and sets them, with a title and a due date, as a class test.
-- It is a homework row with a title and question ids; students do it in the app and their answers are kept with their practice,
-- so the class page reads how many each student has done and got right first time. Same rules as homework (teacher or manager).
alter table public.org_homework add column if not exists title text check (title is null or char_length(title) between 1 and 80);
alter table public.org_homework add column if not exists qids text[] check (qids is null or (cardinality(qids) between 1 and 30
  and array_to_string(qids, ',') ~ '^[A-Za-z0-9_.-]{1,40}(,[A-Za-z0-9_.-]{1,40})*$'));

create or replace function public.org_set_test(p_class bigint, p_course int, p_unit int, p_due date, p_title text, p_qids text[]) returns bigint
language plpgsql security definer set search_path = public as $$
declare v bigint;
begin
  if nullif(trim(coalesce(p_title, '')), '') is null then raise exception 'bad_title'; end if;
  if p_qids is null or cardinality(p_qids) = 0 then raise exception 'no_questions'; end if;
  if cardinality(p_qids) > 30 then raise exception 'too_many_questions'; end if;
  v := public.org_set_homework(p_class, p_course, p_unit, p_due, null);   -- checks teacher, course, due date and the open limit
  update public.org_homework set title = left(trim(p_title), 80), qids = (select array_agg(distinct q) from unnest(p_qids) q) where id = v;
  return v;
end $$;
revoke all on function public.org_set_test(bigint, int, int, date, text, text[]) from public, anon;
grant execute on function public.org_set_test(bigint, int, int, date, text, text[]) to authenticated;

create or replace function public.org_class_work(p_class bigint) returns jsonb language plpgsql stable security definer set search_path = public as $$
begin
  if not public.org_can_teach(p_class) then raise exception 'forbidden' using errcode = '42501'; end if;
  return jsonb_build_object(
    'homework', (select coalesce(jsonb_agg(jsonb_build_object('id', h.id, 'course', h.course, 'unit', h.unit, 'due', h.due, 'note', h.note, 'title', h.title, 'qids', h.qids,
        'students', (select coalesce(jsonb_agg(jsonb_build_object('learner_id', l.id, 'name', l.certificate_name,
            'passed', exists (select 1 from public.unit_results r where r.learner_id = l.id and r.unit = public.unit_key(h.course, h.unit)),
            'started', exists (select 1 from public.progress p where p.learner_id = l.id and p.unit = public.unit_key(h.course, h.unit)
                               and exists (select 1 from jsonb_each(coalesce(p.state -> 'items', '{}')) i where (i.value ->> 'done')::boolean)),
            -- a class test: how many of its questions the student has done, and how many right first time
            'qdone', case when h.qids is not null then (select count(*) from public.progress p, unnest(h.qids) q
                       where p.learner_id = l.id and p.unit = public.unit_key(h.course, h.unit) and (p.state -> 'items' -> q ->> 'done')::boolean) end,
            'qright', case when h.qids is not null then (select count(*) from public.progress p, unnest(h.qids) q
                       where p.learner_id = l.id and p.unit = public.unit_key(h.course, h.unit) and (p.state -> 'items' -> q ->> 'done')::boolean
                         and (p.state -> 'items' -> q ->> 'ok')::boolean and coalesce((p.state -> 'items' -> q ->> 'tries')::int, 1) <= 1) end)
          order by l.certificate_name), '[]') from public.learners l where l.class_id = p_class))
        order by h.due, h.id), '[]')
      from public.org_homework h where h.class_id = p_class and h.due >= current_date - 14),
    'units', (select coalesce(jsonb_agg(u order by (u ->> 'first')::numeric nulls last), '[]') from (
      select jsonb_build_object('unit', x.unit, 'started', x.started,
               'first', case when x.done >= 5 then round(100.0 * x.first / x.done) end,
               'test', t.avg, 'tested', coalesce(t.n, 0)) u
      from (select p.unit, count(distinct p.learner_id) started,
                   sum((select count(*) from jsonb_each(coalesce(p.state -> 'items', '{}')) i where (i.value ->> 'done')::boolean)) done,
                   sum((select count(*) from jsonb_each(coalesce(p.state -> 'items', '{}')) i where (i.value ->> 'done')::boolean and (i.value ->> 'ok')::boolean
                        and coalesce((i.value ->> 'tries')::int, 1) <= 1)) first
            from public.progress p join public.learners l on l.id = p.learner_id
            where l.class_id = p_class and p.unit ~ '^stage[0-9]+-unit[0-9]{2}$'
              and substring(p.unit from '^stage([0-9]+)')::int % 10 = (select stage from public.org_classes where id = p_class) group by p.unit) x
      left join (select b.unit, round(avg(b.best)) avg, count(*) n from (
                   select a.learner_id, a.unit, max(a.pct) best from public.attempts a join public.learners l on l.id = a.learner_id
                   where l.class_id = p_class and a.status = 'final' group by 1, 2) b group by b.unit) t on t.unit = x.unit) s));
end $$;

create or replace function public.my_homework(p_learner uuid) returns jsonb language plpgsql stable security definer set search_path = public as $$
begin
  if not public.owns_learner(p_learner) then raise exception 'forbidden' using errcode = '42501'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('id', h.id, 'course', h.course, 'unit', h.unit, 'due', h.due, 'note', h.note, 'title', h.title, 'qids', h.qids,
      'passed', exists (select 1 from public.unit_results r where r.learner_id = p_learner and r.unit = public.unit_key(h.course, h.unit))) order by h.due, h.id), '[]')
    from public.org_homework h join public.learners l on l.class_id = h.class_id and l.id = p_learner
    where h.due >= current_date - 7);
end $$;
