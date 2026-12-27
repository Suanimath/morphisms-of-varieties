"""Convert paragraphs, displayed equations, lists and references to semantic HTML."""
from __future__ import annotations
import re
from html import escape as e
from tex import group, prose, opt, MATH_RE, LABEL_RE, Math, simple, THM_TYPES, REF_RE,CIT_RE
from catalog import Catalog,Page,EDITION

INLINE=re.compile(r'\\(?:emph|textit|textbf|texttt|textsc|href|ref|eqref|supp|pageref|cite|ix|label|url|texorpdfstring)\b')
STRUCT=re.compile(r'\\(begin|end)\{(enumerate|itemize)\}|\\item\b(?:\[([^\]]+)\])?|\x03(\d+)\x04|\n\s*\n')
TOK=re.compile(r'\\begin\{verbatim\}(.*?)\\end\{verbatim\}|\\begin\{center\}\s*\\begin\{tabular\}\{[a-z]+\}(.*?)\\end\{tabular\}\s*\\end\{center\}',re.S)
def text_title(pg):
    return CIT_RE.sub('',pg.title).replace('{}','').strip()
def public(pg):
    return pg.url[:-len('index.html')]
def aid(n):
    return 'ref-'+str(n)
def clean_url(t):
    return t.replace(r'\_', '_').replace(r'\%', '%').replace(r'\&','&').replace(r'\#','#').replace('\n','').strip()
def slug(p):
    return p.tag.lower()

