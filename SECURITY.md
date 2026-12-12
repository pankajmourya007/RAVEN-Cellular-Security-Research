# Security Policy

## Scope

This repository is educational material plus a small offline toolkit. The
`raven` CLI stores research records in a local SQLite database and makes no
network connections.

## Reporting a vulnerability

If you find a security issue in the `raven` package (for example a SQL
injection path, unsafe deserialization, or a file-handling flaw), report it
privately rather than in a public issue:

- Use GitHub's "Report a vulnerability" feature under the repository's
  Security tab, or
- Contact the maintainer through the GitHub profile linked in the repository.

Please include the affected version, a minimal reproduction, and the impact.

## What is not in scope

- Content disagreements about telecom standards or research claims; open a
  normal issue for those.
- Requests for operational surveillance, interception, or tracking guidance.
  These are outside the project's purpose and will not be addressed.
- Issues in the nested `5G-Network-Security` repository, which has its own
  history; report those against that repository.

## Safe use

Do not use the course material against networks you do not own or are not
explicitly authorized to test. See
[`IMSI-RAVEN/SAFETY-AND-ETHICS.md`](IMSI-RAVEN/SAFETY-AND-ETHICS.md).
