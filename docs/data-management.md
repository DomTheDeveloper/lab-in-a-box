# Data management and public/private separation

## Classification

| Class | Examples | Location and access | Public release |
| --- | --- | --- | --- |
| Public synthetic | Generated example inputs and outputs | Repository and demonstration workspace | Allowed with explicit synthetic label and provenance |
| Public licensed | Approved open data with documented license | Repository only when redistribution is permitted | Preserve license, attribution and permitted-use limits |
| Coded human research | Survey rows, task observations, diary codes | Approved institutional private storage; named study team only | Not released by this kit's public exporter |
| Direct identifiers | Consent forms, contact details, ID key, withdrawal requests | Separate restricted location; minimal coordinator access | Never in repository or showcase |
| Institutional/fiscal | Approval records, employee details, receipts, private contracts | Approved institutional records system | Only cleared summaries |
| Secrets | API credentials, tokens, private keys | Approved secret store/environment; never tracked | Never |

Pseudonymized data are still potentially identifiable, especially in small pods. Public GitHub is a dissemination destination, not a participant database.

## Data lifecycle

1. **Plan:** record purpose, source, permission, fields, owner, access, retention and deletion in the [data-management plan](../templates/data-management-plan.md).
2. **Acquire:** use only reviewed collection routes and permitted datasets. Preserve source version and checksums. Do not scrape private conversations.
3. **Separate:** assign opaque study IDs. Store the identity key separately from analysis data and consent records. Do not derive IDs from names or student numbers.
4. **Validate:** preserve an untouched source, log corrections, reject invalid values and record exclusions. Never substitute a synthetic value for missing human data.
5. **Analyze:** use private paths for human input and output. Avoid console output that exposes records or identifiers. Record software versions and run metadata.
6. **Review:** assess whether every proposed public field is necessary and permitted. Small cells, rare attributes, text and overlapping summaries need particular care.
7. **Retain/delete:** apply the actual institutionally approved retention period and documented deletion procedure, including backups and linked identifiers.

## Local workspace

The repository's synthetic demonstration workspace can be regenerated. A `private/` directory name or Git ignore entry is only an accidental-publication aid; it does not provide encryption, institutional approval or access restriction. Real records belong on the approved institutional storage system. If local processing is authorized, use the institution's device and storage controls and keep the resulting files outside any public publishing tree.

Do not put human outputs in `site/`, a public release archive, screenshots, issue attachments or CI artifacts. Do not upload them to hosted AI tools. The public exporter is synthetic-only; do not relabel data to bypass it.

## Access and retention decisions

Grant access by role and data class. Review access at launch, role changes and cohort close. Remove departing users through the actual storage system. Log who can join IDs to identities. An instructor who grades participants should not receive unnecessary consent-status or identifiable survey information.

The public kit does **not** invent a universal retention period. Before collection, the project lead and data steward record the applicable institutional requirement, its source, start event, retention end date, backup treatment and deletion owner. The consent wording must match that plan.

## Disclosure review

Use a minimum cell size of five as an additional operational safeguard when applicable, not a guarantee of anonymity. With pods of three to six, per-pod human tables often cannot be released. Check whether totals or repeated reports reconstruct suppressed counts. Remove raw free text unless specifically reviewed and permitted. Document the release decision and exact artifact hash.

## Incident response

Stop further exposure, preserve minimum restricted evidence and notify the responsible institutional contact. Revoke exposed credentials through the provider if applicable. A normal Git deletion leaves history available; use the repository host's appropriate incident process under the maintainer's authority. Do not copy the exposed data into a public issue while describing the incident. Record the corrective action privately and publish only an authorized general notice if needed.
