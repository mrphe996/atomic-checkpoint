"""Pictures of the ESL questions of Stages 3-9: one CamDay drawing of a thing that the question or its text names.
Usage: python3 tools/esl_pics.py [21-29 …]     (all of 23-29 when no course is given; twice gives the same result)
Table: content/authoring/esl_pics.json
  words = {word in the question: drawing}   only things that can be drawn, never a word of an instruction (match, picture, paper, game)
  texts = {"26.1|first line of the text": drawing}   the drawing of a reading text, chosen by hand; other texts take the best word of their title
No picture: matching and speaking tasks, a recording that has pictures, questions about a colour, a number, a look or the meaning of a word, and a drawing of the answer or of an option.
Pictures made by hand (another "fig", "pic", "data") stay. Ours carry "src": "sf". The private keyed copy gives the answers of the tests."""
import collections, glob, json, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
TAB = json.load(open(P('content/authoring/esl_pics.json'), encoding='utf-8')); WORDS, TEXTS = TAB['words'], TAB['texts']
LONG = max(len(w.split()) for w in WORDS)
ORDER = re.compile(r'Listen[^.?!:]*[.?!:]|Read[^.?!:]*[.?!:]|(?:Match|Type|Choose|Write|Complete|Put|Make|Use of English|Practice|Review|Start|Hint)\b[^.?!:]*[.:]|\* Advanced\.')
LOOK = re.compile(r"[’'] means |colou?r|how many|how much|look like|wearing|\bshape|(?:which|what) (?:animal|bird|food|fruit|sport|building|place|object|word|picture)", re.I)


def draws(text):
    """the drawings that the words of a text stand for, longest words first ("wind turbine" before "wind")"""
    ws = re.findall(r"[a-z]+", re.sub(r'\b(Mr|Mrs|Ms|Miss|Dr|Captain|Coach|Professor|Aunt|Uncle) [A-Z]\w+', r'\1', text).lower()); out = []; i = 0   # Mrs Hill is not a hill
    while i < len(ws):
        n = next((n for n in range(LONG, 0, -1) if ' '.join(ws[i:i + n]) in WORDS), 0)
        if n: out.append(WORDS[' '.join(ws[i:i + n])])
        i += n or 1
    return out


def right(q):
    """all right answers of a question as one string"""
    out = [o.get('t', '') for o in q.get('options') or [] if isinstance(o, dict) and o.get('ok')]
    for k in ('answer', 'answers', 'accept', 'alts', 'blanks', 'model'): out.append(json.dumps(q.get(k) or '', ensure_ascii=False))
    return ' '.join(map(str, out))


heard = lambda q: (q.get('listen') or {}).get('pics')   # the recording has its own pictures
key = lambda st, u, text: f'{st}.{u}|{text.split(chr(10))[0][:75]}'
ours = lambda q: not (q.get('pic') or q.get('data') or q['type'] in ('graph', 'label', 'table', 'sim', 'scale') or (q.get('fig') and not (isinstance(q['fig'], dict) and q['fig'].get('src') == 'sf')))
fig = lambda d: {'kind': 'scene', 'h': 170, 'art': [['@' + d, 240, 85, 160]], 'src': 'sf'}


def course(st):
    files = sorted(glob.glob(P(f'web/content/stage{st}-unit*.json'))); units = [(f, json.load(open(f, encoding='utf-8'))) for f in files]; full = {}
    allq = lambda d: [q for s in d['sections'] for k in ('req', 'prac', 'adv', 'more') for q in s.get(k) or []] + [q for p in (d.get('tests') or {}).values() if isinstance(p, list) for q in p]
    for f in glob.glob(P(f'content/private/align/esl/keyed/stage{st}-unit*.json')): full.update({q['id']: q for q in allq(json.load(open(f, encoding='utf-8')))})
    df = collections.Counter(); [df.update(set(draws((q.get('ctx') or '') + ' ' + q['prompt']))) for f, d in units for q in allq(d)]
    new = {}; stat = collections.Counter()
    for f, d in units:
        u = int(re.search(r'unit(\d+)', f).group(1)); byt = collections.defaultdict(list); [byt[q['ctx']].append(q) for q in allq(d) if q.get('ctx')]
        for text, qs in byt.items():
            head = text.split('\n')[0]; title = draws(head if len(head) <= 70 else head[:110]); body = collections.Counter(draws(text)); said = set(draws(' '.join(right(full.get(q['id'], q)) for q in qs))) - set(title)
            pick = [TEXTS[key(st, u, text)]] if key(st, u, text) in TEXTS else []
            pick += sorted((w for w in body if w not in said), key=lambda w: -(3 * title.count(w) + min(3, body[w]) - .45 * math.log(df[w] + 1)))
            for q in qs: new[q['id']] = pick[0] if pick and not heard(q) else None
        for q in allq(d):
            if q.get('ctx') or heard(q) or q['type'] in ('repeat', 'speak', 'match', 'order') or LOOK.search(q['prompt']): new.setdefault(q['id'], None); continue
            k = full.get(q['id'], q); no = set(draws(right(k) + ' ' + ' '.join(str(o.get('t', '')) for o in q.get('options') or [] if isinstance(o, dict))))
            task = ' '.join(re.split(r'(?<=[.?!:])\s', q['prompt'])[:2]) if q['type'] == 'para' else ORDER.sub(' ', q['prompt'])   # a writing task says at once what it is about
            c = [w for w in draws(task) if w not in no]; new[q['id']] = min(c, key=lambda w: df[w]) if c else None
    for paths in (files, glob.glob(P(f'content/private/align/esl/keyed/stage{st}-unit*.json'))):
        for f in paths:
            d = json.load(open(f, encoding='utf-8'))
            for q in allq(d):
                if q['id'] not in new or not ours(q): continue
                q.pop('fig', None)
                if new[q['id']]: q['fig'] = fig(new[q['id']])
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    qs = [q for f in files for q in allq(json.load(open(f, encoding='utf-8')))]; seen = sum(bool(q.get('fig') or q.get('pic') or q.get('data') or heard(q)) for q in qs)
    print(f'stage{st}: {len(qs)} questions, {seen} with a picture ({100 * seen // len(qs)}%), {sum((q.get("fig") or {}).get("src") == "sf" for q in qs)} from this tool')


if __name__ == '__main__':
    assert draws('Mrs Hill feeds the red panda') == ['redpanda']
    assert draws('Match the words. A wind turbine on the islands') == ['windturbine', 'island'] and not draws('Match each picture')
    for st in sys.argv[1:] or range(23, 30): course(int(st))
