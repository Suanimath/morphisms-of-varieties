"""Check complete physical site, including fragments and offline entry points."""
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit,urljoin,unquote
from functools import lru_cache
from html import unescape
import json,re
from sitegen import BASE, REPO
from tex import CACHE

LINK=re.compile(r'\s(?:href|src|action)="([^"]+)"')
ANCHOR=re.compile(r'\sid="([^"]+)"')
UNFINISHED=re.compile(r'\\(?:begin|end|ref|cite|supp|ix|label|roadmap|lead)\s*[{[]|\?\?|katex-error|\x01|\x02|\x03|\x04')
NOLEAK=re.compile(r'(?i)revised-manuscript\.pdf|FQ-automorphisms-Main\.pdf|textClipping|/(?:home|Users)/|gh[pousr]_\w{30}|github_pat_')
# Limit the two authorized manuscript names to exact external links on the downloads page.
ORIGINAL_LINK=re.compile(r'<a href="'+re.escape(REPO+'/blob/main/project/')+
                         r'(?:revised-manuscript|FQ-automorphisms-Main)\.pdf">')
# A university citation may link to a public directory of individual homepages.
PUBLIC_DIRECTORY=re.compile(r'(<a\b[^>]*?\shref="https?://[a-z0-9.-]+(?::[0-9]+)?)/(?:home|users)/',re.I)

@lru_cache(maxsize=80000)
def resolve(local,link):
    dest=urljoin(BASE+local,link)
    if not dest.startswith(BASE):return None,None
    parsed=urlsplit(dest[len(BASE):])
    path=unquote(parsed.path)
    if not path or path.endswith('/'):path+='index.html'
    anchor=unquote(parsed.fragment) if path.endswith('.html') else ''
    return path,anchor

def verify(out,draft=False):
    listing={f.relative_to(out).as_posix() for f in out.rglob('*') if f.is_file()}
    index=(out/'assets/search-index.js').read_text()
    records,links=index.strip().split(';\nwindow.MV_LINKS=')
    entries=json.loads(records.removeprefix('window.MV_INDEX='))
    graph=json.loads(links[:-1])
    tags={row[0] for row in entries}
    assert len(tags)==len(entries) and tags==set(graph)
    tagpages={f'tag/{key}/index.html' for key in tags}
    assert tagpages=={path for path in listing if path.startswith('tag/')}
    assert all(t in graph[u][1] for t,(edges,_) in graph.items() for u in edges)
    assert all(t in graph[u][0] for t,(_,edges) in graph.items() for u in edges)
    ids={}
    urls=set()
    errors=[]
    page_stats=Counter()
    summary=[]
    for path in sorted(listing):
        if not path.endswith('.html'):continue
        data=(out/path).read_text()
        page_stats['pages']+=1
        page_stats['equations']+=data.count('<math xmlns=')
        page_stats['math_sources']+=data.count('<annotation encoding="application/x-tex">')
        if path.startswith('tag/'):
            tag=path.split('/')[1]
            if 'data-tag="'+tag+'"' not in data:errors.append((path,'wrong tag'))
            if BASE+'tag/'+tag+'/' not in data:errors.append((path,'no permanent URL'))
        reviewed=ORIGINAL_LINK.sub('<a>',data) if path=='downloads.html' else data
        reviewed=PUBLIC_DIRECTORY.sub(r'\1/',reviewed)
        if not draft and ('in preparation</span>' in data or 'Reference under review.' in data or NOLEAK.search(reviewed)):
            errors.append((path,'publication review'))
        if data.count('<h1>')!=1 or data.count('<main ')!=1 or data.count('</main>')!=1:
            errors.append((path,'landmark or heading'))
        if data.count('<details')!=data.count('</details>'):errors.append((path,'details'))
        # Remove math spans before checking for unparsed prose.
        if UNFINISHED.search(data):
            line=re.sub(r'<annotation[^>]*>.*?</annotation>','',data,flags=re.S)
            m=UNFINISHED.search(line)
            if m:errors.append((path,'unconverted',line[max(0,m.start()-35):m.end()+40]))
        counts=Counter(ANCHOR.findall(data))
        duplicate=[key for key,n in counts.items() if n>1]
        if duplicate:errors.append((path,'duplicate HTML ids',duplicate))
        ids[path]=set(counts)
        for raw in LINK.findall(data):
            href=unescape(raw)
            if href.startswith(('mailto:','data:')):continue
            target,anchor=resolve(path,href)
            page_stats['links']+=1
            if target is None:continue
            page_stats['internal']+=1
            if anchor:page_stats['fragments']+=1
            if target not in listing:errors.append((path,'broken link',href))
            elif anchor:urls.add((target,anchor,path))
    for dest,anchor,path in sorted(urls):
        if anchor not in ids[dest]:errors.append((path,'missing anchor',dest,anchor))
    if page_stats['equations']!=page_stats['math_sources'] or not page_stats['equations']:
        errors.append(('math','missing MathML or TeX annotations',page_stats['equations'],page_stats['math_sources']))
    if not draft and NOLEAK.search(index):errors.append(('index','publication review'))
    page_stats['tags']=len(tags)
    page_stats['references']=sum(len(v[0]) for v in graph.values())
    page_stats['errors']=len(errors)
    report=dict(stats=page_stats,errors=errors)
    (CACHE/('preview-report.json' if draft else 'report.json')).write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print('Web verification:',dict(page_stats))
    if errors:raise ValueError(('Web checks',errors[:6]))
    return page_stats
