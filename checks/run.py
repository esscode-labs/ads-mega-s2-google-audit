"""Runner: python -m checks lab-07 | 7 | all   [--solutions]      and   python -m checks score [--solutions]"""

import argparse
import sys
from pathlib import Path

from .labs import CHECKS
from .lib import ROOT, Fail


def lab_dir(base, n):
    found = sorted(Path(base).glob(f"lab-{n:02d}-*"))
    return found[0] if found else None


def run_one(base, n):
    d = lab_dir(base, n)
    if d is None:
        return False, f"folder lab-{n:02d}-* not found in {base}", ""
    try:
        CHECKS[n](d)
    except Fail as e:
        return False, str(e), e.hint
    except Exception as e:  # a student file the check could not read: still no traceback
        return (
            False,
            f"could not read your files ({type(e).__name__}: {e})",
            "check the file names and formats in the lab README",
        )
    return True, "", ""


def main(argv=None):
    p = argparse.ArgumentParser(prog="python -m checks", description="Self-check your labs.")
    p.add_argument("labs", nargs="*", default=["all"], help="lab-07, 7, all or score")
    p.add_argument("--solutions", action="store_true", help="check the reference solutions instead of your labs")
    args = p.parse_args(argv)
    if args.labs == ["score"]:
        from .score import main as score_main

        return score_main(args.solutions)
    base = ROOT / ("solutions" if args.solutions else "labs")
    nums = []
    for a in args.labs:
        if a == "all":
            nums = sorted(CHECKS)
            break
        try:
            nums.append(int(a.lower().replace("lab-", "").replace("lab", "").split("-")[0]))
        except ValueError:
            print(f"unknown lab '{a}' (use lab-07, 7 or all)", file=sys.stderr)
            return 2
    bad = [n for n in nums if n not in CHECKS]
    if bad:
        print(f"unknown lab number(s): {bad}. Labs: 1-12", file=sys.stderr)
        return 2
    failed = 0
    for n in nums:
        ok, msg, hint = run_one(base, n)
        d = lab_dir(base, n)
        label = d.name if d else f"lab-{n:02d}"
        if ok:
            print(f"PASS  {label}")
        else:
            failed += 1
            print(f"FAIL  {label}\n      {msg}" + (f"\n      hint: {hint}" if hint else ""))
    print(f"\n{len(nums) - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
