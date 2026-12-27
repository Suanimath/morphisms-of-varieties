"""Run the independent arithmetic checks without writing files or using a network."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
from time import perf_counter


def main():
    if sys.version_info<(3,10) or not __debug__:
        raise SystemExit("Use Python >=3.10 without -O so all assertions are active.")
    folder=Path(__file__).resolve().parent
    pdf=Path(os.environ.get("K7_PDF",folder.parents[1]/"revised-manuscript.pdf")).resolve()
    if not pdf.is_file():
        raise SystemExit("Set K7_PDF to the absolute path of revised-manuscript.pdf.")
    if not shutil.which("pdftotext"):
        raise SystemExit("pdftotext is required to compare (J33) with pp. 49–50.")
    env=dict(os.environ,K7_PDF=str(pdf))
    start=perf_counter()
    import sympy,flint
    print("Python",sys.version.split()[0],"SymPy",sympy.__version__,
          "python-flint",flint.__version__,flush=True)
    for filename in ("verify.py","construction.py","global_checks.py",
                     "fibres.py","pencils.py","jets.py","maclane.py"):
        t=perf_counter()
        subprocess.run([sys.executable,"-B",str(folder/filename)],env=env,check=True)
        print(f"{filename}: {perf_counter()-t:.1f} s",flush=True)
    print(f"All arithmetic assertions passed in {perf_counter()-start:.1f} s.")


if __name__=="__main__":
    main()

