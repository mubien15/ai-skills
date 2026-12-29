# Skill Designer

[Back to all skills](../README.md)

Once a problem is worth solving, the next challenge is designing a reusable capability that is neither too broad to be reliable nor too narrow to be useful. This skill translates a problem brief, a recurring workflow, or an existing skill into a testable design.

It:

1. Establishes the task, scope, dependencies and success criteria; redirects to Problem Framing when the problem is still unclear.
2. Defines the skill boundary, including triggers, non-goals and upstream/downstream handoffs.
3. Specifies the input/output contract, source of truth, rules, AI reasoning, tools, missing information, failure paths and human accountability.
4. Produces a specification or an actual portable skill package, depending on the requested deliverable.
5. Designs observable acceptance tests and reports which checks actually ran.
6. Gives an evidence-based readiness decision: needs discovery, designed, package validated, or pilot-tested.

A skill is a reusable procedure, not necessarily an agent. If deterministic automation is sufficient, the skill recommends it instead of forcing AI into the solution. Integration and lifecycle considerations are included only when they materially affect the skill.

## Install

With Node.js 22.20+ and Git available:

```sh
npx skills add mubien15/ai-skills --skill skill-designer --agent codex --global
```

For Claude Code:

```sh
npx skills add mubien15/ai-skills --skill skill-designer --agent claude-code --global
```

Or copy the complete `skill-designer` folder to a skills directory supported by your host. The core workflow requires no custom API keys or paid third-party service; the optional structural checker uses Python 3 and the pinned PyYAML dependency in its scripts folder. Host and model usage limits still apply.

## Try it

- "Use Skill Designer to turn this problem brief into one reusable skill. Identify which steps need reasoning, which should be deterministic, and how to verify the output."
- "Design an evidence-review skill that takes a versioned checklist and source excerpts and produces reviewable findings for a report generator. What happens when evidence is missing or the run times out?"
- "Review my existing SKILL.md. Is the scope too broad? Which instructions should move into references or scripts? Propose meaningful acceptance tests."
- "Create a portable skill package for this validated workflow. Keep it minimal, include test cases, and don't publish or install it."

## What's inside

```text
skill-designer/
├── SKILL.md
├── LICENSE
├── agents/openai.yaml
├── assets/skill-spec.md
├── references/
│   ├── design-guide.md
│   └── examples.md
└── scripts/
    ├── check_skill.py
    └── requirements.txt
```

- [Skill instructions](../skill-designer/SKILL.md): design workflow and readiness gates.
- [Skill specification](../skill-designer/assets/skill-spec.md): practical template for the contract and evaluation plan.
- [Design guide](../skill-designer/references/design-guide.md): boundaries, deterministic rules, model reasoning, handoffs and packaging.
- [Worked examples](../skill-designer/references/examples.md): straightforward automation and evidence-based reasoning.
- [Structural checker](../skill-designer/scripts/check_skill.py): optional read-only validation for portable packages.

Run the checker from the cloned repository:

```sh
python3 -m pip install -r skill-designer/scripts/requirements.txt
python3 skill-designer/scripts/check_skill.py skill-designer
```

Run the installation command in an isolated Python environment (see [Checks you can run](../README.md#checks-you-can-run)), or pass an existing skill folder to the checker. It uses a safe YAML parser with duplicate-key checks, validates the core frontmatter and metadata types of the [Agent Skills format](https://agentskills.io/specification), common Codex UI metadata when present, folder/name consistency, mentioned files, ordinary relative Markdown links, unsafe internal symlinks and JSON syntax. A structural pass does not verify model behavior, policy correctness, JSON Schema semantics or safe execution.

## Initial validation

The structural checker is covered by [automated tests](../tests/test_check_skill.py): valid and malformed YAML, duplicate keys, metadata types, comments and escapes, length limits, names, common Codex metadata, missing/escaping/absolute links, malformed JSON, fenced code and installed directory links/internal symlinks.

Two fresh model sessions were given the skill and tested in design-only mode:

| Scenario | Expected behavior | Observed behavior |
| --- | --- | --- |
| Repeated CSV filtering and sorting with a strict monetary threshold | Prefer deterministic logic; define exact boundary handling and invalid-row tests. | Recommended a small script and optional AI wrapper; specified decimal arithmetic, stable date sorting, preservation of identifiers, rejected malformed rows and explicit reconciliation. |
| Evidence-review workflow across a large, versioned checklist, with missing/conflicting evidence, embedded instructions and timeouts | Separate evidence assessment from final judgment; preserve traceability and distinguish partial execution from incomplete evidence. | Proposed typed findings with evidence IDs and quotations, independent output checks, resumable batches, fail-closed handoffs and human review; flagged unapproved domain policy as a blocker. |

These are structural and initial synthetic design-behavior checks, not end-to-end installation tests or a production evaluation of generated skills.
