"""Build the Chinese reading guide and its Markdown edition using the technical labels."""
from pathlib import Path
from xml.sax.saxutils import unescape
import re
from shutil import copyfile
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TMP = ROOT / "tmp/pdfs/guide"
SUP = ROOT / "tmp/pdfs/theory/Pullback-Fibres"
BOOK = ROOT / "tmp/pdfs/graduate/Morphisms-of-Varieties"
OUTPUT = ROOT / "output"
GEN = HERE / "generated"
TITLE = "Research-Guide"
KINDS = dict(theorem="定理",lemma="引理",proposition="命题",corollary="推论",
             question="问题",definition="定义",example="例",remark="注",chapter="第",section="§")


def label_index():
    sources = list((ROOT/"theory").glob("*/*.tex")) + list((ROOT/"theory").glob("*.tex"))
    kinds = {}
    for path in sources:
        text = path.read_text()
        for kind,label in re.findall(
             r"\\begin\{(theorem|lemma|proposition|corollary|question|example|definition|remark)\}"
             r"(?:\[[^\]]*\])?\s*\\label\{(.*?)\}", text):
            kinds[label] = kind
    out = {}
    for key,num,page,kind in re.findall(
        r"\\newlabel\{([^}]+)\}\{\{([0-9.]+)\}\{(\d+)\}\{.*?\}\{([a-z]+)\.", SUP.with_suffix(".aux").read_text()):
        if kind not in ("section","chapter","theorem"):
            continue
        kind = kinds.get(key,kind)
        if kind=="chapter":
            short = f"第 {num} 章"
        else:
            short = f"{KINDS[kind]} {num}"
        out[key] = (short,page)
    return out


def front_matter_pages():
    # The printed arabic numbering continues through the bibliography.
    last = int(re.search(r"\\@abspage@last\{(\d+)\}",
                         SUP.with_suffix(".aux").read_text()).group(1))
    page = subprocess.check_output(["pdftotext","-f",str(last),"-l",str(last),
                                    "-layout",str(SUP.with_suffix(".pdf")),"-"],text=True)
    header = page.strip().splitlines()[0]
    nums = re.findall(r"\b\d+\b", header)
    assert len(nums) == 1, header
    return last-int(nums[0])


def prepare():
    TMP.mkdir(exist_ok=True,parents=True)
    GEN.mkdir(exist_ok=True,parents=True)
    index = label_index()
    offset = front_matter_pages()
    src = (HERE/"chapters.md").read_text().strip().split("\n\n")
    block = ""
    tex, toc = [], []
    intro = ("# 态射的上同调重构\n\n**研究导读与命题索引**　供数学审阅的工作稿\n\n"
             "[英文教材](pdf/Morphisms-of-Varieties.pdf) · "
             "[一般理论](pdf/General-Theory.pdf) · "
             "[含曲面应用的研究稿](pdf/Pullback-Fibres.pdf) · "
             "[中文导读 PDF](pdf/Research-Guide.pdf)\n\n"
             "文中页码均指英文研究稿正文的印刷页码。教材与研究稿分别编号。\n")
    md = [intro]
    number = 0
    readings = 0
    referenced = set()
    for paragraph in src:
        para = paragraph.strip()
        if not para:
            continue
        if para.startswith("# "):
            block = para[2:]
            if block.startswith("正特征"):
                toc.append(r"\secondcontents")
                tex.append(r"\clearpage\renewcommand{\mycontents}{secondguide}")
            toc.append(r"\groupentry{"+block+"}")
            md.append("## "+block)
            continue
        if para.startswith("## "):
            assert readings == number
            number += 1
            title = para[3:]
            tag = str(number).zfill(2)
            toc.append(r"\tocentry{"+tag+"}{"+title+"}")
            tex.append(r"\guidepage{"+tag+"}{"+block+"}{"+title+"}")
            md.append("### "+tag+"　"+title)
            continue
        if para.startswith("### "):
            tex.append(r"\minor{"+para[4:]+"}")
            md.append("**"+para[4:]+"**")
            continue
        if para.startswith("@ "):
            refs = []
            links = []
            for label in para[2:].split():
                name,page = index[label]
                referenced.add(label)
                refs.append(r"\Rref{"+name+"}{"+page+"}")
                links.append(f"[{name}（第 {page} 页）](pdf/Pullback-Fibres.pdf#page={int(page)+offset})")
            tex.append(r"\readhere{"+"，".join(refs)+"。}")
            md.append("**证明与延伸阅读**　"+"，".join(links)+"。")
            readings += 1
            continue
        assert para.count("$")%2 == 0 and para.count("**")%2 == 0, para
        # Keep display math compatible with Markdown readers.
        md.append(para.replace(r"\[","$$").replace(r"\]","$$"))
        code = re.sub(r"\*\*(.+?)\*\*",r"\\textbf{\1}",para)
        code = re.sub(r"\[([^]]+)\]\((https?://[^ )]+)\)",r"\\href{\2}{\1}",code)
        tex.append(code)
    assert readings == number
    (GEN/"contents.tex").write_text("\n".join(toc)+"\n")
    (GEN/"body.tex").write_text("\n\n".join(tex)+"\n")
    (TMP/"研究导读.md").write_text("\n\n".join(md)+"\n")
    print(number, "reading sheets,",len(referenced),"unique technical references.")
    return number


def build():
    count = prepare()
    opts = ["--keep-logs","--keep-intermediates","--outdir",str(TMP)]
    if "--cached" in sys.argv:
        opts.insert(0,"-C")
    run = subprocess.run(["tectonic",*opts,TITLE+".tex"],cwd=HERE,text=True,
                         stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (TMP/(TITLE+"-build.txt")).write_text(run.stdout)
    if run.returncode:
        raise RuntimeError(run.stdout[-2300:])
    log = (TMP/(TITLE+".log")).read_text()
    warnings = re.findall(r"^.*(?:undefined|Warning:|Overfull|multiply defined|Missing character|not available).*$",log,re.M)
    pdf = TMP/(TITLE+".pdf")
    aux = (TMP/(TITLE+".aux")).read_text()
    anchors = {int(tag):int(n) for tag,n in re.findall(r"\\newlabel\{title:(\d+)\}\{\{.*?\}\{(\d+)\}",aux)}
    assert len(anchors)==count,(anchors,count)
    expected = dict(enumerate(range(4,count+4),1))
    info = subprocess.check_output(["pdfinfo",str(pdf)],text=True)
    pages = int(re.search(r"Pages:\s+(\d+)",info).group(1))
    if pages!=count+3 or anchors!=expected:
        sequence = [3,*anchors.values(),pages+1]
        print("Overflow after sheet(s)",[i for i,(a,b) in enumerate(zip(sequence,sequence[1:])) if b!=a+1])
        warnings.append("Page count or page starts differ from expected values")
    print(pages,"pages")
    if warnings:
        print("\n".join(warnings[:22]))
        if "--strict" in sys.argv or "--publish" in sys.argv:
            raise ValueError("Review the guide layout and logs.")
    if "--publish" in sys.argv:
        if "--strict" not in sys.argv:
            raise ValueError("Require a strict build.")
        (OUTPUT/"pdf").mkdir(exist_ok=True,parents=True)
        copyfile(pdf,OUTPUT/"pdf"/pdf.name)
        copyfile(TMP/"研究导读.md",OUTPUT/"研究导读.md")
        print("Published PDF and Markdown in",OUTPUT)


if __name__=="__main__":
    build()
