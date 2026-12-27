"""Introductions, reading paths and the degree-two projection on the cover."""
from __future__ import annotations
import math
from html import escape as e
from sitegen import BASE,REPO,PROJECT,VERSION,EDITION,FILES,top,jump,layout,shorten,tag_badge

def diagram():
    # Smooth parameters at all three finite branch points.
    def xy(x,sign):
        return 172+124*x,118-46*sign*math.sqrt(max(0,x**3-x))
    def path(points):
        return 'M'+' '.join(f'{x:.3f},{y:.3f}' for x,y in points)
    oval=path([xy(-math.cos(j*math.pi/180)**2,1 if j<=90 else -1) for j in range(181)])
    arc=path([xy(1+.72*(j/110)**2,-1 if j<0 else 1) for j in range(-110,111)])
    # One ordinary fibre with two points. A vertical line over another x
    # can be moved with a slider. The initial x is a rational number.
    x,a=xy(-.6,1)
    _,b=xy(-.6,-1)
    return f'''<figure class="cover-graph">
<svg class="curve" viewBox="0 0 410 258" role="img" aria-labelledby="drawing-title drawing-info">
<title id="drawing-title">Projection of an elliptic curve to the projective line</title>
<desc id="drawing-info">The real affine points of y squared equals x cubed minus x lie above two intervals. An ordinary fibre over the left interval consists of two points.</desc>
<g fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M23 118h364" stroke="#b8c7c5" stroke-width="1.1" stroke-dasharray="3 5"/>
<path d="M27 217h357m-6-4 6 4-6 4" stroke="#557676" stroke-width="1.5"/>
<path d="M48 118v100M172 118v100M296 118v100" stroke="#b8c7c5" stroke-dasharray="3 5"/>
<path d="M233 137v50m-4-7 4 7 4-7" stroke="#557676" stroke-width="1.6"/>
<path d="{oval} Z {arc}" stroke="#153f42" stroke-width="3.1"/>
<path d="M48 213v8m124-8v8m124-8v8" stroke="#557676" stroke-width="1.5"/>
</g>
<g class="plotlabels" text-anchor="middle">
<text x="48" y="241">−1</text><text x="172" y="241">0</text><text x="296" y="241">1</text>
<text x="383" y="241" font-style="italic">x</text>
<text x="248" y="168" font-style="italic">π</text>
<text x="47" y="41" text-anchor="start" class="eqn"><tspan font-style="italic">E</tspan>  ∶  <tspan font-style="italic">y</tspan>² = <tspan font-style="italic">x</tspan>³ − <tspan font-style="italic">x</tspan></text>
</g>
<g id="fibre" fill="#a34327">
<line id="f-line" x1="{x}" x2="{x}" y1="{a}" y2="217" stroke="currentColor" stroke-width="1.6"/>
<circle id="f-top" cx="{x}" cy="{a}" r="4.4"/><circle id="f-bottom" cx="{x}" cy="{b}" r="4.4"/>
<circle id="f-base" cx="{x}" cy="217" r="4.4"/></g>
</svg>
<figcaption><details class="experiment"><summary>Explore the double cover</summary>
<p>Move along the real axis. The projection π forgets the sign of <i>y</i>. Over the complex numbers the degree stays two, even at a branch point where the two sheets meet.</p>
<div class="slider" hidden><label for="project-x">Coordinate <i>x</i></label>
<input type="range" min="-110" max="170" step="5" value="-60" id="project-x">
<output for="project-x" id="project-y" aria-live="polite"></output></div>
</details></figcaption></figure>'''

