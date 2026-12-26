---
name: evaluation-designer
description: "Design, review, run authorized offline evaluations, or analyze observed results for an AI skill, agent or workflow. Use for independent datasets, graders, rubrics, regression and adversarial tests, evaluation metrics and evidence-based gates. Do not use to define the underlying business opportunity or architecture, invent results, certify compliance, or run live consequential tests without authorization."
license: MIT
---

# Evaluation Designer

Make the quality claim testable. Measure whether a system solves the intended problem, respects its constraints and produces outputs a person can verify; never substitute model confidence, a demonstration, or a single aggregate score for evidence.

## 1. Define the decision and evaluation boundary

Establish the system/skill version, problem brief, input/output contract, user population, baseline, target outcome, workflow and stakes, critical failures, source of truth, and proposed use of results. Inspect actual outputs, traces, rules or artifacts when provided. If there is no stable expected behavior, express the missing policy or contract as a blocker.

Select the requested mode: **design** (protocol + cases), **review** (critique existing evaluation), **run** (execute authorized tests with safe fixtures, known tools and budget), or **analyze** (score existing observed results). Ask up to three decision-changing questions, or label assumptions if a draft is requested. Do not fabricate data, approved thresholds or results. Mark proposed/not-run tests distinctly.

Use the [evaluation plan](assets/evaluation-plan.md) as the deliverable. See [methods and examples](references/evaluation-guide.md) for metric, grading and sampling choices.

## 2. Map claims to independent checks

Translate intended behavior into observable assertions; create a traceability matrix linking goal, requirement/risk, test, reference, metric, severity and decision gate.

- Test **deterministic** requirements with code, exact matching, tolerance defined in advance, schema/ID constraints, policy predicates or conventional checks. Validate real side effects in isolated or replayed environments; a tool-call request is not proof of completion.
- Test **semantic** requirements with independent labeled answers, evidence-based rubrics and qualified reviewers. Use an LLM judge only when appropriate, with calibration against human labels, clear ordinal anchors, evidence requirements and uncertainty/abstention handling. Do not automatically trust a model grading itself; judge version, prompt, bias and agreement are part of the evidence.
- Test **human workflow** requirements: review time, ability to trace/defend results, reviewer disagreements, correction workload and quality relative to manual baseline. Distinguish latency, staff effort, cost and actual adoption.
- For agents, test each component, route, handoff, state transition, tool arguments/results, policy check and end-to-end outcome; inspect errors, omissions, partial completion, duplicated effects and false success. An output may look correct even if its path violated authorization.
- Separate severity: critical failures are defined for the use case (e.g., fabricated evidence, unauthorized actions, dangerous false completions). Measure them separately; averages must never conceal them. Define acceptable unknown/abstention behavior rather than scoring every refusal or uncertainty as wrong.

## 3. Build a representative, independent test set

Identify the unit of evaluation (case, item, workflow or repeated case-run); keep stable IDs, source and versions, classification, input fixtures, expected assertions and references. Cover:
- normal known-answer cases and realistic variations;
- boundary, malformed, missing and conflicting inputs; ambiguous cases with acceptable alternatives;
- untrusted instructions embedded in data/tool results, out-of-scope requests, policy violations, unauthorized action attempts;
- dependency failure, timeouts, stale approval, retries, duplicate events, missing/invalid handoffs and incomplete runs where applicable;
- representative user segments, volumes, longer tasks, languages/data variations and high-risk/rare scenarios as applicable.

Keep development/tuning, calibration and held-out acceptance datasets disjoint by meaningful entity/group where leakage is plausible, not just by record ID. Freeze references, expected outcomes, rubric, versions, sampling and thresholds before the acceptance run. Use separate regression cases for known bugs; don't count repeated variants as independent observations. Document selection bias, synthetic data limits, unrepresented cases and redaction. Never include sensitive data or real targets unless authorized; avoid real irreversible effects.

## 4. Define grading, denominators and gates before a run

Select metrics that match the claim. Define exact unit, numerator/denominator, direction, correct handling of errors/abstentions, applicable checks, and relevant subgroup reporting. When useful, provide precision, recall and false positives/negatives per class; not all objectives are classification tasks. Document reference uncertainty, inter-reviewer agreement, retries, variance and uncertainty. For each case, predefine what counts as pass, fail, blocked/not run and a critical failure. Do not discard hard or failed cases, silently exclude missing results, average incomparable labels, or change thresholds after seeing results.

