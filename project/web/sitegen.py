"""Presentation and stable links of the English web edition."""
from __future__ import annotations
from collections import defaultdict
from html import escape as e
from pathlib import Path
import json,re
from catalog import Catalog, EDITION, FILES, IS_NUMBERED
from reader import Reader, slug, aid, public
from tex import THM_TYPES,LABEL_RE,REF_RE,CIT_RE,simple

BASE='https://suanimath.github.io/morphisms-of-varieties/'
REPO='https://github.com/Suanimath/morphisms-of-varieties'
PROJECT='Morphisms of Varieties'
DESCRIPTION='A graduate text and research reference on the geometry of morphisms, cohomological pullback and Torelli problems.'
VERSION='December 2026'

def jump(href,title,cls=''):
    return '<a href="'+e(href)+'"'+(' class="'+e(cls)+'"' if cls else '')+'>'+e(str(title))+'</a>'

def clean_words(s):
    s=CIT_RE.sub('',s)
    s=re.sub(r'\\(?:lead|roadmap|subsection|subsubsection|item|hint|chapter|reading)\*?\b',' ',s)
    s=s.replace('}{','} {')
    return re.sub(r'\\[A-Za-z]+\b|[\\\[\]]','',simple(s)).strip()

def shorten(txt,n):
    if len(txt)<=n:return txt
    first=txt[:n-1].rsplit(' ',1)[0]
    return first.rstrip(',.-')+'…'

def first_line(p,n=182):
    txt=p.question or p.lead or p.raw
    txt=REF_RE.sub('',txt)
    txt=re.sub(r'\\(?:href|url)\{[^}]*\}','',txt)
    return shorten(clean_words(txt),n)

def label(p,n=88):
    return shorten(p.short,n) if p.title and p.short!=p.name else first_line(p,n)

def tag_badge(p,link=False):
    return jump(p.url,p.tag,'tag') if link else '<span class="tag">'+p.tag+'</span>'

def top(title,kicker='',description=''):
    return ('<header class="page-heading">'+('<div class="kicker">'+e(kicker)+'</div>' if kicker else '')+
            '<h1>'+e(title)+'</h1>'+('<p>'+description+'</p>' if description else '')+'</header>')

def layout(main,side):
    return '<div class="layout"><article>'+main+'</article><aside aria-label="On this page">'+side+'</aside></div>'

LENS='<svg viewBox="0 0 24 24" width="19" height="19" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="6.8"></circle><path d="m15 15 6 6"></path></svg>'
MENU='<svg viewBox="0 0 24 24" width="23" height="23" fill="none" aria-hidden="true"><path d="M2 5h20M2 12h20M2 19h20"></path></svg>'

class Publisher:
    def __init__(self,catalog,out,offsets):
        self.cat=catalog
        self.out=Path(out)
        self.r=Reader(catalog)
        self.offsets=offsets
        self.rank={p:i for i,p in enumerate(catalog.pages)}
        self.index=[]
        self.links={}
        self.terms=defaultdict(set)
        self.paths=[]
        for p in self.cat.pages:
            if p.ed=='T' and p.kind in ('section','chapter','exercise'):
                for t in re.findall(r'\\ix\{([^}]+)\}',catalog.source_text(p)):
                    self.terms[t].add(p)
        self.missing_pdf=[]

    def write(self,path,s):
        dest=self.out/path
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_text(s,encoding='utf-8')
        if path.endswith('.html'):self.paths.append(path)

    def page(self,path,title,body,*,active='',mode='',site_class='',description='',tag=''):
        prefix=('../../' if path.startswith('tag/') else BASE if path=='404.html' else '')
        canonical=BASE+(path[:-10] if path.endswith('index.html') else path)
        full=title+' · '+PROJECT if title!=PROJECT else title
        links=''
        for url,name in [('contents.html','Contents'),('paths.html','Reading paths'),('tags.html','Tags'),
                         ('bibliography.html','Bibliography'),('about.html','About')]:
            links+='<a href="'+prefix+url+'"'+(' aria-current="page"' if url==(active or path) else '')+'>'+name+'</a>'
        foot=''.join(jump(prefix+url,name) for url,name in [
               ('index-terms.html','Subject index'),('glossary.html','Glossary'),('references.html','References'),
               ('downloads.html','PDFs'),('about.html#cite','How to cite')])
        html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(description or DESCRIPTION)}">
