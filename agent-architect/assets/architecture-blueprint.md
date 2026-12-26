# Agent architecture blueprint — [workflow]

**Status:** Needs discovery | Designed | Implementation checked | Pilot-tested  
**Problem brief / skill contracts:** [source and version]  
**Outcome / owner:** [who, measurable result, accountable owner]

## 1. Decisions and scope

- Baseline, scope, error consequence, scale and constraints:
- Selected topology and why simpler alternatives are insufficient:
- In/out of scope; assumptions, blockers and platform verification:
- Data classification and execution authority:

## 2. Component and dependency map

| Component | Responsibility / type (code, skill, agent, human) | Required input / source / version | Output / schema / evidence | Allowed actions / error state |
| --- | --- | --- | --- | --- |

- Dataflow or diagram:
- Shared state and storage/retention (if required):
- Handoff validator: schema, IDs, versions, semantic review, missing/contradictory data:
- Completion and coverage rules:

## 3. Execution and control

| State / step | Entry / precondition | Operation | Guard / exit condition | Next state / failure |
| --- | --- | --- | --- | --- | --- |

| Tool or integration | Contract / data | Minimum access | Side effect / idempotency | Validation / fallback |
| --- | --- | --- | --- | --- |

| Risk / invariant | Enforcement mechanism / layer | Evidence or approval | Failure and recovery |
| --- | --- | --- | --- |

- Explicit approval scope and invalidation:
- Untrusted content and tool permissions:
- Retryable errors, bounded attempts, deadline, cancellation and ambiguous write handling:
- Stable business-action identity, atomic in-flight claim, immutable provider request key, receipt reconciliation and crash recovery (for consequential writes):
- Parallelism, batch checkpoint and merge policy; token/cost caps:
- Observability, privacy and traceability:

## 4. Evaluation and staged release

| Scenario / metric | Baseline / test input | Expected outcome / reference | Pass gate and critical failure | Method / result |
| --- | --- | --- | --- | --- |

- Component, handoff, end-to-end and adversarial checks:
- Quality, cost, latency, coverage and review effort:
- Isolated pilot; authorized human approval before rollout:
- Actual checks performed and limitations:
- Readiness and smallest evidence-producing next step:
