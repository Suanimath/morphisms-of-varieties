"""Read chapters, stable labels, exercises, proof locations and dependencies."""
from __future__ import annotations
from dataclasses import dataclass,field
from collections import Counter,defaultdict
from pathlib import Path
import sys, re, json
from tex import (ROOT, HERE, CACHE, clean, opt, heading, group, THM_RE, THM_TYPES,
                 REF_RE, LABEL_RE, CIT_RE, MATH_RE, simple, label_at, arg)
TEXT=ROOT/'monograph'/'graduate'
THEORY=ROOT/'theory'
sys.path.insert(0,str(TEXT/'tools'))
from bibliography import bib,bibliography_sources,selected

EDITION={'T':'Textbook','R':'Research'}
FILES={'T':'Morphisms-of-Varieties','R':'Pullback-Fibres'}
HEADING=re.compile(r'\\(part|chapter|section|topic)\b')
MARK=re.compile(r'\\(subsection|subsubsection)(\*?)\s*(?=\[|\{)')
LAB=re.compile(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([0-9a-z]+)\}\{.*?\}\{([^}]+)\}\{\}\}')
IS_NUMBERED=('theorem','lemma','proposition','corollary')

# These research sections open directly with text. Preserve the original
# introductions, while requiring the two-part opening for new sections.
PROSE_OPENINGS = frozenset("""
cor:affinecover cor:affopen cor:allnonconstant cor:allquot cor:ambient cor:atomic
cor:bounded-family cor:coincidence cor:conductorsection cor:count cor:currents
cor:curvebettisection cor:curvecount cor:dergraphs cor:diag cor:effective
cor:elliptic cor:end:sec1 cor:end:sec2 cor:end:sec3 cor:etale cor:exactpowersection
cor:exponentialsection cor:field cor:fixedsource cor:forms cor:generic
cor:individual cor:jetbettisection cor:jets cor:jointdegrees cor:jointprofiles
cor:jointrank cor:jump cor:kernels cor:marked cor:markedweight cor:monodromy
cor:nonproper cor:normspace cor:onecomplex cor:onemark cor:optcurve cor:pencils
cor:quot cor:rankone cor:ruledexp cor:schemebound cor:sharp cor:sp cor:symsource
cor:todd cor:uniruled cor:virtual cor:vol cor:weightedperm cor:weightsection
""".split())

def commands(text,rx):
    """Return heading command, title, following label and offsets."""
    for m in rx.finditer(text):
        draft_title,pos=opt(text,m.end())
        title,pos=group(text,pos)
        label,end=label_at(text,pos)
        yield m[1],heading(title),label,m.start(),end,('*' in m[0])

def solution_map():
    s=clean((TEXT/'solutions.tex').read_text())
    ans={}
    matches=list(re.finditer(r'\\answer\s*\{([^}]+)\}',s))
    for i,m in enumerate(matches):
        title,end=group(s,m.end())
        ans[m[1]]=(title,s[end:matches[i+1].start() if i+1<len(matches) else len(s)].strip())
    return ans

@dataclass(eq=False)
class Page:
    ed:str
    kind:str
    number:str
    title:str
    key:str
    parent:'Page|None'=None
    part:str=''
    tag:str=''
    raw:str=''
    lead:str=''
    question:str=''
    method:str=''
    blocks:list=field(default_factory=list)
    children:list=field(default_factory=list)
    exercises:list=field(default_factory=list)
    back:list=field(default_factory=list)
    proofs:list=field(default_factory=list)
    links:set=field(default_factory=set)
    backlinks:set=field(default_factory=set)
    cites:set=field(default_factory=set)
    subs:list=field(default_factory=list)
    previous:'Page|None'=None
    following:'Page|None'=None
    pdf:str=''
    source:str=''
    @property
    def chapter(self):
        x=self
        while x.kind!='chapter':x=x.parent
        return x
    @property
    def ident(self):
        return self.ed+':'+self.key
    @property
    def url(self):
        return 'tag/'+self.tag+'/index.html'
    @property
    def name(self):
        k='Appendix' if self.kind=='chapter' and self.number.isalpha() else self.kind.title()
        return k+' '+self.number
    @property
    def short(self):
        return simple(CIT_RE.sub('',self.title)) or self.name

