# Audit report: <account name>

Prepared by: <your name>   Date: <date>   Mode: read-only (no setting was changed)

## 0. Scope and conditions (fill in first)
- Customer ID: <placeholder or masked>
- Currency: <code>   Account time zone: <zone>   Business time zone: <zone>
- Period analyzed: <dates>   Cross-check period: <dates>
- Excluded and why: <e.g. local services, not managed by this audit>
- Data source: <direct script / MCP / exported file>   Queries used: <file names>

## 1. Summary (five lines maximum)
1. <Biggest finding with the amount at stake, labeled "possible loss" or "confirmed">
2. <Second finding>
3. <Third finding>
4. <Access and changes: can the account be trusted as it is?>
5. <What you recommend doing first>

## 2. Findings
Copy this block once per finding. Keep facts and inference apart.

### Finding <N>: <short title>
- **Fact (what the data shows):** <numbers, with the query file and period>
- **Inference (what you believe it means):** <one sentence, marked as inference>
- **Check done against the false-positive trap:** <what you checked, for example the 180-day cross-check>
- **Size:** <amount in currency, per period, labeled possible loss / confirmed loss / missed opportunity>
- **Confidence:** high / medium / low, because <reason>
- **Proposed action (not performed):** <what a human should approve>

## 3. Access and changes
- Access: <findings from the access review; mask every address with mask_email>
- Tokens: <token ids with scope against purpose>
- Changes: <change ids from the history diff with their code>
- Verdict: <can the access list and the change log be trusted?>

## 4. Things I looked at and did NOT flag
(One line each: what looked bad and why it is not a finding. This proves you checked the traps.)

## 5. Limits of this audit
- Data not available through the API: <e.g. auction insights>
- Periods too short or segments too thin to judge: <list>
- Anything you could not verify: <list>

## 6. Next step
The prioritized fix list is attached (fix-list.md). Every fix needs a human approval before anything changes in the account.
