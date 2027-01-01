#!/usr/bin/env python3
"""Write the synthetic access export, change history and approvals for Lumen Tea Co. (fictional).

Hand-written lists, no randomness, so the files are identical on every run. All addresses use the reserved
`.example` domains. The field names are invented for the course: a real account export has other names (UNVERIFIED).
Usage:  python3 generate_security_data.py [output_dir]   (default: this folder)
"""

import csv
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent

ACCESS = {
    "account": "1234567890",
    "exported_on": "2026-12-25",
    "note": "synthetic; field names are invented for the course",
    "allowed_domains": ["lumentea.example", "agency.example"],
    "users": [
        {
            "email": "owner@lumentea.example",
            "role": "ADMIN",
            "two_factor": True,
            "last_login_days": 3,
        },
        {
            "email": "marketing@lumentea.example",
            "role": "ADMIN",
            "two_factor": False,
            "last_login_days": 5,
        },
        {
            "email": "freelancer@outside.example",
            "role": "ADMIN",
            "two_factor": None,
            "last_login_days": 12,
        },
        {
            "email": "backup-admin@lumentea.example",
            "role": "ADMIN",
            "two_factor": None,
            "last_login_days": 20,
        },
        {
            "email": "analyst@agency.example",
            "role": "STANDARD",
            "two_factor": True,
            "last_login_days": 2,
        },
        {
            "email": "intern@lumentea.example",
            "role": "STANDARD",
            "two_factor": False,
            "last_login_days": 40,
        },
        {
            "email": "exagency@old-agency.example",
            "role": "STANDARD",
            "two_factor": True,
            "last_login_days": 212,
        },
        {
            "email": "reader@lumentea.example",
            "role": "READ_ONLY",
            "two_factor": False,
            "last_login_days": 9,
        },
        {
            "email": "newhire@lumentea.example",
            "role": "STANDARD",
            "two_factor": True,
            "last_login_days": 0,
        },
        {
            "email": "billing@lumentea.example",
            "role": "READ_ONLY",
            "two_factor": True,
            "last_login_days": 30,
        },
    ],
    "api_tokens": [
        {
            "token_id": "tok-reporting",
            "purpose": "weekly report script",
            "needs": "read",
            "scope": "read",
            "owner": "owner@lumentea.example",
            "last_used_days": 1,
        },
        {
            "token_id": "tok-agent",
            "purpose": "assistant read-only audit",
            "needs": "read",
            "scope": "write",
            "owner": "marketing@lumentea.example",
            "last_used_days": 2,
        },
        {
            "token_id": "tok-old-sync",
            "purpose": "old sync job",
            "needs": "read",
            "scope": "read",
            "owner": "former@old-agency.example",
            "last_used_days": 400,
        },
        {
            "token_id": "tok-upload",
            "purpose": "offline upload job",
            "needs": "write",
            "scope": "write",
            "owner": "owner@lumentea.example",
            "last_used_days": 6,
        },
    ],
}

