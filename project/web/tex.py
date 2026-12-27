"""Small, strict reader for the TeX subset used in both books.

The mathematical source remains in the annotated MathML. All formulae are
typeset at build time. No client-side library or article fetch is needed.
"""
from __future__ import annotations
from dataclasses import dataclass
from html import escape as esc
from pathlib import Path
from collections import Counter
import hashlib, json, re, sqlite3, subprocess, unicodedata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = ROOT/"tmp"/"web"
CACHE.mkdir(parents=True, exist_ok=True)
LABEL_RE = re.compile(r'\\label\s*\{([^}]+)\}')
MATH_RE = re.compile(
    r'(?<!\\)\$(?P<inline>.*?)(?<!\\)\$'
    r'|\\\[(?P<display>.*?)\\\]'
    r'|\\begin\{(?P<env>equation|align\*|gather\*)\}(?P<body>.*?)\\end\{(?P=env)\}',
    re.S)
THM_TYPES = ('theorem','proposition','corollary','lemma','definition','remark','example','question')
THM_RE = re.compile(r'\\begin\{('+'|'.join(THM_TYPES)+r'|proof)\}(.*?)\\end\{\1\}',re.S)
CIT_RE = re.compile(r'\\cite\s*(?:\[([^\]]*)\]\s*)?\{([^}]+)\}')
REF_RE = re.compile(r'\\(ref|supp|eqref|pageref)\*?\s*\{([^}]+)\}')
ACC = {"'":"\u0301",'"':"\u0308","^":"\u0302","~":"\u0303","v":"\u030c","c":"\u0327","u":"\u0306",chr(96):"\u0300","=":"\u0304",".":"\u0307","H":"\u030b"}

def accents(s):
    def accent(m):
        return unicodedata.normalize('NFC',(m[2] or m[3]).replace(r'\i','i') + ACC[m[1]])
    s=re.sub(r"""\\(['"^~\x60=]|[vcuH](?![a-zA-Z])|\.(?=[a-zA-Z]))\s*(?:\{([A-Za-z]|\\i)\}|([A-Za-z]|\\i))""",accent,s)
    return re.sub(r'\\(aa|AA|ae|AE|oe|OE|ss|o|O|l|L|i)\b(?:\{\})?',
                  lambda m:dict(aa='å',AA='Å',ae='æ',AE='Æ',oe='œ',OE='Œ',ss='ß',o='ø',O='Ø',l='ł',L='Ł',i='ı')[m[1]],s)

def prose(s):
    s=re.sub(r'\\\s+',' ',s)
    s=s.replace(r'\textquotedblleft ','“').replace(r'\textquotedblright','”')
    s=accents(s).replace(r'\S','§').replace(r'\&','&').replace(r'\%','%')
    s=s.replace(r'\#','#').replace(r'\_','_').replace('\\ ',' ').replace(r'\,','\u2009')
    s=s.replace('---','—').replace('--','–').replace(chr(96)*2,'“').replace("''",'”')
    return re.sub(r'\s+',' ',s).replace('~','\u00a0')

def clean(s):
    return re.sub(r'(?<!\\)%[^\n]*\n','',s).replace('\r','').strip()

def group(s,pos=0,left='{',right='}'):
    """Balanced TeX argument including nested braces and escaped delimiters."""
    while pos<len(s) and s[pos].isspace():
        pos+=1
    if pos>=len(s) or s[pos]!=left:
        raise ValueError(('expected '+left,pos,s[max(0,pos-20):pos+70]))
    start=pos+1
    level=1
    braces=0
    pos=start
    while pos<len(s):
        ch=s[pos]
        if ch=='\\':
            pos+=2
            continue
        if left=='[':
            if ch=='{': braces+=1
            if ch=='}': braces-=1
        if braces==0:
            if ch==left:level+=1
            if ch==right:
                level-=1
                if level==0: return s[start:pos],pos+1
        pos+=1
    raise ValueError(('unclosed argument',s[start:start+80]))

def opt(s,pos=0):
    t=pos
    while t<len(s) and s[t].isspace():t+=1
    if t<len(s) and s[t]=='[':return group(s,t,'[',']')
    return '',pos

def arg(s,name):
    m=re.search(r'\\'+name+r'\b',s)
    return group(s,m.end())[0] if m else ''

def heading(s):
    s=s.strip()
    m=re.match(r'\\texorpdfstring\b',s)
    if m:
        visual,after=group(s,m.end())
        _,end=group(s,after)
        return visual+s[end:]
    return re.sub(r'\\texorpdfstring\{([^{}]*)\}\{([^{}]*)\}',r'\1',s)

def label_at(s,pos=0):
    m=re.compile(r'\s*\\label\s*\{([^}]+)\}').match(s,pos)
    return (m[1],m.end()) if m else ('',pos)

