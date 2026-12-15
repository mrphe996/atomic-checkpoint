// Signed lesson-video links for the side pages (library, Stage 1 practice): the same gate as the app (supabase/functions/media),
// with the saved login of this site if there is one. Empty string = not allowed or not found.
window.vgate = async function (path) {
  const C = window.ATOMIC_CONFIG || {}, f = String(path).replace(/^(\.\.\/)?media\/mv\//, '').split('?')[0];
  if (!C.videoGate) return (C.videoBase || '../media/mv/') + f;
  let tok = null; try { const s = JSON.parse(localStorage.getItem('atomic.session')); if (s && Date.now() < s.expires_at) tok = s.access_token; } catch (e) { }
  const j = await fetch(C.videoGate, { method: 'POST', headers: { 'Content-Type': 'application/json', ...(tok ? { Authorization: 'Bearer ' + tok } : {}) }, body: JSON.stringify({ f }) })
    .then(r => (r.ok ? r.json() : {})).catch(() => ({}));
  return j.url || '';
};
