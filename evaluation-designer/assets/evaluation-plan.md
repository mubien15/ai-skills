# AI evaluation plan — [system / version]

**Mode / status:** Design | Review | Run | Analyze; Needs discovery | Designed | Evaluation incomplete | Gate failed | Gate passed on evaluated sample  
**Decision / decision owner:** [what decision, who owns it]  
**Problem / baseline / scope:** [source, measurable outcome, limits]

## 1. Claims, risks and acceptance gates

| Requirement / risk | Observable assertion | Reference / rule version | Method / grader | Critical? | Acceptance gate |
| --- | --- | --- | --- | --- | --- |

- Unit(s) of analysis, numerator/denominator and abstention/error treatment:
- Minimum coverage, slice requirements, thresholds, latency/cost and reviewer effort:
- Critical failures and required human oversight:
- Unapproved thresholds / blocking decisions:

## 2. Dataset and case design

- Population / sampling / case diversity and hard cases:
- Synthetic / authorized data, redaction, version, source and labels:
- Development, calibration and held-out split; group leakage controls:
- Frozen manifest identity, version, independently retained pre-run SHA-256 and approval owner (when using binary gates):
- Repeats, randomization and configuration; independence and limitations:

| Case ID / slice | Input / fixture / versions | Expected assertions and reference | Critical failure conditions | Method / pass criteria |
| --- | --- | --- | --- | --- |

Include normal, boundary, missing, conflict, out-of-scope, adversarial, dependency and end-to-end cases as applicable.

## 3. Execution protocol

- Frozen model, skill, tools, environment, rubric and judge versions:
- Exact deterministic checks; rubric anchors and independent graders/adjudication:
- Mocks/sandbox, permissions, budgets and stop conditions:
- Attempt/run logs, trace evidence, privacy and record retention:

## 4. Observed results (not run if no evidence)

| Case / attempt ID | Observed result and source | Pass / fail / blocked | Critical failure? | Error category / reviewer |
| --- | --- | --- | --- | --- |

| Metric / slice | Numerator / denominator | Actual / uncertainty | Gate | Decision |
| --- | --- | --- | --- | --- |

- Coverage, missing results, disagreements and critical failures:
- Baseline comparison, measured reviewer effort, latency, cost:
- Root cause confirmed vs suspected; targeted fix and regression tests:
- Readiness decision, limits, accountable reviewer and next action:
