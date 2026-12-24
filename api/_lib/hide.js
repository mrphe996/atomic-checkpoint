// What a child types may hold a name, an address or a number the AI service has no need for: taken out before the text leaves Camday.
// shortcut: the learner's own names, e-mail addresses and Vietnamese phone numbers; a friend's name still goes through (would need a names model)
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const plain = s => [...s].map(c => { const b = c.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace('đ', 'd').replace('Đ', 'D'); return b.length === c.length ? b : c; }).join('');   // "Trần" → "Tran", same length
export function hide(text, l) {
  let t = String(text == null ? '' : text).normalize('NFC').replace(/[^\s@]+@[^\s@]+\.[^\s@]+/g, '[email]').replace(/(?<!\d)(?:\+?84[ .-]?|0)\d(?:[ .-]?\d){8}(?!\d)/g, '[phone]');
  const full = String((l && l.certificate_name) || '').normalize('NFC').trim(), nick = String((l && l.nickname) || '').normalize('NFC').trim();
  if (/\s/.test(full)) {   // the whole name, also typed without accents or capitals
    const re = new RegExp(`(?<![\\p{L}\\p{N}])${esc(plain(full))}(?![\\p{L}\\p{N}])`, 'giu'); let at = 0, out = '';
    for (const m of plain(t).matchAll(re)) { out += t.slice(at, m.index) + '[name]'; at = m.index + m[0].length; }
    t = out + t.slice(at);
  }
  return nick.length >= 4 ? t.replace(new RegExp(`(?<![\\p{L}\\p{N}])${esc(nick)}(?![\\p{L}\\p{N}])`, 'gu'), '[name]') : t;   // exactly as written: "An" or "will" is also a word of the lesson
}
