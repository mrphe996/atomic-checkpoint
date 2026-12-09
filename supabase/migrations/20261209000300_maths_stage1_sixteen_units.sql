-- Maths Stage 1 follows the Learner's Book: sixteen units (unit titles and the free first lesson of every unit).
insert into public.stage_units (stage, unit, title, free_sections) values
 (11, 'stage11-unit01', 'Numbers to 10', array['1.1']),
 (11, 'stage11-unit02', 'Geometry', array['2.1']),
 (11, 'stage11-unit03', 'Fractions', array['3.1']),
 (11, 'stage11-unit04', 'Measures', array['4.1']),
 (11, 'stage11-unit05', 'Working with numbers to 10', array['5.1']),
 (11, 'stage11-unit06', 'Position', array['6.1']),
 (11, 'stage11-unit07', 'Statistics', array['7.1']),
 (11, 'stage11-unit08', 'Time', array['8.1']),
 (11, 'stage11-unit09', 'Numbers to 20', array['9.1']),
 (11, 'stage11-unit10', 'Geometry (2)', array['10.1']),
 (11, 'stage11-unit11', 'Fractions (2)', array['11.1']),
 (11, 'stage11-unit12', 'Measures (2)', array['12.1']),
 (11, 'stage11-unit13', 'Working with numbers to 20', array['13.1']),
 (11, 'stage11-unit14', 'Statistics (2)', array['14.1']),
 (11, 'stage11-unit15', 'Time (2)', array['15.1']),
 (11, 'stage11-unit16', 'Position, direction and patterns', array['16.1'])
on conflict (stage, unit) do update set title = excluded.title, free_sections = excluded.free_sections;   -- the lessons of every unit changed, so the free lesson is the new first one
