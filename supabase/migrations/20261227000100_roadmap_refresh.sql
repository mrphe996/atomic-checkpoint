-- News & roadmap: the first list said that things already there were still coming (review of 27 Dec 2026). Only rows nobody has edited are changed; nothing is deleted.
-- 1. staging ran the first insert twice: the second copy is hidden
update public.roadmap r set published = false, updated_at = now()
 where r.published and exists (select 1 from public.roadmap x where x.title = r.title and x.body = r.body and x.id < r.id);
-- 2. what is true today
update public.roadmap r set title = coalesce(n.title, r.title), body = coalesce(n.body, r.body), status = n.status, target = n.target, published = r.published and n.shown, updated_at = now()
  from (values
    ('One stage per learner, with subject plans', null, 'Choose your stage when you sign up, then one subject or the whole stage. The next stage opens when 70% of your practice and Unit Tests are done.', 'released', 'November 2026', true),
    ('Online payment', null, 'Pay for a subject or a whole stage by bank transfer with a QR code.', 'released', 'December 2026', true),
    ('Sign in with Google and Apple', null, null, 'planned', 'December 2026', false),
    ('Weekly report for parents', null, null, 'released', 'December 2026', true),
    ('Install Atomic on your phone', 'Install Camday on your phone', 'Add Camday to your home screen and open it like an app: see Settings.', 'released', 'December 2026', true)
  ) as n(old, title, body, status, target, shown)
 where r.title = n.old and r.updated_at = r.created_at;