HEADER = [
    "change_id",
    "time_utc",
    "actor",
    "client",
    "resource",
    "field",
    "old_value",
    "new_value",
]
CHANGES = [
    [
        "C01",
        "2026-12-21T15:02:00Z",
        "owner@lumentea.example",
        "UI",
        "campaign:Search - Loose Leaf",
        "budget",
        "60.00",
        "70.00",
    ],
    [
        "C02",
        "2026-12-21T15:10:00Z",
        "agent-apply@lumentea.example",
        "API",
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "",
        "free tea samples [EXACT]",
    ],
    [
        "C03",
        "2026-12-21T15:11:00Z",
        "agent-apply@lumentea.example",
        "API",
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "",
        "tea kettle repair [EXACT]",
    ],
    [
        "C04",
        "2026-12-21T15:12:00Z",
        "agent-apply@lumentea.example",
        "API",
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "",
        "how to cancel tea subscription [EXACT]",
    ],
    [
        "C05",
        "2026-12-22T09:30:00Z",
        "agent-apply@lumentea.example",
        "API",
        "campaign:Search - Generic Broad",
        "budget",
        "80.00",
        "160.00",
    ],
    [
        "C06",
        "2026-12-22T11:00:00Z",
        "marketing@lumentea.example",
        "UI",
        "ad:9006",
        "status",
        "PAUSED",
        "ENABLED",
    ],
    [
        "C07",
        "2026-12-22T22:41:00Z",
        "system:auto-apply",
        "SYSTEM",
        "campaign:Search - Generic Broad",
        "keyword",
        "",
        "tea [BROAD]",
    ],
    [
        "C08",
        "2026-12-23T02:55:00Z",
        "marketing@lumentea.example",
        "UI",
        "user:freelancer@outside.example",
        "role",
        "STANDARD",
        "ADMIN",
    ],
    [
        "C09",
        "2026-12-23T14:00:00Z",
        "owner@lumentea.example",
        "UI",
        "campaign:Search - Brand",
        "target_cpa",
        "12.00",
        "14.00",
    ],
    [
        "C10",
        "2026-12-23T14:05:00Z",
        "agent-apply@lumentea.example",
        "API",
        "ad_group:Tea Generic",
        "status",
        "ENABLED",
        "PAUSED",
    ],
    [
        "C11",
        "2026-12-24T10:00:00Z",
        "agent-apply@lumentea.example",
        "API",
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "",
        "tea mug amazon [EXACT]",
    ],
    [
        "C12",
        "2026-12-24T10:01:00Z",
        "agent-apply@lumentea.example",
        "API",
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "",
        "tea plant care pdf [EXACT]",
    ],
    [
        "C13",
        "2026-12-24T16:20:00Z",
        "owner@lumentea.example",
        "UI",
        "campaign:Search - Tea Subscriptions",
        "tablet_bid_adjustment",
        "0%",
        "-30%",
    ],
    [
        "C14",
        "2026-12-25T00:30:00Z",
        "agent-apply@lumentea.example",
        "API",
        "campaign:Search - Loose Leaf",
        "budget",
        "70.00",
        "75.00",
    ],
]


def appr(i, resource, field, value, who, start, end):
    return {
        "approval_id": f"A-{i}",
        "resource": resource,
        "field": field,
        "new_value": value,
        "approved_by": who,
        "valid_from": start,
        "valid_until": end,
    }


OWNER = "owner@lumentea.example"
APPROVALS = [
    appr(
        101,
        "campaign:Search - Loose Leaf",
        "budget",
        "70.00",
        OWNER,
        "2026-12-21T14:00:00Z",
        "2026-12-22T00:00:00Z",
    ),
    appr(
        102,
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "free tea samples [EXACT]",
        OWNER,
        "2026-12-21T14:00:00Z",
        "2026-12-22T00:00:00Z",
    ),
    appr(
        103,
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "tea kettle repair [EXACT]",
        OWNER,
        "2026-12-21T14:00:00Z",
        "2026-12-22T00:00:00Z",
    ),
    appr(
        104,
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "how to cancel tea subscription [EXACT]",
        OWNER,
        "2026-12-21T14:00:00Z",
        "2026-12-22T00:00:00Z",
    ),
    appr(
        105,
        "campaign:Search - Generic Broad",
        "budget",
        "90.00",
        OWNER,
        "2026-12-22T08:00:00Z",
        "2026-12-23T00:00:00Z",
    ),
    appr(
        106,
        "campaign:Search - Brand",
        "target_cpa",
        "14.00",
        OWNER,
        "2026-12-23T13:00:00Z",
        "2026-12-24T00:00:00Z",
    ),
    appr(
        107,
        "ad_group:Tea Generic",
        "status",
        "PAUSED",
        OWNER,
        "2026-12-23T12:00:00Z",
        "2026-12-23T14:00:00Z",
    ),
    appr(
        108,
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "tea mug amazon [EXACT]",
        OWNER,
        "2026-12-24T09:00:00Z",
        "2026-12-25T00:00:00Z",
    ),
    appr(
        109,
        "campaign:Search - Generic Broad",
        "negative_keyword",
        "tea plant care pdf [EXACT]",
        OWNER,
        "2026-12-24T09:00:00Z",
        "2026-12-25T00:00:00Z",
    ),
    appr(
        110,
        "campaign:Search - Tea Subscriptions",
        "tablet_bid_adjustment",
        "-30%",
        OWNER,
        "2026-12-24T15:00:00Z",
        "2026-12-25T00:00:00Z",
    ),
]

(OUT / "access_export.json").write_text(json.dumps(ACCESS, indent=2) + "\n", encoding="utf-8")
(OUT / "approvals.json").write_text(json.dumps(APPROVALS, indent=2) + "\n", encoding="utf-8")
with open(OUT / "change_history.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(HEADER)
    w.writerows(CHANGES)
print("written to", OUT)
