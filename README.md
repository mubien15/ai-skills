# AI skills by Mubien Ahsan

**Make sense of AI. Build with confidence.**

Four skills that take an AI idea from "should we build this?" to "how do we know it works?". They are for people who want to solve real problems, not just build impressive demos.

| Start with | Use | What you get |
| --- | --- | --- |
| An AI idea, repetitive process, or unclear business need | [**Problem Framing**](./docs/problem-framing.md) | A decision-ready brief: who is affected, what it is worth, and whether to stop, validate or pilot. |
| A validated workflow, problem brief, or existing skill | [**Skill Designer**](./docs/skill-designer.md) | A reusable skill with clear inputs, outputs, rules, failure paths and acceptance tests. |
| Multiple skills, tools or an agent workflow | [**Agent Architect**](./docs/agent-architect.md) | A minimal blueprint: orchestration, handoffs, controls and failure recovery. |
| A skill, agent or workflow with quality claims | [**Evaluation Designer**](./docs/evaluation-designer.md) | An evaluation plan: test cases, grading, critical failures and readiness gates. |

Each one works on its own.

## Install

With Node.js 22.20+ and Git installed, run this for Claude Code:

```sh
npx skills add mubien15/ai-skills --skill problem-framing --agent claude-code --global
```

For Codex, change `claude-code` to `codex`. For another skill, change `problem-framing` to `skill-designer`, `agent-architect` or `evaluation-designer`. Without the command line, add the files of one skill folder to a project or conversation and ask the model to follow `SKILL.md`.

## Try it

Open a new session and paste this:

> /problem-framing We want an AI agent that reviews customer onboarding documents. We process about 160 packets a month, each one takes 12 minutes today, and a person would still need to verify the output. What should I measure, and is it worth building?

You get a recommendation to stop, validate or pilot, and the reasons for it. The skill's page has [a worked example](./docs/problem-framing.md). In Codex, write `$problem-framing` instead of `/problem-framing`. Call a skill by its name, because a model may not pick it by itself.

## Good to know

- **Cost:** the skills are free and need no API key. Your AI service's normal usage limits apply.
- **Evidence:** the scripts have automated tests. How well a model follows the skills has only been checked in a few small sessions with made-up tasks, which each skill's page describes.
- **Limits:** the skills support a decision. They do not replace the judgment of the person who is accountable for it.

## How the skills work together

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

Problem Framing can also stop or redirect the idea, or request validation before design. Skip Agent Architect when one capability is enough. Evaluation starts during design and feeds what it finds back into earlier decisions. It does not itself authorize a rollout.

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

The tests cover the scripts, package structure, release fixtures, and license copies. See [behavioral evaluation cases and installation checks](./evals/README.md) for a reproducible offline acceptance protocol. Automated structural and script tests do not measure how well a model follows the skills. The initial model sessions described on each skill's page were small, synthetic design checks; their original transcripts are not published, so treat them as notes rather than evidence. See [changelog](./CHANGELOG.md) for the release changes.

## About

My background in risk consulting and corporate law shapes the way I approach AI: understand the problem, choose the simplest effective solution, and make the result verifiable. These are independent, personal resources.

[Website](https://mubienahsan.com) · [Frozen Truth, my free newsletter](https://mubienahsan.com/frozentruth) · [LinkedIn](https://www.linkedin.com/in/mubienahsan)

## Questions and contributions

Have you tried a skill? I'd love to hear what worked, what it missed, and which decision was hardest to make. Open an issue or reach me through [mubienahsan.com](https://mubienahsan.com). Use synthetic or redacted examples; please don't post sensitive business or personal information.

## License

MIT. See [LICENSE](./LICENSE). Attribution is appreciated, and the license notice must be retained; each skill folder includes a copy.
