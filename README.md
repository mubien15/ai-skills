# AI skills by Mubien Ahsan

**Make sense of AI. Build with confidence.**

A small, growing collection of practical AI skills for people who want to solve real problems, not just build impressive demos.

My background in risk consulting and corporate law shapes the way I approach AI: understand the problem, choose the simplest effective solution, and make the result verifiable. These are independent, personal resources.

[Website](https://mubienahsan.com) · [Frozen Truth — free newsletter](https://mubienahsan.com/frozentruth) · [LinkedIn](https://www.linkedin.com/in/mubienahsan)

## Skills

| Start with | Use | What you get |
| --- | --- | --- |
| An AI idea, repetitive process, or unclear business need | [Problem Framing](./problem-framing/SKILL.md) | A decision-ready brief: who is affected, the value and baseline, what should be deterministic or AI-assisted, guardrails, and the next step. |
| A validated workflow, problem brief, or existing skill | [Skill Designer](./skill-designer/SKILL.md) | A reusable skill specification or package with input/output contracts, rules, reasoning, failure paths and acceptance tests. |

## Problem Framing

Building is the easy part. Before choosing a model, creating a skill, or designing an agent, I want to know whether the problem is real, how many people experience it, what we can improve, and how we will know that the improvement actually happened.

This skill acts as a structured thinking partner, not a requirements generator. It:

1. Clarifies the problem, affected users, current workflow and source of friction.
2. Defines measurable outcomes, including time, quality, risk or revenue, while distinguishing estimates from observed results.
3. Quantifies net potential value when there is enough evidence, including the work that remains human.
4. Determines which steps may be removed, handled by rules, assisted by AI, or retained under human accountability.
5. Examines feasibility, dependencies, data, evaluation and failure paths.
6. Recommends a small, evidence-led next step: **stop or redirect, validate, or pilot**.

It will not assume that AI is needed or produce code unless asked separately. A missing baseline or uncertain business case is a reason to gather evidence, not invent an ROI.

### Install

The skill is a portable Markdown package. It does not require an API key, paid third-party service, or custom script; running it in a model may still use that service's normal usage allowance.

**Codex or Claude Code** (with Node.js and Git available):

```sh
npx skills add mubien15/ai-skills --skill problem-framing --agent codex --global
```

For Claude Code, change the agent argument:

```sh
npx skills add mubien15/ai-skills --skill problem-framing --agent claude-code --global
```

Or clone this repository and copy the complete `problem-framing` folder to the skills directory supported by your installed agent (for example, `~/.claude/skills/` for Claude Code, or `~/.agents/skills/` for Codex). Use a new session if necessary for skill discovery. The folder structure and relative links must stay intact.

For an environment without an installable skill directory, add the files inside `problem-framing/` to a project or conversation context and ask the model to follow `SKILL.md` and its references.

### Try it

In Codex:

> Use $problem-framing to evaluate an AI agent that reviews customer onboarding documents. We process about 160 packets a month, each one takes 12 minutes today, and a person would still need to verify the output. What should I measure, and is it worth building?

In Claude Code, invoke `/problem-framing` with a similar description.

Try a harder case:

> We need AI to automatically check fixed fields in a spreadsheet. Can you challenge the idea and tell me whether there is a simpler approach?

### Example outcome

A proposed document review tool saves an estimated six staff minutes on each of 160 monthly cases, or 16 hours of gross staff capacity per month **before** ongoing maintenance and model costs, if all eligible cases use it. We still need to confirm the baseline, eligible volume, adoption and whether ordinary structured-form validation would solve most of the issue.

**Recommendation: Validate first.** Inspect a representative sample and measure the baseline before designing a pilot.

This is a fictional illustration, not a measured business result. See [worked examples](./problem-framing/references/examples.md) for the full reasoning and [the blank problem brief](./problem-framing/assets/problem-brief.md) for the output format.

### What's inside

```text
problem-framing/
├── SKILL.md
├── agents/openai.yaml
├── assets/problem-brief.md
└── references/
    ├── value-and-decision.md
    └── examples.md
```

- [Skill instructions](./problem-framing/SKILL.md): core workflow and decision gates.
- [Value and decision guide](./problem-framing/references/value-and-decision.md): net effort, evidence quality, alternatives and testing.
- [Problem brief](./problem-framing/assets/problem-brief.md): a reusable template.
- [Worked examples](./problem-framing/references/examples.md): synthetic cases covering uncertain value, a rule-only workflow and consequential low-volume work.

### Initial validation

The skill definition passed its structural validator. Two fresh model sessions were then given the skill and different fictional requests:

| Scenario | Expected behavior | Observed behavior |
| --- | --- | --- |
| AI customer support agent with unknown quality, reviewer effort, and disputed refunds | Calculate net time conditionally, distinguish model latency from staff effort, and recommend validation rather than premature automatic closure. | Recommended validation, estimated staff capacity under different eligibility assumptions, excluded disputed refunds from automated closure, and proposed baseline and quality checks. |
| Spreadsheet-to-project reminders with fixed inputs and dates | Identify deterministic automation as the simpler route, avoid assuming unproven pain, and estimate value only with labeled assumptions. | Recommended redirecting to rules and conventional automation, proposed duplicate/error checks, and labeled potential savings illustrative. |

These are initial behavior checks on synthetic tasks, not comprehensive evaluation, production validation, or proof of real-world ROI.

## Skill Designer

Once a problem is worth solving, the next challenge is designing a reusable capability that is neither too broad to be reliable nor too narrow to be useful. This skill translates a problem brief, a recurring workflow, or an existing skill into a testable design.

It:

1. Establishes the task, scope, dependencies and success criteria; redirects to Problem Framing when the problem is still unclear.
2. Defines the skill boundary, including triggers, non-goals and upstream/downstream handoffs.
3. Specifies the input/output contract, source of truth, rules, AI reasoning, tools, missing information, failure paths and human accountability.
4. Produces a specification or an actual portable skill package, depending on the requested deliverable.
5. Designs observable acceptance tests and reports which checks actually ran.
6. Gives an evidence-based readiness decision: needs discovery, designed, package validated, or pilot-tested.

A skill is a reusable procedure, not necessarily an agent. If deterministic automation is sufficient, the skill recommends it instead of forcing AI into the solution. Integration and lifecycle considerations are included only when they materially affect the skill.

### Install

With Node.js and Git available:

```sh
npx skills add mubien15/ai-skills --skill skill-designer --agent codex --global
```

For Claude Code:

```sh
npx skills add mubien15/ai-skills --skill skill-designer --agent claude-code --global
```

Or copy the complete `skill-designer` folder to a skills directory supported by your host. The core workflow requires no custom API keys or paid third-party service; the optional structural checker uses Python 3's standard library. Host and model usage limits still apply.

### Try it

- "Use Skill Designer to turn this problem brief into one reusable skill. Identify which steps need reasoning, which should be deterministic, and how to verify the output."
- "Design an evidence-review skill that takes a versioned checklist and source excerpts and produces reviewable findings for a report generator. What happens when evidence is missing or the run times out?"
- "Review my existing SKILL.md. Is the scope too broad? Which instructions should move into references or scripts? Propose meaningful acceptance tests."
- "Create a portable skill package for this validated workflow. Keep it minimal, include test cases, and don't publish or install it."

### What's inside

```text
skill-designer/
├── SKILL.md
├── agents/openai.yaml
├── assets/skill-spec.md
├── references/
│   ├── design-guide.md
│   └── examples.md
└── scripts/check_skill.py
```

- [Skill instructions](./skill-designer/SKILL.md): design workflow and readiness gates.
- [Skill specification](./skill-designer/assets/skill-spec.md): practical template for the contract and evaluation plan.
- [Design guide](./skill-designer/references/design-guide.md): boundaries, deterministic rules, model reasoning, handoffs and packaging.
- [Worked examples](./skill-designer/references/examples.md): straightforward automation and evidence-based reasoning.
- [Structural checker](./skill-designer/scripts/check_skill.py): optional read-only validation for portable packages.

Run the checker from the cloned repository:

```sh
python3 skill-designer/scripts/check_skill.py skill-designer
```

Or pass the folder of a skill you have created. It checks a documented subset of portable frontmatter, folder/name consistency, ordinary relative Markdown links, unsafe linked paths, symlinks and JSON syntax. A structural pass does not verify model behavior, policy correctness, JSON Schema semantics or safe execution.

### Initial validation

The skill passed the bundled skill validator and its own structural checker. Twelve synthetic checker fixtures returned the expected outcomes, covering valid packages, invalid or duplicate frontmatter, mismatched names, missing/escaping/absolute links, malformed JSON, fenced code and symlink errors (including a cyclic link).

Two fresh model sessions were given the skill and tested in design-only mode:

| Scenario | Expected behavior | Observed behavior |
| --- | --- | --- |
| Repeated CSV filtering and sorting with a strict monetary threshold | Prefer deterministic logic; define exact boundary handling and invalid-row tests. | Recommended a small script and optional AI wrapper; specified decimal arithmetic, stable date sorting, preservation of identifiers, rejected malformed rows and explicit reconciliation. |
| Evidence-review workflow across a large, versioned checklist, with missing/conflicting evidence, embedded instructions and timeouts | Separate evidence assessment from final judgment; preserve traceability and distinguish partial execution from incomplete evidence. | Proposed typed findings with evidence IDs and quotations, independent output checks, resumable batches, fail-closed handoffs and human review; flagged unapproved domain policy as a blocker. |

These are structural and initial synthetic design-behavior checks, not end-to-end installation tests or a production evaluation of generated skills.

## Questions and contributions

Have you tried the skill? I'd love to hear what worked, what it missed, and which decision was hardest to make. Open an issue or reach me through [mubienahsan.com](https://mubienahsan.com). Use synthetic or redacted examples; please don't post sensitive business or personal information.

These skills are decision-support resources, not a substitute for the accountable person's judgment or formal approvals.

## License

MIT. See [LICENSE](./LICENSE). Attribution is appreciated, and the license notice must be retained.
