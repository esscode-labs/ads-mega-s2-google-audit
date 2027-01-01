"""Lab 11: diff the change history against the recorded approvals. Offline files: data/change_history.csv, data/approvals.json.

classify(changes, approvals) returns {change_id: code}. Codes:
  OK              an unused approval matches the change: same resource, same field, same new_value, and the change time
                  is inside [valid_from, valid_until] (times are UTC strings like 2026-12-21T15:02:00Z)
  EXPIRED         the value matches but the change is outside the window
  VALUE_MISMATCH  an unused approval exists for the same resource and field, but the new_value differs
  NO_APPROVAL     nothing unused matches the resource and field
One approval covers ONE change: mark it used. Go through the changes in time order.
Run the check: python -m checks lab-11
"""


def classify(changes, approvals):
    result = {}
    # TODO: loop over sorted(changes, key=...) and apply the four codes
    return result
