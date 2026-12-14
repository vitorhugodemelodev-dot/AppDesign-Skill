# Perceived quality: states, continuity, and recovery

Polished visuals help with first impressions; they do not demonstrate that a product is reliable or worth more. Treat the **commoditization ceiling** as a heuristic: when appearance and basic functions are easy to reproduce, differentiate through the quality of actual use. Use familiar conventions when they reduce effort; create identity through decisions that help the task. Perceived quality and willingness to pay are distinct hypotheses: do not assume revenue, retention, or conversion impact without data.

## 1. Bring intent into the interface

Start with the main flow, including non-ideal exits. At every transition, answer: **what just happened, what was preserved, can I undo, and what do I do now?** Do not approve a prototype merely because the happy path works or the rationale describes behavior missing from the implementation.

| Situation | Verifiable behavior |
|---|---|
| Action started, slow, or pending | Acknowledge receipt; distinguish actual progress from an indeterminate wait; allow cancellation when safe and prevent duplicate submissions. |
| Insufficient input or partial outcome | Explain the criterion and consequence before work is lost; preserve safe input and show a useful partial result when applicable. E.g., a brief audio test can display the captured level without recording a session. |
| Success or reversible change | Confirm the actual effect and show the next step. Offer undo with a clear target and time limit if reversal is real; confirm before high-impact irreversible operations. |
| Empty, offline, limit, error, or unknown confirmation | Distinguish cause and status when known; explain what remains available and offer a safe action. Do not present lack of connection as absence of data. |

For each critical decision, point to the state and action in the interface, transition in code/contract, and acceptance test. In prototypes, mark simulations; in implementations, audit real behavior, including accessible feedback and focus where relevant.

## 2. Evaluate the journey, not a collection of screens

Walk through a continuous journey, ideally up to an hour when scope justifies it: first visit, repeated use, and return after closing or interruption. For smaller scopes, walk through the changed flow and its entry and exit points. Compare distant points during the task: navigation position and names, information hierarchy, date/unit formats, labels, Back behavior, filters, and business rules. Treat intentional differences as documented variants in `DESIGN.md`.

Standardize meaning, not just appearance. E.g., the export limit should show `3 of 3 exports used`, explain the period, and give the exact renewal date if known, both in editor and account. Use the same rule and data source; do not use a generic message or invent a date. Where there is no renewal, indicate the next real option.

Observe hesitation, incorrect returns, errors, task time, and requests for help when measurable; reported perception complements rather than replaces observed behavior. Record step, evidence, impact, and regression test.

## 3. Design for the worst moment

Prioritize failure prevention. When failures occur, recovery can preserve trust—do not treat that effect as guaranteed or introduce failures to surprise users. Use recurring support signals when available to choose the highest-impact scenarios (money, loss of work, privacy, access, or deadlines).

1. Explain what happened, what is still unknown, and the confirmed impact. Do not claim a charge did or did not occur without checking.
2. Preserve permitted progress and offer the most useful contextual action: resume, correct, check status, safely retry, or access support within the flow. Share only necessary context with support, without sensitive data.
3. Distinguish definitive refusal from timeout with an unknown outcome. For a confirmed insufficient-funds refusal, offer to check balance or change payment method. If status is unknown, check the existing operation before allowing a retry that could duplicate it; define deduplication with the service where applicable.
4. In low-risk cases, an optional fallback may be useful or pleasant (e.g., offering a local offline copy). Do this only after clarifying status and the way out; for billing, security, or data loss, prefer a calm, direct tone.
5. In an authorized test environment, simulate disconnection mid-task, empty lists, integration failure, and unknown outcome. Check return to the flow, data integrity, and absence of duplication; do not cause failures in production or use real user data or transactions.
