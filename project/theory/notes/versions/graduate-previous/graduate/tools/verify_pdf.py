"""Check the rendered editions using Poppler and pypdf. Never rewrites source PDFs."""
from pathlib import Path
import re
import sys
import subprocess
from collections import Counter
from html import unescape
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]
PDF = ROOT / "output" / "pdf"
BUILT = ROOT / "tmp" / "pdfs"
CONTENTS = (ROOT/"monograph/proposal/Contents.tex").read_text()
CHAPTERS = re.findall(r"^\\entry\{(\d+)\}",CONTENTS,re.M)
PARTS = re.findall(r"^\\division\{([^}]+)\}",CONTENTS,re.M)
SECTIONS = re.findall(r"^\\topic\{(\d+\.\d+)\}",CONTENTS,re.M)


def research_chapters():
    root = ROOT/"theory"
    src = (root/"Pullback-Fibres.tex").read_text().split(r"\mainmatter",1)[1].split(r"\backmatter",1)[0]
    general = re.sub(r"\\ifdefined\\mainonly\\else\b.*?\\fi\b","",src,flags=re.S)
    def expanded(text):
        return re.sub(r"\\input\{([^}]+)\}",lambda m: expanded((root/(m[1]+".tex")).read_text()),text)
    return [len(re.findall(r"^\\chapter[\[{]",expanded(text),re.M)) for text in (general,src)]


def extract(file):
    data = subprocess.check_output(["pdftotext", "-bbox", str(file), "-"]).decode("utf-8")
    for page, (w,h,src) in enumerate(re.findall(
            r'<page width="(.*?)" height="(.*?)">(.*?)</page>',data,re.S),1):
        words = re.findall(
            r'<word xMin="(.*?)" yMin="(.*?)" xMax="(.*?)" yMax="(.*?)">(.*?)</word>',src)
        if not words:
            raise ValueError((file.name,"empty page",page))
        for x,y,u,v,text in words:
            margins = (float(x),float(y),float(w)-float(u),float(h)-float(v))
            if min(margins) < 15:
                raise ValueError((file.name,"edge text",page,text,margins))
            if "??" in text or "\ufffd" in text:
                raise ValueError((file.name,"unresolved text",page,text))
        yield " ".join(unescape(word[4]) for word in words)


