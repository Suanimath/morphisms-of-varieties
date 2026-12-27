"""Prepare the book from the agreed contents and the supplement labels."""
import re
from pathlib import Path
from standalone import index_source
from bibliography import bib, bibliography_sources, selected

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[1]
OUT = ROOT / "tmp" / "pdfs"
GEN = HERE / "generated"
GEN.mkdir(exist_ok=True)
(OUT / "graduate").mkdir(exist_ok=True, parents=True)
NAME = "Morphisms-of-Varieties"


def write(name, value):
    dest = GEN / (name + ".tex")
    if not dest.exists() or dest.read_text() != value:
        dest.write_text(value)
        return True
    return False


def read_toc():
    parts, chapters, topics = {}, {}, {}
    active = None
    for line in (HERE.parent / "proposal/Contents.tex").read_text().splitlines():
        args = re.findall(r"\{([^}]*)\}", line)
        if line.startswith(r"\division{"):
            active = args[0]
            parts[active] = [*args[1:3], []]
        elif line.startswith(r"\entry{"):
            n = int(args[0])
            assert n not in chapters, ("duplicate chapter", n)
            chapters[n] = args[1]
            parts[active][2].append(n)
        elif line.startswith(r"\topic{"):
            i,j = (int(u) for u in args[0].split("."))
            assert (i,j) not in topics, ("duplicate section", i, j)
            assert i == n, ("misplaced section", i, j, n)
            topics[i,j] = args[1]
    assert len(parts) == 11 and list(chapters) == list(range(1, 37))
    assert all(n in chapters for n, _ in topics)
    for n in chapters:
        sections = [j for i, j in topics if i == n]
        assert sections and sections == list(range(1, len(sections) + 1)), (n, sections)
    return parts, chapters, topics


def declare(key,value):
    return r'\expandafter\def\csname '+key+r'\endcsname{'+value+'}\n'


