# Design decisions and upcoming missions

## Scope of 0.1.0-dev

Start with a self-contained prompt distributed through loglm, then evaluate its behavior in real projects. A ChatGPT plugin, a custom execution platform, and a release automation service are outside this initial scope.

Key decisions:

- Use two modes: design and implementation. Research, validation, and review are activities within both modes.
- Assign three tech leads to product/architecture, security, and quality/operations. Describe reviewer independence accurately for the execution environment.
- Record the connection from version goals to acceptance criteria, small missions, and evidence to detect drift during automated coding.
- Consider Rust first for substantial new projects, choosing Go, Python, C++, or another language based on fit. Language selection and migration of existing code are separate decisions.
- Preserve the user's PQC requirement and disclose unsupported external dependencies. Distinguish application cryptography from distribution-platform support.
- Require unanimous NPC GO alongside candidate identity, CI evidence, and publication authorization. Technical enforcement belongs in the host or CI.
- Maintain documentation primarily in English. Add Japanese editions selectively when useful, link them to the English originals, and update them together. Conversations continue in the user's language.

## Mission sequence

| Mission | Completion evidence |
| --- | --- |
| M01 Standalone prompt and package validation | Package tests, loglm installation in a temporary directory, and content comparison |
| M02 Trial with a small local tool | Beginner-friendly demonstration, logs covering design through TDD and review, and scenario verdicts |
| M03 Improve an existing project | Baseline, regression tests, change scope, and renewed review records |
| M04 Exercise publication gates | Isolated tests for stale approvals, missing evidence, and duplicate publication |
| M05 Release 0.1.0 | All acceptance scenarios, three review perspectives, candidate and validation records, and a confirmed publication destination |
| M06 ChatGPT plugin | Incorporate lessons from M02–M04 while avoiding duplicated core instructions and version management |

Apply mutation testing first to important behavior in each target project. This package currently consists mainly of a prompt, so its automated tests cover the distribution contract. Add behavioral evaluation next, and apply TDD and implementation mutation testing when executable components are introduced.
