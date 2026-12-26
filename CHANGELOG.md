# Changelog

## Unreleased — proposed 1.0.0

Release-preparation changes for the framework and portable skill packages.

- Added the framework diagram, clarified skill activation boundaries and documented the handoffs and feedback loop.
- Problem Framing: differentiate measurable improvement from a justified novel feasibility experiment; distinguish substantiated measurements from unsupported claims.
- Skill Designer: replace partial YAML parsing with safe YAML validation, duplicate-key rejection, correct metadata types, common Codex metadata checks and explicit checker dependency; accept the explicitly selected installed-directory link while rejecting internal symlinks.
- Agent Architect: specify stable logical action IDs, durable atomic in-flight claims, crash recovery, reconciliation before retry or replacement, and new adversarial acceptance scenarios.
- Evaluation Designer: use separate versioned manifest and results documents, match a separately retained pre-run SHA-256, reject zero acceptance thresholds, preserve incomplete and critical-failure gates, and include runnable fictional examples.
- Evaluation Designer: state in plain words what a matching checksum does and does not show, and record a repeat of the behavioral smoke check.
- Expand automated regression tests and add a GitHub Actions QA workflow, repeatable behavioral test cases and a host installation/invocation checklist.

**Scorer migration:** the previous single JSON results command is replaced by a frozen manifest, separate results file and independently recorded `--manifest-sha256` argument. Previous combined files must be intentionally migrated before a new evaluation, not rehashed after observing results.
