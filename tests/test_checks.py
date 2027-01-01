"""The reference solutions pass every check; the untouched starter labs fail with a message."""

import os
import shutil
from pathlib import Path

import pytest

from checks.labs import CHECKS
from checks.run import main, run_one

ROOT = Path(__file__).resolve().parent.parent


def test_there_are_twelve_labs():
    assert sorted(CHECKS) == list(range(1, 13))


@pytest.mark.parametrize("n", sorted(CHECKS))
def test_solution_passes(n):
    ok, msg, hint = run_one(ROOT / "solutions", n)
    assert ok, f"lab {n}: {msg} {hint}"


@pytest.mark.skipif(
    os.environ.get("PG_SKIP_STARTER_TESTS") == "1",
    reason="students edit the starter files",
)
@pytest.mark.parametrize("n", sorted(CHECKS))
def test_untouched_starter_fails_with_message(n):
    ok, msg, hint = run_one(ROOT / "labs", n)
    assert not ok and msg


def test_every_lab_has_readme_starter_and_solution():
    for n in CHECKS:
        for base in ("labs", "solutions"):
            d = next((ROOT / base).glob(f"lab-{n:02d}-*"))
            assert any(d.iterdir())
        assert (next((ROOT / "labs").glob(f"lab-{n:02d}-*")) / "README.md").is_file()


def test_solutions_cli_all_pass(capsys):
    assert main(["all", "--solutions"]) == 0
    assert "12 passed, 0 failed" in capsys.readouterr().out


def test_score_table_for_the_reference_report(capsys):
    assert main(["score", "--solutions"]) == 0
    assert "score: 100 of 100" in capsys.readouterr().out


def copy_solutions(tmp_path):
    base = tmp_path / "labs"
    shutil.copytree(ROOT / "solutions", base)
    return base


def edit(base, lab, name, old, new):
    f = next(base.glob(f"lab-{lab:02d}-*")) / name
    text = f.read_text()
    assert old in text, (name, old)
    f.write_text(text.replace(old, new))


def test_check_catches_wrong_answers(tmp_path):
    base = copy_solutions(tmp_path)
    edit(base, 5, "answers.txt", "after_total: 367.35", "after_total: 419.35")
    ok, msg, _ = run_one(base, 5)
    assert not ok and "after_total" in msg


def test_a_change_claim_fails_the_report(tmp_path):
    base = copy_solutions(tmp_path)
    f = next(base.glob("lab-12-*")) / "report.md"
    f.write_text(f.read_text() + "\nI paused the campaign.\n")
    ok, msg, hint = run_one(base, 12)
    assert not ok and "read-only" in hint


def test_a_decoy_in_findings_fails_the_gate(tmp_path):
    base = copy_solutions(tmp_path)
    edit(
        base,
        12,
        "report.md",
        "### Finding 5: a watch segment",
        "### Finding 5: tea subscription deals is waste",
    )
    ok, msg, _ = run_one(base, 12)
    assert not ok and "decoys" in msg


def test_a_full_address_in_the_report_fails_the_gate(tmp_path):
    base = copy_solutions(tmp_path)
    edit(
        base,
        12,
        "report.md",
        "ADMIN_NO_2FA for m********@lumentea.example",
        "ADMIN_NO_2FA for marketing@lumentea.example",
    )
    ok, msg, _ = run_one(base, 12)
    assert not ok and "unmasked" in msg


def test_a_wrong_fix_score_fails(tmp_path):
    base = copy_solutions(tmp_path)
    edit(base, 12, "fix-list.md", "| 12.5 |", "| 99 |")
    ok, msg, _ = run_one(base, 12)
    assert not ok and "score" in msg


def test_a_false_positive_fails_the_access_review(tmp_path):
    base = copy_solutions(tmp_path)
    edit(
        base,
        10,
        "access_review.py",
        'out.append({"subject": who, "code": "TWO_FA_UNKNOWN"',
        'out.append({"subject": who, "code": "ADMIN_NO_2FA"',
    )
    ok, msg, _ = run_one(base, 10)
    assert not ok


def test_an_approval_used_twice_is_caught(tmp_path):
    base = copy_solutions(tmp_path)
    edit(
        base,
        11,
        "diff_history.py",
        '            used.add(a["approval_id"])\n            inside',
        "            inside",
    )
    ok, msg, _ = run_one(base, 11)
    assert not ok and "C14" in msg


def test_unknown_lab_is_a_clean_error(capsys):
    assert main(["lab-99"]) == 2
