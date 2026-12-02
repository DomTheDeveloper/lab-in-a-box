# Data-management plan

**Complete before real collection.** Public maintainer: Dom the Developer.

Default public inputs are synthetic. For the proposed feasibility study collect only coded IDs, pre/post ratings, minimal contribution counts, optional reflections and approved artifact ratings. Additional fields require a purpose and review.

| Decision | Required record |
| --- | --- |
| Owner/steward | Actual authorized role and private contact |
| Source/permission | Source/version/license or approved collection procedure |
| Classification | Public synthetic, public licensed, coded human, identifier, institutional or secret |
| Storage | Actual approved location and institutional authorization |
| Access | Authorized roles, minimal access, backup owner |
| Identity link | Separate location/coordinator; no name-derived IDs |
| Retention | Actual requirement/source, start event and end date |
| Deletion | Owner, method and backup handling |
| Withdrawal | Approved method, cutoff and limits after aggregation |
| Incident route | Actual institutional contact and response process |
| Release | Permitted fields, reviewer, record and output hash |

Preserve an untouched source, validate import and log corrections/exclusions. Never invent missing values. Keep identity keys separate. Store human inputs/outputs outside public builds, CI artifacts and archives. Do not transmit records to unapproved AI services.

Review access at launch, role change and close. Match consent to retention/deletion. File-ignore rules are not access controls; cell suppression is not anonymity.

Attach the exact [data dictionary](../docs/measurement-instruments.md), instrument version, transformations, units and missing-value rules. Mark data kind in all outputs.

Default human raw-data release decision: **do not publish**. The kit's public export is synthetic-only. Any human-derived publication requires separate approved disclosure review. Record actual reviewer, date, scope and hash privately; never fabricate approval.
