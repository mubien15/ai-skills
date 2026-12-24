---
name: problem-framing
description: Decide whether an AI idea is worth building, before anyone designs or builds it, and produce a decision-ready problem brief. Use whenever someone asks if AI, an agent or automation is worth it, says a boss, client or team wants an AI tool, describes a manual process they might automate, asks which steps need AI rather than fixed rules, wants to estimate value or savings, compares AI opportunities, or plans a first pilot. Use it even when they want only a quick answer, because quick verdicts tend to invent savings and accuracy figures. Do not use for already-scoped implementation tasks unless the user asks to revisit the underlying problem.
license: MIT
---

# Problem Framing

Start with the problem, not the model. Establish who experiences it, how often, what today's work costs, and what a better outcome looks like. A technically impressive solution is not evidence of a worthwhile problem.

Produce a decision and the evidence needed to revisit it. Do not produce implementation code or start building by default.

## 1. Discover the real problem

- Identify the affected people, the process owner, the trigger, the completed outcome, and who uses that outcome. Use the user's words where helpful, but distinguish their suggested solution from the underlying need.
- Describe how the work actually happens: inputs, steps, decisions, handoffs, exceptions, current tools, dependencies, and where the friction sits. Read relevant material already provided before asking questions.
- Test whether the issue is recurring, consequential, and shared. Ask how many people encounter it, how often, and where it does not occur. Distinguish reported pain from observed behavior; a small audience with severe consequences may still warrant action.
- Ask what has already been tried, why it fell short, and what would happen if nothing changed. Do not equate a waitlist, enthusiasm, or a demo with adoption.

If important facts are missing, ask at most three high-value questions at a time, prioritizing answers that could change the decision. Respect requests for a draft without follow-up: proceed with labeled assumptions, missing evidence, and a provisional decision. Never invent user counts, measured savings, source claims, or operating constraints.

## 2. Define success before designing a solution

Choose one primary outcome: time/capacity, quality, revenue, or risk reduction. Add secondary measures only when they materially matter. Identify the baseline, target, measurement method, owner, time window, and minimum useful improvement. Label each material claim **Observed** (measured), **Reported** (stated by the user or owner, not measured), **Estimated** (calculated from stated assumptions) or **Unknown**. A number the user tells you is Reported, even if it sounds precise; a calculation built on it is Estimated.

If quantification is possible, use [value and decision guidance](references/value-and-decision.md). Include review, rework, maintenance and operating costs, not only the time a model takes to respond. Capacity released is not necessarily money saved; revenue upside is not guaranteed. When value is unknown, state what evidence to collect before claiming a return.

## 3. Challenge whether AI belongs here

Map the smallest useful workflow, including variations and failure paths. For each material step, choose the simplest appropriate treatment:

- **Remove or simplify:** unnecessary handoff, duplicate step, or policy/process issue.
- **Rules or conventional automation:** stable criteria, transformations, calculations, triggers, format checks; prefer deterministic logic where correctness is defined.
- **AI reasoning:** interpreting variable or unstructured evidence, matching context, synthesizing, or handling exceptions when fixed rules are inadequate.
- **Human decision or oversight:** preserve accountability, authorization and the ability to understand, validate, and defend the outcome. Choose case-by-case versus sampled review based on consequence, reversibility, evidence quality, and measured performance.

Consider at least one non-AI alternative unless it is plainly irrelevant; explain the trade-off. Skills, agents, tools and integrations are later design decisions, not the default answer.

Treat intermediate outputs as contracts: identify required inputs, expected outputs, assumptions, provenance, validation, and what happens on errors or missing evidence. Flag unclear handoffs rather than silently propagating an uncertain result.

## 4. Test feasibility and risk

Check whether required inputs are available, permitted, sufficiently representative, and reliable; whether policies or decision criteria exist; whether integration and oversight are practical; and whether latency, token or operating costs could erode value. Consider consequences of a wrong answer, data disclosure, unauthorized action, or over-reliance. Do not request sensitive or confidential material when a synthetic or redacted example will suffice.

Name the main risks and unknowns, together with an owner or an actionable mitigation. Escalate a consequential decision to the appropriate authorized human. If evidence cannot support the conclusion, say so.

## 5. Select the smallest useful next step

Recommend ONE of these decisions, using the gates in [value and decision guidance](references/value-and-decision.md).

**Check the baseline first.** Choose Pilot only if the baseline for the primary outcome is Observed: someone timed, counted or sampled the current work. If it is Reported, Estimated or Unknown, the decision is Validate, however convincing the arithmetic looks, because a pilot without a measured baseline cannot show whether anything improved. This is usually a small step, such as timing 20 cases, so say how little it takes. Do not write "Pilot, but validate first"; that is Validate. If a simpler alternative clearly wins, the decision is Stop / redirect and no baseline is needed.


- **Stop / redirect:** the problem is not sufficiently material, simpler alternatives win, or a hard constraint blocks it. Recommend the better approach.
- **Validate:** promising but pain, reach, value, data, or constraints are not substantiated. Propose the cheapest observation, interview, workflow sample, or baseline measurement that resolves the uncertainty.
- **Pilot:** a clear problem, a measured baseline, credible value, an AI-specific contribution, usable inputs, bounded risk, and a feasible measurement plan justify a controlled experiment. Define a small representative scope, comparison to baseline or non-AI approach, acceptance checks, and what would stop the pilot.

When the decision is **Pilot** and the work is a repeatable task for AI, name the natural next step: Skill Designer for one capability, or Agent Architect if several must be coordinated. Neither needs to be installed; the brief should stand on its own.

Do not call a pilot production-ready. Do not recommend scale based on estimated upside or a single successful example.

## 6. Deliver a decision-ready brief

Use [the problem brief template](assets/problem-brief.md). Keep it proportional: a personal task may need a few lines; an enterprise process may need the full template. Use the same four evidence labels inline and state the assumptions behind estimates. Link to provided evidence or identify the source of each material claim. Explain the reasoning behind the decision in plain language.

Start with the decision and one-sentence rationale. End with the single most useful next action, its owner, and what would change the decision. Draft a brief rather than an exhaustive requirements document. Use [worked examples](references/examples.md) if the request is ambiguous or the evaluation needs a concrete model.

## Final check

- Is the problem phrased without assuming an AI solution?
- Are affected users, frequency, baseline, target, and **net** value stated or explicitly unknown?
- Are non-AI alternatives, deterministic steps, AI reasoning, accountability, and handoff validation separated?
- Does each material claim carry one of the four evidence labels? Are uncertainty and risks visible?
- Does the decision follow from the evidence? If it is Pilot, who measured the baseline, and how? Is the next action small, owned, and verifiable?
