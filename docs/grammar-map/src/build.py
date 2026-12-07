import re,json,glob,csv,sys,collections
sys.path.insert(0,'/tmp/gt')
from idx import index
R='/home/claude/atomic-checkpoint/'
UT={3:['Working together','Families','The desert','Look again!','Inventions','Dinosaurs','Puzzles and codes','Our amazing body','Robots'],
    4:['Our community','Earth and beyond','Homes','Food','Adventures','Going places','Australia','Nature matters','School’s out!'],
    5:['Talking about people','Food and health','Places','Special occasions','Our brains','Great stories','Ancient Rome and Egypt','Rainforests','Animal Kingdom']}
BOOK={1:'Global English 1 LB, 2nd ed. (2021), bản scan 178 tr.',2:'Global English 2 LB, 2nd ed. (2021), ISBN 9781108963626',3:'Global English 3 LB, 2nd ed. (2021)',4:'Global English 4 LB, 2nd ed., ISBN 9781108810821',5:'Global English 5 LB, 2nd ed. (2021)',6:'Global English 6 LB, 2nd ed. (2021)',7:'Global English 7 LB, 2nd ed. (2021), bản scan',8:'Global English 8 LB, 2nd ed., bản scan (PDF 290 tr.)',9:'Global English 9 LB, 2nd ed., bản scan'}
ROLE={'new':'Học mới','extend':'Mở rộng','review':'Ôn lại'}
LV={'N':'Nghe hiểu','R':'Nhận diện','C':'Chọn đúng','P':'Tự tạo câu','F':'Sửa lỗi','W':'Vận dụng trong đoạn văn'}
def authoring(st):
    fs=sorted(glob.glob(R+f'content/authoring/esl/stage{st}_u0*.py')) or [R+f'content/authoring/esl/stage{st}.py']
    G={}; T={}; cur=None
    for f in fs:
        for l in open(f):
            if l.startswith('L '): p=[x.strip() for x in l[2:].split('|')]; cur=p[0]; T[cur]=p[1]
            elif l.startswith('G ') and cur: G[cur]=l[2:].split('|')[0].strip()
    return G,T
def isg(q): return (q.get('tap') or {}).get('part')=='gram' or str(q.get('prompt','')).startswith('Choose the word that fits')
GEN={'Knowledge','Listening','Reasoning','Speaking','Vocabulary','Writing','Reading','Use of English','Grammar','Application','Analysis','Understanding'}
def gs(q):
    k=q.get('skill'); return isg(q) or (isinstance(k,str) and k not in GEN)
def content(st,G):
    out=collections.defaultdict(lambda:[0,0]); titles={}
    for f in sorted(glob.glob(R+f'web/content/stage{20+st}-unit*.json')):
        d=json.load(open(f)); titles[d['unit']['n']]=d['unit']['title']
        o2s={k:v.get('sec') for k,v in d['objectives'].items()}; s2s={}
        for s in d['sections']:
            for pool in ('req','prac','adv','more'):
                for q in (s.get(pool) if isinstance(s.get(pool),list) else []):
                    if gs(q):
                        out[s['id']][0]+=1
                        if isinstance(q.get('skill'),str) and q['skill'] not in GEN: s2s.setdefault(q['skill'],s['id'])
        for P,paper in d['tests'].items():
            for q in (paper if isinstance(paper,list) else []):
                if not gs(q): continue
                k=s2s.get(q.get('skill')) if isinstance(q.get('skill'),str) else None
                k=k or o2s.get(q.get('obj'))
                if k: out[k][1]+=1
    return out,titles

import sys; sys.path.insert(0,'/tmp/gt')
from topics import topic
from ex import pages
STOP=set('the a an and or of to in on at for with is are be it its this that these those you your my his her we they he she i not no yes can do does did have has had what who which where when how why one two three use using uses forms form verbs verb more than as by from into about there their them our was were will after before then too very some any all many much like get got make made if but so because lesson unit review words word sentences sentence other each'.split())
def toks(s, keep_short=False):
    w=re.findall(r"[a-z’']+", s.lower().replace('’',"'"))
    return {x.strip("'") for x in w if (len(x)>2 and x not in STOP) or (keep_short and len(x)>1)}
