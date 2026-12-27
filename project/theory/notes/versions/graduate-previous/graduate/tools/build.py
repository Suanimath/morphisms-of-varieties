"""Build the technical supplement and the graduate text. Python 3.9+ and Tectonic."""
from prepare import HERE, ROOT, OUT, NAME, prepare, update_index
from bibliography import research_bibliographies
from pathlib import Path
from shutil import copyfile
import re
import subprocess
import sys

def typeset(base, title, folder):
    out = OUT / folder
    out.mkdir(exist_ok=True,parents=True)
    opts = ["--keep-logs","--keep-intermediates","--outdir",str(out)]
    if "--cached" in sys.argv: opts.insert(0,"-C")
    result = subprocess.run(["tectonic", *opts, title+".tex"],cwd=base,text=True,
                            stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (out/(title+"-build.txt")).write_text(result.stdout)
    if result.returncode:
        print(result.stdout[-2400:])
        sys.exit(result.returncode)
    log=(out/(title+".log")).read_text()
    errors=re.findall(r"^.*(?:undefined|Warning|Overfull|multiply defined|Missing character).*$",log,re.MULTILINE)
    if errors: print("\n".join(errors[:14]))
    print(out/(title+".pdf"))
    return errors


if __name__=="__main__":
    strict = "--strict" in sys.argv
    if "--text-only" not in sys.argv:
        research_bibliographies(ROOT)
        for name in ("Pullback-Fibres","General-Theory"):
            issues = typeset(ROOT/"theory",name,"theory")
            if strict and issues: sys.exit(1)
        issues = typeset(ROOT/"monograph"/"proposal","Contents","proposal")
        if strict and issues: sys.exit(1)
    prepare(strict)
    for _ in range(3):
        issues = typeset(HERE,NAME,"graduate")
        if not update_index(): break
    if strict and issues: sys.exit(1)
    if "--publish" in sys.argv:
        if not strict or "--text-only" in sys.argv:
            raise ValueError("Use --publish with --strict on the complete set of books.")
        destination = ROOT/"output"/"pdf"
        destination.mkdir(exist_ok=True,parents=True)
        for folder,title in (("graduate",NAME),("theory","General-Theory"),
                             ("theory","Pullback-Fibres")):
            copyfile(OUT/folder/(title+".pdf"),destination/(title+".pdf"))
        copyfile(OUT/"proposal"/"Contents.pdf",destination/"Morphisms-Contents.pdf")
        print("Verified copies in",destination)
