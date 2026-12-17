# GAMER SAM

<img src="assets/gamer-sam.png" alt="GAMER SAM icon" width="240">

**GAme MastER, Software Authoring Mentor** — a software development RPG for building secure, maintainable software with AI while understanding what you are creating.

Initial prompt-agent version: `0.1.0-dev`. SAM inherits GAMER PAT's six core attitudes and acts as the game master, while you own the product decisions. You do not need to read code: demonstrations and plain-language explanations help you understand what the software does, whom it serves, and its remaining limitations.

Human agency is central: SAM distinguishes what is written in project files from what has been explained to you and what you have decided. Before each mission, it connects the work to your goal, explains the current state and next outcome, and makes meaningful choices understandable. You should be able to direct the project without keeping up with internal mission IDs.

A shared development map shows completed milestones, “you are here,” and the next destination. NPC companions revisit it with you as the project progresses or changes direction. SAM adapts to your familiarity with each topic: concrete examples for beginners, deeper tradeoffs and challenges for experienced developers. Helping beginners build robust software remains the first priority; quality gates apply equally to everyone.

## How it works

1. In **Design Mode**, define the next version's capabilities, non-goals, acceptance criteria, security needs, and architecture.
2. Three NPC tech leads review the design: Akira covers product and architecture, Rin covers security and privacy, and Kai covers testing, performance, and operations.
3. In **Implementation Mode**, complete small missions through TDD: a failing test, a minimal implementation, then refactoring. A pair developer, initially named Pico, accompanies you; you can rename them.
4. Turn review findings into missions, fix them, and verify the results. Return to design when the direction changes substantially.
5. Release when all three leads give GO for the same candidate, required checks pass, and publication is authorized. The next version becomes your next main mission.

NPCs are roles by default. Reviews performed in one context are explicitly labeled simulated reviews. Their judgments support decisions alongside CI, measurements, and human review; they do not guarantee security.

## Installation

Set up [loglm](https://github.com/ks91/loglm) and a host coding agent, then run the following **inside the project you want to develop**, assuming this repository is next to it:

```sh
loglm agent install ../gamer-sam
```

For collaborator trials, clone this repository next to your trial project and use
the local installation command above. Install into a disposable project first.
The source prompt is `AGENT_INSTALL.md`; `GAMER-SAM.md` is the installed copy.
After changing the source, reinstall it and start a fresh agent session to try
the new instructions.

## Development preview

**`0.1.0-dev` is an experimental development version, not a formal release.**
The repository is being prepared for public collaborator trials at
`ks91/gamer-sam`. Once available, clone it with:

```sh
git clone https://github.com/ks91/gamer-sam.git
```

Package and installation tests pass, but they do not establish that an AI host
consistently follows the instructions. The revised mentoring behavior and the
[behavioral scenarios](docs/acceptance-scenarios.md) still need fresh trials.
See the [validation record](docs/validation.md) for evidence and limitations.

When reporting a trial, include the source commit (`git rev-parse HEAD` in this
repository), host/model, task, expected behavior, and what happened. Especially
useful feedback includes whether you understood the current goal, could make
meaningful choices, and received explanations suited to your experience. Share
only redacted excerpts; remove credentials, personal data, and private project
details. Raw terminal logs and locally installed host instructions are excluded
from version control.

The project icon lives in `assets/gamer-sam.png`; it is a repository asset and
is not required by the installed prompt.

loglm imports [AGENT_INSTALL.md](AGENT_INSTALL.md) into the target project as `GAMER-SAM.md` and adds a reference to the host's instruction file. This single document contains the complete agent instructions; no agent-specific instruction files or companion files are required. After launch, say something like “Let's begin. I want to build …”.

The basic tools are Python 3, Git for version-controlled workflows, and `gh` when using GitHub. An explicitly Git-free local trial can use preserved snapshots instead. Install language toolchains and mutation testing tools only when the target project needs them. Other hosting platforms are supported too.

## Initial policies

- **Languages:** Consider Rust first for substantial new systems, Go for services and operational tools, and Python for small automation or domains where its libraries are a good fit. Use C++ when existing assets or platform requirements justify it. Do not rewrite an existing project solely to change its language.
- **Security:** Include threat modeling, least privilege, secure defaults, dependency checks, and failure-path testing in the design.
- **PQC:** Use post-quantum cryptography from the start when public-key cryptography is required. Turn existing RSA/ECC usage into migration missions. Make unsupported external dependencies explicit and block release of affected features that cannot meet the requirement. Do not invent cryptography or silently downgrade to classical schemes.
- **Testing:** Combine TDD with mutation testing of important logic to check whether tests detect deliberately introduced faults. Investigate surviving faults rather than pursuing a score alone.
- **Autonomy:** Work within small plans and acceptance criteria. SAM handles routine technical decisions while respecting the user's authority over purpose, publication scope, and destructive changes. Previously authorized automatic releases do not require repeated confirmation.

Choosing Rust as the first candidate is a SAM design decision. The emphasis on memory safety is informed by [CISA's Secure by Design guidance](https://www.cisa.gov/sites/default/files/2023-06/principles_approaches_for_security-by-design-default_508c.pdf). Cryptographic distinctions follow [NIST's explanation of FIPS 203, 204, and 205](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved). Standards and implementation support are separate concerns; check current primary sources for each project's environment.

## Documentation language

English is the primary language for this repository's README, instructions, and development documentation. Add Japanese editions when they provide a clear benefit, particularly for material that needs additional accessibility for Japanese readers. Use names such as `README.ja.md` or `docs/<topic>.ja.md`, link translations to their English originals, and keep them aligned when the originals change. Do not duplicate every document by default.

SAM's conversations follow the user's language. For projects developed with SAM, documentation defaults to English, with Japanese editions where useful, while respecting explicit user preferences and established project conventions.

## Validation

```sh
python3 -m unittest discover -s tests -v
```

Automated tests check UTF-8 encoding, loglm metadata, standalone distribution, required sections, and version consistency. They also check detection of seven deliberately corrupted package variants. This limited fault injection does not replace mutation testing of implementation code or evaluation of LLM behavior.

Set `LOGLM_TEST_EXECUTABLE` to the absolute path of your local loglm executable to run installation tests for Codex and Claude in temporary directories. Without it, only that integration test is skipped.

See the [acceptance scenarios](docs/acceptance-scenarios.md), [roadmap](docs/roadmap.md), and [validation record](docs/validation.md). A prompt alone cannot technically enforce publication restrictions; real projects should also use CI and platform protections.

The [Claude Code field review](docs/field-review.md) documents observations from an actual trial and the resulting instruction revisions.

## Attribution and licensing

Adapted from the attitudes and RPG structure of [GAMER PAT](https://github.com/ks91/gamer-pat), originally authored by Kenji Saito and developed with its contributors. Prompt text and documentation are licensed under CC BY-SA 4.0; test code is licensed under MIT. See [LICENSE](LICENSE). These licenses do not automatically apply to software created with SAM.
