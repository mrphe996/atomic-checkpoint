-- A plan closes at its own end time: check every hour instead of once a day (03:23 UTC), so a course is open at most ~1 hour past its end.
select cron.alter_job(job_id := (select jobid from cron.job where jobname = 'expire-plans'), schedule := '7 * * * *');
