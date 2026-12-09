-- Science Stages 1 and 2 follow the Learner's Books: unit titles and the free first lesson of every unit.
insert into public.stage_units (stage, unit, title, free_sections) values
 (1, 'stage1-unit01', 'Living things', array['1.1']),
 (1, 'stage1-unit02', 'Sound', array['2.1']),
 (1, 'stage1-unit03', 'Materials in my world', array['3.1']),
 (1, 'stage1-unit04', 'The Earth', array['4.1']),
 (1, 'stage1-unit05', 'Humans', array['5.1']),
 (1, 'stage1-unit06', 'Forces', array['6.1']),
 (2, 'stage2-unit01', 'Environments and habitats', array['1.1']),
 (2, 'stage2-unit02', 'Forces and movement', array['2.1']),
 (2, 'stage2-unit03', 'Getting materials right', array['3.1']),
 (2, 'stage2-unit04', 'Humans and animals grow', array['4.1']),
 (2, 'stage2-unit05', 'Light', array['5.1']),
 (2, 'stage2-unit06', 'Electricity', array['6.1'])
on conflict (stage, unit) do update set title = excluded.title, free_sections = excluded.free_sections;
