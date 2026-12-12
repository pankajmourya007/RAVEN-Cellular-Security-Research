# Contributing

Contributions to the courses and the toolkit are welcome. This project mixes
documentation with a small Python package, so read the relevant section below.

## Course content

- Each lesson is a standalone Markdown file under its numbered module
  directory, named `Lesson-NN-<Topic>.md` (labs use `Lab-NN-<Topic>.md`).
- Follow the lesson structure used by the surrounding course. Do not shorten
  or delete technical explanations to make a file smaller.
- Grade every claim: standardised, implementation-dependent, experimentally
  demonstrated, documented incident, or theoretical. Never present a
  theoretical possibility as a confirmed vulnerability.
- Cite primary sources (3GPP/ETSI specifications, peer-reviewed papers,
  vendor advisories) with document number, release or version, and a link.
  Never invent references.
- Use synthetic identities and fictional operators in examples.
- If you add or rename a lesson, update the course's `COURSE-ROADMAP.md` and
  the links that point to it.

## Python toolkit (`5g-raven-tool/`)

- Python 3.11 or newer; standard library only.
- Keep the code offline-first: no network calls, no telemetry.
- Match the existing style: type hints, docstrings, dataclasses for records,
  `ValueError` for user-facing validation errors.
- Add or update a test for every behavior change. Run the suite before
  submitting:

  ```bash
  cd 5g-raven-tool
  python -m unittest discover -s tests -v
  ```

- Do not add features for unauthorized interception, subscriber tracking, or
  bypassing telecom security. This project is for defensive and authorized
  research only.

## Workflow

1. Open an issue describing the change, or discuss it first for larger edits.
2. Make focused changes; avoid reformatting unrelated files.
3. Verify Markdown links still resolve and the test suite passes.
4. Submit a pull request that explains what changed and why.

Do not commit local databases (`*.sqlite3`), virtual environments, caches, or
the nested `5G-Network-Security/.git` data.
