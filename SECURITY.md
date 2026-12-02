# Data and software issue reporting

For ordinary defects, open an issue with a synthetic minimal example. Never
attach participant records, credentials, approval letters, identity maps or
private expense evidence. Use GitHub private vulnerability reporting when
available for sensitive software reports; otherwise use an established private
channel to the repository owner.

The built-in server binds only to `127.0.0.1`, serves an explicit static-file
allowlist, validates Host and Origin for local operations, and requires a
session CSRF token for experiment execution. It is a single-user development
tool, not an authenticated multi-user research-data service. Do not proxy it to
the public internet. Public sharing uses the static `site/` export only.

Institutional research incidents belong in the approved study's incident and
data-management process. This issue tracker is not a participant-data repository
or a substitute for institutional reporting.
