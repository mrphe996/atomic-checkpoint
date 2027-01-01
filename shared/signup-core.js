/* Camday — what the sign-up page, its server (api/signup.js) and the demo backend decide alike: ages, the Stages that fit them, first names and login names.
   Only the year of birth is asked, so an age is the one reached during this year (Vietnam). A school year begins in August: a child of Grade 1 is six then, five or seven is usual too.
   Cambridge Stage n is the school year of children who are n + 4 when it begins; a Stage below and one above are open as well. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(); else root.SignupCore = factory();
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  const YOUNGEST = 4, OLDEST = 18, TOP = 9;   // TOP: the highest Stage that is open
  const vn = now => new Date((now === undefined ? Date.now() : Number(now)) + 7 * 36e5), year = now => vn(now).getUTCFullYear();
  const age = (by, now) => year(now) - by, atSchool = (by, now) => age(by, now) - (vn(now).getUTCMonth() < 7 ? 1 : 0), cap = n => Math.max(1, Math.min(TOP, n));
  const words = name => String(name).normalize('NFC').trim().split(/\s+/), plain = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase().replace(/[^a-z0-9]/g, '');
  // a Vietnamese name ends with the first name, others begin with it. shortcut: told by its letters or by one of the common family names; whoever it gets wrong changes the name in Settings
  const vietnamese = w => /[ăđơưạ-ỹ]/i.test(w.join('')) || /^(nguyen|tran|le|pham|hoang|huynh|phan|vu|vo|dang|bui|do|ho|ngo|duong|ly)$/.test(plain(w[0]));
  const given = name => { const w = words(name); return w[w.length > 1 && vietnamese(w) ? w.length - 1 : 0]; };
  return { YOUNGEST, OLDEST, age, atSchool, given,
    years: now => Array.from({ length: OLDEST - YOUNGEST + 1 }, (_, i) => year(now) - YOUNGEST - i),
    fits: (by, now) => Number.isInteger(by) && age(by, now) >= YOUNGEST && age(by, now) <= OLDEST,
    under16: (by, turned16, now) => age(by, now) < 16 || (age(by, now) === 16 && turned16 !== true),   // in the year of the 16th birthday one more question settles it
    stages: (by, now) => [cap(atSchool(by, now) - 5), cap(atSchool(by, now) - 3)],   // [lowest, highest]; from 14 on both are the highest open Stage
    usual: (by, now) => cap(atSchool(by, now) - 4),
    // Nguyễn Minh An, 2018 → annm18: for a child whose parent's address already opens the account of a brother or sister
    login: (name, by) => { const w = words(name), g = given(name); return (plain(g).slice(0, 12) + w.filter(x => x !== g).map(x => plain(x).slice(0, 1)).join('').slice(0, 3) || 'camday') + String(by).slice(-2); } };
});
