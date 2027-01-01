# Prioritized fix list: Lumen Tea Co. (fictional)

Nothing here has been performed. Score = Impact x Confidence / Effort (each 1 to 5). Write the Impact cell as `<1-5> (<amount>)`. Close doors before saving money: access and token fixes come first.

| # | Fix | Evidence | Impact | Confidence | Effort | Score | Reversible? | Verify after approval |
|---|---|---|---|---|---|---|---|---|
| 1 | Propose to require 2FA for the admin user m********@lumentea.example and to remove or confirm the external admin f*********@outside.example | access_export.json: ADMIN_NO_2FA, EXTERNAL_ADMIN; change C08 gave the admin role at night without approval | 5 (account control) | 5 | 2 | 12.5 | yes | Re-read the access export after approval: every admin shows 2FA true and an allowed domain |
| 2 | Propose to replace token tok-agent (write scope, read-only purpose) with a read-only token and to revoke tok-old-sync | access_export.json: WRITE_TOKEN_FOR_READ_PURPOSE, STALE_TOKEN, ORPHAN_TOKEN | 4 (an assistant could change spend) | 5 | 2 | 10.0 | yes | Re-read the export: no token with write scope for a read purpose |
| 3 | Propose exact negatives for the five wasteful search terms in Search - Generic Broad | q05_search_terms_waste and 180d: 367.35 USD possible loss | 3 (367 USD per 30 days) | 4 | 1 | 12.0 | yes | Re-run q05_search_terms_waste after 30 days: the five terms show no cost |
| 4 | Propose a rule that every budget change needs a recorded approval and a cap (C05 doubled a budget) | change_history.csv: C05 VALUE_MISMATCH, C14 NO_APPROVAL | 4 (budget) | 4 | 2 | 8.0 | yes | Re-run the history diff after a week: no unapproved change |
