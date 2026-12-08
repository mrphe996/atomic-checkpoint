-- ESL Stage 4 follows Global English 4: nine units (unit titles and the free first lesson of every unit).
insert into public.stage_units (stage, unit, title, free_sections) values
 (24, 'stage24-unit01', 'Our community', array['1.1']),
 (24, 'stage24-unit02', 'Earth and beyond', array['2.1']),
 (24, 'stage24-unit03', 'Homes', array['3.1']),
 (24, 'stage24-unit04', 'Food', array['4.1']),
 (24, 'stage24-unit05', 'Adventures', array['5.1']),
 (24, 'stage24-unit06', 'Going places', array['6.1']),
 (24, 'stage24-unit07', 'Australia', array['7.1']),
 (24, 'stage24-unit08', 'Nature matters', array['8.1']),
 (24, 'stage24-unit09', 'School''s out', array['9.1'])
on conflict (stage, unit) do update set title = excluded.title;   -- keep the free lesson already chosen for existing units
