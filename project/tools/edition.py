"""Typeset, check and package the textbook and research editions."""
import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output"
BOOK = ROOT / "monograph" / "graduate" / "tools"
FULL = "Morphisms-of-Varieties-Sources"
GENERAL = "General-Theory-Sources"
TEXTBOOK = "Morphisms-of-Varieties-Textbook"
PDF_NAMES = ["Morphisms-of-Varieties","Pullback-Fibres","General-Theory",
             "Morphisms-Contents","Research-Guide"]


def run(cmd, directory=ROOT):
    print("Running",*map(str,cmd),flush=True)
    subprocess.run(cmd,cwd=directory,check=True)


def build(cached):
    flags = ["--strict","--publish"]
    if cached:
        flags.append("--cached")
    run([sys.executable,"-B",BOOK/"build.py",*flags])
    run([sys.executable,"-B",ROOT/"monograph"/"guide"/"build.py",*flags])


def verify():
    run([sys.executable,"-B",BOOK/"verify_pdf.py","--guide"])


def archive(name,contents):
    path = OUT / (name+".zip")
    path.parent.mkdir(exist_ok=True)
    stamps = []
    with ZipFile(path,"w") as result:
        for member,body in sorted(contents.items()):
            if Path(member).is_absolute() or ".." in Path(member).parts:
                raise ValueError(member)
            if Path(member).suffix.lower() not in {".tex",".py",".md",".txt",".g"}:
                raise ValueError(member)
            if re.search(rb"(?:/home|/Users)/[\w.-]+/",body):
                raise ValueError("A host-specific path appears in "+member)
            info = ZipInfo(name+"/"+member)
            info.external_attr=0o100644<<16
            result.writestr(info,body,compress_type=ZIP_DEFLATED,compresslevel=9)
            stamps.append(hashlib.sha256(body).hexdigest()+"  "+member)
        info=ZipInfo(name+"/SHA256SUMS")
        info.external_attr=0o100644<<16
        result.writestr(info,"\n".join(stamps)+"\n",compress_type=ZIP_DEFLATED)
    with ZipFile(path) as check:
        assert check.testzip() is None
    print("Created",path,"with",len(stamps),"source files.")
    return path


def full_edition():
    files = {}
    for pattern in (
            "README.md","tools/*.txt","tools/*.py","tools/*.md",
            "monograph/proposal/Contents.tex","monograph/references.tex",
            "monograph/graduate/**/*.tex","monograph/graduate/tools/*.py",
            "monograph/graduate/authoring.md","monograph/guide/**/*.tex",
            "monograph/guide/*.md","monograph/guide/*.py",
            "theory/*.tex","theory/core/*.tex","theory/general/*.tex",
            "theory/surfaces/*.tex","theory/generated/*.tex",
            "theory/surfaces/*.py","theory/surfaces/requirements.txt",
            "theory/checks/*.py","theory/checks/*.md","theory/checks/mixed/*.py",
            "theory/checks/mixed/*.g","theory/surfaces/audit.md"):
        for file in ROOT.glob(pattern):
            if file.name=="schoen.tex":  # Independent draft outside the book.
                continue
            files[file.relative_to(ROOT).as_posix()] = file.read_bytes()
    assert "README.md" in files
    return archive(FULL,files)


def general_edition():
    # Export only the transitive TeX imports of the parts in the general edition.
    # Resolve the optional edition switches before traversing those imports.
    files={}
    driver=ROOT/"theory"
    def collect(name):
        if name in files:
            return
        s = (driver/name).read_text()
        s = re.sub(r"\\ifdefined\\mainonly\b(.*?)\\else\b(.*?)\\fi\b",
                   lambda m:r"\ifdefined\mainonly"+m[1]+r"\else\fi",s,flags=re.S)
        assert r"\part{Surface applications in characteristic zero}" not in s
        for token in ("srf:K7","srf:FQ","revised-manuscript.pdf","FQ-automorphisms-Main.pdf"):
            if token in s:
                raise ValueError((name,token))
        files[name]=s.encode()
        for item in re.findall(r"\\input\{([^{}]+)\}",s):
            collect(item+".tex")
    collect("General-Theory.tex")
    assert "generated/biblio-full.tex" not in files
    assert not any(p in files for p in ("surfaces/special.tex","core/campedelli.tex",
               "surfaces/methods.tex","core/maclane.tex","general/local-periods.tex"))
    files["README.md"]=(ROOT/"tools"/"general-readme.md").read_bytes()
    return archive(GENERAL,files)


