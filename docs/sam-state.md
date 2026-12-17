# SAM project state

Updated: 2026-12-17. Conversation: Japanese. Pair: Pico.

## Purpose and current map

Develop GAMER SAM itself. Share the development version with collaborators to
collect feedback before considering a formal release.

Prompt and installation checks complete → sharing preparation (current) → fresh
field trials → corrections → formal release review.

The user requested an appropriate PNG location and GitHub sharing before a formal
release. Explained the proposed `assets/gamer-sam.png` location, README preview,
development status, exclusion of local logs/configuration, and validation plan.
User confirmed destination `ks91/gamer-sam` with Public visibility.
No tag, GitHub Release, or production deployment is authorized by this task.

## Sharing preparation design, before edits

Design identifier: sharing-prep-20261217-1.
Scope: move the existing PNG without changing its contents; show it in README;
document local-clone trials and limitations; exclude generated local instructions
and logs from version control. Preserve the installed prompt and host instructions
on disk. Do not change executable behavior or the distributed prompt.

Acceptance oracle: PNG digest unchanged; README image and local links resolve;
trial instructions work with the existing installer contract; five existing tests
pass; sharing candidates omit logs, generated instructions, and personal paths.
No new runtime dependencies, service, sensitive-data processing, or cryptography.
GitHub authentication is an external boundary; its PQC properties are unverified.
No end-to-end PQC claim is made.

Simulated multi-perspective design review (one assistant, not independent):

| Lead | Verdict | Scope and evidence |
| --- | --- | --- |
| Akira | GO | Repository structure and README inspected; assets directory supports reusable branding; explicit development status fits the requested trial. |
| Rin | GO | `.gitignore` and local instructions inspected; exclude logs and generated machine-specific instructions, preserve originals; no new application trust boundary. |
| Kai | GO | Existing five tests passed, including Codex/Claude installation and seven packaging fault injections; digest/link checks cover this documentation-only change. |

These are design verdicts for local sharing preparation, not release approval.

## Missions

| ID | Title / purpose | Parent goal | Acceptance / dependencies | Status |
| --- | --- | --- | --- | --- |
| SHARE-1 | Organize icon and trial documentation | Collaborator trials | Design above; unchanged image, valid links, passing tests | DONE |
| SHARE-2 | Publish development source on GitHub | Collaborator trials | SHARE-1; authenticated account, confirmed destination/visibility, reviewed candidate and applicable publication gates | BLOCKED |

## Evidence and remaining limits

- Read decoded logs from 2026-12-16 and 2026-12-17 and `docs/field-review.md`.
- Baseline and post-edit check: `LOGLM_TEST_EXECUTABLE=<local-loglm-path> python3 -m unittest discover -s tests -v`: five tests, OK, native macOS / Python 3.14.6.
- `gh auth status` failed with an invalid token both inside and outside the sandbox.
  User-side reauthentication is required; never put credentials in chat.
- Initialized Git with branch `main`. Initial commit preparation is in progress.
  No release GO exists; GitHub publication has not occurred.
- Behavioral scenarios remain unexecuted formally; structural tests do not prove
  mentoring quality. See `validation.md` and `acceptance-scenarios.md`.
- Verified local Markdown/image links in six documents. Icon SHA-256 before and
  after moving: `c51a919f7ecf9e1581184cbde6c445573c43f7390f4d14355ab80f6350b03b58`.
- `git check-ignore` confirms logs, `AGENTS.md`, `GAMER-SAM.md`, and `.loglm_agent`
  are excluded. No installed instructions were removed or modified.
- Simulated SHARE-1 review: Akira GO (development status, trial instructions and
  valid asset links); Rin GO (local/log exclusions, no new executable behavior);
  Kai GO (five tests, seven existing fault injections, unchanged PNG digest).
  Scope is the local documentation/asset mission only. Performance, recovery,
  and new logic mutation tests are inapplicable to this change.
- Next: user reauthenticates with `gh auth login -h github.com`; inspect remote
  state, review the immutable sharing candidate against applicable publication
  requirements, then create/push the authorized public development repository.
  Formal behavioral validation and release gates remain unmet; do not label the
  development source a formally approved release.
