-- ESL Stage 5 follows Global English 5: nine units (unit titles and the free first lesson of every unit).
insert into public.stage_units (stage, unit, title, free_sections) values
 (25, 'stage25-unit01', 'Talking about people', array['1.1']),
 (25, 'stage25-unit02', 'Staying healthy', array['2.1']),
 (25, 'stage25-unit03', 'Places', array['3.1']),
 (25, 'stage25-unit04', 'Special occasions', array['4.1']),
 (25, 'stage25-unit05', 'Our brains', array['5.1']),
 (25, 'stage25-unit06', 'Great stories', array['6.1']),
 (25, 'stage25-unit07', 'Ancient Rome and Egypt', array['7.1']),
 (25, 'stage25-unit08', 'Rainforests', array['8.1']),
 (25, 'stage25-unit09', 'Animal kingdom', array['9.1'])
on conflict (stage, unit) do update set title = excluded.title;   -- keep the free lesson already chosen for existing units
