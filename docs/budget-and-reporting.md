# Budget, compute and grant reporting

## Source and status

The recovered December 16, 2025 user-provided award message described an AY26 CRI Seed Grant of **up to $5,000**. It required pre-approval for every expenditure, student labor through the Student Worker mechanism, no gift cards and eligible participation incentives capped at $30 under its stated conditions. These are historical award instructions; the repository does not establish a current balance, extension, approval or reimbursement entitlement.

The original itemized proposal budget was not recovered. The allocation below is a **new planning scenario**, not a record of approved or actual spending.

| Category | Planning amount | Rationale | Status |
| --- | ---: | --- | --- |
| Student labor | $3,000 | Approved student-worker support for implementation, curation and documentation | Pending required approval |
| Compute | $900 | Optional approved experiments and bounded service usage | Pending required approval |
| Accessibility | $500 | Accessible materials, captioning or approved support | Pending required approval |
| Participant incentives | $300 | Only eligible approved participation, within award limits | Pending required approval |
| Dissemination | $300 | Approved artifact/publication/showcase costs | Pending required approval |
| **Total** | **$5,000** | Ceiling scenario | **Not spending authority** |

The local synthetic demonstration requires no paid model API or cloud provisioning. No expense is incurred merely by running the reference code on an existing computer.

## Expense workflow

1. Prepare [expense-request.md](../templates/expense-request.md) with item, purpose, quantity, full expected cost, tax/fees, category, payment route and requested period.
2. Send it through the actual CRI pre-approval process specified for the award. The kit does not send requests.
3. Preserve written approval and conditions in private institutional storage. Do not mark a request approved based on silence.
4. For student labor, complete the required employment process before charging hours.
5. Record commitments separately from actual charges. Reconcile invoices and receipts, including refunds and recurring subscriptions.
6. Request any required change before exceeding scope, category or amount. Stop optional usage at the approved cap.

## Compute planning

Define maximum runs, requests per run, input/output tokens, per-unit prices, storage/egress and a hard authorized ceiling. Use conservative upper bounds where output length varies. Include setup and failed runs. Track local execution separately from paid API use. A budget estimate should name its pricing date and source when external services are used.

The budget command checks the repository's scenario and ledger:

```bash
python -m labbox budget --config config/budget.json --ledger config/ledger.csv
```

A validation pass verifies arithmetic and configured rules; it does not verify that a fiscal approver authorized an expense. Keep the private approval reference and actual receipt in the institutional record. Never commit payment details or staff employment records.

## Incentives

The historical cap is not a permission to offer compensation. Obtain the required fiscal and study approvals, define the exact eligible activity and amount, and state the terms consistently in recruitment/consent. Do not use gift cards under the recovered award conditions. The $300 scenario could support ten $30 eligible payments if approved; it does not promise a payment to all 18–36 prospective students. No compensation is assumed in the default consent draft.

## Historical reports

| Reporting interval in recovered award message | Historical deadline |
| --- | --- |
| December 15, 2025–February 28, 2026 | March 6, 2026 |
| March 1–April 30, 2026 | May 7, 2026 |
| May 1–June 30, 2026 | July 7, 2026 |

These dates have passed as of December 2, 2026. Confirm current reporting instructions or an extension with the actual administrator. Do not backdate reports or imply that installing the kit completes historical obligations.

Use the [quarterly report](../templates/quarterly-report.md) and [final report](../templates/final-report.md). Report verified activity, delivered artifacts, actual spending, deviations, limitations and next decisions. Distinguish planned, implemented, tested, deployed and evaluated. A software release does not demonstrate actual participant recruitment, empirical outcomes or grant expenditure.