def check(folder,name,chapters):
    file = PDF/(name+".pdf")
    original = BUILT / folder / (("Contents" if folder == "proposal" else name)+".pdf")
    if original.exists() and original.read_bytes() != file.read_bytes():
        raise ValueError("Republish before checking "+name)
    pages=list(extract(file))
    errors=[]
    pdf = PdfReader(file)
    destinations = pdf.named_destinations
    def dest(where):
        return pdf.get_destination_page_number(destinations[where])
    assert len(pages)==len(pdf.pages)
    print(f"{name}: {len(pages)} pages")
    actions,urls = Counter(), set()
    internal=set()
    by_page = set()
    for i, page in enumerate(pdf.pages,1):
        for obj in page.get("/Annots",[]):
            item = obj.get_object()
            if item.get("/Subtype")!="/Link":
                continue
            action = item.get("/A")
            if action is None:
                raise ValueError((file.name,i,"missing action"))
            kind=action["/S"]
            actions[kind]+=1
            if kind == "/GoTo":
                key=action["/D"]
                if key not in destinations:
                    raise ValueError((file.name,i,"missing link target", key))
                internal.add(key)
                by_page.add((i-1,str(key)))
            elif kind=="/URI":
                link=str(action["/URI"])
                if not re.match(r"^https?://\S+$",link):
                    raise ValueError((file.name,i,"bad reference address",link))
                urls.add(link)
            else:
                raise ValueError((file.name,i,"unexpected link type",kind))
    for key in internal:
        assert 0<=dest(key)<len(pages)
    nums=set(k for k in destinations if re.fullmatch(r'chapter\.[0-9]+',k))
    assert len(nums)==chapters, (file,nums,chapters)
    first=dest("page.1")
    for page in range(first,len(pages)):
        if dest(f"page.{page+1-first}")!=page:
            raise ValueError((file.name,"wrong page anchor",page))
    print("  internal links",actions["/GoTo"],"distinct web addresses",len(urls))
    toc=BUILT / folder / (name+".toc")
    if toc.exists():
        source=toc.read_text()
        for key,title,num,anchor in re.findall(
            r"\\contentsline \{(part|chapter|section)\}\{(.*?)\}\{([a-z0-9]+)\}\{([^}]+)\}",source):
            page=dest(anchor)
            if dest("page."+num)!=page:
                errors.append(("TOC",name,key,title,num,anchor,page+1))
            if title=="Bibliography":
                assert "Bibliography" in pages[page], (file,page)
        if name=="Morphisms-of-Varieties":
            assert source.count(r"\contentsline {part}")==len(PARTS)
            assert re.findall(r"\\numberline \{(\d+\.\d+)\}",source)==SECTIONS
    aux=toc.with_suffix(".aux")
    if aux.exists():
        seen=set()
        for key,title,num,anchor in re.findall(
            r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([a-z0-9]+)\}\{.*?\}\{([^}]+)\}\{\}\}",aux.read_text()):
            if anchor in seen:
                continue
            seen.add(anchor)
            page=dest(anchor)
            if dest("page."+num)!=page:
                errors.append(("label",name,key,title,num,anchor,page+1))
        print("  labeled destinations",len(seen))
        if name=="Morphisms-of-Varieties":
            labels = {key:anchor for key,anchor in re.findall(
                r"\\newlabel\{((?:problem|answer):[A-C\d.]+)\}\{\{[^}]*\}\{[^}]*\}\{.*?\}\{([^}]+)\}\{\}\}",aux.read_text())}
            exercises = {x.split(":",1)[1] for x in labels if x.startswith("answer:")}
            problems = {x.split(":",1)[1] for x in labels if x.startswith("problem:")}
            src=ROOT/"monograph/graduate"
            assert exercises == set(re.findall(r"\\answer\{([^}]+)\}",(src/"solutions.tex").read_text()))
            assert {x.split(".")[0] for x in exercises} == set(CHAPTERS+list("ABC"))
            assert exercises <= problems
            assert len(problems) == sum(f.read_text().split(r"\begin{problems}",1)[1].split(
                    r"\end{problems}",1)[0].count(r"\item") for folder in ("chapters","appendices")
                    for f in (src/folder).glob("*.tex"))
            for number in exercises:
                a,b = labels["problem:"+number],labels["answer:"+number]
                assert (dest(a),b) in by_page and (dest(b),a) in by_page, number
            print("  reciprocal exercise links",len(exercises))
            assert not any("revised-manuscript.pdf" in page or "FQ-automorphisms-Main.pdf" in page for page in pages)
            assert not any(re.search(r"[\u4e00-\u9fff]", page) for page in pages)
    if name=="Morphisms-Contents":
        assert len(pages)==len(PARTS)+2, "Unexpected page break in book plan"
        for i in CHAPTERS:
            assert f"C{i}.1" in destinations
    if name=="Research-Guide":
        targets = {k for k in destinations if re.fullmatch("guide[0-9]+",k)}
        assert len(targets)==len(pages)-3
        for i in range(1,len(pages)-2):
            key=f"guide{i:02d}"
            assert dest(key)==i+2 and key in internal, key
        assert "guidecontents" in internal and dest("guidecontents")==1
        assert "secondguide" in internal and dest("secondguide")==2
        assert len(urls)>=10
        md = (PDF.parent / "研究导读.md").read_text()
        assert md==(BUILT/"guide"/"研究导读.md").read_text()
        hashes = re.findall(r"（第 (\d+) 页）\]\(pdf/Pullback-Fibres\.pdf#page=(\d+)\)", md)
        assert len(hashes) == len(md.split("#page="))-1 >=len(targets)
        book = PdfReader(PDF/"Pullback-Fibres.pdf")
        anchors = book.named_destinations
        for num,physical in hashes:
            assert book.get_destination_page_number(anchors["page."+num])+1==int(physical)
        print("  guide sheets",len(targets),"Markdown proof links",len(hashes))
    if name in ("General-Theory","Pullback-Fibres"):
        forbidden = ("revised-manuscript.pdf","FQ-automorphisms-Main.pdf")
        assert not any(s in text for text in pages for s in forbidden)
    if errors:
        for error in errors[:15]:
            print("Page mismatch",error)
    return errors


def main():
    errors = check("graduate","Morphisms-of-Varieties",len(CHAPTERS))
    general,full=research_chapters()
    errors.extend(check("theory","General-Theory",general))
    errors.extend(check("theory","Pullback-Fibres",full))
    errors.extend(check("proposal","Morphisms-Contents",0))
    if "--guide" in sys.argv:
        errors.extend(check("guide","Research-Guide",0))
    if errors:
        raise ValueError(str(len(errors))+" destination errors")
    print("Verified page geometry, destinations, contents links and output copies.")


if __name__=="__main__":
    main()
