-- Maths Stage 2 follows the Learner's Book: fifteen units (unit titles and the free first lesson of every unit).
insert into public.stage_units (stage, unit, title, free_sections) values
 (12, 'stage12-unit01', 'Numbers to 100', array['1.1']),
 (12, 'stage12-unit02', 'Geometry', array['2.1']),
 (12, 'stage12-unit03', 'Measures', array['3.1']),
 (12, 'stage12-unit04', 'Statistics', array['4.1']),
 (12, 'stage12-unit05', 'Working with numbers to 100', array['5.1']),
 (12, 'stage12-unit06', 'Money', array['6.1']),
 (12, 'stage12-unit07', 'Time', array['7.1']),
 (12, 'stage12-unit08', 'Numbers to 100 (2)', array['8.1']),
 (12, 'stage12-unit09', 'Statistics (2)', array['9.1']),
 (12, 'stage12-unit10', 'Calculating', array['10.1']),
 (12, 'stage12-unit11', 'Geometry (2)', array['11.1']),
 (12, 'stage12-unit12', 'Telling the time', array['12.1']),
 (12, 'stage12-unit13', 'Measures (2)', array['13.1']),
 (12, 'stage12-unit14', 'Pattern and probability', array['14.1']),
 (12, 'stage12-unit15', 'Symmetry, position and movement', array['15.1'])
on conflict (stage, unit) do update set title = excluded.title, free_sections = excluded.free_sections;
