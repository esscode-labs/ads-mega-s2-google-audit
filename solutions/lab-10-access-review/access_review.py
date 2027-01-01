"""Lab 10 (reference): review the access export of the fictional account."""


def mask_email(address):
    name, _, domain = address.partition("@")
    if len(name) <= 1 or not domain:
        return address
    return name[0] + "*" * (len(name) - 1) + "@" + domain


def review(export):
    allowed = set(export["allowed_domains"])
    users = {u["email"] for u in export["users"]}
    out = []
    for u in export["users"]:
        who, admin = u["email"], u["role"] == "ADMIN"
        if u["two_factor"] is False:
            out.append({"subject": who, "code": "ADMIN_NO_2FA" if admin else "NO_2FA", "detail": f"role {u['role']}"})
        elif u["two_factor"] is None:
            out.append({"subject": who, "code": "TWO_FA_UNKNOWN", "detail": "export does not say; ask the owner"})
        if who.split("@")[-1] not in allowed:
            out.append(
                {"subject": who, "code": "EXTERNAL_ADMIN" if admin else "EXTERNAL_USER", "detail": "domain not allowed"}
            )
        if u["last_login_days"] > 90:
            out.append({"subject": who, "code": "STALE_USER", "detail": f"{u['last_login_days']} days"})
    for t in export["api_tokens"]:
        if t["needs"] == "read" and t["scope"] == "write":
            out.append({"subject": t["token_id"], "code": "WRITE_TOKEN_FOR_READ_PURPOSE", "detail": t["purpose"]})
        if t["last_used_days"] > 90:
            out.append({"subject": t["token_id"], "code": "STALE_TOKEN", "detail": f"{t['last_used_days']} days"})
        if t["owner"] not in users:
            out.append({"subject": t["token_id"], "code": "ORPHAN_TOKEN", "detail": "owner has no user"})
    return out


def render(findings):
    lines = []
    for f in findings:
        subject = mask_email(f["subject"]) if "@" in f["subject"] else f["subject"]
        lines.append(f"{f['code']}: {subject}")
    return "\n".join(lines) + "\n"