def simple(s):
    """Text for document titles, search snippets and navigation."""
    s=heading(s)
    s=LABEL_RE.sub('',s)
    s=re.sub(r'\\(?:ix|worked)\{[^}]*\}','',s)
    s=re.sub(r'\\(?:begin|end)\{[^}]+\}',' ',s)
    s=re.sub(r'\\(?:operatorname|text|textit|textbf|mathrm|mathbb|mathbf|mathcal|emph|mathsf|texttt|textsc)\b','',s)

    special={'PP':'ℙ','CC':'ℂ','RR':'ℝ','QQ':'ℚ','ZZ':'ℤ','FF':'𝔽','cO':'O','Omega':'Ω','omega':'ω',
             'kappa':'κ','ell':'ℓ','sigma':'σ','varphi':'φ','phi':'φ','pi':'π','rho':'ρ',
             'alpha':'α','beta':'β','gamma':'γ','eta':'η','lambda':'λ','Delta':'Δ','delta':'δ',
             'chi':'χ','epsilon':'ε','varepsilon':'ε','Sigma':'Σ','mu':'μ','nu':'ν','theta':'θ',
             'infty':'∞','tau':'τ','le':'≤','leq':'≤','ge':'≥','geq':'≥','ne':'≠',
             'times':'×','to':'→','mapsto':'↦','longrightarrow':'→','otimes':'⊗','oplus':'⊕',
             'subset':'⊂','subseteq':'⊆','in':'∈','circ':'∘','simeq':'≃','sim':'∼',
             'wedge':'∧','cap':'∩','cup':'∪','perp':'⊥','cdot':'·','ldots':'…','cdots':'…',
             'left':'','right':'','qquad':' ','quad':' ','colon':'∶','lfloor':'⌊','rfloor':'⌋',
             'lceil':'⌈','rceil':'⌉','leqslant':'≤','langle':'⟨','rangle':'⟩','mid':'∣',
             'emptyset':'∅','varnothing':'∅','neg':'¬','rightarrow':'→'}
    def strip_formula(m):
        z=m['inline'] or m['display'] or m['body'] or ''
        z=re.sub(r'\\([A-Za-z]+)',lambda t:special.get(t[1],t[1]),z)
        return z.replace('&',' ').replace('\\\\',' ').replace('\\','')
    s=MATH_RE.sub(strip_formula,s)
    s=accents(s)
    s=re.sub(r'\\(?:noindent|smallskip|medskip|item|qquad|quad|enspace)\b',' ',s)
    s=s.replace('^2','²').replace('^3','³').replace('^1','¹').replace('^0','⁰')
    s=s.replace('^*','*').replace('_','').replace('{','').replace('}','').replace('$','')
    return prose(s).strip()

def normalize_math(m,lookup):
    display=m['inline'] is None
    expr=m['body'] if m['env'] else m['display'] if display else m['inline']
    expr=LABEL_RE.sub('',expr)
    expr=REF_RE.sub(lambda t: ('('+lookup(t[2])+')') if t[1]=='eqref' else lookup(t[2]),expr)
    if m['env'] in ('align*','gather*'):
        name={'align*':'aligned','gather*':'gathered'}[m['env']]
        expr='\\begin{'+name+'}'+expr+'\\end{'+name+'}'
    expr=expr.replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
    expr=expr.replace(r'\lhook\joinrel\longrightarrow',r'\hookrightarrow')
    expr=expr.replace(r'\multicolumn{3}{c}{\xrightarrow{\hspace{12mm}u\hspace{12mm}}}',r'&\xrightarrow{\qquad u\qquad}&')
    expr=re.sub(r'\s+',' ',expr).strip()
    return expr,display

class Math:
    def __init__(self):
        self.formulae={}
        self.rendered={}
        self.count=0

    def collect(self,text,lookup):
        for m in MATH_RE.finditer(text):
            key=normalize_math(m,lookup)
            self.formulae.setdefault(key,len(self.formulae))
            self.count+=1

    def render(self,m,lookup):
        return self.rendered[normalize_math(m,lookup)]

    def compile(self):
        version=hashlib.sha256((HERE/'scripts/math.cjs').read_bytes()+(HERE/'assets/math/katex.min.js').read_bytes()).hexdigest()
        con=sqlite3.connect(CACHE/'math.db')
        con.execute("CREATE TABLE IF NOT EXISTS output (signature TEXT, src TEXT, display INT, html TEXT, PRIMARY KEY(signature,src,display))")
        self.rendered={(src,bool(display)):html for src,display,html in con.execute("SELECT src,display,html FROM output WHERE signature=?",(version,)) if (src,bool(display)) in self.formulae}
        ordered=list(self.formulae)
        todo=[(i,z,d) for (z,d),i in self.formulae.items() if (z,d) not in self.rendered]
        print('Mathematics:',self.count,'expressions,',len(ordered),'distinct,',len(todo),'to typeset')
        if todo:
            data=''.join(json.dumps(rec)+'\n' for rec in todo)
            logfile=CACHE/'math-output.jsonl'
            with logfile.open('wb') as out:
                subprocess.run(['node',str(HERE/'scripts/math.cjs')],input=data.encode(),stdout=out,check=True)
            errors=[]
            with logfile.open(encoding='utf8') as out:
                for row in out:
                    i,html,error=json.loads(row)
                    key=ordered[i]
                    if error:
                        errors.append([key,error])
                        continue
                    self.rendered[key]=html
                    con.execute('INSERT OR REPLACE INTO output VALUES (?,?,?,?)',(version,key[0],int(key[1]),html))
            con.commit()
            (CACHE/'math-failures.json').write_text(json.dumps(errors,ensure_ascii=False,indent=1))
            if errors: raise ValueError((len(errors),'KaTeX failures',errors[:2]))
            logfile.unlink()
        con.close()
        if len(self.rendered)!=len(self.formulae):raise ValueError('Missing formulae')
