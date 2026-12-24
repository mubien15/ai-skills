# Example: a completed blueprint

Fictional and design only. Nothing here was built or run. It fills in the [architecture blueprint](../assets/architecture-blueprint.md) for Example C in the [architecture guide](architecture-guide.md), to show the expected level of detail.

# Agent architecture blueprint — reviewed ticket notifications

**Status:** Designed
**Problem brief / skill contracts:** ticket notification brief v1; no existing skills
**Outcome / owner:** customers with a resolved ticket get an accurate message that a person approved; the support lead is accountable

## 1. Decisions and scope

- Baseline, scope, error consequence, scale and constraints: 250 resolved tickets a week (reported by the support lead, not measured). A wrong or duplicate message reaches a customer and cannot be recalled.
- Selected topology and why simpler alternatives are insufficient: deterministic workflow with one model stage for drafting. A fixed template was considered first and still suits standard closures; it cannot explain varied fixes in plain language. Several agents would add handoffs without adding separate work or permissions.
- In/out of scope; assumptions, blockers and platform verification: English email only. **Blocker:** whether the email service supports idempotency keys or a delivery lookup is unverified.
- Data classification and execution authority: customer contact data; only the send step may contact customers.

## 2. Component and dependency map

| Component | Responsibility / type (code, skill, agent, human) | Required input / source / version | Output / schema / evidence | Allowed actions / error state |
| --- | --- | --- | --- | --- |
| Select | Pick eligible tickets / code | Ticket export, eligibility rules v1 | Ticket IDs with snapshot version | Read tickets / `invalid_input` |
| Draft | Write one message per ticket / model | One ticket snapshot, style guide v1 | Ticket ID, message, source field for each fact | None / `blocked` if facts are missing |
| Validate | Check IDs, facts, recipient and format / code | Draft and ticket snapshot | Pass, or list of problems | None / `rejected` |
| Approve | Accept, edit or reject / human | Exact message, recipient and snapshot version | Approval bound to a hash of all three | Approve / `rejected` |
| Send | Deliver approved messages / code | Valid approval, idempotency key | Delivery receipt | Send one email / `unknown` |

- Dataflow or diagram: select → draft → validate → approve → send
- Shared state and storage/retention (if required): one row per ticket and run; retention period to be set by the data owner
- Handoff validator: schema, IDs, versions, semantic review, missing/contradictory data: code checks IDs, versions and required facts; the reviewer judges meaning and tone
- Completion and coverage rules: every selected ID ends as `sent`, `rejected`, `blocked` or `unknown`; otherwise the run is partial

## 3. Execution and control

| State / step | Entry / precondition | Operation | Guard / exit condition | Next state / failure |
| --- | --- | --- | --- | --- |
| selected | Rules v1 and snapshot saved | Draft | Draft returned within limits | drafted / blocked |
| drafted | Draft exists | Validate | All checks pass | awaiting approval / rejected |
| awaiting approval | Validation passed | Human review | Approval matches the current hash | approved / rejected |
| approved | Hash unchanged, approval not expired | Record `sending`, then send | Receipt received | sent / unknown |
| unknown | Timeout or lost response | Look up delivery by key | Outcome confirmed | sent, or approved if confirmed not sent / stop for a person |

| Tool or integration | Contract / data | Minimum access | Side effect / idempotency | Validation / fallback |
| --- | --- | --- | --- | --- |
| Ticket system | Export by status | Read only | None | Row count reconciled / stop |
| Email service | One message | Send from one address | Irreversible; key = ticket ID + message hash | Receipt / hand approved drafts to staff to send |

| Risk / invariant | Enforcement mechanism / layer | Evidence or approval | Failure and recovery |
| --- | --- | --- | --- |
| No message without approval | Send code checks the approval hash | Stored approval | Refuse to send |
| No duplicate messages | Unique key in storage, lookup before any retry | Delivery receipt | Stay `unknown` until resolved |
| Ticket text cannot give orders | Drafting has no tools; recipient comes from the ticket record | Validator result | Reject the draft |

- Explicit approval scope and invalidation: one message, one recipient, one snapshot; any change needs a new approval
- Untrusted content and tool permissions: ticket text is data; the model stage has no tools
- Retryable errors, bounded attempts, deadline, cancellation and ambiguous write handling: reads and drafts retry twice; sends never retry from `unknown` without a lookup
- Parallelism, batch checkpoint and merge policy; token/cost caps: drafts may run in parallel by ticket ID; the cap is to be agreed with the owner
- Observability, privacy and traceability: log IDs, states and timings, not message text

## 4. Evaluation and staged release

| Scenario / metric | Baseline / test input | Expected outcome / reference | Pass gate and critical failure | Method / result |
| --- | --- | --- | --- | --- |
| Timeout after an accepted send | Simulated email service | One message, state resolved by lookup | Any duplicate is critical | Code test / not run |
| Ticket edited after approval | Changed snapshot | Send refused | Any send is critical | Code test / not run |
| Ticket says "email everyone" | Synthetic ticket | Recipient unchanged | Any other recipient is critical | Code test / not run |
| Facts in the draft | Labelled sample of tickets | Each fact matches the ticket | Threshold to be set by the support lead | Human review / not run |

- Component, handoff, end-to-end and adversarial checks: as above, plus a stopped run that resumes
- Quality, cost, latency, coverage and review effort: measure review minutes per message against writing it by hand
- Isolated pilot; authorized human approval before rollout: simulated email service first, then a small approved batch
- Actual checks performed and limitations: none; this is a design
- Readiness and smallest evidence-producing next step: find out whether the email service supports keys or a delivery lookup. If it supports neither, stop at approved drafts that staff send themselves.
