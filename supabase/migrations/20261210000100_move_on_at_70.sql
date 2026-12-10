-- One stage per learner: another stage opens when 70 % (was 80 %) of the current stage's Unit Tests are passed.
-- (The app also asks for 70 % of the practice; practice is kept in the learner's own progress, so only the tests are checked here.)
do $$
declare d text;
begin
  select pg_get_functiondef('public.enrol_stage(uuid, int, text)'::regprocedure) into d;
  if position('level_tests_pct(p_learner, v_cur) < 80' in d) = 0 then raise exception 'enrol_stage: 80 %% check not found'; end if;
  d := replace(d, 'level_tests_pct(p_learner, v_cur) < 80', 'level_tests_pct(p_learner, v_cur) < 70');
  d := replace(d, 'finish 80%% of Stage', 'finish 70%% of Stage');
  execute d;
end $$;
