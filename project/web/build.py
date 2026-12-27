"""Build the local or public static reference from the two checked books.

Use --draft to preview unpublished changes without touching output/site.
--update-tags allocates tags for newly labelled items and must be deliberate.
"""
from __future__ import annotations
from pathlib import Path
from html import escape as e
from tempfile import TemporaryDirectory
import argparse,json,re,shutil,sys,zipfile,os
from tex import CACHE,ROOT,HERE
from catalog import Catalog,FILES
from sitegen import Publisher,BASE,PROJECT
from content import Guide
from verify import verify

def assets(out):
    dest=out/'assets'
    shutil.copytree(HERE/'assets',dest,ignore=shutil.ignore_patterns('katex.min.js','*.json','.DS_Store'))
    css=dest/'math/katex.min.css'
    # Only ship the woff2 fonts. Preserve all mathematical layout rules.
    css.write_text(re.sub(r',url\([^()]*\.(?:woff|ttf)\) format\("[^"]+"\)','',css.read_text()))
    (out/'.nojekyll').write_bytes(b'')
    offsets={}
    (out/'pdf').mkdir()
    for ed,name in FILES.items():
        src=ROOT/'output/pdf'/(name+'.pdf')
        ex=ROOT/'tmp/pdfs'/('graduate' if ed=='T' else 'theory')
        f=ex/(name+'.aux')
        if options.draft and (ex/src.name).is_file():
            src=ex/src.name
        if not src.is_file():
            if not options.draft:raise FileNotFoundError(src)
        else:
            if not options.draft and (ex/src.name).read_bytes()!=src.read_bytes():
                raise ValueError(('stale PDF',src.name))
            shutil.copyfile(src,out/'pdf'/src.name)
        count=re.findall(r'\\HyPL@Entry\{(\d+)<</S/D>>\}',f.read_text()) if f.exists() else []
        if not options.draft and len(count)!=1:raise ValueError(('page offset',ed,count))
        offsets[ed]=int(count[0]) if count else 0
    return offsets

def extras(s):
    urls=sorted(BASE+(path[:-len('index.html')] if path.endswith('index.html') else path)
                for path in s.paths if path not in ('404.html','search.html','references.html'))
    s.write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
            ''.join('<url><loc>'+e(url)+'</loc></url>\n' for url in urls)+'</urlset>\n')
    s.write('robots.txt','User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
    readme="""# Morphisms of Varieties

[Read online]({url}) · [Table of contents]({url}contents.html) · [Reading paths]({url}paths.html) · [Tag index]({url}tags.html) · [PDF downloads]({url}downloads.html)

A graduate text and a research volume on reconstruction, realisation and deformation of morphisms. When two morphisms induce the same pullback on cohomology, how can we distinguish them geometrically?

The published HTML includes {n:,} permalinks covering both volumes. Each item has a citation, a link to its printed context and a list of explicit references. Search is local to your browser. Download this repository as a ZIP, extract it and open [index.html](index.html) to read offline.

The books are independent working manuscripts developed with AI assistance. The research arguments are available for mathematical review and have not undergone independent peer review. To propose a correction, please open an issue with the **MV tag** and the relevant passage.

The use of stable tags is inspired by [The Stacks Project](https://stacks.math.columbia.edu/tags). Formulae are typeset with [KaTeX](assets/math/LICENSE). The fonts are [Source Serif 4](assets/fonts/source-serif-4.LICENSE.txt) and [Source Sans 3](assets/fonts/source-sans-3.LICENSE.txt).

This repository contains the static web edition. GitHub Pages serves the root of the main branch.
"""
    s.write('README.md',readme.format(url=BASE,n=len(s.cat.pages)).replace('realisation','realization'))

def pack(out):
    dst=out.parent/'Morphisms-of-Varieties-Web.zip'
    temp=dst.with_suffix('.zip.tmp')
    with zipfile.ZipFile(temp,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as z:
        for f in sorted(out.rglob('*')):
            if not f.is_file():continue
            entry=zipfile.ZipInfo('Morphisms-of-Varieties/'+f.relative_to(out).as_posix(),(2026,12,26,0,0,0))
            entry.external_attr=0o100644<<16
            z.writestr(entry,f.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=8)
    with zipfile.ZipFile(temp) as z:assert z.testzip() is None
    temp.replace(dst)
    print('Packed',dst.name,round(dst.stat().st_size/1e6,2),'MB')

def install(src,dst):
    # Only replace a previously generated website in a fixed managed location.
    old=src.parent/'previous'
    if dst.exists() and (dst.is_symlink() or not (dst/'assets/search-index.js').is_file()
                         or not (dst/'tag').is_dir()):raise ValueError(('unrecognized site',dst))
    if dst.exists():dst.rename(old)
    try:src.rename(dst)
    except Exception:
        if old.exists():old.rename(dst)
        raise
    if old.exists():shutil.rmtree(old)

def make():
    dst=CACHE/'preview' if options.draft else ROOT/'output/site'
    if options.check:
        verify(dst,options.draft)
        return
    dst.parent.mkdir(parents=True,exist_ok=True)
    cat=Catalog(draft=options.draft,update=options.update_tags)
    with TemporaryDirectory(prefix='web-stage-',dir=dst.parent) as td:
        out=Path(td)/'site'
        out.mkdir()
        offsets=assets(out)
        s=Publisher(cat,out,offsets)
        s.all_tags()
        s.contents()
        s.directory()
        s.bibliography()
        s.term_index()
        s.search_page()
        Guide(s).build()
        extras(s)
        print('Text fragments with unresolved commands',len(s.r.bad),'unlocated PDF entries',len(s.missing_pdf))
        if s.r.bad:
            (CACHE/'unparsed.json').write_text(json.dumps(s.r.bad,indent=2,ensure_ascii=False))
            raise ValueError(('unparsed TeX',s.r.bad[:5]))
        if not options.draft and s.missing_pdf:raise ValueError(('PDF',s.missing_pdf[:10]))
        if not options.draft and len(s.cat.pages)!=len(set(p.tag for p in cat.pages)):raise ValueError('Duplicate tags')
        if not options.fast or not options.draft:verify(out,options.draft)
        install(out,dst)
    print('Built',len(s.paths),'HTML documents at',dst)
    if options.zip and not options.draft:pack(dst)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--draft',action='store_true',help='Unpublished preview in tmp/web/preview')
    cli.add_argument('--fast',action='store_true',help='Skip full verification in preview mode')
    cli.add_argument('--update-tags',action='store_true',help='Assign permanent IDs to new labels')
    cli.add_argument('--zip',action='store_true',help='Write an offline archive of the public edition')
    cli.add_argument('--check',action='store_true',help='Check an existing edition without rebuilding it')
    options=cli.parse_args()
    if options.draft and options.update_tags:cli.error('A preview cannot assign permanent tags')
    make()
