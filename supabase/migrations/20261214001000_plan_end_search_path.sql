-- Security advisor 0011: pin search_path on plan_end (it uses only built-ins, so an empty path is enough).
alter function public.plan_end(text, timestamptz) set search_path = '';
