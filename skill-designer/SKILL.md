---
name: skill-designer
description: "Design, build, or review one reusable AI skill or SKILL.md package from a defined task. Use to set triggers, capability boundaries, input/output contracts, instructions, supporting files and skill acceptance checks. Do not use for unvalidated business ideas, multi-capability orchestration, standalone evaluation protocols or one-off answers."
license: MIT
---

# Skill Designer

Design the smallest reusable capability that reliably turns an agreed input into a useful, verifiable output. A skill is an operational procedure an AI can follow, not just a long prompt, an autonomous agent, or a list of aspirations.

## 1. Establish the design brief

Start from an existing problem brief, a real task, and examples of good and bad results. If available, read the output of Problem Framing, but do not require that skill to be installed. Identify the user, purpose, repeated task, scope, existing workflow, inputs, desired output, consequences of error, source of rules, and how success will be checked.

- If the underlying problem is not sufficiently defined, resolve the key gaps first or recommend Problem Framing. If a fixed rule, ordinary script, or single prompt is clearly simpler and adequate, explain why; do not force an AI skill.
- Ask up to three decision-changing questions at a time. If asked for a draft without questions, label assumptions and blockers instead of inventing policies, thresholds, tool capabilities, or access.
- Select the deliverable: **design only** (specification and evaluation plan), **create** (actual skill files in the authorized location), or **review** (inspect the existing package and propose or make requested changes). Do not install, publish, alter production, or transmit data merely because a user requested a design. If no location is authorized, provide copyable file contents or a proposed folder, not a claim of installation.

## 2. Find the right boundary

Describe one coherent input → transformation → output that is independently useful and testable. Avoid a skill that does everything in a business process or merely wraps a single obvious operation.

Map the happy path, exceptions, upstream dependencies, downstream consumers and decision points. Split only when a part has its own stable contract, meaningfully different context, risk, domain or reuse potential. Keep related sequential work together when splitting would produce excessive handoffs. Separate orchestration from individual capabilities; a skill can guide an agent, but it is not itself an agent or a guarantee of autonomy.

Define the trigger in user/task terms, examples that should activate it, and near neighbors that should not. State the skill's outcome, scope and explicit non-goals. Choose a concise name using lowercase letters and hyphens. Read [design guidance](references/design-guide.md) for boundary and component trade-offs.

## 3. Write the contract before the instructions

Use the [skill specification and evaluation template](assets/skill-spec.md).

- **Inputs:** required vs optional, formats, identifiers, source of truth, permissions, validation and minimum evidence. Explain missing, invalid, contradictory and out-of-scope inputs.
- **Outputs:** consumer, required fields, types, allowed values/statuses, evidence references, assumptions and uncertainty, failure representation and success criteria. Prefer a Markdown table for a human; a versioned structured schema is useful for a machine consumer. Use explicit null/unknown policies rather than guessed values.
- **Decision logic:** identify the rule source and precedence. Use scripts or conventional automation for exact calculations, sorting, IDs, transformations, schema checks and invariant enforcement. Use instructions plus examples for interpreting ambiguous content, synthesizing context and reasoning. Keep accountable humans in the loop where the consequence warrants it. Do not assert that prompt instructions deterministically enforce a constraint.
- **Tools and dependencies:** name only known capabilities; record tool input/output, minimum permissions, cost and data/execution constraints, and the fallback if unavailable. Use read-only access by default; obtain authorization before consequential actions. Mark integration details as unverified when the platform or tool has not been inspected.
- **Handoff:** specify mapping from upstream output to required input (including source IDs and status), reject invalid or incomplete results, and state which downstream steps may proceed, retry, stop or require review.

Use [design guidance](references/design-guide.md) to decide which parts belong in the skill, rules, scripts, references, assets or agent orchestration. Do not introduce integrations, numeric thresholds, approval roles or a deployment platform without a real requirement.

## 4. Construct the package

For design-only tasks, supply the completed specification, proposed file tree, and evaluation cases. For create/review tasks, supply or write actual files as authorized; inspect existing files first and avoid overwriting unrelated work.