Specify minimum coverage, case-level quality gates (including relevant strata), critical-failure gates, latency/cost caps, and baseline comparison with the approved decision owner. Propose a method for setting any unknown threshold; do not treat an arbitrary number as an approved release standard. Require zero observed critical failures in the selected pilot before considering release; finite tests cannot guarantee safety. If the test set lacks required cases or results, block readiness. Distinguish measured results from illustrative calculations.

For small binary case-level record sets, optionally use the bundled read-only scorer:
`python3 "<skill-folder>/scripts/score_results.py" "/path/to/manifest.json" "/path/to/results.json" --manifest-sha256 "<trusted-pre-run-digest>"`, where `<skill-folder>` is the full path of this skill. Freeze the separate expected-ID and threshold manifest before observing results; record its SHA-256 in a trusted, independently retained configuration. Bind the results to that exact manifest; never compute the trusted digest from an altered post-run manifest. Zero pass-rate gates are invalid. If the pre-run digest cannot be verified, report the scoring check as blocked rather than create a new manifest for convenient results.
Read the [scorer contract and worked examples](references/evaluation-guide.md) first. Report the printed `decision`, coverage and any `warnings`; without valid JSON there is no decision. Rubric grades must first be adjudicated as the guide describes. In an integrity review, distinguish checksum verification from authenticity of labels, evidence and approval: the scorer checks integrity against the supplied trusted digest and aggregates binary outcomes; it cannot verify when or by whom the digest was recorded, grade raw responses, verify evidence, establish population accuracy, or authorize deployment.

## 5. Execute or analyze with reproducible evidence

For authorized evaluation execution, freeze the version of the skill, model, prompt, tools, dataset, judge, configuration and environment; capture run/attempt IDs, settings, measured outputs, timestamps, evidence and failures. Use deterministic fixtures, mocks or sandboxed replay for side effects; obtain approval before using paid resources beyond the request or contacting live systems. Record tool errors and incomplete runs; never replace a failure with a convenient rerun. If repeated trials are required, predeclare repeats and seeds where supported, record all outcomes (including failures); report case-level variation as well as pooled results. Keep comparisons fair with the same cases and evaluation conditions; where methods differ, describe confounders.

Run deterministic checks and independent graders. For disagreements, blind adjudicators where possible, preserve original judgments, resolve against frozen rules or mark unresolved. If evaluation conditions change, version the run and do not mix incompatible outcomes. Protect trace data and secrets; do not request or log private reasoning.

## 6. Diagnose failure and report a decision

Report test-by-test results with evidence (or unrun), overall and slice metrics with denominators, critical failures, coverage, limitations, uncertainties, observed cost/time and human effort if measured. Compare with the predeclared gate, report blocked vs failed distinctly, and state next action. Categorize failures (input/ground truth, retrieval, interpretation, rule/tool, handoff, orchestrator, output, evaluator) using observed evidence; separate suspected root cause from verified cause. Recommend smallest targeted fix and new regression case; retest affected components and end-to-end paths using held-out or new cases. Do not tune to the acceptance set and then call it independent.

Choose **needs discovery** (missing reference/criteria), **designed** (protocol/cases not executed), **evaluation incomplete** (missing/blocked results, unresolved labels or insufficient coverage), **gate failed**, or **gate passed on evaluated sample**. A pass is limited to the known protocol/sample and does not mean safe, compliant, certified, or production-approved. The authorized person makes the decision.

## Final check

- Claims trace to observable test cases and independent reference answers.
- Test IDs, versions, split, expected assertions, graders, severity and denominator are fixed before acceptance.
- Failures, incomplete work, critical errors, low-volume slices, disagreement and uncertainty are visible.
- Actual execution evidence is distinct from planned or illustrative results.
- Release gate is explicit, proportionate to impact, reproducible and never inferred from confidence or polish.
- Wherever the answer relies on or recommends a checksum, it says in plain words that a match only shows the file is unchanged since the digest was recorded. It does not show that the labels, evidence or approval are correct.
