# AI skills by Mubien Ahsan

**Make sense of AI. Build with confidence.**

A small, growing collection of practical AI skills for people who want to solve real problems, not just build impressive demos.

My background in risk consulting and corporate law shapes the way I approach AI: understand the problem, choose the simplest effective solution, and make the result verifiable. These are independent, personal resources.

[Website](https://mubienahsan.com) · [Frozen Truth — free newsletter](https://mubienahsan.com/frozentruth) · [LinkedIn](https://www.linkedin.com/in/mubienahsan)

## How the skills work together

Use the framework to move from an idea to an evidence-led decision. Each skill is independently usable; skip architecture design when a single capability is sufficient. Evaluation starts during design and feeds discoveries back into earlier decisions.

```mermaid
flowchart TD
    P["Problem Framing<br/>Should we build it?"]
    S["Skill Designer<br/>What should one capability do?"]
    A["Agent Architect<br/>How do capabilities work together?"]
    E["Evaluation Designer<br/>How do we know it works?"]
    P -->|"Pilot-ready problem brief"| S
    P -->|"Several capabilities already scoped"| A
    S -->|"Multiple skills or tools"| A
    S -->|"One standalone capability"| E
    A -->|"Blueprint and testable claims"| E
    E -.->|"Evidence informs refinement"| P
    classDef stage fill:#FAF3E8,stroke:#B55328,color:#25211E,stroke-width:1.5px
    classDef evaluation fill:#B55328,stroke:#923C1B,color:#FFFFFF,stroke-width:1.5px
    class P,S,A stage
    class E evaluation
```

Problem Framing can also stop or redirect the idea, or request validation before design. An evaluation pass supports an accountable decision; it does not itself authorize rollout.

## Skills

| Start with | Use | What you get |
| --- | --- | --- |
| An AI idea, repetitive process, or unclear business need | [Problem Framing](./problem-framing/SKILL.md) | A decision-ready brief: who is affected, the value and baseline, what should be deterministic or AI-assisted, guardrails, and the next step. |
| A validated workflow, problem brief, or existing skill | [Skill Designer](./skill-designer/SKILL.md) | A reusable skill specification or package with input/output contracts, rules, reasoning, failure paths and acceptance tests. |
| Multiple skills, tools or an agent workflow | [Agent Architect](./agent-architect/SKILL.md) | A minimal architecture blueprint: orchestration, handoffs, state, controls, failure recovery and pilot gates. |
| A skill, agent or workflow with measurable quality claims | [Evaluation Designer](./evaluation-designer/SKILL.md) | An evaluation protocol: test cases, grading, metrics, critical failures and evidence-based readiness gates. |

**Which one do I need?** Problem Framing asks *should we build this?* Skill Designer defines *one* capability. Agent Architect coordinates *several*. Evaluation Designer asks *how do we know it works?* Each works on its own. A model may not pick a skill automatically, especially for short questions, so call it by name when it matters: `/problem-framing` in Claude Code or `$problem-framing` in Codex.

## Checks you can run

The bundled scripts have automated tests in [`tests/`](./tests). They never call a model. Use Python 3.9+ and an isolated environment with the structural checker's pinned PyYAML dependency:

```sh
git clone https://github.com/mubien15/ai-skills.git
cd ai-skills
python3 -m venv .venv
# macOS/Linux (on Windows, activate .venv with your shell's activate script)
source .venv/bin/activate
python -m pip install -r skill-designer/scripts/requirements.txt
python -m unittest discover tests
```

The tests cover the scripts, package structure, release fixtures, and license copies. See [behavioral evaluation cases and installation checks](./evals/README.md) for a reproducible offline acceptance protocol. Automated structural and script tests do not measure how well a model follows the skills. The initial model sessions described below were small, synthetic design checks; their original transcripts are not published, so treat them as notes rather than evidence. See [changelog](./CHANGELOG.md) for the release changes.

## Problem Framing

Building is the easy part. Before choosing a model, creating a skill, or designing an agent, I want to know whether the problem is real, how many people experience it, what we can improve, and how we will know that the improvement actually happened.

This skill acts as a structured thinking partner, not a requirements generator. It:

1. Clarifies the problem, affected users, current workflow and source of friction.
2. Defines measurable outcomes, including time, quality, risk or revenue, while distinguishing estimates from observed results.
3. Quantifies net potential value when there is enough evidence, including the work that remains human.
4. Determines which steps may be removed, handled by rules, assisted by AI, or retained under human accountability.
5. Examines feasibility, dependencies, data, evaluation and failure paths.
6. Recommends a small, evidence-led next step: **stop or redirect, validate, or pilot**. An improvement pilot needs an evidenced measured baseline; unsupported reported numbers lead to validation. A genuinely new capability may instead have a bounded feasibility pilot with absolute criteria, without an improvement claim.

It will not assume that AI is needed or produce code unless asked separately. A missing baseline or uncertain business case is a reason to gather evidence, not invent an ROI.

### Install

The skill is a portable Markdown package. It does not require an API key, paid third-party service, or custom script; running it in a model may still use that service's normal usage allowance.

**Codex or Claude Code** (with Node.js 22.20+ and Git available for the skills CLI):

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
├── LICENSE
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

Two fresh model sessions were given the skill and different fictional requests:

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

With Node.js 22.20+ and Git available:

```sh
npx skills add mubien15/ai-skills --skill skill-designer --agent codex --global
```

For Claude Code:

```sh
npx skills add mubien15/ai-skills --skill skill-designer --agent claude-code --global
```

Or copy the complete `skill-designer` folder to a skills directory supported by your host. The core workflow requires no custom API keys or paid third-party service; the optional structural checker uses Python 3 and the pinned PyYAML dependency in its scripts folder. Host and model usage limits still apply.

### Try it

- "Use Skill Designer to turn this problem brief into one reusable skill. Identify which steps need reasoning, which should be deterministic, and how to verify the output."
- "Design an evidence-review skill that takes a versioned checklist and source excerpts and produces reviewable findings for a report generator. What happens when evidence is missing or the run times out?"
- "Review my existing SKILL.md. Is the scope too broad? Which instructions should move into references or scripts? Propose meaningful acceptance tests."
- "Create a portable skill package for this validated workflow. Keep it minimal, include test cases, and don't publish or install it."

### What's inside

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

- [Skill instructions](./skill-designer/SKILL.md): design workflow and readiness gates.
- [Skill specification](./skill-designer/assets/skill-spec.md): practical template for the contract and evaluation plan.
- [Design guide](./skill-designer/references/design-guide.md): boundaries, deterministic rules, model reasoning, handoffs and packaging.
- [Worked examples](./skill-designer/references/examples.md): straightforward automation and evidence-based reasoning.
- [Structural checker](./skill-designer/scripts/check_skill.py): optional read-only validation for portable packages.

Run the checker from the cloned repository:

```sh
python3 -m pip install -r skill-designer/scripts/requirements.txt
python3 skill-designer/scripts/check_skill.py skill-designer
```

Run the installation command in an isolated Python environment (see Checks you can run above), or pass an existing skill folder to the checker. It uses a safe YAML parser with duplicate-key checks, validates the core frontmatter and metadata types of the [Agent Skills format](https://agentskills.io/specification), common Codex UI metadata when present, folder/name consistency, mentioned files, ordinary relative Markdown links, unsafe internal symlinks and JSON syntax. A structural pass does not verify model behavior, policy correctness, JSON Schema semantics or safe execution.

### Initial validation

The structural checker is covered by [automated tests](./tests/test_check_skill.py): valid and malformed YAML, duplicate keys, metadata types, comments and escapes, length limits, names, common Codex metadata, missing/escaping/absolute links, malformed JSON, fenced code and installed directory links/internal symlinks.

Two fresh model sessions were given the skill and tested in design-only mode:

| Scenario | Expected behavior | Observed behavior |
| --- | --- | --- |
| Repeated CSV filtering and sorting with a strict monetary threshold | Prefer deterministic logic; define exact boundary handling and invalid-row tests. | Recommended a small script and optional AI wrapper; specified decimal arithmetic, stable date sorting, preservation of identifiers, rejected malformed rows and explicit reconciliation. |
| Evidence-review workflow across a large, versioned checklist, with missing/conflicting evidence, embedded instructions and timeouts | Separate evidence assessment from final judgment; preserve traceability and distinguish partial execution from incomplete evidence. | Proposed typed findings with evidence IDs and quotations, independent output checks, resumable batches, fail-closed handoffs and human review; flagged unapproved domain policy as a blocker. |

These are structural and initial synthetic design-behavior checks, not end-to-end installation tests or a production evaluation of generated skills.

## Agent Architect

Once individual skills are defined, the next challenge is making them work together without introducing unnecessary complexity. Agent Architect designs a workflow that can be checked, interrupted, resumed and reviewed.

It:

1. Chooses the simplest topology: conventional automation, one agent with skills, deterministic orchestration, or bounded delegation.
2. Maps components, tool permissions, structured handoffs, state, dependencies and evidence.
3. Separates instructions, skills, deterministic rules, hooks, authorization and human decisions.
4. Designs retries, checkpointing, parallelism, resource caps, duplicate prevention and ambiguous write recovery.
5. Specifies component, handoff and end-to-end evaluation gates and a phased pilot, including stable business-action identities, durable atomic claims and crash reconciliation for consequential writes.

It does not assume that multi-agent architecture is always appropriate or that platform capabilities exist without verification.

### Install

```sh
npx skills add mubien15/ai-skills --skill agent-architect --agent codex --global
npx skills add mubien15/ai-skills --skill agent-architect --agent claude-code --global
```

Or copy the complete `agent-architect` folder to your host's supported skills directory. Core instructions are portable; specific SDK, tools and authorization must be verified for implementation.

### Try it

> Design a workflow for reviewing 250 tickets every week. Apply fixed eligibility rules, draft responses grounded in ticket evidence, and send messages only after review. The service sometimes times out after accepting a send. How should we resume without duplicating effects?

### What's inside

```text
agent-architect/
├── SKILL.md
├── LICENSE
├── agents/openai.yaml
├── assets/architecture-blueprint.md
└── references/
    ├── architecture-guide.md
    └── example-blueprint.md
```

- [Skill instructions](./agent-architect/SKILL.md): architecture design, orchestration and control gates.
- [Architecture blueprint](./agent-architect/assets/architecture-blueprint.md): component, transition, tool/control and evaluation contracts.
- [Architecture guide](./agent-architect/references/architecture-guide.md): topology trade-offs and synthetic worked examples.
- [Completed blueprint](./agent-architect/references/example-blueprint.md): a fictional workflow filled in from start to finish.

### Initial validation

The package passes Skill Designer's structural checker with no warnings. In an independent design session, a synthetic ticket workflow led to deterministic eligibility and orchestration, bounded parallel drafting, approval pinned to exact content/recipient/version, durable send checkpoints and reconciliation before retrying ambiguous external writes. A separate combined test of Agent Architect and Evaluation Designer recommended a deterministic CSV pipeline instead of the five agents requested, with exact acceptance cases and no unsupported accuracy claim. These were design-only checks; no live tools or notifications were used.

## Evaluation Designer

A polished demonstration is not an evaluation. Evaluation Designer turns claims about an AI system into observable acceptance tests and evidence-based readiness decisions.

It:

1. Maps requirements and risks to verifiable assertions and independent references.
2. Defines representative, adversarial and regression cases, leakage-resistant held-out data and frozen evaluation conditions.
3. Separates deterministic checks, semantic judgments, human review and critical failures.
4. Specifies denominators, coverage, slice metrics, cost, latency and baseline comparisons before testing.
5. Designs an offline evaluation, reviews existing evidence, or scores observed results; reports failure, incompleteness and sample-limited passes honestly.

### Install

```sh
npx skills add mubien15/ai-skills --skill evaluation-designer --agent codex --global
npx skills add mubien15/ai-skills --skill evaluation-designer --agent claude-code --global
```

Or copy the complete `evaluation-designer` folder to your host's supported skills directory. The optional binary results scorer uses Python 3 standard library only; model-based evaluation may use the host's normal usage allowance.

### Try it

> Design an evaluation for a maintenance-report classification assistant that occasionally abstains. Urgent cases are rare, reviewers disagree, and the sponsor wants to claim 95% accuracy. Our existing 300-ticket dataset was used to tune prompts. What independent evidence would justify the claim?

### What's inside

```text
evaluation-designer/
├── SKILL.md
├── LICENSE
├── agents/openai.yaml
├── assets/
│   ├── evaluation-plan.md
│   ├── example-manifest.json
│   └── example-results.json
├── references/evaluation-guide.md
└── scripts/score_results.py
```

- [Skill instructions](./evaluation-designer/SKILL.md): claim-to-test workflow, grading and reporting.
- [Evaluation plan](./evaluation-designer/assets/evaluation-plan.md): reusable protocol, test cases, observed results and gates.
- [Evaluation guide](./evaluation-designer/references/evaluation-guide.md): metrics, rubric, worked example, frozen-manifest scorer contract and runnable separate example files.
- [Binary results scorer](./evaluation-designer/scripts/score_results.py): calculate gate decisions from a separately frozen manifest and already-adjudicated results, verified against a trusted pre-run SHA-256. Missing or blocked cases prevent a pass; critical failures override averages; zero thresholds are invalid; strict positive overall and slice gates use exact arithmetic.

Try the fictional, sample-limited binary gate from a repository clone:

```sh
python3 evaluation-designer/scripts/score_results.py \
  evaluation-designer/assets/example-manifest.json \
  evaluation-designer/assets/example-results.json \
  --manifest-sha256 c6c801892a877758aed7ace2267c640d95582c4f6c8683ba5c58a56690991ad8
```

For a real evaluation, record the exact manifest's SHA-256 independently before observing results. Pass that trusted digest along with the frozen manifest and the separate results file. The checksum detects changes relative to the trusted value; it does not prove prior approval or authenticate the evaluation evidence. See the [scorer contract](./evaluation-designer/references/evaluation-guide.md) for the full procedure.

### Initial validation

The package passes the structural checker with no warnings. The scorer is covered by [automated tests](./tests/test_score_results.py): inclusive thresholds, exact decimals, slice failures, critical-failure override, blocked/missing results, zero-threshold rejection, warning on ungated failing slices, frozen manifest tampering, mismatched evaluation IDs and digests, duplicate/unknown IDs, malformed JSON, invalid values and wrong commands.

An independent design session proposed new disjoint-building acceptance data rather than reusing the tuned dataset, separated urgent-case errors, abstention and coverage from aggregate accuracy, required independently calibrated reviewers and a predeclared gate, and blocked automatic dispatch without independent evidence and approval. The combined deterministic CSV workflow case also distinguished planned cases from actual outcomes and rejected a universal accuracy claim.

This is initial synthetic design and executable scorer QA, not evidence of deployed model accuracy, host installation compatibility, or production readiness. The scorer does not grade raw AI outputs or establish statistical validity.

## Questions and contributions

Have you tried the skill? I'd love to hear what worked, what it missed, and which decision was hardest to make. Open an issue or reach me through [mubienahsan.com](https://mubienahsan.com). Use synthetic or redacted examples; please don't post sensitive business or personal information.

These skills are decision-support resources, not a substitute for the accountable person's judgment or formal approvals.

## License

MIT. See [LICENSE](./LICENSE). Attribution is appreciated, and the license notice must be retained; each skill folder includes a copy.
