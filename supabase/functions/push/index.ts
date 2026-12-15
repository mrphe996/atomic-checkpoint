// POST /functions/v1/push — woken daily by pg_cron (public.push_kick). Sends each device at most one reminder a day, so it needs no caller check.
import webpush from 'npm:web-push@3.6.7';
import { run } from './push.js';
const env = (k: string) => Deno.env.get(k) || '';
Deno.serve(async () => {
  try {
    if (env('VAPID_PUBLIC_KEY') && env('VAPID_PRIVATE_KEY')) webpush.setVapidDetails(env('VAPID_SUBJECT') || 'mailto:support@camday.academy', env('VAPID_PUBLIC_KEY'), env('VAPID_PRIVATE_KEY'));
    return Response.json(await run(env, (sub: unknown, body: string) => webpush.sendNotification(sub as webpush.PushSubscription, body, { TTL: 6 * 3600 })));
  } catch (e) { console.error(e); return Response.json({ error: 'server' }, { status: 500 }); }
});
