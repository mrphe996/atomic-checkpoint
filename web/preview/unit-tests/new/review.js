(() => {
  'use strict';
  const groups = {"stage17":"Math · Stage 7 (1 Unit)","stage18":"Math · Stage 8 (1 Unit)","stage19":"Math · Stage 9 (14 Unit)","stage7":"Science · Stage 7 (3 Unit)","stage8":"Science · Stage 8 (4 Unit)","stage9":"Science · Stage 9 (9 Unit)"};
  const byId = id => document.getElementById(id), course=byId('course'), unit=byId('unit'), form=byId('form'), changed=byId('changed'), questions=byId('questions'), summary=byId('summary'), jump=byId('jump');
  const params = new URLSearchParams(location.search), initialUnit = params.get('unit'), initialGroup = initialUnit?.split('-')[0];
  const cache = new Map(); let current=[], request=0;
  function node(tag,cls,txt){const e=document.createElement(tag); if(cls)e.className=cls; if(txt!=null)e.textContent=txt;return e;}
  function option(value,text){const e=node('option','',text);e.value=value;return e;}
  course.replaceChildren(...Object.entries(groups).map(([id,label])=>option(id,label)));
  if(Object.hasOwn(groups,initialGroup)) course.value=initialGroup;
  if(params.get('form')==='B') form.value='B';
  changed.checked=params.get('changed')==='1';
  function render(){
    const u=current.find(x=>x.id===unit.value); if(!u)return;
    const qs=u.tests[form.value], edits=new Set(u.changed[form.value]), visible=qs.map((q,i)=>({q,i:i+1})).filter(({i})=>!changed.checked||edits.has(i));
    summary.textContent=`Unit ${u.n}: ${u.title} · Đề ${form.value} · ${qs.length} câu · ${qs.reduce((n,q)=>n+(q.pts||1),0)} điểm · ${edits.size} câu sửa`;
    questions.replaceChildren(); jump.replaceChildren();
    for(const {q,i} of visible){
      const a=node('a',edits.has(i)?'revised':'',String(i));a.href='#q'+i;jump.append(a);
      const card=node('article','qcard'+(edits.has(i)?' revised':''));card.id='q'+i;
      const header=node('div','qhead'), left=node('span','review-label','Câu '+i), right=node('span','review-mark',String(q.pts||1)+' điểm');
      left.append(node('small','',q.id));if(edits.has(i))right.prepend(node('span','review-badge','Đã sửa'));
      header.append(left,right);card.append(header,node('p','qp',q.prompt));questions.append(card);
      try{QE.renderBody(q,card,{seed:'staging-unit-review',live:false});if(course.value.startsWith('stage1'))window.AtomicMath?.typeset(card);}
      catch(err){card.append(node('p','review-error','Không thể hiển thị dạng câu này.'));console.error(q.id,err);}
    }
    const p=new URLSearchParams({unit:u.id,form:form.value});if(changed.checked)p.set('changed','1');
    history.replaceState(null,'',location.pathname+'?'+p.toString());
  }
  async function load(preferred){
    const group=course.value, token=++request; summary.textContent='Đang tải đề…';questions.replaceChildren();jump.replaceChildren();unit.disabled=true;
    try{
      if(!Object.hasOwn(groups,group))throw Error('Invalid course');
      if(!cache.has(group)){const res=await fetch('/preview/unit-tests/new/'+group+'.json',{cache:'no-store'});if(!res.ok)throw Error('HTTP '+res.status);cache.set(group,await res.json());}
      if(token!==request)return;current=cache.get(group);
      if(!Array.isArray(current)||!current.length)throw Error('Empty course');
      unit.replaceChildren(...current.map(u=>option(u.id,'Unit '+u.n+' · '+u.title)));
      if(current.some(u=>u.id===preferred))unit.value=preferred;unit.disabled=false;render();
    } catch(e){if(token!==request)return;summary.textContent='Không tải được đề. Vui lòng thử lại.';questions.append(node('p','review-error','Không thể tải dữ liệu. Hãy tải lại trang.'));console.error(e);}
  }
  course.addEventListener('change',()=>load());unit.addEventListener('change',render);form.addEventListener('change',render);changed.addEventListener('change',render);
  load(initialUnit);
})();