# Claude Code field review — 2026-12-16

Reviewed the local trial transcript `loglm-claude-log-20261216-182524-pid14909.txt` from `test-sam3/logs`, decoded with loglm-decode into a temporary file. The task was a browser demo of perfect-play tic-tac-toe. The installed prompt was inspected alongside the transcript. Terminal redraws contain duplicated text, so repeated transcript fragments were not counted as separate incidents. Raw logs are not included in this repository.

After removing loglm's provenance line, the installed prompt exactly matched the pre-review source.

## Findings and changes

| Observation | Instruction change |
| --- | --- |
| English progress reports and milestone summaries appeared during Japanese conversation. After the user corrected this at M5, the completion summary reverted to English and needed another correction. | Replace the generic language reminder with a whole-reply check covering progress, NPCs, and summaries. Separate conversation, documentation, and UI language. |
| After “Git is unnecessary,” the agent ran `rm -rf .git .gitignore`. It had checked that the newly initialized repository had no commits, but the request did not ask for deletion. | Distinguish stopping use from deleting state. Allow snapshot/digest identity for Git-free local trials without bypassing Git-hosted publication requirements. |
| M3 and M4 ended with requests to proceed to the next already planned mission; the earlier commit question was repeated within one response. | Continue authorized missions automatically; ask only at actual decision, permission, blocker, or feedback boundaries. |
| Mutation checks exposed verdict conditions that normal agreeing computations never challenged. Inconsistent inputs eventually caught the faults. | Explicitly test disagreement, empty evidence, and negative verdicts. Preserve the prohibition on weakening gates to make tests pass. |
| A mutant skipping position deduplication was called equivalent because it changed speed but not results. The visible log does not establish a performance-contract check for that classification. | Require equivalence judgments to consider relevant performance/resource behavior, or retain uncertainty. |
| Real Chrome interaction checks, screenshots, and four UI fault injections provided useful evidence beyond logic tests. | Require scenario-first UI validation in a real browser when available, with visual/accessibility checks and explicit gaps. |
| The chat announced design GO after implementing rules; the terminal excerpts do not expose enough of the design document to establish when verdicts were recorded. | Clarify that design verdicts must be recorded before implementation; do not claim a proven violation from incomplete excerpts. |
| Kickoff and milestone reports repeated tables, mission descriptions, lessons, and meta-observations. | Keep chat to outcome, evidence, next action, and at most one lesson; store detailed records in the project. |

The transcript's self-diagnosis that SAM requires a commit after every mission is not supported by the inspected instructions. No such requirement was added. Likewise, do not generalize the verdict example into “cross-check failures can never be tested normally”; fault injection, integration tests, or a testable decision boundary can provide suitable evidence.

## Compression and validation

Rewrote existing sections rather than appending a new troubleshooting section. Consolidated repeated explanations of user ownership, plain-language teaching, progress reporting, candidate identity, and publication. Shortened tool recommendations, setup, and mode descriptions while retaining all six PAT attitudes, review evidence, TDD, mutation analysis, security/PQC, and release gates.

Instruction size: **24,527 → 19,918 UTF-8 bytes (18.8% smaller)**; **3,428 → 2,651 whitespace-separated words (22.7% fewer)**. These are file/word measurements, not model token counts. Detailed trial analysis stays here and is not part of the installed prompt.

After revision, all five package/integration tests passed, including local loglm installation for Codex and Claude. Local documentation links also passed validation. The development version remains `0.1.0-dev`; no release was made.

Added S19–S25 as behavioral regression scenarios. The transcript demonstrates useful trial behavior and failure cases for the previous prompt; it does not validate the revised prompt. Package and installation tests are structural checks, not evidence that the language or autonomy problems are fixed. A fresh Claude Code trial should exercise these scenarios next.