WBPDF={7:lambda p:p-1}
def wb_pages(st):
    try: P=pages(f'wb{st}')
    except Exception: return []
    out=[]
    for i,p in enumerate(P):
        if i<8: continue
        if st<=6:
            ix=index(f'wb{st}')
        out.append((i+1,p))
    return out
def unit_of_wb(st,pdf,ix):
    if st==8: return (pdf-10)//16+1
    if st==9: return (pdf-8)//16+1
    cur=0
    for k,v in sorted(ix.items(), key=lambda kv: kv[1][0]):
        if v[0]<=pdf and v[0]>8: cur=int(k[0])
    return cur
def wb_ref(st,u,les,pat,WP,ix):
    """best Workbook grammar page for this target inside its unit"""
    T=toks(pat.split(':')[0]) | toks(pat)
    best=(0,None,None)
    for pdf,txt in WP:
        if unit_of_wb(st,pdf,ix)!=u: continue
        head=txt[:900]
        if st>=7 and 'Use of English' not in txt[:400]: continue
        sc=len(T & toks(head))
        if st<=6 and ix.get(les) and ix[les][0]<=pdf<=ix[les][0]+1: sc+=3   # the Workbook lesson with the same number
        if sc>best[0]: best=(sc,pdf,txt)
    if not best[1] or best[0]<3: return ''
    parts=[x for x in ('Focus','Practice','Challenge') if re.search(r'\b'+x+r'\b',best[2])]
    n=len(set(re.findall(r'^\s*(\d)\s{1,6}[A-Z]',best[2],re.M)))
    pg=best[1]-1 if st<=7 else best[1]
    return f"WB{st} {'tr.' if st<=7 else 'PDF tr.'} {pg}"+(f" · {' / '.join(parts)}" if parts else '')+(f" · {n} bài tập" if n else '')
def qtext(q): return ' '.join([str(q.get('prompt','')),str(q.get('skill','')),' '.join(str(o.get('t','')) for o in (q.get('options') or []) if o.get('ok') or True),str(q.get('reason','')),str((q.get('tap') or {}).get('rule',''))])
def content2(st):
    """per section: lists of grammar question texts in practice and tests"""
    P=collections.defaultdict(list); E=collections.defaultdict(list); titles={}
    for f in sorted(glob.glob(R+f'web/content/stage{20+st}-unit*.json')):
        d=json.load(open(f)); titles[d['unit']['n']]=d['unit']['title']
        o2s={k:v.get('sec') for k,v in d['objectives'].items()}; s2s={}
        for s in d['sections']:
            for pool in ('req','prac','adv','more'):
                for q in (s.get(pool) if isinstance(s.get(pool),list) else []):
                    if gs(q):
                        P[s['id']].append(qtext(q))
                        if isinstance(q.get('skill'),str) and q['skill'] not in GEN: s2s.setdefault(q['skill'],s['id'])
        for _,paper in d['tests'].items():
            for q in (paper if isinstance(paper,list) else []):
                if not gs(q): continue
                k=(s2s.get(q.get('skill')) if isinstance(q.get('skill'),str) else None) or o2s.get(q.get('obj'))
                if k: E[k].append(qtext(q))
    return P,E,titles
def split(rows_idx, pats, qs):
    """share a lesson's grammar questions between the targets that point at it"""
    if len(rows_idx)==1: return {rows_idx[0]:len(qs)}
    out={i:0 for i in rows_idx}; out['?']=0
    T={i:toks(pats[i],True) for i in rows_idx}
    for q in qs:
        tq=toks(q,True); sc={i:len(T[i]&tq) for i in rows_idx}; m=max(sc.values())
        w=[i for i in rows_idx if sc[i]==m]
        if m==0 or len(w)>1: out['?']+=1
        else: out[w[0]]+=1
    return out
raw=[]
for st in range(1,10):
    for l in open(f'/tmp/gt/map/s{st}.txt'):
        if l.startswith('#') or not l.strip(): continue
        les,pat,can,lv,role,pg,cd,note=[x.strip() for x in l.split('|')]
        raw.append(dict(st=st,les=les,pat=pat,can=can,lv=lv,role=role,pg=pg,cd=cd,note=note,u=int(les.split('.')[0]) if les!='0' else 0))
