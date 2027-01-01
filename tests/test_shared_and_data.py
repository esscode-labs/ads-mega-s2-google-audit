"""Drift guards: files copied from Section 1 stay byte-identical, frozen query outputs stay frozen, generated data is stable."""

import subprocess
import sys
from pathlib import Path

import pytest

from gaql_engine import run_file

ROOT = Path(__file__).resolve().parent.parent
S1 = ROOT.parent / "ads-mega-s1-safe-setup"

# Files that Section 2 copies from Section 1 and must not edit here: change them in Section 1 and copy again.
SHARED = [
    "harness/__init__.py",
    "harness/ads_guard.py",
    "harness/context.py",
    "harness/evidence.py",
    "harness/fixtures.py",
    "harness/hygiene.py",
    "templates/evidence.md",
    "templates/session-log.md",
    "data/fixtures/accounts.json",
    "data/fixtures/SEEDED.md",
    "data/fixtures/generate_fixtures.py",
    "data/fixtures/google/performance_7d.csv",
    "data/fixtures/google/search_terms_7d.csv",
    "data/fixtures/meta/insights_7d.csv",
    "data/fixtures/meta/insights_page1.json",
    "data/fixtures/meta/insights_page2.json",
]


@pytest.mark.skipif(
    not S1.is_dir(),
    reason="Section 1 playground is not next to this one (standalone copy)",
)
@pytest.mark.parametrize("rel", SHARED)
def test_shared_file_is_identical_to_section_1(rel):
    assert (ROOT / rel).read_bytes() == (S1 / rel).read_bytes(), (
        f"{rel} drifted from Section 1: copy it again, do not edit it here"
    )


def test_every_query_matches_its_frozen_snapshot():
    """snapshots/<query>.csv is the engine output of the day the course was recorded; a changed table or query shows up here."""
    for q in sorted((ROOT / "queries").glob("*.gaql")):
        snap = ROOT / "snapshots" / (q.stem + ".csv")
        assert snap.is_file(), f"missing snapshot for {q.name}: python snapshots/make_snapshots.py"
        res = run_file(q)
        lines = [",".join(res.columns)] + [",".join("" if v is None else str(v) for v in r) for r in res.rows]
        assert snap.read_text(encoding="utf-8").splitlines() == lines, q.name


def test_hunt_pack_is_up_to_date():
    sys.path.insert(0, str(ROOT / "solutions"))
    try:
        import build_hunt_pack
    finally:
        sys.path.pop(0)
    assert (ROOT / "hunt" / "seeded.pack").read_bytes().strip() == build_hunt_pack.pack()


def test_security_data_is_reproducible(tmp_path):
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "data" / "generate_security_data.py"),
            str(tmp_path),
        ],
        check=True,
        capture_output=True,
    )
    for f in ("access_export.json", "approvals.json", "change_history.csv"):
        assert (tmp_path / f).read_bytes() == (ROOT / "data" / f).read_bytes(), f


ASSETS = ROOT.parent.parent / "content" / "courses" / "ads-mega-s2-google-audit" / "assets"


@pytest.mark.skipif(
    not ASSETS.exists(),
    reason="course assets folder not present (playground published alone)",
)
def test_course_assets_match_playground():
    """The download pack in the course folder is a copy: queries, data and templates stay identical to the playground."""
    for sub in ("queries", "data", "templates"):
        for src in sorted((ASSETS / sub).iterdir()):
            if src.is_file():
                mine = ROOT / sub / src.name
                assert mine.read_bytes() == src.read_bytes(), f"{sub}/{src.name} differs from the playground copy"
    for q in sorted((ASSETS / "queries").glob("*.gaql")):
        assert run_file(str(q)) is not None


def test_data_has_no_real_looking_secrets_or_addresses():
    blob = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "data").glob("*.json"))
    assert "@" not in blob.replace("@lumentea.example", "").replace("@outside.example", "").replace(
        "@agency.example", ""
    ).replace("@old-agency.example", "")
