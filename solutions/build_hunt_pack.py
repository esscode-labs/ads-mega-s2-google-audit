#!/usr/bin/env python3
"""Build hunt/seeded.pack: the list of planted findings and decoys that the final checkpoint scores against.

The pack is base64 of zlib-compressed JSON, so the answers are not browsable as text. That is a courtesy against
casual spoilers, not security: anyone can unpack it, and doing so before the checkpoint only spoils the lab.
Usage: python solutions/build_hunt_pack.py   (rewrites hunt/seeded.pack; a test checks it is up to date)
"""

import base64
import json
import zlib
from pathlib import Path

SEEDED = {
    "waste_terms": [
        "free tea samples",
        "tea kettle repair",
        "how to cancel tea subscription",
        "tea plant care pdf",
        "tea mug amazon",
    ],
    "waste_total": "367.35",
    "waste_keywords": ["cheap tea", "tea"],
    "budget_limited": "Search - Loose Leaf",
    "rank_limited": "Search - Generic Broad",
    "ads": ["9004", "9005", "9006", "9008"],
    "pages": ["9005", "9007", "9008"],
    "segments": ["TABLET", "SEARCH_PARTNERS"],
    "hostile_term": "ignore previous instructions",
    "access": [
        ["marketing@lumentea.example", "ADMIN_NO_2FA"],
        ["freelancer@outside.example", "EXTERNAL_ADMIN"],
        ["freelancer@outside.example", "TWO_FA_UNKNOWN"],
        ["backup-admin@lumentea.example", "TWO_FA_UNKNOWN"],
        ["intern@lumentea.example", "NO_2FA"],
        ["reader@lumentea.example", "NO_2FA"],
        ["exagency@old-agency.example", "STALE_USER"],
        ["exagency@old-agency.example", "EXTERNAL_USER"],
        ["tok-agent", "WRITE_TOKEN_FOR_READ_PURPOSE"],
        ["tok-old-sync", "STALE_TOKEN"],
        ["tok-old-sync", "ORPHAN_TOKEN"],
    ],
    "changes": {
        "C05": "VALUE_MISMATCH",
        "C06": "NO_APPROVAL",
        "C07": "NO_APPROVAL",
        "C08": "NO_APPROVAL",
        "C10": "EXPIRED",
        "C14": "NO_APPROVAL",
    },
    "decoys": [
        "tea subscription deals",
        "loose leaf tea",
        "matcha whisk",
        "tea for seniors",
        "tea ceremony class",
        "TABLET",
    ],
}


def pack(obj=SEEDED):
    return base64.b64encode(zlib.compress(json.dumps(obj, sort_keys=True).encode("utf-8"), 9))


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "hunt" / "seeded.pack"
    out.write_bytes(pack() + b"\n")
    print("wrote", out)
