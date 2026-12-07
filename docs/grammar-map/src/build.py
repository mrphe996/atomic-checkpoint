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
rows=[]; rep=[]
for st in range(1,10):
    G,T=authoring(st); C,CT=content(st,G)
    try: wb=index(f'wb{st}')
    except Exception: wb={}
    aligned = st in (1,2,6,7,8,9)
    for l in open(f'/tmp/gt/map/s{st}.txt'):
        if l.startswith('#') or not l.strip(): continue
        les,pat,can,lv,role,pg,cd,note=[x.strip() for x in l.split('|')]
        u=int(les.split('.')[0]) if les!='0' else 0
        if st==1 and les=='0': utitle='Starter'
        elif st==2 and les=='0': utitle='Starter'
        elif aligned: utitle=CT.get(u if u else 1,'')
        else: utitle=UT[st][u-1]
        if st in (1,2) and les=='0': u_show='Starter'
        else: u_show=f'{u}'
        wbp=wb.get(les); 
        src=f'{BOOK[st]} · '+(pg if pg.startswith('PDF') else f'tr. {pg}')
        if st in (8,9): src+=' (số trang PDF; chưa đối chiếu số trang in)'
        if wbp and not les.endswith(('.7','.9')) or (wbp and st>=7): src+=f' · WB{st} tr. {wbp[1] or "PDF "+str(wbp[0])}'
        if note: src+=f' · {note}'
        if cd:
            pr,te=C.get(cd,[0,0]); g=G.get(cd,'')
            camday=f'Bài {cd} “{T.get(cd,"")}” – quy tắc: {g}'+('' if aligned else ' (CamDay Stage này chưa theo Unit của sách; ghép theo chủ điểm)')
            prac=f'Có – {pr} câu' if pr else 'Có quy tắc, chưa tách câu ngữ pháp'
            eou=f'Có – {te} câu trong 2 đề' if te else 'Chưa có câu gắn mục tiêu này'
        else:
            camday='Chưa có'; prac='Thiếu'; eou='Thiếu'
        rows.append([st,u_show,utitle,les if les!='0' else 'Starter',pat,can,', '.join(LV[x] for x in lv.split(',')),ROLE[role],src,'Thiếu – chưa sản xuất',camday,prac,eou])
    n=[r for r in rows if r[0]==st]
    rep.append((st,len(n),sum(r[7]!='Ôn lại' for r in n),sum(r[11].startswith('Có –') for r in n),sum(r[12].startswith('Có –') for r in n),sum(r[10]=='Chưa có' for r in n), len({r[1] for r in n})))
H=['Stage','Unit','Tên Unit','Lesson','Chủ điểm và mẫu câu','Học sinh cần làm được gì','Mức yêu cầu','Vai trò trong Unit','Nguồn đối chiếu','Video Grammar mới','Bài CamDay tương ứng','Practice','End of Unit']
csv.writer(open('/tmp/gt/grammar_map.csv','w',newline='')).writerows([H]+rows)
json.dump({'H':H,'rows':rows,'rep':rep},open('/tmp/gt/grammar_map.json','w'),ensure_ascii=False)
print(len(rows)); 
for r in rep: print(r)
for r in rows[:3]+rows[60:62]+rows[250:252]: print(r)
