# Agent Architect

[Back to all skills](../README.md)

Once individual skills are defined, the next challenge is making them work together without introducing unnecessary complexity. Agent Architect designs a workflow that can be checked, interrupted, resumed and reviewed.

It:

1. Chooses the simplest topology: conventional automation, one agent with skills, deterministic orchestration, or bounded delegation.
2. Maps components, tool permissions, structured handoffs, state, dependencies and evidence.
3. Separates instructions, skills, deterministic rules, hooks, authorization and human decisions.
4. Designs retries, checkpointing, parallelism, resource caps, duplicate prevention and ambiguous write recovery.
5. Specifies component, handoff and end-to-end evaluation gates and a phased pilot, including stable business-action identities, durable atomic claims and crash reconciliation for consequential writes.

It does not assume that multi-agent architecture is always appropriate or that platform capabilities exist without verification.

## Install

```sh
npx skills add mubien15/ai-skills --skill agent-architect --agent codex --global
npx skills add mubien15/ai-skills --skill agent-architect --agent claude-code --global
```

Or copy the complete `agent-architect` folder to your host's supported skills directory. Core instructions are portable; specific SDK, tools and authorization must be verified for implementation.

## Try it

> Design a workflow for reviewing 250 tickets every week. Apply fixed eligibility rules, draft responses grounded in ticket evidence, and send messages only after review. The service sometimes times out after accepting a send. How should we resume without duplicating effects?

## What's inside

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

- [Skill instructions](../agent-architect/SKILL.md): architecture design, orchestration and control gates.
- [Architecture blueprint](../agent-architect/assets/architecture-blueprint.md): component, transition, tool/control and evaluation contracts.
- [Architecture guide](../agent-architect/references/architecture-guide.md): topology trade-offs and synthetic worked examples.
- [Completed blueprint](../agent-architect/references/example-blueprint.md): a fictional workflow filled in from start to finish.

## Initial validation

The package passes Skill Designer's structural checker with no warnings. In an independent design session, a synthetic ticket workflow led to deterministic eligibility and orchestration, bounded parallel drafting, approval pinned to exact content/recipient/version, durable send checkpoints and reconciliation before retrying ambiguous external writes. A separate combined test of Agent Architect and Evaluation Designer recommended a deterministic CSV pipeline instead of the five agents requested, with exact acceptance cases and no unsupported accuracy claim. These were design-only checks; no live tools or notifications were used.