def textbook_edition():
    root = BOOK.parent
    files = {}
    for pattern in ("Morphisms-of-Varieties.tex","front.tex","cover.tex","notation.tex",
                    "solutions.tex","chapters/*.tex","appendices/*.tex","generated/*.tex"):
        for file in root.glob(pattern):
            contents = file.read_bytes()
            if b"revised-manuscript.pdf" in contents or b"FQ-automorphisms-Main.pdf" in contents:
                raise ValueError("Remove private filenames from the graduate edition.")
            files[file.relative_to(root).as_posix()] = contents
    files["tools/build.py"] = (BOOK/"standalone.py").read_bytes()
    files["README.md"] = (ROOT/"tools"/"textbook-readme.md").read_bytes()
    return archive(TEXTBOOK,files)


def package():
    textbook_edition()
    general_edition()
    full_edition()
    checks = []
    for path in [OUT/"pdf"/(n+".pdf") for n in PDF_NAMES] + [
         OUT/"研究导读.md", OUT/(TEXTBOOK+".zip"),OUT/(FULL+".zip"),OUT/(GENERAL+".zip")]:
        checks.append(hashlib.sha256(path.read_bytes()).hexdigest()+"  "+
                      path.relative_to(OUT).as_posix())
    (OUT/"SHA256SUMS").write_text("\n".join(checks)+"\n")


def compare(pdf,reference):
    def rendered(path):
        return subprocess.check_output(["pdftotext","-layout",path,"-"])
    assert rendered(pdf)==rendered(reference), (pdf.name,"layout text differs")
    print("Matched page text of",pdf.name)


def rebuild(cached):
    # Start without any auxiliary files, original case PDFs or local research notes.
    with TemporaryDirectory(prefix="morphisms-rebuild-") as dirname:
        for name in [TEXTBOOK,FULL,GENERAL]:
            with ZipFile(OUT/(name+".zip")) as f:
                f.extractall(dirname)
            base=Path(dirname)/name
            for line in (base/"SHA256SUMS").read_text().splitlines():
                sha,member=line.split("  ",1)
                assert hashlib.sha256((base/member).read_bytes()).hexdigest()==sha
        work=Path(dirname)/FULL
        for sub in ["monograph/graduate/generated","monograph/guide/generated","theory/generated"]:
            if (work/sub).is_dir():
                shutil.rmtree(work/sub)
        flags = ["--cached"] if cached else []
        textbook = Path(dirname)/TEXTBOOK
        (textbook/"generated"/"subject.tex").unlink()
        run([sys.executable,"-B","tools/build.py",*flags],textbook)
        compare(textbook/(PDF_NAMES[0]+".pdf"),OUT/"pdf"/(PDF_NAMES[0]+".pdf"))
        run([sys.executable,"-B","tools/edition.py","--build","--verify",*flags],work)
        for name in PDF_NAMES:
            compare(work/"output"/"pdf"/(name+".pdf"),OUT/"pdf"/(name+".pdf"))
        assert (work/"output"/"研究导读.md").read_bytes()==(OUT/"研究导读.md").read_bytes()
        run([sys.executable,"-B","theory/checks/run_checks.py","--general"],work)
        base=Path(dirname)/GENERAL
        run(["tectonic",*(["-C"] if cached else []),"General-Theory.tex"],base)
        compare(base/"General-Theory.pdf", OUT/"pdf"/"General-Theory.pdf")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build",action="store_true",help="build and publish all editions locally")
    parser.add_argument("--verify",action="store_true",help="verify all PDF destinations and labels")
    parser.add_argument("--pack",action="store_true",help="make three source archives after verification")
    parser.add_argument("--rebuild-test",action="store_true",help="test archives in a temporary directory")
    parser.add_argument("--cached",action="store_true",help="allow only the local TeX bundle")
    args=parser.parse_args()
    if sys.version_info<(3,10) or not __debug__:
        raise SystemExit("Use Python 3.10 or later without -O.")
    if not any([args.build,args.verify,args.pack,args.rebuild_test]):
        parser.print_help()
        return
    if args.build:
        build(args.cached)
    if args.verify or args.pack:
        verify()
    if args.pack:
        package()
    if args.rebuild_test:
        rebuild(args.cached)


if __name__=="__main__":
    main()
