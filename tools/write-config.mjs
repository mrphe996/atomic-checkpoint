#!/usr/bin/env node
// Writes web/config.js from environment variables (public values only).
import fs from 'node:fs';
const e = (k, d = '') => process.env[k] || d;
const payos = e('PAYOS', 'off') === 'on';
const cfg = {
  // env: 'test' (staging, data may be reset) | 'production' (real families) | 'demo' (no server)
  env: e('ATOMIC_ENV', process.env.ATOMIC_MODE !== 'live' ? 'demo' : process.env.VERCEL_ENV === 'production' ? 'production' : 'test'),
  mode: e('ATOMIC_MODE', 'demo'), billing: e('BILLING', 'off'),
  apiBase: e('API_BASE', '/api'), directSignup: e('DIRECT_SIGNUP', 'off') === 'on', signupUrl: e('SIGNUP_URL', ''), supabaseUrl: e('SUPABASE_URL'), supabaseAnonKey: e('SUPABASE_ANON_KEY'),
  // international card through Dodo Payments (supabase/functions/dodo): CARD_PAY=dodo turns the "International card" choice on
  cardPay: e('CARD_PAY', 'off'),
  priceLabels: { monthly: e('PRICE_LABEL_MONTHLY', '£9.99 / month'), yearly: e('PRICE_LABEL_YEARLY', '£79 / year') },
  // B2C plans: one subject of a stage, or the whole stage (all its subjects). Labels only until the real checkout is connected.
  stagePrice: e('COURSE_PRICE', 'US$49'), pairPrice: e('PAIR_PRICE', 'US$95'), bundlePrice: e('BUNDLE_PRICE', 'US$119'),
  // stages learners cannot open yet, e.g. LOCKED_STAGES=19 (11–19 = Mathematics Stages 1–9, 22–29 = ESL Stages 2–9). Default: every course is open (26/11/2026).
  lockedStages: e('LOCKED_STAGES', '').split(',').map(x => Number(x.trim())).filter(Boolean),
  // lesson videos live outside the repo: VIDEO_BASE=https://<ref>.supabase.co/storage/v1/object/public/lesson-videos/ (default on Vercel; empty elsewhere = the local web/media/mv files)
  videoBase: e('VIDEO_BASE', process.env.VERCEL ? 'https://camrubtiydncxqyjmkja.supabase.co/storage/v1/object/public/lesson-videos/' : ''),
  // the private bucket's gate: signed links for the videos the account may watch (supabase/functions/media); empty = plain links (local preview)
  videoGate: e('VIDEO_GATE', process.env.VERCEL ? 'https://camrubtiydncxqyjmkja.supabase.co/functions/v1/media' : ''),
  // Vietnamese families pay by bank transfer. PAYOS=on: on payOS's page, into the company's account (supabase/functions/payos); the old VietQR account is locked, not even published.
  // PAYOS off: our own VietQR card with that account, shown only when the bank and account are set.
  payos, vietqr: { ...(payos ? {} : { bank: e('VIETQR_BANK'), account: e('VIETQR_ACCOUNT'), name: e('VIETQR_NAME') }), course: Number(e('VND_COURSE', '1250000')), bundle: Number(e('VND_BUNDLE', '2990000')), vat: Number(e('VAT_PCT', '10')), off12: Number(e('PLAN_YEAR_OFF', '30')) },   // PLAN_YEAR_OFF: percent off two 6-month plans for the 1-year plan;   // VAT_PCT: tax added on top of the price (percent)
  // the company line in the footer (each part shown only when set): COMPANY_NAME, COMPANY_TAX_ID, COMPANY_ADDRESS; COMPANY_REP = the legal representative (contact page and contract)
  // from the business registration certificate (public company details); env vars override
  company: { name: e('COMPANY_NAME', 'CÔNG TY TNHH CÔNG NGHỆ VÀ ĐÀO TẠO GIÁO DỤC ATOMIC (Atomic Education Training and Technology Company Limited)'), taxId: e('COMPANY_TAX_ID', '0110603466'), rep: e('COMPANY_REP', 'Lưu Quang Nghĩa'), phone: e('COMPANY_PHONE', '0333 373 106'), email: e('COMPANY_EMAIL', 'support@camday.academy'),
    address: e('COMPANY_ADDRESS', 'Tầng 14, Tòa nhà Việt Á, Số 9, Phố Duy Tân, Phường Cầu Giấy, Thành phố Hà Nội, Việt Nam') },
  // daily study reminders (Web Push): the VAPID public key; empty = the reminder switch is hidden
  vapidPublicKey: e('VAPID_PUBLIC_KEY'),
  supportEmail: e('SUPPORT_EMAIL', 'support@camday.academy'), legalVersion: '2026-12-27',   // web/legal/<version>.<language>.json
  // the version to come: the Terms page announces it, and on its day (Vietnam) it counts by itself. On production only after the letter to the families, sent 15 days or more before (family-law.md)
  legalNext: process.env.VERCEL_ENV === 'production' ? '' : '2027-01-20',
  // accounts of learners under 16 made before the family rules: until this date a reminder, from this date closed until a parent confirms (empty = reminder only)
  familyBy: e('FAMILY_BY'),
  release: (process.env.VERCEL_GIT_COMMIT_SHA || '').slice(0, 7)
};
if (cfg.mode === 'live' && (!cfg.supabaseUrl || !cfg.supabaseAnonKey)) { console.error('ATOMIC_MODE=live needs SUPABASE_URL and SUPABASE_ANON_KEY'); process.exit(1); }
// the first server calls start sooner when the browser has already opened the connection to Supabase (config.js runs in <head>)
const pre = cfg.supabaseUrl ? `(function () { const l = document.createElement('link'); l.rel = 'preconnect'; l.href = ${JSON.stringify(cfg.supabaseUrl)}; l.crossOrigin = ''; document.head.appendChild(l); })();\n` : '';
const next = cfg.legalNext ? `(function (c) { if (new Date(Date.now() + 252e5).toISOString().slice(0, 10) >= c.legalNext) { c.legalVersion = c.legalNext; c.legalNext = ''; } })(window.ATOMIC_CONFIG);\n` : '';
fs.writeFileSync(process.env.CONFIG_OUT || new URL('../web/config.js', import.meta.url), `/* generated by tools/write-config.mjs */\nwindow.ATOMIC_CONFIG = ${JSON.stringify(cfg, null, 2)};\n${next}${pre}`);
console.log(`web/config.js written (env ${cfg.env}, mode ${cfg.mode}, billing ${cfg.billing})`);
