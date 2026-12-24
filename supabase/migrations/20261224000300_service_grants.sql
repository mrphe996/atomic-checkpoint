-- The staging project does not give new tables to the service role by itself: the AI log and the paper attempts could not be read by the functions (daily limits, data export).
grant select, insert, update, delete on public.ai_marks, public.paper_attempts to service_role;
