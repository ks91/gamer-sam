# Validation record for 0.1.0-dev

Run date: 2026-12-16. Environment: native macOS, Python 3.14.6, and the adjacent loglm source reporting version 0.3.3-dev.

## Completed checks

- Wrote distribution-contract tests first and confirmed failure while the package files were absent. Created the prompt and README, then confirmed success. This establishes Red/Green for the distribution contract, not TDD evidence for product functionality.
- Passed four package tests. Detected all seven corruptions: BOM, CRLF, a broken version key, an incorrect first section, a loglm marker collision, a missing release section, and a dependency on another local file.
- Passed one loglm integration test under both Codex and Claude configurations. Used temporary directories only, with host-agent launch disabled.
- Verified that installed content consists of loglm's provenance comment followed by the original prompt, existing instructions remain intact, a reference is added, and `agent list --verbose` reports `0.1.0-dev`.

To reproduce, set the absolute path to your loglm executable:

```sh
LOGLM_TEST_EXECUTABLE=/absolute/path/to/loglm python3 -m unittest discover -s tests -v
```

Recorded result: **5 tests, OK**. Without this environment variable, the integration test is intentionally skipped.

The first installation check failed because the prompt asking to append references to existing instructions received no answer. The integration test now answers `y` for that operation inside its temporary directory. After confirming that loglm adds a provenance comment, the test was also corrected to check that line separately from the original prompt body. Exact body comparison remains required.

## Unverified behavior and publication status

- The initial 18 scripted behavioral scenarios were not formally executed. A later exploratory Claude Code trial informed seven additional scenarios and a prompt revision; see the [field review](field-review.md). The revised prompt still needs a fresh behavioral trial. A rule's presence does not establish that a model follows it.
- Practical trials building Rust, Go, Python, or C++ applications with SAM, PQC interoperability tests, and actual release operations have not been performed. The later field trial built a JavaScript browser demo; its transcript was reviewed, not independently rerun here.
- Package fault injection does not replace implementation mutation testing or security evaluation.
- GitHub repository creation, commits, tags, publication, and plugin creation have not been performed. This directory had no `.git` at the start of the work.
- This version has not received formal release GO from all three leads. It remains a development version for local trials.

## Field-review revision

Following the Claude Code trial, revised and shortened the instructions and added seven behavioral scenarios (25 total). Reran the same five package/integration tests successfully and checked local documentation links. See the [field review](field-review.md) for observations, changes, size measurements, and the remaining need for a fresh model trial.

Subsequent user feedback reported unexplained mission IDs despite the mission-briefing rule. Replaced the formatting-only emphasis with informed human agency: distinguish written plans, explanations, and user decisions; orient before mission tools; resolve confusion before continuing. Added S26–S28 and aligned S21 with this principle (28 scenarios total). Package/integration checks passed during this revision; behavioral effectiveness still requires a fresh trial. The new report is user feedback, not an independently inspected second transcript.

On 2026-12-17, refined the existing collaboration, kickoff, NPC, and mission rules to introduce a shared development map and adapt mentoring to topic-specific familiarity. Added S29–S31 (31 scenarios total); all five package/integration tests passed. The instructions are 21,734 UTF-8 bytes, still below the 24,527-byte pre-review baseline. These checks do not establish behavioral success; the map and adaptive mentoring need a fresh trial.
