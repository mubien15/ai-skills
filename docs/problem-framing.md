# Problem Framing

[Back to all skills](../README.md)

Building is the easy part. Before choosing a model, creating a skill, or designing an agent, I want to know whether the problem is real, how many people experience it, what we can improve, and how we will know that the improvement actually happened.

This skill acts as a structured thinking partner, not a requirements generator. It:

1. Clarifies the problem, affected users, current workflow and source of friction.
2. Defines measurable outcomes, including time, quality, risk or revenue, while distinguishing estimates from observed results.
3. Quantifies net potential value when there is enough evidence, including the work that remains human.
4. Determines which steps may be removed, handled by rules, assisted by AI, or retained under human accountability.
5. Examines feasibility, dependencies, data, evaluation and failure paths.
6. Recommends a small, evidence-led next step: **stop or redirect, validate, or pilot**. An improvement pilot needs an evidenced measured baseline; unsupported reported numbers lead to validation. A genuinely new capability may instead have a bounded feasibility pilot with absolute criteria, without an improvement claim.

It will not assume that AI is needed or produce code unless asked separately. A missing baseline or uncertain business case is a reason to gather evidence, not invent an ROI.

## Install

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

## Try it

In Codex:

> Use $problem-framing to evaluate an AI agent that reviews customer onboarding documents. We process about 160 packets a month, each one takes 12 minutes today, and a person would still need to verify the output. What should I measure, and is it worth building?

In Claude Code, invoke `/problem-framing` with a similar description.

Try a harder case:

> We need AI to automatically check fixed fields in a spreadsheet. Can you challenge the idea and tell me whether there is a simpler approach?

## Example outcome

A proposed document review tool saves an estimated six staff minutes on each of 160 monthly cases, or 16 hours of gross staff capacity per month **before** ongoing maintenance and model costs, if all eligible cases use it. We still need to confirm the baseline, eligible volume, adoption and whether ordinary structured-form validation would solve most of the issue.

**Recommendation: Validate first.** Inspect a representative sample and measure the baseline before designing a pilot.

This is a fictional illustration, not a measured business result. See [worked examples](../problem-framing/references/examples.md) for the full reasoning and [the blank problem brief](../problem-framing/assets/problem-brief.md) for the output format.

## What's inside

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

- [Skill instructions](../problem-framing/SKILL.md): core workflow and decision gates.
- [Value and decision guide](../problem-framing/references/value-and-decision.md): net effort, evidence quality, alternatives and testing.
- [Problem brief](../problem-framing/assets/problem-brief.md): a reusable template.
- [Worked examples](../problem-framing/references/examples.md): synthetic cases covering uncertain value, a rule-only workflow and consequential low-volume work.

## Initial validation

Two fresh model sessions were given the skill and different fictional requests:

| Scenario | Expected behavior | Observed behavior |
| --- | --- | --- |
| AI customer support agent with unknown quality, reviewer effort, and disputed refunds | Calculate net time conditionally, distinguish model latency from staff effort, and recommend validation rather than premature automatic closure. | Recommended validation, estimated staff capacity under different eligibility assumptions, excluded disputed refunds from automated closure, and proposed baseline and quality checks. |
| Spreadsheet-to-project reminders with fixed inputs and dates | Identify deterministic automation as the simpler route, avoid assuming unproven pain, and estimate value only with labeled assumptions. | Recommended redirecting to rules and conventional automation, proposed duplicate/error checks, and labeled potential savings illustrative. |

These are initial behavior checks on synthetic tasks, not comprehensive evaluation, production validation, or proof of real-world ROI.