class Reader:
    def __init__(self,catalog:Catalog):
        self.cat=catalog
        self.math=Math()
        self.bad=[]
        self.mat_seen=0
        self.ed='T'
        self.prefix=''
        self.page=None
        for p in self.cat.pages:
            self.ed=p.ed
            self.math.collect(self.cat.source_text(p),self.lookup_math)
        for ed in EDITION:
            self.ed=ed
            for part in self.cat.parts[ed].values():
                self.math.collect(part['title']+' '+part['question']+' '+part['overview'],self.lookup_math)
        for s in self.cat.bib.values():self.math.collect(s,self.lookup_math)
        self.math.compile()

    def target(self,key,ed):
        return self.cat.lookup.get((ed,key))

    def lookup_math(self,key):
        data=self.target(key,self.ed)
        if not data:
            if self.cat.draft:return '0'
            raise KeyError(key)
        return data[1]

    def point(self,prefix,ed='T',pg=None):
        self.prefix=prefix
        self.ed=ed
        self.page=pg
        return self

    def record(self,s):
        txt=prose(s)
        txt=txt.replace(r'\textquotedblleft','“').replace(r'\textquotedblright','”')
        txt=txt.replace(r'\!','').replace(r'\:',' ').replace(r'\;',' ').replace(r'\/','')
        txt=txt.replace('}','').replace('{','')
        if '\\' in txt or '$' in txt:
            self.bad.append([self.page.ident if self.page else 'other',txt[:300]])
        return e(txt,quote=False)

    def href(self,pg,anchor=''):
        return self.prefix+pg.url+('#'+anchor if anchor else '')

    def cross(self,cmd,key):
        ed='R' if cmd=='supp' else self.ed
        tgt=self.target(key,ed)
        if not tgt:
            if self.cat.draft:return '<span>Reference in preparation</span>'
            raise KeyError((cmd,key))
        dest,num,anchor=tgt
        label=num
        if cmd=='supp':
            typ='Equation' if anchor.startswith('eq-') else dest.kind.title()
            label='Research '+typ.lower()+' '+num
        if cmd=='eqref':label='('+label+')'
        if cmd=='pageref':label=dest.pdf or num
        title=EDITION[ed]+' · '+dest.name+(' · '+dest.short if dest.short!=dest.name else '')+' · '+dest.tag
        return '<a class="xref" href="'+self.href(dest,anchor)+'" title="'+e(title)+'">'+e(label)+'</a>'

    def cite(self,keys,note=''):
        items=[]
        for key in keys.split(','):
            k=key.strip()
            k=self.cat.alias.get(k,k)
            n=self.cat.bibnum[k]
            url=self.prefix+'bibliography.html#'+aid(n)
            title=simple(re.sub(r'\\href\{[^}]+\}','',self.cat.bib[k]))[:212]
            items.append('<a href="'+url+'" title="'+e(title)+'">'+str(n)+'</a>')
        return '<span class="citation">['+', '.join(items)+(', '+self.inline(note) if note else '')+']</span>'

    def inline0(self,s,slots):
        output=[]
        i=0
        for m in INLINE.finditer(s):
            if m.start()<i:continue
            output.append(self.record(s[i:m.start()]))
            cmd=m[0][1:]
            b=m.end()
            if b<len(s) and s[b]=='*':b+=1
            note=''
            if cmd=='cite':note,b=opt(s,b)
            value,i=group(s,b)
            if cmd in ('ix','label'):continue
            if cmd in ('ref','supp','eqref','pageref'):
                html=self.cross(cmd,value)
            elif cmd=='cite':
                html=self.cite(value,note)
            elif cmd in ('href','url'):
                disp=value
                if cmd=='href':disp,i=group(s,i)
                url=clean_url(value)
                if not re.fullmatch(r'https?://[^<>\s"]+',url):raise ValueError(('bad external href',url))
                html='<a class="external" href="'+e(url)+'" rel="noreferrer">'+self.inline0(disp,slots)+'</a>'
            elif cmd=='texorpdfstring':
                _,i=group(s,i)
                html=self.inline0(value,slots)
            else:
                tag={'emph':'em','textit':'i','textbf':'strong','texttt':'code','textsc':'span'}[cmd]
                html='<'+tag+'>'+self.inline0(value,slots)+'</'+tag+'>'
            output.append(html)
        output.append(self.record(s[i:]))
        return re.sub(r'\x01(\d+)\x02',lambda m:slots[int(m[1])],''.join(output)).strip()

    def patch_math(self,s,slots,displays):
        def math(m):
            self.mat_seen+=1
            html=self.math.render(m,self.lookup_math)
            if m['inline'] is not None:
                slots.append(html)
                return '\x01'+str(len(slots)-1)+'\x02'
            label=LABEL_RE.search(m[0])
            attrs=''
            num=''
            if label:
                dest,n,anchor=self.target(label[1],self.ed)
                attrs=' id="'+anchor+'"'
                num='<span class="eqno">('+e(n)+')</span>'
            displays.append('<div class="formula"'+attrs+'><div class="scroll-math">'+html+'</div>'+num+'</div>')
            return '\x03'+str(len(displays)-1)+'\x04'
        return MATH_RE.sub(math,s)

    def inline(self,s):
        if not s:return ''
        slots,display=[],[]
        txt=self.patch_math(s,slots,display)
        if display:raise ValueError(('display in inline element',s[:130]))
        return self.inline0(txt,slots)

    def body(self,src):
        if not src.strip():return ''
        slots,displays=[],[]
        def special(m):
            if m[1] is not None:
                html='<pre><code>'+e(m[1].strip('\n'))+'</code></pre>'
            else:
                html='<div class="scroll-table"><table>'
                for i,row in enumerate(m[2].split('\\\\')):
                    tag='th' if i==0 else 'td'
                    cols=[self.inline(z.replace(r'\hline','').strip()) for z in row.split('&')]
                    html+='<tr>'+''.join('<'+tag+'>'+c+'</'+tag+'>' for c in cols)+'</tr>'
                html+='</table></div>'
            displays.append(html)
            return '\x03'+str(len(displays)-1)+'\x04'
        s=TOK.sub(special,src)
        s=re.sub(r'\\(smallskip|medskip|bigskip)\b','\n\n',s).replace(r'\noindent','')
        s=self.patch_math(s,slots,displays)
        out=[]
        stack=[]
        off=0
        def paras(t):
            if t.strip():
                v=self.inline0(t.strip(),slots)
                if v:out.append('<p>'+v+'</p>')
        for m in STRUCT.finditer(s):
            paras(s[off:m.start()])
            off=m.end()
            if m[4] is not None:
                out.append(displays[int(m[4])])
            elif m[1]=='begin':
                typ='ol' if m[2]=='enumerate' else 'ul'
                out.append('<'+typ+'>')
                stack.append([typ,0])
            elif m[1]=='end':
                if not stack:raise ValueError(('no list open',s[:94]))
                typ,n=stack.pop()
                out.append(('</li>' if n else '')+'</'+typ+'>')
            elif m[0].startswith(r'\item'):
                if not stack:raise ValueError(('item outside list',s[:94]))
                if stack[-1][1]:out.append('</li>')
                stack[-1][1]+=1
                out.append('<li>')
                if m[3]:out.append('<b>'+self.inline0(m[3],slots)+'</b> ')
        if stack:raise ValueError(('list not closed',s[:70]))
        paras(s[off:])
        return '\n'.join(out)

    def statement(self,item):
        title=(' <span class="subtitle">('+self.inline(item.title)+')</span>' if item.title else '')
        link=self.href(item)
        return ('<div class="statement '+item.kind+'" id="'+slug(item)+'">'
                '<div class="statement-head"><h3><a href="'+link+'">'+e(item.name)+'</a>'+title+'</h3>'
                '<a class="tag" aria-label="Open tag '+item.tag+'" href="'+link+'">'+item.tag+'</a></div>'+
                self.body(item.raw)+'</div>')

    def proof(self,title,body,anchor,visible=False,open_text=''):
        summary=self.inline(title)
        if open_text:summary+=' '+open_text
        return ('<details class="proof" id="'+anchor+'"'+(' open' if visible else '')+'>'
                '<summary>'+summary+'</summary><div class="argument">'+self.body(body)+
                '<span class="qed" aria-label="End of proof">□</span></div></details>')

    def section(self,page):
        html=[]
        prev=None
        for key,data in page.blocks:
            if key=='text':html.append(self.body(data))
            elif key=='sub':
                level,title,i,number=data
                h='h2' if level=='subsection' else 'h3'
                num='<span class="subnum">'+number+'</span> ' if number else ''
                html.append('<'+h+' class="subheading" id="sub-'+str(i)+'">'+num+self.inline(title)+'</'+h+'>')
            elif key=='statement':
                html.append(self.statement(data))
            elif key=='proof':
                title,body,owner,anchor=self.cat.proofs[data]
                info=''
                if owner and not REF_RE.search(title) and owner!=prev:
                    info=' · <a href="'+self.href(owner)+'">'+e(owner.name)+'</a>'
                html.append(self.proof(title,body,anchor,page.ed=='T',info))
            prev=data
        return '\n'.join(html)