raw.sort(key=lambda r:(r['st'],r['u'],float(r['les']) if r['les']!='0' else 0))
first={}
for r in raw:
    t=topic(r['pat']); r['topic']=t
    if t.startswith('Check your progress'): r['role2']='review'; r['first']=''; continue
    if t and t not in first: first[t]=r; r['role2']='new'; r['first']='lần đầu ở đây'
    elif t:
        f=first[t]; r['first']=f"Stage {f['st']} · {'Starter' if f['les']=='0' else f['les']}"; r['role2']='review' if r['role']=='review' else 'extend'
    else: r['role2']=r['role']; r['first']=''
rows=[]; rep=[]; changed=0
for st in range(1,10):
    G,T=authoring(st); P,E,CT=content2(st); aligned = st in (1,2,6,7,8,9)
    try: ix=index(f'wb{st}')
    except Exception: ix={}
    WP=wb_pages(st)
    mine=[r for r in raw if r['st']==st]; pats={id(r):r['pat'] for r in mine}
    bycd=collections.defaultdict(list)
    for r in mine:
        if r['cd']: bycd[r['cd']].append(id(r))
    sp={cd:(split(ids,pats,P.get(cd,[])),split(ids,pats,E.get(cd,[]))) for cd,ids in bycd.items()}
    for r in mine:
        u=r['u']; les=r['les']
        utitle='Starter' if les=='0' else (CT.get(u,'') if aligned else UT[st][u-1])
        src=f"{BOOK[st]} · tr. {r['pg']}"+(f" · {r['note']}" if r['note'] else '')
        wbr=wb_ref(st,u if u else 1,les,r['pat'],WP,ix) if not r['topic'].startswith('Check') else ''
        if r['cd']:
            a,b=sp[r['cd']]; pr,te=a[id(r)],b[id(r)]; sh=(a.get('?',0),b.get('?',0)); shared=len(bycd[r['cd']])>1
            camday=f"Bài {r['cd']} “{T.get(r['cd'],'')}” – quy tắc: {G.get(r['cd'],'')}"
            if not aligned: camday+=' · sẽ thay khi dựng lại theo 9 Unit của sách'
            prac=(f'Có – {pr} câu đúng mục tiêu' if pr else ('Thiếu – bài có '+str(sh[0])+' câu ngữ pháp chung, chưa câu nào đúng mục tiêu này' if shared else 'Thiếu'))
            if shared and pr and sh[0]: prac+=f' (+{sh[0]} câu chung của bài)'
            eou=(f'Có – {te} câu đúng mục tiêu' if te else 'Thiếu')
            if shared and te and sh[1]: eou+=f' (+{sh[1]} câu chung)'
        else: camday='Chưa có'; prac='Thiếu'; eou='Thiếu'
        if r['role2']!=r['role']: changed+=1
        rows.append([st,('Starter' if les=='0' else str(u)),utitle,('Starter' if les=='0' else les),r['pat'],r['can'],', '.join(LV[x] for x in r['lv'].split(',')),ROLE[r['role2']],r['topic'],r['first'],src,wbr or ('' if r['topic'].startswith('Check') else 'Chưa khớp được trang Workbook'),'Thiếu – chưa sản xuất',camday,prac,eou])
H=['Stage','Unit','Tên Unit','Lesson','Chủ điểm và mẫu câu','Học sinh cần làm được gì','Mức yêu cầu','Vai trò trong Unit','Nhóm chủ điểm','Đã gặp lần đầu ở','Nguồn Learner’s Book','Workbook','Video Grammar mới','Bài CamDay tương ứng','Practice','End of Unit']
csv.writer(open('/tmp/gt/grammar_map.csv','w',newline='')).writerows([H]+rows)
open('/tmp/gt/site/data.json','w').write('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n]')
print(len(rows),'roles changed',changed)
for st in range(1,10):
    n=[r for r in rows if r[0]==st]
    print(st,len(n),'new',sum(r[7]=='Học mới' for r in n),'ext',sum(r[7]=='Mở rộng' for r in n),'rev',sum(r[7]=='Ôn lại' for r in n),'| WB',sum(r[11].startswith('WB') for r in n),'| prac',sum(r[14].startswith('Có') for r in n),'eou',sum(r[15].startswith('Có') for r in n),'nocd',sum(r[13]=='Chưa có' for r in n))
for i in (5,60,130,300,340): print(rows[i][3:5],rows[i][7:10],rows[i][11],'|',rows[i][14],'|',rows[i][15])
