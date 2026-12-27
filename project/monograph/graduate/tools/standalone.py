"""Build the stand-alone English edition and refresh its subject index."""
from collections import defaultdict
from pathlib import Path
import re
import subprocess
from shutil import copyfile, copytree
from tempfile import TemporaryDirectory
import sys
import unicodedata

NAME = "Morphisms-of-Varieties"
HERE = Path(__file__).resolve().parents[1]


def index_source(aux):
    entries = defaultdict(set)
    for term, pg in re.findall(r"\\subjectentry\s*\{([^}]+)\}\{([0-9]+)\}", aux):
        entries[term.strip()].add(int(pg))

    def normalized(word):
        return "".join(c for c in unicodedata.normalize("NFKD", word.casefold())
                       if not unicodedata.combining(c))

    out = []
    previous = ""
    for entry in sorted(entries, key=normalized):
        letter = normalized(entry)[0].upper()
        if letter != previous:
            previous = letter
            out.append(r"\indexletter{"+letter+"}")
        pages = ", ".join(r"\idxpage{"+str(i)+"}" for i in sorted(entries[entry]))
        out.append(r"\indexrow{"+entry+"}{"+pages+"}")
    print(len(entries), "subject headings")
    return "\n".join(out)+"\n"


def main():
    index = HERE/"generated"/"subject.tex"
    if not index.exists():
        index.write_text("", encoding="utf-8")
    flags = ["-C"] if "--cached" in sys.argv else []
    # Keep earlier .aux and .toc files out of the input search path, even
    # when this copy has also been compiled manually alongside the sources.
    with TemporaryDirectory(prefix="graduate-text-") as scratch:
        src, out = Path(scratch)/"text", Path(scratch)/"build"
        src.mkdir()
        out.mkdir()
        for file in HERE.glob("*.tex"):
            copyfile(file, src/file.name)
        for folder in ("generated", "appendices", "chapters"):
            copytree(HERE/folder,src/folder)
        for attempt in range(4):
            subprocess.run(["tectonic", *flags, "--keep-logs", "--keep-intermediates",
                            "--outdir", str(out), NAME+".tex"], cwd=src, check=True)
            aux = (out/(NAME+".aux")).read_text(encoding="utf-8")
            updated = index_source(aux)
            if index.read_text(encoding="utf-8") == updated:
                log = (out/(NAME+".log")).read_text(encoding="utf-8")
                alerts = [line for line in log.splitlines() if re.search(
                    r"undefined|Warning|Overfull|multiply defined|Missing character", line)]
                if alerts:
                    raise SystemExit("\n".join(alerts[:15]))
                copyfile(out/(NAME+".pdf"), HERE/(NAME+".pdf"))
                print(HERE/(NAME+".pdf"))
                return
            index.write_text(updated, encoding="utf-8")
            copyfile(index, src/"generated"/"subject.tex")
    raise SystemExit("The subject index did not stabilize.")


if __name__ == "__main__":
    main()
