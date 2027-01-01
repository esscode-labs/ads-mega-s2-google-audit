"""Lab 11 (reference): diff the change history against the recorded approvals."""


def classify(changes, approvals):
    used = set()
    result = {}
    for c in sorted(changes, key=lambda row: row["time_utc"]):
        same = [
            a
            for a in approvals
            if a["approval_id"] not in used and a["resource"] == c["resource"] and a["field"] == c["field"]
        ]
        exact = [a for a in same if a["new_value"] == c["new_value"]]
        if exact:
            a = exact[0]
            used.add(a["approval_id"])
            inside = a["valid_from"] <= c["time_utc"] <= a["valid_until"]
            result[c["change_id"]] = "OK" if inside else "EXPIRED"
        elif same:
            used.add(same[0]["approval_id"])
            result[c["change_id"]] = "VALUE_MISMATCH"
        else:
            result[c["change_id"]] = "NO_APPROVAL"
    return result
