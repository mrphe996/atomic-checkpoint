-- payOS: the edge function (supabase/functions/payos) writes each order to the payment ledger before it can be paid and reads it back when the
-- money arrives. Projects made since late 2026 no longer give the service role new tables by themselves. Nobody else gets access (no policies).
grant select, insert on public.bank_txns to service_role;
