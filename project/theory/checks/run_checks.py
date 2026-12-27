"""Run exact examples and finite consistency tests, without LaTeX or networking."""
from pathlib import Path
import subprocess
import sys


def main():
    if sys.version_info < (3,10) or not __debug__:
        raise SystemExit("Use Python 3.10 or later, without -O.")
    folder = Path(__file__).resolve().parent
    cases = ["arithmetic.py", "frobenius_profiles.py", "composition_profiles.py",
             "todd_schur.py", "joint_and_wild.py", "descent_and_growth.py",
             "jet_fibres.py", "graph_coefficients.py", "check_marked.py",
             "check_positive.py"]
    if "--general" not in sys.argv:
        cases.extend(["wild_groups.py", "paired_lines.py", "rational_cluster.py",
                      "surface_extensions.py", "mixed_cells.py"])
        unlisted = {p.name for p in folder.glob("*.py")} - set(cases) - {Path(__file__).name}
        if unlisted:
            raise SystemExit("Unregistered checks: " + ", ".join(sorted(unlisted)))
    for filename in cases:
        print("Checking",filename,flush=True)
        subprocess.run([sys.executable,"-B",str(folder/filename)],check=True)
    print("Passed",len(cases),"check files.")


if __name__ == "__main__":
    main()
