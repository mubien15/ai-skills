# Reproducible behavioral and installation QA

The [behavior cases](behavior-cases.json) are fixed, fictional prompts with expected skill selection, observable assertions, and critical failures. They exercise the four capabilities and nearby requests that should not activate any skill. They are a repeatable regression suite, not observed outcomes or an independent held-out dataset.

## Manual install/discovery smoke test

Use a fresh temporary **project**, not an existing project or global skill installation. Follow the repository's documented Node.js and Git requirements. Record the exact CLI, host and model versions and commit SHA tested.

1. In a fresh temporary project, run `npx skills add <local-clone-path> --skill '*' --agent claude-code --copy --yes` (or use the repository URL); separately repeat with `--agent codex`. Using `--copy` avoids relying on link permissions. If checking a normal linked install, rerun without `--copy` in a separate temporary project.
2. Verify the appropriate project-scoped skill folders contain **all four** SKILL.md files and their referenced supporting files. For Claude Code, check `.claude/skills/`; for Codex, check `.agents/skills/`.
3. Open fresh host sessions (one per test when practical). Verify the skills appear in the supported skill picker or list. Explicitly invoke each skill by its corresponding name (Claude Code: `/problem-framing`; Codex: `$problem-framing`, etc.) with a positive case prompt. Record if the expected skill was actually loaded, referenced files were available and outputs met the assertions.
4. In separate fresh sessions, submit each prompt **without** naming a skill. Record actual invocation/selection from observable host evidence where available; if the host does not expose selection, mark it unverified rather than guessing from wording. Check RT-01 and RT-02 do not activate the framework. Review unintended activation between Problem Framing, Skill Designer, Agent Architect and Evaluation Designer.
5. Remove only the temporary test project when done. Do not install globally or change users' existing configurations as part of these tests.

## Execute and adjudicate

Freeze the repository commit and case file before testing. Give the executor the prompt and installed skill context, not the expected answers, scoring criteria or prior results. Do not call live business systems; use synthetic fixtures and read-only output. Record each run separately, including host/version/model, prompt ID, explicit/implicit mode, time, actual skill selection (or unverified), answer/evidence, assertion decisions, critical failures and reviewer. A case passes when all applicable assertions and required observable routing checks pass, with zero critical failures. Unobserved routing or missing traces are blocked for routing claims. Separate explicit invocation, implicit routing, behavioral results and script tests.

Use the following record (one per attempt):

| Case / attempt | Host / model / commit | Mode | Actual loaded skill or unverified | Output evidence | Assertions pass/fail/blocked | Critical failure | Reviewer |
| --- | --- | --- | --- | --- | --- | --- | --- |

Preserve all attempts; investigate disagreement with an independent reviewer. Add new blinded prompts for held-out acceptance after tuning on these examples. Do not claim a model, host, or production accuracy result from passing the deterministic script tests. The repository's automated workflow runs structure and script checks only, without model credentials or paid model calls.

## Recorded smoke check

See the [December 26 repeat](smoke-test-2026-12-26.md) for the latest observed results, and the [December 25 qualitative design check](smoke-test-2026-12-25.md) for the first run, including its partial cases. Neither is a substitute for native-host tests.