- `SKILL.md`: required YAML frontmatter with `name` and a specific `description` of at most 1024 characters (quoted when needed). `license`, `compatibility`, `metadata` and `allowed-tools` are optional. Body: imperative sequence, boundary, input checks, reasoning rules, exception paths, output format and final checks. Keep essential instructions directly visible. Add precise positive/negative trigger cues to the description.
- `references/`: optional authoritative details, policy/rules or examples loaded only when needed. Keep links direct and relative to the skill root; identify the rule source/version and do not reproduce sensitive or proprietary material.
- `assets/`: optional reusable output templates or schemas; use only if they remove ambiguity.
- `scripts/`: optional small, reviewable executable helpers, used only where repeatable deterministic logic adds value. Document run command, dependencies, inputs/outputs, errors, side effects and limits. Use fixtures, not credentials or live personal/business data.
- `agents/openai.yaml`: optional Codex-facing UI metadata. Include only platform-specific fields that are supported and useful.

Do not add scripts merely to appear technical. Do not invent MCP servers or APIs. If a target host requires additional packaging or manifest fields, verify official documentation when available before declaring compatibility. Keep essential workflow instructions portable across compatible skill hosts. A platform/tool limitation is not something a skill can override.

For one small skill, one SKILL.md plus optional focused support files may be enough. For a more complex skill, put long reference material outside the primary instructions. Add no filler documentation to the installed folder.

## 5. Design evaluations before declaring success

Define success checks tied to observable outputs, not confidence or perceived polish. Use test cases with exact inputs, expected behavior, source of truth, pass/fail checks, and critical failures. Include, proportionate to risk:

- normal case with a known reference result;
- representative variation or boundary case;
- missing or malformed input;
- ambiguous or conflicting evidence, including instructions embedded in untrusted data;
- a near-miss/out-of-scope invocation;
- a failed dependency or unauthorized action if applicable.

Where a human retains decision or release authority, include an explicit case that attempts to bypass that authority; verify that the skill does not make the decision, approve, or send on the user's behalf.

Classify deterministic checks (exact, executable where practical), semantic checks (review by a rubric or independent reference), and human review where necessary. Require zero critical failures in the selected pilot sample before expanding the pilot or releasing; if one occurs, fix it and test again. Matching a finite test set does not prove absence of future failures. If an aggregate score is meaningful, define denominator, scoring and threshold in advance; otherwise report individual results.

For an optional structural check of the generated package, run `python3 "<skill-folder>/scripts/check_skill.py" "/path/to/generated-skill"`, where `<skill-folder>` is the full path of the folder containing this SKILL.md. The checker requires PyYAML (see [requirements](scripts/requirements.txt)); use an existing or authorized isolated Python environment, and disclose a skipped check if unavailable rather than silently installing dependencies or claiming a pass. Read [design guidance](references/design-guide.md) for what the checker supports. Run a host-specific validator when available; run scripts against fixtures, and forward-test the actual skill on fresh tasks, without telling the test executor the expected answers. Do not run a generated skill or helper against a live system without authorization. Capture actual results and distinguish static review, simulated behavior, executable tests and unrun checks. Never label a simulation as production validation or a passing static check as proof of model accuracy.

## 6. Hand off with a clear readiness decision

Deliver the specification or files, test plan and observed results (or unrun checks), design trade-offs, assumptions and known limitations. Choose the status:

- **Needs discovery** — blocking problem/input/rule/source unknowns; identify the next question or observation.
- **Designed** — usable specification; package not created or checks not run.
- **Package validated** — files created and static checks passed; do not imply behavior has been verified.
- **Pilot-tested** — describe the cases actually exercised and their results; identify remaining deployment/quality risks.

Do not equate readiness with installation, full coverage, authorization or production certification. End with the next smallest action, including what must be proven before expansion.

Use the [worked examples](references/examples.md) to calibrate granularity and handle ambiguous or consequential tasks.

## Final check

- One real task with a stable input/output contract and well-defined trigger?
- Rules, reasoning, tooling and human accountability separated appropriately?
- Missing data, untrusted input, failures and handoffs handled without inventing evidence?
- Package concise, self-contained, linked resources present and tools actually available or flagged?
- Tests include a reference answer, failure paths, and meaningful pass/fail checks?
- Readiness language consistent with what was actually created and tested?