def prepare(strict=False):
    parts, chapters, topics = read_toc()
    intros = (HERE / "intros.tex").read_text().strip().split("% PART ")[1:]
    intros = {block.splitlines()[0]: "\n".join(block.splitlines()[1:]).strip() for block in intros}
    inputs = [HERE/"front.tex", HERE/"notation.tex", HERE/"intros.tex"]
    labels, body, appendices, unfinished = [], [], [], []
    for n,t in topics:
        labels.append(declare(f"topic-{n}-{t}", topics[n,t]))
    for part,(title,question,nums) in parts.items():
        have = [n for n in nums if (HERE/f"chapters/ch{n:02}.tex").is_file()]
        if not have:
            unfinished += nums
            continue
        if part not in intros and strict:
            raise ValueError("Missing part opening "+part)
        write("intro-"+part,intros.get(part,"")+"\n")
        write("list-"+part,"\n".join(r"\partline{"+str(i)+"}{"+chapters[i]+"}" for i in have)+"\n")
        body.append(r"\gradpart{"+title+"}{"+question+"}{"+part+"}")
        for i in nums:
            if i not in have:
                unfinished.append(i)
                continue
            if not strict:
                body.append(r"\setcounter{chapter}{"+str(i-1)+"}")
            body.append(r"\chapter{"+chapters[i]+r"}\label{ch:"+str(i)+"}")
            body.append(r"\input{chapters/ch"+f"{i:02}"+"}")
            file = HERE/f"chapters/ch{i:02}.tex"
            inputs.append(file)
            if strict:
                src = file.read_text()
                declared = [int(j) for j in re.findall(r"\\topic\{([0-9]+)\}",src)]
                expected = [j for n,j in topics if n==i]
                assert declared == expected, (file,declared,expected)
                for pattern in (r"\lead{",r"\begin{problems}",r"\end{problems}",r"\hint{",r"\reading{"):
                    assert pattern in src, (pattern, file)
    for letter, title in zip("ABC", (
         "Intersection Forms, Lattices, and Discriminant Groups",
         "Sheaf Cohomology, Base Change, and Duality",
         "Complexes, Signs, and Categorical Conventions")):
        file = HERE/f"appendices/{letter}.tex"
        if file.exists():
            appendices.extend([r"\chapter{"+title+r"}\label{ap:"+letter+"}",r"\input{appendices/"+letter+"}"])
            inputs.append(file)
        else:
            unfinished.append(letter)
    if unfinished:
        if strict:
            raise ValueError(unfinished)
        print("In progress",unfinished)
    write("body","\n".join(body)+"\n")
    write("appendices","\n".join(appendices)+"\n")

    theory = ROOT/"theory"
    label_kind = {}
    for file in theory.glob("*/*.tex"):
        txt=file.read_text()
        for kind,tag in re.findall(r"\\begin\{(theorem|proposition|corollary|lemma|remark|example|question|definition)\}(?:\[[^\]]*\])?\s*\\label\{([^}]+)\}",txt):
            label_kind[tag]=kind.title()
    reference = OUT / "theory" / "Pullback-Fibres.aux"
    data = {}
    for key, number, pg, caption, kind in re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}\{(.*?)\}\{([a-z]+)\.",reference.read_text()):
        if kind in ("section","chapter","subsection","equation"):
            entry = kind.title()+"~"+number
        elif key in label_kind:
            entry = label_kind[key]+"~"+number
        else:
            entry = r"p.~"+pg
        if not entry.startswith(r"p.~"):
            entry += r" (p.~"+pg+")"
        data[key]=entry
    solutions = (HERE/"solutions.tex").read_text()
    if strict:
        keys = re.findall(r"\\answer\{([A-C\d.]+)\}", solutions)
        expected = []
        count = 0
        for i in [*chapters, *"ABC"]:
            source = HERE/(f"chapters/ch{i:02}.tex" if isinstance(i,int) else f"appendices/{i}.tex")
            tasks = source.read_text().split(r"\begin{problems}")[1].split(r"\end{problems}")[0]
            count += tasks.count(r"\item")
            worked = [(j,s) for j,s in enumerate(tasks.split(r"\item")[1:],1)
                      if s.startswith(r"\worked{")]
            assert worked, (i, "missing selected solution")
            for j, src in enumerate(tasks.split(r"\item")[1:],1):
                number = f"{i}.{j}"
                if src.startswith(r"\worked{"+number+"}"):
                    expected.append(number)
                else:
                    assert src.startswith(r"\label{problem:"+number+"}"), (src,number)
            src=source.read_text()
            hints = list(map(int, re.findall(r"\\hint\{(\d+)\}", src)))
            numbers = set(range(1, tasks.count(r"\item") + 1))
            assert hints == sorted(set(hints)), (i, "duplicate or misplaced hint", hints)
            assert set(hints) | {j for j, _ in worked} == numbers, (i, "incomplete hints")
            headings=re.findall(r"^\\(?:topic|section)\{[^}]+\}(?:\s*\\label\{[^}]+\})?\s*(\\roadmap\{)?",src,re.M)
            assert headings and all(headings) and len(headings)==src.count(r"\roadmap{"), ("missing section introduction",i)
        assert keys == expected, (keys,expected)
        print(count, "exercises,",len(keys),"worked solutions.")
    text="\n".join(f.read_text() for f in inputs)+"\n"+solutions
    needed = set(re.findall(r"\\supp\{([^}]+)\}",text))
    missing = needed-set(data)
    if missing:
        print("Missing technical references",missing)
        if strict: raise ValueError(missing)
    for key in sorted(needed):
        labels.append(declare("sup-"+key,data.get(key,"??")))
    write("labels","".join(labels))
    bibfiles = [*bibliography_sources(theory), HERE.parent/"references.tex",
                *sorted(HERE.glob("*-bib.tex"))]
    bibliography, want = selected(text,bib(bibfiles))
    # The textbook cites the manuscripts by title, independently of local filenames.
    bibliography = re.sub(r", \\texttt\{(?:revised-manuscript|FQ-automorphisms-Main)\.pdf\}", "", bibliography)
    bibliography = bibliography.replace("Supplied revised manuscript,", "Revised manuscript,")
    bibliography = bibliography.replace("Supplied manuscript, 27 pages", "Manuscript, 27 pages")
    write("biblio",bibliography)
    if not (GEN / "subject.tex").exists():
        write("subject","")
    print(len(inputs)-3,"chapters including appendices,",len(needed),"supplement references,",len(want),"works cited.")


def update_index():
    aux = (OUT/"graduate"/(NAME+".aux")).read_text()
    return write("subject",index_source(aux))


if __name__=="__main__":
    import sys
    prepare("--strict" in sys.argv)
