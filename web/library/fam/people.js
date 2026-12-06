/* Hình rời: people. Every combination of role, hair, face, action, top colour and one extra is its own CamDay drawing,
   all describable in words (en/vi), so a description like "a girl with long red hair waving, glasses" finds its pictures.
   Skin tone is spread across the set by index (it is not a separate count). */
(function () {
  const { family, part } = CamKho, V = (v, en, vi) => ({ v, en, vi });
  part('rig', { title: 'CamDay character rig (IK poses, faces, hair, clothes, props)' });
  const DIMS = [
    { k: 'role', label: { en: 'person', vi: 'người' }, values: [V('girl', 'girl', 'bé gái'), V('boy', 'boy', 'bé trai'), V('woman', 'woman', 'phụ nữ'), V('man', 'man', 'đàn ông'), V('grandma', 'grandma grandmother old woman', 'bà'), V('grandpa', 'grandpa grandfather old man', 'ông')] },
    { k: 'hair', label: { en: 'hair', vi: 'kiểu tóc' }, values: [V('short', 'short hair', 'tóc ngắn'), V('long', 'long hair', 'tóc dài'), V('curly', 'curly hair', 'tóc xoăn'), V('ponytail', 'ponytail', 'tóc buộc đuôi ngựa'), V('spiky', 'spiky hair', 'tóc dựng'), V('bun', 'bun', 'búi tóc')] },
    { k: 'hairc', label: { en: 'hair colour', vi: 'màu tóc' }, values: [V('black', 'black hair', 'tóc đen'), V('brown', 'brown hair', 'tóc nâu'), V('blonde', 'blonde hair fair', 'tóc vàng'), V('red', 'red hair ginger', 'tóc đỏ'), V('grey', 'grey hair gray', 'tóc bạc')] },
    { k: 'face', label: { en: 'feeling', vi: 'cảm xúc' }, values: [V('happy', 'happy smiling', 'vui'), V('sad', 'sad unhappy', 'buồn'), V('angry', 'angry cross', 'giận'), V('surprised', 'surprised', 'ngạc nhiên'), V('scared', 'scared afraid frightened', 'sợ'), V('tired', 'tired sleepy', 'mệt'), V('thinking', 'thinking wondering', 'suy nghĩ'), V('laughing', 'laughing', 'cười lớn')] },
    { k: 'act', label: { en: 'action', vi: 'hành động' }, values: [V('stand', 'standing', 'đứng'), V('wave', 'waving hello goodbye', 'vẫy tay'), V('point', 'pointing', 'chỉ tay'), V('walk', 'walking', 'đi bộ'), V('run', 'running', 'chạy'), V('jump', 'jumping', 'nhảy'), V('sit', 'sitting', 'ngồi'),
      V('raise', 'raising a hand', 'giơ tay'), V('clap', 'clapping', 'vỗ tay'), V('read', 'reading a book', 'đọc sách'), V('write', 'writing', 'viết'), V('eat', 'eating', 'ăn'), V('drink', 'drinking', 'uống'), V('tray', 'carrying a tray returning the tray canteen', 'bưng khay'), V('phone', 'on the phone calling', 'gọi điện')] },
    { k: 'top', label: { en: 'top colour', vi: 'màu áo' }, values: [V('red', 'red top', 'áo đỏ'), V('blue', 'blue top', 'áo xanh dương'), V('green', 'green top', 'áo xanh lá'), V('yellow', 'yellow top', 'áo vàng'), V('purple', 'purple top', 'áo tím'), V('orange', 'orange top', 'áo cam')] },
    { k: 'extra', label: { en: 'extra', vi: 'phụ kiện' }, values: [V('none', '', ''), V('glasses', 'glasses', 'kính'), V('hat', 'hat', 'mũ'), V('backpack', 'backpack school bag', 'ba lô')] }];
  const word = (p, k, lang) => DIMS.find(d => d.k === k).values.find(x => x.v === p[k])[lang].split(' ')[0];
  const describe = (p, lang = 'en') => {
    const D = k => DIMS.find(d => d.k === k).values.find(x => x.v === p[k])[lang];
    if (lang === 'vi') return `${D('role')}, ${D('hair')}, ${D('hairc')}, ${D('face')}, đang ${D('act')}, ${D('top')}${p.extra !== 'none' ? ', ' + D('extra') : ''}`;
    const first = s => s.split(' ')[0], act = { stand: 'standing', wave: 'waving', point: 'pointing', walk: 'walking', run: 'running', jump: 'jumping', sit: 'sitting', raise: 'raising a hand', clap: 'clapping', read: 'reading a book', write: 'writing', eat: 'eating', drink: 'drinking', tray: 'carrying a tray', phone: 'on the phone' }[p.act];
    return `${/^[aeiou]/.test(first(D("face"))) ? "An" : "A"} ${first(D("face"))} ${p.role} with ${p.hair === 'ponytail' || p.hair === 'bun' ? `${p.hairc} hair in a ${p.hair}` : `${p.hair} ${p.hairc} hair`}, ${act}, in a ${p.top} top${p.extra === 'glasses' ? ', with glasses' : p.extra === 'hat' ? ', with a hat' : p.extra === 'backpack' ? ', with a backpack' : ''}.`; };
  family({ id: 'r-person', kind: 'asset', subject: 'Hình rời', stages: [1, 2, 3, 4, 5, 6, 7, 8, 9], w: 200, h: 240, dims: DIMS,
    title: { en: 'People', vi: 'Người' }, context: { en: 'people in any scene', vi: 'người trong mọi cảnh' }, action: { en: 'describe, find, place in a scene', vi: 'mô tả, tìm, đặt vào cảnh' }, topic: 'people describing appearance feelings actions',
    alt: p => describe(p), purpose: p => describe(p), describe,
    // family words, feelings and actions → a person showing them
    match(w) { const base = { role: 'girl', hair: 'short', hairc: 'brown', face: 'happy', act: 'stand', top: 'blue', extra: 'none' };
      const ROLEW = { mother: ['woman', 'long'], mum: ['woman', 'long'], father: ['man', 'short'], dad: ['man', 'short'], sister: ['girl', 'ponytail'], brother: ['boy', 'short'], grandma: ['grandma', 'bun'], grandmother: ['grandma', 'bun'], grandpa: ['grandpa', 'short'], grandfather: ['grandpa', 'short'], girl: ['girl', 'long'], boy: ['boy', 'spiky'], woman: ['woman', 'long'], man: ['man', 'short'] };
      if (ROLEW[w]) return Object.assign(base, { role: ROLEW[w][0], hair: ROLEW[w][1], hairc: /grand/.test(w) ? 'grey' : 'brown', act: 'wave' });
      const FW = { happy: 'happy', sad: 'sad', angry: 'angry', cross: 'angry', surprised: 'surprised', scared: 'scared', afraid: 'scared', frightened: 'scared', tired: 'tired', sleepy: 'tired', laugh: 'laughing', laughing: 'laughing', think: 'thinking', worried: 'scared' };
      if (FW[w]) return Object.assign(base, { face: FW[w] });
      const AW = { wave: 'wave', point: 'point', walk: 'walk', run: 'run', jump: 'jump', sit: 'sit', clap: 'clap', read: 'read', write: 'write', eat: 'eat', drink: 'drink', 'phone call': 'phone', 'raise your hand': 'raise', stand: 'stand' };
      if (AW[w]) return Object.assign(base, { act: AW[w] });
      return null; },
    draw(p) { const f = CamKho.FAM['r-person'], i = f.index(p); return CamRig.person(p, 100, 148, 1.05, (i * 7 + (i >> 5)) % 4); } });
})();