<meta name="theme-color" content="#153f42">
<link rel="canonical" href="{e(canonical)}">
<link rel="icon" href="{prefix}assets/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/math/katex.min.css">
<link rel="stylesheet" href="{prefix}assets/reader.css">
<script defer src="{prefix}assets/reader.js"></script>
</head>
<body data-root="{prefix}" data-mode="{mode}" data-tag="{tag}" class="{site_class}">
<a class="skip" href="#main">Skip to content</a>
<header class="masthead"><div class="shell mast-inner">
<a class="brand" href="{prefix}index.html"><img src="{prefix}assets/mark.svg" width="35" height="35" alt="">Morphisms of Varieties</a>
<button id="nav-btn" aria-label="Navigation" type="button" aria-controls="nav" aria-expanded="false" hidden>{MENU}</button>
<nav aria-label="Main" id="nav">{links}</nav>
<form class="quicksearch" action="{prefix}search.html" role="search">
<label for="quick" class="visually-hidden">Search the books</label>
<button aria-label="Search" type="submit">{LENS}</button><input name="q" id="quick" type="search" placeholder="Search or enter tag" autocomplete="off" spellcheck="false" aria-controls="suggestions"><kbd>/</kbd>
<div id="suggestions" hidden></div></form>
</div></header>
<main class="shell" id="main">{body}</main>
<footer class="site-footer"><div class="shell">
<div class="footer-links"><div><a class="foot-brand" href="{prefix}index.html">Morphisms of Varieties</a><div class="fine">Working edition · {VERSION}</div></div>
<nav aria-label="Reference links">{foot}<a href="{REPO}" rel="noreferrer">GitHub ↗</a></nav></div>
</div></footer>
</body></html>
'''
        self.write(path,html)

    def side_group(self,heading,items,cls=''):
        if not items:return ''
        return ('<section class="sidegroup '+cls+'"><h2>'+e(heading)+'</h2><ul>'+
                ''.join('<li>'+z+'</li>' for z in items)+'</ul></section>')

    def pdf_link(self,p):
        o=p
        while p and not p.pdf:p=p.parent
        extra=''
        if p and p.pdf.isnumeric():
            extra='#page='+str(int(p.pdf)+self.offsets[o.ed])
        else:self.missing_pdf.append(o.ident)
        return '../../pdf/'+FILES[o.ed]+'.pdf'+extra

    def breadcrumbs(self,p):
        def visible(url,s):
            return jump('../../'+url,s)
        part=self.cat.parts[p.ed][p.part]
        parts=[visible('contents.html#'+p.ed,EDITION[p.ed]),
               visible('contents.html#'+p.ed+'-'+p.part,('Part '+p.part+' · ' if p.part!='A' else '')+part['title'])]
        if p!=p.chapter:parts.append(visible(p.chapter.url,p.chapter.name))
        if p.kind in THM_TYPES:parts.append(visible(p.parent.url,'§'+p.parent.number))
        return '<nav class="crumbs" aria-label="Breadcrumb">'+'<span aria-hidden="true">/</span>'.join(parts)+'</nav>'

    def cite_box(self,p):
        url=BASE+public(p)
        short=EDITION[p.ed]+' · '+p.name
        tex=('@misc{MV-'+p.tag+',\n  title = {{Morphisms of Varieties}, '+EDITION[p.ed]+', '+p.name+'},\n'
             '  howpublished = {Tag '+p.tag+'},\n  url = {'+url+'}\n}')
        return ('''<details class="cite" id="cite"><summary>Cite this entry</summary><p>'''+PROJECT+
                ', '+short+', Tag '+p.tag+'. '+jump(url,url)+'</p><pre><code id="bibtex">'+e(tex)+'</code></pre>'
                '<button hidden type="button" class="small-btn copy" data-copy="bibtex">Copy BibTeX</button></details>')

    def prevnext(self,p):
        out='<nav class="pager" aria-label="Reading order">'
        for candidate,title in ((p.previous,'← Previous'),(p.following,'Next →')):
            if candidate:
                out+='<a href="../../'+candidate.url+'"><span>'+title+' · '+candidate.name+'</span>'+e(label(candidate,64))+'</a>'
            else:out+='<span></span>'
        return out+'</nav>'

    def connections(self,p):
        def neighbours(seq,title):
            if not seq:return ''
            out='<details class="relations"><summary>'+title+' <span>('+str(len(seq))+')</span></summary><ul>'
            for q in seq:
                out+='<li>'+jump('../../'+q.url,EDITION[q.ed]+' · '+q.name+' · '+label(q,92))+' '+tag_badge(q)+'</li>'
            return out+'</ul></details>'
        outgoing=sorted(p.links,key=self.rank.get)
        incoming=sorted(p.backlinks,key=self.rank.get)
        self.links[p.tag]=[[q.tag for q in group] for group in (outgoing,incoming)]
        out=neighbours(outgoing,'References')+neighbours(incoming,'Cited by')
        if p.cites:
            out+='<details class="relations"><summary>Bibliographic sources ('+str(len(p.cites))+')</summary><ul>'
            for k in sorted(p.cites,key=self.cat.bibnum.get):
                n=self.cat.bibnum[k]
                out+='<li>'+jump('../../bibliography.html#'+aid(n),'['+str(n)+']')+' '+self.r.inline(self.cat.bib[k])+'</li>'
            out+='</ul></details>'
        return '<div class="connections">'+out+self.cite_box(p)+'</div>'

    def chapter(self,p):
        r=self.r
        html='<div class="lead">'+r.body(p.lead)+'</div>' if p.lead else ''
        html+='<ol class="chapter-list">'
        for sec in p.children:
            html+=('<li><span class="num">'+sec.number+'</span><div><h2><a href="'+r.href(sec)+'">'+
                    r.inline(sec.title)+'</a></h2>')
            if sec.question:html+='<p>'+r.inline(sec.question)+'</p>'
            html+='</div>'+tag_badge(sec)+'</li>'
        html+='</ol>'
        if p.children:
            html+='<p>'+jump(r.href(p.children[0]),'Read the first section →','readlink')+'</p>'
        if p.exercises:
            html+='<h2 id="exercises">Exercises</h2><ol class="exercise-list">'
            for x in p.exercises:
                html+=('<li><h3>'+jump(r.href(x),x.name)+' '+tag_badge(x)+'</h3>'+r.body(x.raw))
                if x.proofs or x.lead:
                    html+=jump(r.href(x,'solution' if x.proofs else 'hint'),'Worked solution →' if x.proofs else 'Hint →')
                html+='</li>'
            html+='</ol>'
        for title,content in p.back:
            html+='<h2>'+r.inline(title)+'</h2>'+r.body(content)
        return html

    def roadmap(self,p,brief=False):
        if not p.question:return ''
        if p.ed=='T' and not brief:
            return '<div class="bodycopy section-opening">'+self.r.body(p.question+' '+p.method)+'</div>'
        output='<div class="roadmap"><div class="question">'+self.r.inline(p.question)+'</div>'
        if not brief:output+='<div class="method">'+self.r.body(p.method)+'</div>'
        return output+'</div>'

    def section(self,p):
        out=self.roadmap(p)
        if any(k=='proof' for k,_ in p.blocks):
            out+='<div class="controls"><button type="button" class="small-btn" id="expand" hidden>Show all proofs</button></div>'
        out+='<div class="bodycopy">'+self.r.section(p)+'</div>'
        if p.chapter.exercises and p.chapter.children[-1]==p:
            out+='<p class="tasklink">'+jump(self.r.href(p.chapter,'exercises'),'Exercises for '+p.chapter.name+' →')+'</p>'
        return out

    def item(self,p):
        r=self.r
        upper=p.parent
        out=('<p class="context-link">In <a href="'+r.href(upper,slug(p) if p.kind!='exercise' else 'exercises')+'">'
             +upper.name+' · '+r.inline(upper.title)+'</a></p>')
        out+='<div class="standalone">'+r.body(p.raw)+'</div>'
        if p.lead:
            out+='<details class="proof" id="hint"><summary>Hint</summary><div class="argument">'+r.body(p.lead)+'</div></details>'
        for title,body,sec,anchor in p.proofs:
            context=''
            if sec is not upper and sec!=p:context=' · '+jump(r.href(sec,anchor),'See '+sec.name)
            out+=r.proof(title,body,anchor,p.kind!='exercise',context)
        if p.kind in IS_NUMBERED and not p.proofs:
            out+='<p class="context-link">'+jump(r.href(upper,slug(p)),'Read this result in context →')+'</p>'
        if p.kind in THM_TYPES and upper.question:
            out+='<div class="context-info"><h2>Question for this section</h2>'+self.roadmap(upper,True)+'</div>'
        return out

    def side(self,p):
        ch=p.chapter
        url=BASE+public(p)
        tools=('<section class="sidegroup tools"><h2>This entry</h2><div class="permalink"><a href="'+url+'" title="Permanent link">'
               +tag_badge(p)+'</a><button hidden type="button" class="copy" data-url="'+url+'">Copy link</button></div>'+
               jump('#cite','Cite this '+p.kind)+jump(self.pdf_link(p),'Open in PDF ↗')+
               jump('../../references.html?tag='+p.tag,'Explore references')+'</section>')
        local=[]
        if p.kind=='section':
            for kind,data in p.blocks:
                if kind=='sub':
                    level,title,i,_=data
                    local.append(jump('#sub-'+str(i),simple(CIT_RE.sub('',title)),'sub-link'))
                elif kind=='statement':
                    local.append(jump('#'+slug(data),data.name+(' · '+label(data,55) if data.title else '')))
            if len(local)>30:
                headers=[item for item in local if 'sub-link' in item]
                if headers:local=headers
        out=tools+self.side_group('In this section',local,'this-section')
        sec=[]
        for q in (ch.exercises if p.kind=='exercise' else ch.children):
            sec.append(jump(self.r.href(q),q.number+' \u2002'+label(q,72),
                     'current' if q==p or q==p.parent else ''))
        if ch.exercises and p.kind!='exercise':sec.append(jump(self.r.href(ch,'exercises'),'Exercises'))
        out+=self.side_group('Exercises' if p.kind=='exercise' else ch.name,sec,'in-chapter')
        if p.kind=='chapter':
            group=self.cat.parts[p.ed][p.part]
            out+=self.side_group(group['title'],[jump(self.r.href(q),q.number+' \u2002'+q.short,'current' if q==p else '')
                                     for q in group['chapters']])
        return out

    def tag_page(self,p):
        r=self.r.point('../../',p.ed,p)
        title=r.inline(p.title)
        heading='<div class="kicker">'+p.name+'</div><h1>'+title+'</h1>' if title else '<h1>'+p.name+'</h1>'
        head='<header class="page-heading entry-heading"><div>'+heading+'</div>'+tag_badge(p)+'</header>'
        content={'chapter':self.chapter,'section':self.section}.get(p.kind,self.item)(p)
        main=head+content+self.connections(p)+self.prevnext(p)
        body=self.breadcrumbs(p)+layout(main,self.side(p))
        t=p.tag+' · '+p.name+(' · '+p.short if p.title else '')
        self.page(p.url,t,body,active='contents.html',mode='reader',site_class='reading '+p.kind+'-page',
                  description=first_line(p) or t,tag=p.tag)
        self.search_record(p)

    def search_record(self,p):
        raw=self.cat.source_text(p)
        raw=LABEL_RE.sub('',raw)
        # The name and chapter are kept separate so title and tag hits can rank first.
        raw=REF_RE.sub(lambda m:self.cat.lookup.get(('R' if m[1]=='supp' else p.ed,m[2]),('',m[2]))[1],raw)
        raw=re.sub(r'\\(?:subsection|subsubsection|roadmap|item|emph|textbf|textit|texttt|ix)\*?\b',' ',raw)
        words=clean_words(raw)
        tokens=' '.join(sorted(set(re.findall(r'\\([A-Za-z]{2,})',raw))))
        self.index.append([p.tag,p.ed,p.kind,p.number,p.short if p.title else '',p.chapter.short,
                           first_line(p),words+' '+tokens+' '+p.key,bool(p.kind=='exercise' and p.proofs)])

    def all_tags(self):
        for p in self.cat.pages:
            try:self.tag_page(p)
            except Exception:
                print('Error at',p.ident,p.number)
                raise
        self.r.point('')
        js='window.MV_INDEX='+json.dumps(self.index,ensure_ascii=False,separators=(',',':'))+';\n'
        js+='window.MV_LINKS='+json.dumps(self.links,separators=(',',':'))+';\n'
        self.write('assets/search-index.js',js)

    def contents(self):
        out=top('Table of contents','Two ways into the subject',
                'Read the graduate text in order, or use the research volume to find a theorem and its proof.')
        out+='<nav class="line-nav">'+jump('#T','Textbook')+jump('#R','Research')+jump('paths.html','Reading paths')+jump('downloads.html','PDF editions')+'</nav>'
        menu=''
        for ed in EDITION:
            self.r.point('',ed)
            parts=self.cat.parts[ed]
            items=[]
            description={'T':'Foundations, examples and exercises','R':'Proofs, refinements and open questions'}[ed]
            out+='<section id="'+ed+'" class="big-toc"><h2>'+EDITION[ed]+'</h2><p>'+description+'</p>'
            for no,part in parts.items():
                name='Part '+no+' · '+part['title'] if no!='A' else part['title']
                items.append(jump('#'+ed+'-'+no,no+' \u2002'+part['title'] if no!='A' else part['title']))
                out+='<section id="'+ed+'-'+no+'" class="part"><h3>'+e(name)+'</h3>'
                out+='<p class="intro">'+self.r.inline(part['question'])+'</p>'
                if part.get('overview'):
                    out+='<details class="overview"><summary>How to read this part</summary>'+self.r.body(part['overview'])+'</details>'
                for ch in part['chapters']:
                    ptr=ch.tag.lower()
                    out+=('<div class="tocrow" id="toc-'+ptr+'"><div><span class="num">'+ch.number+'</span><a href="'+ch.url+'">'+
                          self.r.inline(ch.title)+'</a>'+tag_badge(ch,True)+'</div>')
                    out+='<details><summary>'+str(len(ch.children))+' sections'+(' and exercises' if ch.exercises else '')+'</summary><ul>'
                    for sec in ch.children:
                        out+='<li><a href="'+sec.url+'"><span class="num">'+sec.number+'</span> '+self.r.inline(sec.title)+'</a></li>'
                    if ch.exercises:
                        out+='<li>'+jump(ch.url+'#exercises','Exercises')+'</li>'
                    out+='</ul></details></div>'
                out+='</section>'
            out+='</section>'
            menu+=self.side_group(EDITION[ed],items,'localtoc')
        self.page('contents.html','Table of contents',layout(out,menu),active='contents.html',site_class='contents-page')

    def directory(self):
        p='<p>Each tag identifies one item across editions. Enter a tag, a chapter number, a word or a phrase.</p>'
        s=top('Tag index','Browse the reference')+p
        s+='<div class="filters"><label>Find a tag<input type="search" id="tag-filter" placeholder="Tag, title or number"></label>'
        s+='<label>Volume<select id="edition"><option value="">Both volumes</option><option value="T">Textbook</option><option value="R">Research</option></select></label>'
        kinds=['chapter','section',*THM_TYPES,'exercise']
        s+='<label>Item<select id="kind"><option value="">All types</option>'+''.join(
            '<option value="'+t+'">'+t.title()+'</option>' for t in kinds)+'</select></label></div><p class="fine" id="found" aria-live="polite"></p>'
        s+='<div class="directory" id="tag-list">'
        for pg in self.cat.pages:
            title=label(pg,145)
            s+=('<a href="'+pg.url+'" data-kind="'+pg.kind+'" data-ed="'+pg.ed+'"><span class="tag">'+pg.tag+'</span>'
                '<span class="reg-name">'+pg.name+'</span> <span class="reg-title">'+e(title)+'</span> <span class="reg-ed">'+EDITION[pg.ed]+'</span></a>')
        s+='</div>'
        self.page('tags.html','Tag index',s,active='tags.html',mode='tags')

    def bibliography(self):
        r=self.r.point('')
        out=top('Bibliography','Sources and references',
                'Each entry links back to the sections and results that cite it. The reference numbers here are local to the web edition.')
        out+='<label class="filter-line">Filter works<input type="search" id="bib-filter" placeholder="Author, title or identifier"></label>'
        out+='<p class="fine" id="found" aria-live="polite"></p><ol class="bib-list">'
        for key,txt in self.cat.bib.items():
            n=self.cat.bibnum[key]
            refs=sorted(self.cat.bibref[key],key=self.rank.get)
            shortrefs=[p for p in refs if not (p.kind in THM_TYPES and p.parent in refs)]
            out+='<li id="'+aid(n)+'"><a class="refno" href="#'+aid(n)+'">['+str(n)+']</a><div><div class="bib-details">'+r.inline(txt)+'</div>'
            if shortrefs:
                out+='<details><summary>Used in '+str(len(shortrefs))+(' place' if len(shortrefs)==1 else ' places')+'</summary><ul>'
                for p in shortrefs:
                    out+='<li>'+jump(p.url,EDITION[p.ed]+' · '+p.name+' · '+label(p,89))+'</li>'
                out+='</ul></details>'
            out+='</div></li>'
        out+='</ol>'
        self.page('bibliography.html','Bibliography',out,active='bibliography.html',mode='bibliography')

    def term_index(self):
        out=top('Subject index','Textbook',
                'Look up a term at the section where it is introduced. For occurrences in the research volume, use '+jump('search.html','full-text search')+'.')
        grouped=defaultdict(list)
        for term,items in sorted(self.terms.items(),key=lambda t:simple(t[0]).lower()):
            grouped[simple(term)[0].upper()].append((term,items))
        nav='<nav class="alphabet" aria-label="Index letters">'+''.join(jump('#letter-'+k,k) for k in grouped)+'</nav>'
        out+=nav
        for letter,entries in grouped.items():
            out+='<section class="letter" id="letter-'+letter+'"><h2>'+e(letter)+'</h2><dl>'
            for term,items in entries:
                out+='<div><dt>'+self.r.inline(term)+'</dt><dd>'+', '.join('<a href="'+p.url+'" title="'+e(p.short)+'">'+p.number+'</a>' for p in sorted(items,key=self.rank.get))+'</dd></div>'
            out+='</dl></section>'
        self.page('index-terms.html','Subject index',out,active='index-terms.html')

    def search_page(self):
        s=top('Search','Both volumes')
        s+='''<form action="search.html" class="fullsearch" id="full-search"><div class="findrow">
            <label class="visually-hidden" for="query">Search</label><input id="query" type="search" name="q" placeholder="Try “Torelli”, “Stein factor” or a tag" autocomplete="off">
            <button class="primary-btn">Search</button></div><div class="filters">
            <label>Volume<select id="edition"><option value="">Both volumes</option><option value="T">Textbook</option><option value="R">Research</option></select></label>
            <label>Item<select id="kind"><option value="">All types</option>'''
        s+=''.join('<option value="'+k+'">'+k.title()+'</option>' for k in ('chapter','section',*THM_TYPES,'exercise'))
        s+='''<option value="worked">Worked exercises</option></select></label></div></form>
        <div class="fine" id="count" role="status" aria-live="polite"></div>
        <div class="results" id="results"></div><button hidden class="more-results">More results</button>
        <noscript><p>Interactive search needs JavaScript. The <a href="tags.html">complete tag index</a> and <a href="index-terms.html">subject index</a> also work without it.</p></noscript>'''
        extra=self.side_group('Suggested searches',[jump('search.html?q='+word.replace(' ','+'),word) for word in
             ('Torelli','normalization','nonreduced','unramified cover','period map','Frobenius','Lefschetz')])
        extra+='<section class="sidegroup"><h2>Search tips</h2><p>Type a tag or a number to jump to an entry. Use quotation marks for a phrase. Press <kbd>/</kbd> to focus search and <kbd>Esc</kbd> to close suggestions.</p></section>'
        self.page('search.html','Search',layout(s,extra),mode='search')
        t=top('Reference explorer','Follow the argument',
              'Follow explicitly cited tags in either direction. A reference can supply a definition, an example or a proof. Uncited background facts are outside this graph.')
        t+='''<form action="references.html" class="findrow"><label for="tag-entry">Tag</label>
           <input id="tag-entry" name="tag" type="text" autocomplete="off" maxlength="12" placeholder="MV0001"><button class="primary-btn">Explore</button></form>
           <div id="tree"></div><noscript>For the list of direct references and backlinks, visit any tagged entry.</noscript>'''
        self.page('references.html','Reference explorer',t,mode='references')