class Guide:
    def __init__(self,s):
        self.s=s
        self.cat=s.cat
        self.r=s.r.point('')

    def pg(self,ident):
        # Short references T33 and T1.2 point to the corresponding textbook items.
        if ident.startswith('T') and ident[1].isdigit():
            ident=('T:sec:' if '.' in ident else 'T:ch:')+ident[1:]
        if ident not in self.cat.bypk and self.cat.draft:
            return self.cat.bypk['R:chap:torcurves']
        return self.cat.bypk[ident]

    def link(self,ident,custom=''):
        pg=self.pg(ident)
        return jump(pg.url,custom or pg.short)

    def home(self):
        pl=self.link
        n=len(self.cat.pages)
        out='''<div class="hero">
<div class="hero-copy">
<div class="kicker">Algebraic geometry</div>
<h1>Morphisms of<br> Varieties</h1>
<p>When two maps induce the same pullback on cohomology, what can we still say about their geometry?</p>
<div class="hero-links">'''+jump('contents.html','Table of contents →','primary-btn')+jump('paths.html','Reading paths','readlink')+'''
</div></div>'''+diagram()+'''</div>'''
        out+='<section class="library"><div class="section-header"><h2>The books</h2>'+jump('downloads.html','Download PDFs ↓')+'</div><div class="volumes">'
        for ed,name,description in [
            ('T','Graduate textbook','Start with examples and work through the arguments. Each chapter ends with exercises and a worked solution.'),
            ('R','Research volume','Consult precise hypotheses, detailed proofs, constructions and open problems. This volume is a working manuscript.')]:
            parts=self.cat.parts[ed]
            chs=[ch for part in parts.values() for ch in part['chapters'] if ch.number.isdigit()]
            out+='<section><div class="volhead"><h3>'+jump('contents.html#'+ed,name)+'</h3><span class="fine">'+str(len(chs))+' chapters</span></div><p>'+description+'</p><ol>'
            for no,part in parts.items():
                if not part['chapters']:continue
                url='contents.html#'+ed+'-'+no
                out+='<li><a href="'+url+'"><span class="roman">'+(no if no!='A' else 'A–C')+'</span>'+e(part['title'])+'</a></li>'
            out+='</ol>'+jump(chs[0].url,'Begin with Chapter 1 →','readlink')+'</section>'
        out+='</div></section>'
        out+='<section class="shelf"><h2>Using the reference</h2><div class="shelf-columns">'
        out+='<div><h3>'+jump('tags.html',f'{n:,} tagged entries')+'</h3><p>Each result has a permanent address. Follow its references in either direction, or search by tag and by phrase.</p>'+jump('search.html','Full-text search →')+'</div>'
        out+='<div><h3>'+jump('index-terms.html','Subject index')+'</h3><p>Find where a notion first enters the textbook. Visit the glossary for distinctions such as reduced and irreducible.</p>'+jump('glossary.html','Read the glossary →')+'</div>'
        out+='<div><h3>'+pl('T33','Torelli for maps')+'</h3><p>Can the source Jacobian and a few differentials determine an unknown curve target? Begin with the recovery threshold.</p>'+pl('R:tor:gap','Read the theorem →')+'</div></div></section>'
        self.s.page('index.html',PROJECT,out,site_class='home')

    def paths(self):
        topics=[
            ('begin','A first course in morphisms',
             'How can we tell whether a linear map comes from a geometric map?',
             [('T1','Separate existence from uniqueness using two ruled surfaces.'),
              ('T3','Replace the arrow by its graph and pair with product classes.'),
              ('T4','Pass to a scheme that parametrizes all the maps.'),
              ('T6','See what a linear system recovers that a divisor class forgets.'),
              ('R:gen:foundations','Check the precise descent hypotheses in the research volume.')]),
            ('count','Finiteness and ambiguity',
             'If the pullback is fixed, can an infinite family of maps remain?',
             [('T5','Pass from a finite map to its function field extension.'),
              ('T7','Distinguish isolated points from finitely many components.'),
              ('R:chap:connected','Identify the translations that account for continuous families.'),
              ('R:chap:allestimates','Compare degree, dimension and the size of a fibre.'),
              ('T32','Formulate a bound with all of its dependencies visible.')]),
            ('actions','Group actions and surfaces',
             'How much does a cohomologically trivial action constrain a surface?',
             [('T8','Determine the representation kernel.'),
              ('T9','Read the contribution of each fixed component in a trace.'),
              ('T11','Keep track of the canonical divisor and fibrations.'),
              ('R:chap:surface','Work without prescribing numerical invariants.'),
              ('R:chap:actions','Add finite group and quotient hypotheses only where they enter.')]),
            ('dynamics','Iterates and self-maps',
             'How do infinite-order automorphisms and higher-degree maps differ?',
             [('T14','First separate regular maps from rational maps.'),
              ('T27','Analyse the pullback on the nef cone.'),
              ('T28','Compare degrees of iterates with growth on cohomology.'),
              ('T29','Study infinite groups and the kernel of their action.'),
              ('R:chap:etale','Read the refinements for unramified maps.')]),
            ('periods','Global and local Torelli',
             'Which parts of a period determine a map when one or both varieties move?',
             [('T21','Identify the invariant and the marking in classical Torelli.'),
              ('T33','Find a common curve from a subspace of differentials.'),
              ('R:tor:gap','Check the strict inequality and the examples at equality.'),
              ('T34','Try the same question for varieties of higher dimension.'),
              ('T35','Compute the tangent space and test the differential.'),
              ('R:chap:torrelative','Allow the endpoints to move together.')]),
            ('families','Families and derived geometry',
             'What does an infinitesimal calculation say about a moduli space?',
             [('T17','Write the compatibility equation for first-order deformations.'),
              ('T18','See which stabilizers a moduli stack remembers.'),
              ('T23','Compare the Hodge locus and the locus of actual lifts.'),
              ('T25','Recover a map from an exact tensor functor.'),
              ('T26','Return to the compatibility equation in a derived mapping stack.'),
              ('R:tor:cat-stein','Recover a finite part of the arrow from weaker functorial data.')]),
            ('positive','Positive characteristic',
             'What can detect a map whose differential vanishes?',
             [('T31','Distinguish absolute and relative Frobenius.'),
              ('R:chap:other','Try prime-to-characteristic étale cohomology.'),
              ('R:chap:realizations','Compare the rational invariants with integral ones.'),
              ('T36','Test global and formal recovery separately.'),
              ('R:tor:as-example','Inspect a wild example in which ordinary differentials lose information.')])]
        out=top('Reading paths','Study guide','Choose a question. Each path moves from the graduate text to selected proofs in the research volume.')
        menu=[]
        for key,name,question,rows in topics:
            menu.append(jump('#'+key,name))
            out+='<section class="path" id="'+key+'"><h2>'+name+'</h2><p class="path-question">'+question+'</p><ol>'
            for ident,what in rows:
                p=self.pg(ident)
                out+='<li><div class="fine">'+EDITION[p.ed]+' · '+p.name+'</div><h3>'+jump(p.url,p.short)+'</h3><p>'+e(what)+'</p></li>'
            out+='</ol></section>'
        self.s.page('paths.html','Reading paths',layout(out,self.s.side_group('Choose a question',menu,'localtoc')))

    def glossary(self):
        topics=[
        ('nilpotents','Reduced and irreducible',
        '''Reducedness concerns functions. On any affine open of a reduced scheme, a function whose power vanishes is zero. A nonreduced scheme has some nonzero nilpotent on an affine open. Irreducibility concerns the underlying topological space. It is nonempty and cannot be covered by two proper closed subsets.''',
        '''The dual numbers ℂ[ε]/(ε²) define an irreducible scheme with just one point. The nonzero function ε makes it nonreduced. In the other direction, Spec ℂ[x, y]/(xy) is reduced and reducible. It is the union of the two coordinate axes. A scheme is integral precisely when it is both reduced and irreducible.''',
        'T4','The morphism scheme and its tangent space'),
        ('fixed','Fixed pullback and fixed point',
        '''Fixing a pullback specifies a set of maps between two varieties. A fixed point of a self-map is instead a point of its source. Scheme-theoretically the fixed locus is the intersection of the graph with the diagonal.''',
        '''Translation by a nonzero point of a complex abelian variety acts as the identity on singular cohomology and has no fixed point. The identity map has the same pullback and fixes the whole variety.''',
        'T9','Fixed loci and traces'),
        ('finite','Quasi-finite, finite and generically finite',
        '''A map is quasi-finite if it is of finite type with finite fibres. A finite map is given over every affine open by a finite algebra over its coordinate ring. A dominant generically finite map of integral varieties induces a finite extension of function fields.''',
        '''A nonempty proper open immersion into an integral curve is quasi-finite and fails to be finite. Blowing up a smooth point on a surface gives a generically finite map with an entire curve over that point.''',
        'T5','Finite maps and coverings'),
        ('component','Isolated, reduced and infinitesimally rigid',
        '''An isolated point can carry infinitesimal directions. Over an algebraically closed field, at a closed point of a scheme locally of finite type, the tangent space is dual to the maximal ideal modulo its square. Its vanishing forces the maximal ideal of the local ring to vanish.''',
        '''The single point defined by ε² = 0 is isolated and has a one-dimensional tangent space. It is a useful test case whenever a counting argument is applied to a parameter scheme.''',
        'T17','Deformations of a map'),
        ('graph','Graph and graph class',
        '''The graph of a map from X to Y is a closed subscheme of X × Y when Y is separated over the base. Its projection to X is an isomorphism. Passing to cohomology retains its cycle class.''',
        '''All projective linear automorphisms of the projective line give the same graph class. Their graphs are nevertheless distinct as soon as the maps differ.''',
        'T3','Graphs and correspondences'),
        ('degree','Degree and differential',
        '''The degree of a dominant generically finite map is a function field degree. Its differential compares tangent spaces. In positive characteristic inseparability separates these measurements.''',
        '''On the affine line in characteristic p the coordinate formula t ↦ tᵖ gives a degree p morphism with zero differential. It is injective on geometric points.''',
        'T31','Ground fields and Frobenius'),
        ('marked','Marked and unmarked data',
        '''A marking identifies a varying invariant with a chosen reference object. Removing it usually introduces an action by changes of marking. A statement about a chosen isomorphism of invariants has to say which such changes are allowed.''',
        '''Two embeddings of the same abstract abelian variety in a Jacobian need not have the same image. Remembering the image can determine a quotient that the abstract isomorphism class leaves ambiguous.''',
        'T21','Periods and Torelli'),
        ('local','Infinitesimal, local and global Torelli',
        '''Infinitesimal Torelli asks for injectivity of the differential of a specified period map. Local Torelli asks about a neighbourhood. Global Torelli compares all objects with the same data. The moduli problem and its equivalence relation enter each question.''',
        '''The holomorphic map t ↦ (t², t³) is one-to-one with zero derivative at the origin. The exponential map is locally invertible and has infinite fibres. The first distinction matters when local Torelli means local set-theoretic injectivity.''',
        'T35','Local Torelli for morphisms')]
        out=top('Glossary','A guide to terminology','Common distinctions in the two books. Each entry includes a test case and a link to a longer discussion.')
        menu=[]
        for key,name,txt,example,where,why in topics:
            menu.append(jump('#'+key,name))
            out+='<section id="'+key+'" class="term"><h2>'+e(name)+'</h2><p>'+e(txt)+'</p><p>'+e(example)+'</p>'
            out+='<p class="further">'+self.link(where,why+' →')
            if key=='nilpotents':
                out+=' · '+jump('https://stacks.math.columbia.edu/tag/01OJ','The Stacks Project, §28.3')
            out+='</p></section>'
        self.s.page('glossary.html','Glossary',layout(out,self.s.side_group('Terms',menu,'localtoc')))

    def downloads(self):
        from urllib.parse import quote
        # Only the two reader PDFs travel with the offline ZIP. Other links must work
        # both on the project subpath and after opening the extracted HTML from disk.
        blob=REPO+'/blob/main/project/'
        tree=REPO+'/tree/main/project/'
        raw=REPO+'/raw/refs/heads/main/project/'
        out=top('Downloads and sources','Library',
                'The two books below use the same numbering as the online entries. '
                'The research volume is a working manuscript open to independent review.')
        out+='<nav class="line-nav" aria-label="Download sections">'+''.join(
            jump('#'+key,title) for key,title in [('books','Books'),('guides','Guides'),
            ('archives','ZIP files'),('originals','Original papers'),('drafts','Drafts'),
            ('checks','Checks')])+'</nav>'
        for ed,name,blurb in [
              ('T','Morphisms of Varieties','A graduate text with examples, exercises, selected solutions, notation and a subject index.'),
              ('R','Pullback Fibres of Morphisms of Varieties','The full research volume develops the general theory, its applications to surfaces and the Torelli problems.')]:
            path='pdf/'+FILES[ed]+'.pdf'
            full=self.s.out/path
            size=f'<span class="fine">{full.stat().st_size/1e6:.1f} MB</span>' if full.exists() else ''
            key='books' if ed=='T' else 'research'
            out+=f'''<section class="download" id="{key}"><div class="kicker">{EDITION[ed]}</div>
<h2>{name}</h2><p>{blurb}</p><div class="hero-links">
<a class="primary-btn" download href="{path}" aria-label="Download {name} as a PDF">Download PDF ↓</a>
<a href="{path}" aria-label="Read {name} as a PDF">Read PDF</a>{size}</div></section>'''
        out+=f'''<section class="download" id="guides"><div class="kicker">Companion editions</div>
<h2>General theory and reading guides</h2>
<ul><li>{jump(blob+'output/pdf/General-Theory.pdf','General Theory (PDF)')} collects the general results in a separate volume.</li>
<li>{jump(blob+'output/pdf/Morphisms-Contents.pdf','Proposed contents (PDF)')} records the original plan for the textbook. Use the {jump('contents.html','current contents')} to find an entry.</li>
<li>The Chinese reading guide follows the arguments in the research volume. Read the {jump(blob+'output/pdf/Research-Guide.pdf','PDF')} or the {jump(blob+'output/'+quote('研究导读.md'),'linked Markdown edition')}.</li></ul></section>
<section class="download" id="archives"><div class="kicker">ZIP files</div>
<h2>Offline reader and book sources</h2>
<p>{jump(raw+'output/Morphisms-of-Varieties-Web.zip','Download the offline reader (ZIP)')}, extract the folder and open <code>index.html</code>. The two books, search, formulae and cross-references work offline. GitHub files and external citations require an internet connection.</p>
<p>To typeset a book, choose the corresponding LaTeX archive.</p><ul>
<li>{jump(raw+'output/Morphisms-of-Varieties-Textbook.zip','Graduate textbook (ZIP)')}</li>
<li>{jump(raw+'output/General-Theory-Sources.zip','General Theory (ZIP)')}</li>
<li>{jump(raw+'output/Morphisms-of-Varieties-Sources.zip','Both books and the Chinese reading guide (ZIP)')}</li>
</ul></section>
<section class="download" id="originals"><div class="kicker">Primary sources</div>
<h2>Original papers on surfaces</h2>
<p>These manuscripts supplied the starting questions for the surface chapters. Each has its own hypotheses, numbering and bibliography.</p>
<ul><li>{jump(blob+'revised-manuscript.pdf','Cohomological actions of finite-order automorphisms (PDF)')} studies surfaces with <i>p</i><sub>g</sub> = 0 and <i>K</i>² = 7.</li>
<li>In {jump(blob+'FQ-automorphisms-Main.pdf','Fake quadrics (PDF)')}, Xiang Chen, Yifan Chen and Han Zhang study automorphisms and construct examples.</li></ul></section>
<section class="download" id="drafts"><div class="kicker">Working files</div>
<h2>Research drafts</h2>
<p>The {jump(tree+'research','early research programme')}, {jump(tree+'theory/notes','draft arguments and review notes')} and {jump(blob+'theory/general/schoen.tex','note on Schoen surfaces')} trace the development of the project. These files are unrefereed. Some statements and chapter numbers have changed. Check the current books before citing a result.</p></section>
<section class="download" id="checks"><div class="kicker">Reproducibility</div>
<h2>Source files and checks</h2>
<p>Browse the {jump(tree.rstrip('/'),'complete project on GitHub')} or follow the {jump(blob+'web/README.md','website build instructions')}. The {jump(tree+'theory/checks','finite calculations')} and {jump(blob+'theory/surfaces/run_checks.py','surface checks')} test particular examples. They cannot establish the general theorems.</p>
<p>The {jump(blob+'output/SHA256SUMS','output checksums')} cover the book files and source packages. To verify the entire repository, use the {jump(blob+'FILES.sha256','full file list')} and run this command from the repository root.</p>
<pre><code>sha256sum --check --strict --quiet project/FILES.sha256</code></pre></section>'''
        side=self.s.side_group('Browse online',[jump('contents.html#T','Textbook'),jump('contents.html#R','Research volume'),jump('paths.html','Reading paths')])
        side+=self.s.side_group('On GitHub',[jump(tree.rstrip('/'),'Source tree'),jump(tree+'output','All editions'),jump(tree+'theory/checks','Verification scripts'),jump(blob+'FILES.sha256','File list and hashes')])
        self.s.page('downloads.html','Downloads and sources',layout(out,side))

    def about(self):
        p=self.pg('R:tor:gap')
        url=BASE+p.url[:-10]
        header=top('About the project','Morphisms of Varieties','A graduate course and a research manuscript on what the pullback of a morphism remembers.')
        out=header+'''<h2 id="project">The question</h2><p>Let two varieties be fixed. We can send a map between them to its action on cohomology. We ask which linear maps occur, how many geometric maps can give the same action, and which ones persist in a family.</p>
<p>The Torelli chapters also allow the varieties to vary. A crucial step is to specify the input. Recovering a curve up to isomorphism, finding a target from a subspace of differentials and recovering a marked map are different problems.</p>
<h2 id="edition">Status of this edition</h2>
<p>This is an independent working edition for study and mathematical review. It was developed with AI assistance. Arguments in the research volume have not undergone independent peer review. The inclusion of an argument here makes no claim of priority. Consult the cited sources for the original statements, including their hypotheses.</p>
<p>The textbook gives a first route through the material. The research volume gives more technical proofs. Each volume has its own numbering. The website uses a single combined bibliography. A tag is unique across the two volumes.</p>'''
        out+='<h2 id="downloads">Editions and source material</h2><p>Visit '+jump('downloads.html','Downloads and sources')+' for the five PDF editions, the offline reader and LaTeX archives. The '+jump('downloads.html#originals','original surface papers')+' and '+jump('downloads.html#drafts','unrefereed research drafts')+' are listed separately. The '+jump('downloads.html#checks','verification files')+' include computational examples and checksums.</p>'
        out+='<h2 id="cite">How to cite an entry</h2><p>Use the volume, tag and permanent URL. Include the access date or a commit from the '+jump(REPO+'/commits/main/','revision history')+' for a fixed version.</p>'
        out+='<blockquote>Morphisms of Varieties, Research, '+p.name+', Tag '+p.tag+'. '+jump(url,url)+'</blockquote>'
        out+='<p>Each entry has a citation and a BibTeX record. The '+jump('references.html?tag='+p.tag,'reference explorer')+' follows explicit cross-references. Some links lead to examples and definitions. A reference alone does not imply a logical dependence.</p>'
        out+='''<h2 id="credits">Design and sources</h2><p>The use of permanent tags and linked statements is inspired by <a href="https://stacks.math.columbia.edu/tags">The Stacks Project</a>. This project is independent. Its MV tags belong to this site alone. The diagram on the home page shows the real affine part of a degree-two projection of an elliptic curve.</p>
<p>Equations are typeset with <a href="https://katex.org/">KaTeX</a> (<a href="assets/math/LICENSE">MIT licence</a>). The reader uses Source Serif 4 and Source Sans 3 under the SIL Open Font License (<a href="assets/fonts/source-serif-4.LICENSE.txt">serif</a>, <a href="assets/fonts/source-sans-3.LICENSE.txt">sans serif</a>). Search runs in the browser using a local index. The pages and their formulae are readable without JavaScript.</p>'''
        out+='<h2 id="corrections">Corrections</h2><p>To report a mathematical or typographical error, include the tag, the precise location and a proposed correction in a '+jump(REPO+'/issues','GitHub issue')+'. Include a small example when a missing hypothesis changes a conclusion.</p>'
        self.s.page('about.html','About',layout(out,self.s.side_group('On this page',[jump('#'+k,t) for k,t in [
             ('project','The question'),('edition','Edition and review'),('downloads','Editions and sources'),('cite','Citations'),('credits','Design and sources'),('corrections','Corrections')]])))
        err=top('Page not found','404','Check the tag or search for a word from the title.')
        err+=jump(BASE+'tags.html','Look up a tag')+' · '+jump(BASE+'search.html','Search the books')+' · '+jump(BASE,'Home')
        self.s.page('404.html','Page not found',err)

    def build(self):
        self.home()
        self.paths()
        self.glossary()
        self.downloads()
        self.about()
