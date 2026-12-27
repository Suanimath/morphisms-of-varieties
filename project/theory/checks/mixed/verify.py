"""Reproduce the regular mixed surface calculations, including both GAP libraries."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gap", default="gap", help="GAP executable")
    parser.add_argument("--gap-root", help="GAP root path list as for gap -l")
    parser.add_argument("--stage", choices=("all", "table", "four", "hurwitz"),
                        default="all")
    args = parser.parse_args()
    if sys.version_info < (3, 10) or not __debug__:
        raise SystemExit("Use Python 3.10 or newer without -O.")
    folder = Path(__file__).resolve().parent
    if args.stage in ("all", "table"):
        subprocess.run([sys.executable, "-B", str(folder / "four_count.py")],
                       check=True)
        if args.stage == "table":
            return
    gap = shutil.which(args.gap)
    if not gap:
        raise SystemExit("GAP not found. Set --gap to the executable.")
    gap = str(Path(gap).absolute())
    if args.stage in ("all", "hurwitz"):
        cmd = [gap, "-q", "-A", "-r", "-T"]
        if args.gap_root:
            cmd += ["-l", args.gap_root]
        cmd.append(str(folder / "hurwitz.g"))
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(cmd, cwd=tmp, text=True, capture_output=True)
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        if (result.returncode != 0 or "Error," in result.stdout + result.stderr or
                "HURWITZ CHECK PASSED" not in result.stdout):
            raise SystemExit("The Hurwitz calculation failed or was interrupted.")
        sys.stdout.flush()
    if args.stage in ("all", "four"):
        cmd = [sys.executable, "-B", str(folder / "four_groups.py"), "--gap", gap]
        if args.gap_root:
            cmd += ["--gap-root", args.gap_root]
        subprocess.run(cmd, check=True)
    print("All requested calculations passed.")


if __name__ == "__main__":
    main()