class Catalog:
    def __init__(self,draft=False,update=False):
        self.draft=draft
        self.update=update
        self.pages=[]
        self.bypk={}
        self.parts={'T':{},'R':{}}
        self.lookup={}
        self.alias={}
        self.solution=solution_map()
        self.pending=[]
        self.aux={}
        self.proofnotes=[]
        self.bibref=defaultdict(set)
        for edition in FILES:
            name=FILES[edition]
            path=ROOT/'tmp'/'pdfs'/('graduate' if edition=='T' else 'theory')/(name+'.aux')
            self.aux[edition]={key:(num,page,anchor) for key,num,page,anchor in LAB.findall(path.read_text())} if path.exists() else {}
        self.textbook()
        self.research()
        self.finish()
        self.assign()
        self.bibliography()
        self.find_links()

    def register(self,page):
        pk=page.ident
        if pk in self.bypk:raise ValueError(('duplicate label',pk))
        self.pages.append(page)
        self.bypk[pk]=page
        self.lookup[page.ed,page.key]=(page,page.number,'')
        if page.parent:
            page.part=page.parent.part
            if page.kind=='exercise':page.parent.exercises.append(page)
            else:page.parent.children.append(page)
        else:
            self.parts[page.ed][page.part]['chapters'].append(page)
        if page.key in self.aux[page.ed]:
            num,pg,_=self.aux[page.ed][page.key]
            if not self.draft and num!=(page.number.split('.')[-1] if page.kind=='exercise' else page.number):raise ValueError(('PDF numbering mismatch',pk,num,page.number))
            page.pdf=pg
        return page

    def textbook(self):
        contents=clean((ROOT/'monograph/proposal/Contents.tex').read_text())
        parts=self.parts['T']
        parts_intro={z.splitlines()[0].strip():'\n'.join(z.splitlines()[1:]).strip()
            for z in clean_special_intros().split('% PART ')[1:]}
        section_titles={}
        order=[]
        for line in contents.splitlines():
            args=re.findall(r'\{([^}]*)\}',line)
            if line.startswith(r'\division{'):
                part,title,question=args
                parts[part]=dict(title=title,question=question,overview=parts_intro.get(part,''),chapters=[])
            elif line.startswith(r'\entry{'):
                n,title=args
                order.append((n,title,part,TEXT/f'chapters/ch{int(n):02}.tex'))
            elif line.startswith(r'\topic{'):
                n,title=args
                section_titles[n]=title
        parts['A']=dict(title='Appendices',question='Which background results do the proofs use?',overview='',chapters=[])
        for i,title in zip('ABC',('Intersection Forms, Lattices, and Discriminant Groups',
                                'Sheaf Cohomology, Base Change, and Duality',
                                'Complexes, Signs, and Categorical Conventions')):
            order.append((i,title,'A',TEXT/f'appendices/{i}.tex'))
        for n,title,part,path in order:
            if self.draft and not path.exists():continue
            ch=self.register(Page('T','chapter',n,title,('ap:' if n.isalpha() else 'ch:')+n,part=part))
            s=clean(path.read_text())
            ch.lead=arg(s,'lead')
            main,problem=s.split(r'\begin{problems}',1)
            sections=list(commands(main,HEADING))
            self.thm=0
            self.eq=0
            if main[:sections[0][3]].strip()!=r'\lead{'+ch.lead+'}':
                raise ValueError(('extra textbook introduction',path))
            for j,(cmd,heading_text,label,a,b,star) in enumerate(sections):
                sn=n+'.'+str(j+1)
                if cmd=='topic':
                    assert int(heading_text)==j+1
                    heading_text=section_titles[sn]
                label=label or 'sec:'+sn
                sec=self.register(Page('T','section',sn,heading_text,label,ch))
                sec.raw=main[b:sections[j+1][3] if j+1<len(sections) else len(main)].strip()
                self.parse(sec)
            tasks,notes=problem.split(r'\end{problems}',1)
            for j,task in enumerate(re.split(r'\\item\b',tasks)[1:],1):
                number=n+'.'+str(j)
                key='problem:'+number
                title,answer=self.solution.get(number,('',''))
                pg=self.register(Page('T','exercise',number,title,key,ch))
                pg.raw=re.sub(r'^\\(?:worked|label)\{[^}]+\}','',task.strip()).strip()
                if answer:pg.proofs.append(('Solution',answer,pg,'solution'))
            notes=notes.strip()
            while notes:
                m=re.match(r'\\(hint|subsection\*|reading)',notes)
                if not m:raise ValueError(('unhandled exercise note',n,notes[:92]))
                txt,i=group(notes,m.end())
                if m[1]=='hint':
                    hint,i=group(notes,i)
                    ch.exercises[int(txt)-1].lead=hint
                elif m[1]=='reading':
                    ch.back.append(('Notes and further reading',txt))
                else:
                    q=notes.find(r'\reading',i)
                    if q<0:q=len(notes)
                    ch.back.append((txt,notes[i:q].strip()))
                    i=q
                notes=notes[i:].strip()

    def research(self):
        def expand(m):
            path=THEORY/(m[1]+'.tex')
            if not path.exists() and self.draft:return '\n'
            return '\n'+re.sub(r'\\input\{([^}]+)\}',expand,path.read_text())+'\n'
        s=(THEORY/'Pullback-Fibres.tex').read_text().split(r'\mainmatter',1)[1].split(r'\backmatter',1)[0]
        s=s.replace(r'\ifdefined\mainonly\else','').replace(r'\fi','')
        s=clean(re.sub(r'\\input\{([^}]+)\}',expand,s))
        headings=list(commands(s,HEADING))
        parts=self.parts['R']
        j=0
        romans='I II III IV V VI VII VIII IX'.split()
        routes=(THEORY/'routes.tex').read_text()
        for ix,(cmd,title,label,start,end,star) in enumerate(headings):
            content=s[end:headings[ix+1][3] if ix+1<len(headings) else len(s)].strip()
            if cmd=='part':
                part=romans[len(parts)]
                intro=group(routes,routes.index('}',routes.index(r'\newcommand{\route'+part+'}'))+1)[0].strip()
                question,b=group(intro,len(r'\routequestion'))
                overview=intro[b:].split(r'\routelist')[0].strip()
                parts[part]=dict(title=title,question=question,overview=overview,chapters=[])
                if content:raise ValueError(('unexpected part content',content[:54]))
            elif cmd=='chapter':
                j+=1
                i=0
                self.eq=0
                if not label:raise ValueError(('unlabelled chapter',j))
                ch=self.register(Page('R','chapter',str(j),title,label,part=part))
                ch.lead=content
            elif cmd=='section':
                i+=1
                self.thm=0
                label=label or ch.key+':sec'+str(i)
                sec=self.register(Page('R','section',f'{j}.{i}',title,label,ch))
                sec.raw=content
                self.parse(sec)
            else:raise ValueError(('unexpected heading',cmd))

    def parse(self,sec):
        raw=sec.raw
        if raw.startswith(r'\roadmap'):
            sec.question,end=group(raw,len(r'\roadmap'))
            sec.method,end=group(raw,end)
            raw=raw[end:].strip()
        elif not self.draft and not (sec.ed=='R' and sec.key in PROSE_OPENINGS and raw.strip()):
            raise ValueError(('missing roadmap',sec.key))
        cursor=0
        last=None
        def other(txt):
            if not txt.strip():return
            span=0
            for level,title,key,a,b,star in commands(txt,MARK):
                if txt[span:a].strip():sec.blocks.append(('text',txt[span:a].strip()))
                idx=len(sec.subs)+1
                number=sec.number+'.'+str(idx) if not star else ''
                if key:self.lookup[sec.ed,key]=(sec,number,'sub-'+str(idx))
                sub=(level,title,idx,number)
                sec.subs.append(sub)
                sec.blocks.append(('sub',sub))
                span=b
            if txt[span:].strip():sec.blocks.append(('text',txt[span:].strip()))
        for match in THM_RE.finditer(raw):
            other(raw[cursor:match.start()])
            kind=match[1]
            title,b=opt(match[2])
            key,end=label_at(match[2],b)
            body=match[2][end:].strip()
            if kind=='proof':
                if key:raise ValueError(('proof label',key))
                self.pending.append((sec,last,title,body))
                sec.blocks.append(('proof',len(self.pending)-1))
            else:
                self.thm+=1
                n=(sec.number if sec.ed=='R' else sec.chapter.number)+'.'+str(self.thm)
                key=key or sec.key+':'+kind+'-'+str(1+sum(x.kind==kind for x in sec.children))
                last=self.register(Page(sec.ed,kind,n,title,key,sec))
                last.raw=body
                sec.blocks.append(('statement',last))
            cursor=match.end()
        other(raw[cursor:])
        for m in MATH_RE.finditer(raw):
            if m['env']=='equation':
                self.eq+=1
                key=LABEL_RE.search(m[0])[1]
                num=sec.chapter.number+'.'+str(self.eq)
                anchor='eq-'+num.replace('.','-')
                self.lookup[sec.ed,key]=(sec,num,anchor)
                if not self.draft and self.aux[sec.ed][key][0]!=num:
                    raise ValueError(('equation',key,num,self.aux[sec.ed][key]))
        for key in LABEL_RE.findall(raw):
            if (sec.ed,key) not in self.lookup:
                num=self.aux[sec.ed].get(key,(sec.number,'',''))[0]
                self.lookup[sec.ed,key]=(sec,num,'')

    def finish(self):
        self.proofs=[]
        for sec,prev,title,body in self.pending:
            anchor='proof-'+str(len(self.proofs)+1)
            ref=REF_RE.search(title)
            if ref:
                item=self.lookup.get((sec.ed,ref[2]),(None,))[0]
                if not item or item.kind not in IS_NUMBERED:item=prev
            elif title and (sec.key in PROOF_TARGETS) and PROOF_TARGETS[sec.key].get(title):
                item=self.lookup[sec.ed,PROOF_TARGETS[sec.key][title]][0]
            else:
                item=prev
                if item and (item.kind not in IS_NUMBERED or item.proofs):
                    outstanding=[it for it in sec.children if it.kind in IS_NUMBERED and not it.proofs]
                    prior=[it for it in outstanding if sec.children.index(it)<=sec.children.index(item)]
                    if prior:item=prior[-1]
            if item:item.proofs.append((title or 'Proof',body,sec,anchor))
            self.proofs.append((title or 'Proof',body,item,anchor))
            if title or item!=prev or not item:
                self.proofnotes.append([sec.key,title,prev.key if prev else None,item.key if item else None])
        for ed in EDITION:
            for kind in ['section','chapter','statement','exercise']:
                pages=[p for p in self.pages if p.ed==ed and (p.kind in THM_TYPES if kind=='statement' else p.kind==kind)]
                for x,y in zip(pages,pages[1:]):
                    x.following=y
                    y.previous=x
        info=dict(ambiguous=self.proofnotes,multiple=[(p.key,len(p.proofs)) for p in self.pages if len(p.proofs)>1],
                  missing=[(p.key,p.number,p.title) for p in self.pages if p.kind in IS_NUMBERED and not p.proofs])
        (CACHE/'proofs.json').write_text(json.dumps(info,indent=2,ensure_ascii=False))

    def assign(self):
        path=HERE/'tags.json'
        registry=json.loads(path.read_text()) if path.exists() else {}
        assert len(set(registry.values()))==len(registry)
        i=max((int(t[2:]) for t in registry.values()),default=0)
        for pg in self.pages:
            if pg.ident not in registry:
                if not (self.draft or self.update):raise ValueError(('new tag, run with --update-tags',pg.ident))
                i+=1
                registry[pg.ident]=f'MV{i:04}'
            pg.tag=registry[pg.ident]
        orphaned=set(registry)-set(p.ident for p in self.pages)
        if orphaned and not self.draft:raise ValueError(('stale keys, migrate before building',orphaned))
        if self.update and not self.draft:path.write_text(json.dumps(registry,indent=2,ensure_ascii=False)+'\n')
        self.tags={p.tag:p for p in self.pages}

    def bibliography(self):
        sources=[*bibliography_sources(THEORY),TEXT.parent/'references.tex',*sorted(TEXT.glob('*-bib.tex'))]
        refs=bib(sources)
        for new,old in (('tor:bo','BO'),('tor:cubic','Cubic')):
            if new in refs and old in refs:self.alias[new]=old
        def entries():
            for p in self.pages:
                yield self.source_text(p)
        src='\n'.join(entries())
        src+='\n'+(TEXT/'front.tex').read_text()+'\n'+(THEORY/'opening.tex').read_text()
        for new,old in self.alias.items():src=src.replace('{'+new+'}','{'+old+'}')
        if self.draft:
            for m in CIT_RE.finditer(src):
                for key in m[2].split(','):
                    key=key.strip()
                    refs.setdefault(key,r'\bibitem{'+key+'} Reference under review.')
        _,names=selected(src,refs)
        self.bib={}
        for name in names:
            name=self.alias.get(name,name)
            part=refs[name].split('}',1)[1].strip()
            part=re.sub(r',\s*\\texttt\{(?:revised-manuscript|FQ-automorphisms-Main)\.pdf\}', '',part)
            part=part.replace('Supplied revised manuscript','Revised manuscript').replace('Supplied manuscript','Manuscript')
            self.bib[name]=clean(part)
        self.bibnum={key:i+1 for i,key in enumerate(self.bib)}

    @staticmethod
    def source_text(p):
        extra=' '.join(title+' '+txt for title,txt,_,_ in p.proofs)
        return '\n'.join((p.title,p.lead,p.raw,extra,*[t+' '+s for t,s in p.back]))

    def find_links(self):
        for pg in self.pages:
            s=self.source_text(pg)
            for m in REF_RE.finditer(s):
                ed='R' if m[1]=='supp' else pg.ed
                if (ed,m[2]) not in self.lookup:
                    if self.draft:continue
                    raise ValueError(('missing reference',pg.key,m[2]))
                other,num,anchor=self.lookup[ed,m[2]]
                if pg!=other:
                    pg.links.add(other)
                    other.backlinks.add(pg)
            for match in CIT_RE.finditer(s):
                for k in match[2].split(','):
                    k=k.strip()
                    k=self.alias.get(k,k)
                    pg.cites.add(k)
                    self.bibref[k].add(pg)
        print('Web catalogue:',len(self.pages),'tags,',len(self.bib),'works,',sum(len(pg.links) for pg in self.pages),'links')
        print({ed:dict(Counter(p.kind for p in self.pages if p.ed==ed)) for ed in EDITION})

def clean_special_intros():
    return (TEXT/'intros.tex').read_text().strip()

# Delayed proofs that are not identified by a TeX cross reference.
PROOF_TARGETS={}
