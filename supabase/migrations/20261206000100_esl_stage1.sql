-- Camday English as a Second Language, Stage 1 (course key 21): allow the course everywhere the course keys are listed,
-- add its units, and give testers the course.
alter table public.enrolments drop constraint if exists enrolments_stage_check;
alter table public.enrolments add constraint enrolments_stage_check check (stage in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29));
-- every public function that lists the course keys gets 21 too (enrol_stage, prepare_checkout, …), whatever its latest body is
do $$
declare f record; def text;
begin
  for f in select p.oid from pg_proc p join pg_namespace n on n.oid = p.pronamespace
           where n.nspname = 'public' and p.prokind = 'f' and pg_get_functiondef(p.oid) like '%19, 22, 23, 24, 25, 26, 27, 28, 29%' loop
    def := replace(pg_get_functiondef(f.oid), '19, 22, 23, 24, 25, 26, 27, 28, 29', '19, 21, 22, 23, 24, 25, 26, 27, 28, 29');
    execute def;
  end loop;
end $$;
insert into public.stage_units (stage, unit, title, free_sections) values
 (21, 'stage21-unit01', 'Hello, School!', array['1.1']),
 (21, 'stage21-unit02', 'My Family', array['2.1']),
 (21, 'stage21-unit03', 'Let''s Play', array['3.1']),
 (21, 'stage21-unit04', 'Colours and Clothes', array['4.1']),
 (21, 'stage21-unit05', 'On the Farm', array['5.1']),
 (21, 'stage21-unit06', 'Me and My Senses', array['6.1'])
on conflict (stage, unit) do update set title = excluded.title, free_sections = excluded.free_sections;
insert into public.enrolments (learner_id, stage, method, amount)
select t.learner_id, 21, 'test', 'tester' from public.testers t
on conflict (learner_id, stage) do nothing;
