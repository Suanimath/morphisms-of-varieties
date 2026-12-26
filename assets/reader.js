/* Progressive enhancement. Article bodies, formulae and citations are static. */
'use strict';
(() => {
  const $ = id => document.getElementById(id);
  const root = document.body.dataset.root, mode = document.body.dataset.mode;
  const url = new URL(location.href), args = url.searchParams;
  const volume = {T:'Textbook',R:'Research'};
  const node = (what,txt,cls) => {
    const el = document.createElement(what);
    if (txt) el.textContent = txt;
    if (cls) el.className = cls;
    return el;
  };
  const anchor = (href,txt,cls) => {
    const a = node('a',txt,cls);
    a.href = href;
    return a;
  };
  const tagURL = id => root + 'tag/' + id + '/index.html';
  const simplify = s => (s||'').normalize('NFKD').toLowerCase().replace(/\p{Mn}/gu,'')
       .replace(/ﬁ/g,'fi').replace(/ﬂ/g,'fl').replace(/œ/g,'oe').replace(/ø/g,'o')
       .replace(/ł/g,'l').replace(/ß/g,'ss').replace(/fiber/g,'fibre').replace(/non[\s-]reduced/g,'nonreduced')
       .replace(/p[\s–-]adic/g,'p adic').replace(/\\([a-zA-Z]+)/g,'$1')
       .replace(/[{_$^}]/g,'').replace(/[^a-z0-9.\p{L}]+/gu,' ').trim();
  const startCase = t => t.charAt(0).toUpperCase()+t.slice(1);
  const terms = s => (s.match(/"[^"]*"|“[^”]*”|[^\s]+/g)||[]).map(simplify).filter(Boolean);
  const debounce = (fn,ms=90) => {
    let timer;
    return (...a) => { clearTimeout(timer); timer=setTimeout(()=>fn(...a),ms); };
  };

  document.documentElement.classList.add('js');
  const toggle=$('nav-btn');
  toggle.hidden=false;
  toggle.onclick=()=>toggle.setAttribute('aria-expanded',String($('nav').classList.toggle('active')));

  // Find anchors inside closed proofs and allow printing the complete argument.
  function showHash(){
    if (!location.hash) return;
    let id;
    try { id=decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target=$(id);
    if (!target) return;
    let changed=false;
    for(let x=target;x;x=x.parentElement){
      if(x.tagName==='DETAILS' && !x.open){ x.open=true; changed=true; }
    }
    if(changed) target.scrollIntoView();
  }
  showHash();
  window.addEventListener('hashchange',showHash);
  let toClose=[];
  window.addEventListener('beforeprint',()=>{
    toClose=Array.from(document.querySelectorAll('details.proof:not([open]), .tocrow details:not([open])'));
    toClose.forEach(d=>d.open=true);
  });
  window.addEventListener('afterprint',()=>toClose.forEach(d=>d.open=false));
  if($('expand')){
    const button=$('expand'), proofs=[...document.querySelectorAll('details.proof')];
    const all=()=>proofs.every(el=>el.open);
    const update=()=>button.textContent=all()?'Hide all proofs':'Show all proofs';
    button.hidden=false; update();
    button.onclick=()=>{const next=!all();proofs.forEach(el=>el.open=next);update();};
    proofs.forEach(el=>el.ontoggle=update);
  }
  for(const button of document.querySelectorAll('.copy')){
    const original=button.textContent;
    button.hidden=false;
    let timer;
    button.onclick=async()=>{
      const text=button.dataset.url || $(button.dataset.copy).textContent;
      try{
        await navigator.clipboard.writeText(text);
        button.textContent='Copied';
      }catch{
        const el=node('textarea');
        el.value=text;el.setAttribute('aria-label','Copy this text');
        button.after(el);el.select();
        let ok=false;
        try{ok=document.execCommand('copy');}catch{}
        if(ok){button.textContent='Copied';el.remove();}
        else{button.textContent='Select and copy';el.onblur=()=>el.remove();}
      }
      clearTimeout(timer);timer=setTimeout(()=>button.textContent=original,2000);
    };
  }

  // The real x-line on the cover diagram. The complex fibre has length two.
  if($('project-x')){
    const slider=$('project-x'), output=$('project-y');
    slider.parentNode.hidden=false;
    function draw(){
      const x=Number(slider.value)/100,t=x*x*x-x;
      const u=172+124*x,v=46*Math.sqrt(Math.max(t,0));
      const top=$('f-top'),bottom=$('f-bottom'),line=$('f-line');
      for(const c of [top,bottom,$('f-base')])c.setAttribute('cx',String(u));
      top.setAttribute('cy',118-v);bottom.setAttribute('cy',118+v);
      line.setAttribute('x1',u);line.setAttribute('x2',u);
      line.setAttribute('y1',118-v);
      top.style.display=t<0?'none':'';
      bottom.style.display=t<=0?'none':'';
      line.setAttribute('stroke-dasharray',t<0?'3 5':'none');
      output.textContent='x = '+x.toFixed(2)+' · '+(t<0?'No real point above x':t===0?'One ramification point of multiplicity 2':'Two real points with y ≈ ±'+Math.sqrt(t).toFixed(3));
    }
    slider.oninput=draw;draw();
  }

  // Load the shared index on demand. An ordinary script also works after unzip.
  let ready,records,byTag,graph;
  function load(){
    if(ready) return ready;
    ready=new Promise((resolve,reject)=>{
      const s=node('script');s.src=root+'assets/search-index.js';
      s.onload=()=>{
        graph=window.MV_LINKS;
        records=window.MV_INDEX.map(([tag,ed,kind,num,title,ch,intro,text,worked])=>{
          const type=kind==='chapter' && /^[A-Z]$/.test(num)?'Appendix':startCase(kind);
          const ref=type+' '+num;
          const main=title || intro || ref;
          const head=simplify(title),question=simplify(intro);
          return {tag,ed,kind,num,title,ch,intro,text,worked,ref,main,head,question,
            meta:simplify(volume[ed]+' '+ref+' '+tag+' '+ch),
            body:simplify(text)};
        });
        byTag=new Map(records.map(row=>[row.tag,row]));
        resolve(records);
      };
      s.onerror=()=>reject(new Error('Could not load the local index.'));
      document.head.append(s);
    });
    return ready;
  }
  function matches(q,ed='',kind=''){
    const requested=terms(q), phrase=simplify(q);
    const selected=[];
    const asTag=/^(?:tag )?mv *\d+$/i.test(phrase)?phrase.replace(/^(?:tag )?mv */,'MV'):'';
    for(const rec of records){
      if((ed && rec.ed!==ed) || (kind && (kind==='worked'?!rec.worked:kind!==rec.kind)))continue;
      if(asTag&& !rec.tag.startsWith(asTag))continue;
      if(rec.tag===asTag){selected.push([5000,rec]);continue;}
      if(!requested.length){
        if(kind || ed)selected.push([1,rec]);
        continue;
      }
      let score=0, hit=true;
      for(const token of requested){
        if(rec.head.includes(token))score+=55;
        else if(rec.question.includes(token))score+=28;
        else if(rec.meta.includes(token))score+=16;
        else if(rec.body.includes(token))score+=4;
        else if(asTag)score+=1;
        else {hit=false;break;}
      }
      if(!hit)continue;
      if(rec.head===phrase)score+=240;
      else if(rec.head.startsWith(phrase))score+=90;
      else if(rec.head.includes(phrase))score+=55;
      if(rec.num===phrase || rec.ref.toLowerCase()===phrase)score+=350;
      if(rec.kind==='chapter'||rec.kind==='section')score+=7;
      selected.push([score,rec]);
    }
    return selected.sort((a,b)=>b[0]-a[0]).map(pair=>pair[1]);
  }
  function tagLine(row){
    return row.tag+' · '+volume[row.ed]+' · '+row.ref;
  }
  const shorten=(s,n=109)=>s.length>n?s.slice(0,n-1).replace(/\s\S*$/,'')+'…':s;
  const quick=$('quick'), menu=$('suggestions');
  let active=-1,items=[];
  const close=()=>{menu.hidden=true;active=-1;quick.removeAttribute('aria-activedescendant');quick.setAttribute('aria-expanded','false');};
  quick.setAttribute('role','combobox');
  quick.setAttribute('aria-autocomplete','list');menu.setAttribute('role','listbox');
  close();
  const suggest=debounce(async()=>{
    const q=quick.value.trim();
    if(!q){close();return;}
    try{await load();}
    catch{menu.replaceChildren(anchor(root+'tags.html','Open the tag index'));menu.hidden=false;return;}
    if(q!==quick.value.trim()||document.activeElement!==quick)return;
    const top=matches(q).slice(0,6);
    items=top.map(r=>{
      const item=anchor(tagURL(r.tag),shorten(r.main,91));
      item.prepend(node('span',tagLine(r)));
      return item;
    });
    items.push(anchor(root+'search.html?q='+encodeURIComponent(q),top.length?'All matching entries →':'No matches. Try a different query →','all'));
    items.forEach((el,i)=>{el.id='hit-'+i;el.setAttribute('role','option');el.tabIndex=-1;});
    active=-1;menu.replaceChildren(...items);menu.hidden=false;
    quick.setAttribute('aria-expanded','true');
    quick.removeAttribute('aria-activedescendant');
  });
  quick.oninput=quick.onfocus=suggest;
  quick.onkeydown=ev=>{
    if(ev.key==='Escape'){close();quick.blur();ev.preventDefault();return;}
    if(menu.hidden)return;
    if(ev.key==='Enter' && active>=0){
      ev.preventDefault();items[active].click();return;
    }
    if(ev.key==='ArrowDown'||ev.key==='ArrowUp'){
      ev.preventDefault();
      const dir=ev.key==='ArrowDown'?1:-1;
      active=active<0?(dir===1?0:items.length-1):(active+dir+items.length)%items.length;
      items.forEach((el,i)=>{el.classList.toggle('active',i===active);el.setAttribute('aria-selected',String(i===active));});
      quick.setAttribute('aria-activedescendant',items[active].id);
      items[active].scrollIntoView({block:'nearest'});
    }
  };
  document.addEventListener('pointerdown',e=>{if(!quick.form.contains(e.target))close();});
  document.addEventListener('focusin',e=>{if(!quick.form.contains(e.target))close();});
  document.addEventListener('keydown',ev=>{
    if(ev.key==='/'&&!ev.metaKey&&!ev.altKey&&!ev.ctrlKey && !ev.target.matches('input,textarea,select,[contenteditable]')){
      ev.preventDefault();(mode==='search'?$('query'):quick).focus();
    }
  });

  // The full text form also supports an empty query with a filter, for
  // example all worked solutions in the textbook.
  function message(el){
    el.replaceChildren(node('p','The local search index could not be loaded.'),anchor(root+'tags.html','Browse the complete list of tags.'));
  }
  function setParam(key,value){
    if(value) args.set(key,value);else args.delete(key);
  }
  function updateLocation(){
    try{history.replaceState(null,'',url.href);}catch{}
  }
  if(mode==='search'){
    const form=$('full-search'),field=$('query'),kind=$('kind'),ed=$('edition'),results=$('results'),count=$('count');
    const more=document.querySelector('.more-results');
    field.value=args.get('q')||'';kind.value=args.get('kind')||'';ed.value=args.get('edition')||'';
    const example=['Torelli','Stein factor','étale cohomology'];
    let current=[],shown=0;
    const append=()=>{
      const chunk=document.createDocumentFragment();
      for(const r of current.slice(shown,shown+25)){
        const el=node('section',null,'result');
        const h=node('h2'),meta=node('div',volume[r.ed]+' · '+r.ref+(r.worked?' · Worked solution':''),'fine');
        meta.prepend(node('span',r.tag,'tag'));
        h.append(anchor(tagURL(r.tag),shorten(r.main,142)));
        el.append(meta,h);
        const line=(r.title && r.intro && r.intro!==r.title)?r.intro:(r.ch!==r.main?r.ch:'');
        if(line)el.append(node('p',line));
        chunk.append(el);
      }
      results.append(chunk);shown+=25;more.hidden=shown>=current.length;
    };
    more.onclick=append;
    async function search(){
      const q=field.value.trim();
      setParam('q',q);setParam('kind',kind.value);setParam('edition',ed.value);updateLocation();
      if(!q && !ed.value && !kind.value){
        count.textContent='Try a word, a quoted phrase, a section number or a tag.';
        results.replaceChildren();more.hidden=true;return;
      }
      count.textContent='Searching…';
      try{await load();}catch{message(count);return;}
      if(q!==field.value.trim())return;
      current=matches(q,ed.value,kind.value);shown=0;
      count.textContent=(current.length?current.length.toLocaleString()+(current.length===1?' result':' results'):'No results. Try fewer words or change the filters.');
      results.replaceChildren();append();
    }
    form.onsubmit=ev=>{ev.preventDefault();search();};
    field.oninput=debounce(search,160);
    ed.onchange=kind.onchange=search;
    search();
  }
  if(mode==='tags'||mode==='bibliography'){
    const tags=mode==='tags',field=tags?$('tag-filter'):$('bib-filter');
    const list=tags?[...$('tag-list').children]:[...document.querySelectorAll('.bib-list>li')];
    const indexed=list.map(el=>[el,simplify(tags?el.textContent:el.querySelector('.bib-details').textContent)]);
    const ed=$('edition'),kind=$('kind');
    field.value=args.get('q')||'';
    if(tags){ed.value=args.get('edition')||'';kind.value=args.get('kind')||'';}
    function filter(){
      const q=field.value.trim(),wanted=terms(q);
      let n=0;
      for(const [el,text] of indexed){
        el.hidden=!!((tags && ((ed.value && el.dataset.ed!==ed.value)||(kind.value && el.dataset.kind!==kind.value)))
          || !wanted.every(t=>text.includes(t)));
        if(!el.hidden)n++;
      }
      $('found').textContent='Showing '+n.toLocaleString()+' of '+list.length.toLocaleString()+(tags?' entries':' works');
      setParam('q',q);if(tags){setParam('edition',ed.value);setParam('kind',kind.value);}
      updateLocation();
    }
    field.oninput=debounce(filter);
    if(tags)ed.onchange=kind.onchange=filter;
    filter();
  }
  if(mode==='references'){
    const input=$('tag-entry'),out=$('tree');
    input.value=(args.get('tag')||'').toUpperCase().slice(0,12);
    const treeURL=id=>root+'references.html?tag='+id;
    const branch=(id,dir,path)=>{
      const r=byTag.get(id);
      const el=node('div',null,'branch');
      const title=tagLine(r)+' · '+shorten(r.main,94);
      const edges=graph[id][dir];
      if(path.includes(id)||path.length>=6||!edges.length){
        const row=node('p');
        row.append(anchor(tagURL(id),title));
        if(path.includes(id))row.append(' · Already on this path');
        else if(edges.length)row.append(' · ',anchor(treeURL(id),'Continue'));
        el.append(row);return el;
      }
      const detail=node('details'),intro=node('p');
      detail.append(node('summary',title+' ('+edges.length+')'));
      intro.append(anchor(tagURL(id),'Read this entry'),' · ',anchor(treeURL(id),'Start here'));
      detail.append(intro);el.append(detail);
      detail.ontoggle=()=>{
        if(!detail.open||detail.childElementCount!==2)return;
        detail.append(...edges.map(t=>branch(t,dir,path.concat(id))));
      };
      return el;
    };
    async function explore(){
      try{await load();}catch{message(out);return;}
      const id=input.value.trim().toUpperCase().replace(/\s/g,'');
      setParam('tag',id);updateLocation();
      out.replaceChildren();
      if(!id){
        const start=records.find(r=>graph[r.tag][0].length>=5&&graph[r.tag][1].length>=4)||records[0];
        const p=node('p','Begin with an entry from the ');
        p.append(anchor(root+'tags.html','tag index'),' or try ',anchor(treeURL(start.tag),tagLine(start)),'.');
        out.append(p);return;
      }
      const row=byTag.get(id);
      if(!row){
        out.append(node('p','Unknown tag. Check the letters and digits.'),anchor(root+'tags.html','Look up a tag'));return;
      }
      const h=node('h2',null,'tree-title');
      h.append(node('span',tagLine(row),'fine'),anchor(tagURL(id),row.main));out.append(h);
      graph[id].forEach((links,dir)=>{
        out.append(node('h3',(dir?'Cited by':'References')+' ('+links.length+')'));
        if(!links.length)out.append(node('p','No explicit cross-references in this direction.','fine'));
        else out.append(...links.map(t=>branch(t,dir,[id])));
      });
    }
    input.form.onsubmit=ev=>{ev.preventDefault();explore();};
    explore();
  }
})();
