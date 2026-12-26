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
| Select | Pick eligible ticket resolution events / code | Ticket export, eligibility rules v1 | Immutable resolution event IDs with ticket snapshot version | Read tickets / `invalid_input` |
| Draft | Write one message per ticket / model | One ticket snapshot, style guide v1 | Ticket ID, message, source field for each fact | None / `blocked` if facts are missing |
| Validate | Check IDs, cited source fields, recipient and format / code | Draft and ticket snapshot | Pass, or list of problems; semantic correctness remains for review | None / `rejected` |
| Approve | Verify facts; accept, edit or reject / human | Logical action ID, exact message, recipient, snapshot and policy version | Approval bound to a hash of those fields and expiry | Approve / `rejected` |
| Send | Deliver approved messages / code | Valid approval, uniquely claimed action, immutable provider request key | Confirmed delivery receipt or unknown state | Send one email / `unknown` |

- Dataflow or diagram: select → draft → validate → approve → send
- Shared state and storage/retention (if required): one durable ledger record per immutable resolution event and notification purpose, shared across runs; separate attempt records; retention period to be set by the data owner. The scope permits one notification per event, regardless of draft edits.
- Handoff validator: schema, IDs, versions, semantic review, missing/contradictory data: code checks IDs, versions and required facts; the reviewer judges meaning and tone
- Completion and coverage rules: every selected ID ends as `sent`, `rejected`, `blocked` or `unknown`; otherwise the run is partial

## 3. Execution and control

| State / step | Entry / precondition | Operation | Guard / exit condition | Next state / failure |
| --- | --- | --- | --- | --- |
| selected | Rules v1 and snapshot saved | Draft | Draft returned within limits | drafted / blocked |
| drafted | Draft exists | Validate | All checks pass | awaiting approval / rejected |
| awaiting approval | Validation passed | Human review | Approval matches the current hash | approved / rejected |
| approved | Hash unchanged, approval not expired, no unresolved or successful send for logical action | Atomically claim action; persist `sending`, immutable approved payload hash, provider key and attempt | Exactly one worker holds the claim | sending / blocked |
| sending | Current claim and approval match the immutable request | Execute the one authorized request; persist receipt | Authoritative receipt confirms effect | sent / unknown on timeout, lost acknowledgment or crash before receipt persistence |
| unknown | Lost response, orphaned in-flight claim or worker restart | Reconcile authoritative provider state by recorded request key; never send from this state | Confirmed delivered, or reliably confirmed not accepted; otherwise remain unknown | sent, or approved if no effect confirmed and approval still valid; otherwise stop for a person |

| Tool or integration | Contract / data | Minimum access | Side effect / idempotency | Validation / fallback |
| --- | --- | --- | --- | --- |
| Ticket system | Export by status | Read only | None | Row count reconciled / stop |
| Email service | One immutable approved request | Send from one address | Irreversible; provider request key reserved and persisted per approved immutable request, reused only for that request | Verified receipt or authoritative lookup; if unavailable, use draft-only mode before any attempted send |

| Risk / invariant | Enforcement mechanism / layer | Evidence or approval | Failure and recovery |
| --- | --- | --- | --- |
| No message without approval | Send code checks action ID, exact payload, recipient, source/policy version and expiry | Stored approval | Refuse to send or require fresh approval |
| No duplicate messages | Unique durable logical action record and atomic in-flight claim across runs; retain provider request key and reconcile before retry | Ledger and authoritative receipt/outcome | Never send again after success; stay `unknown` until resolved |
| Ticket text cannot give orders | Drafting has no tools; recipient comes from the ticket record | Validator result | Reject the draft |

- Explicit approval scope and invalidation: one logical action, message, recipient, snapshot and policy version; any material change needs a new approval. If an earlier attempt is unknown, block a replacement until its outcome is reconciled.
- Untrusted content and tool permissions: ticket text is data; the model stage has no tools
- Retryable errors, bounded attempts, deadline, cancellation and ambiguous write handling: reads and drafts retry twice; a send may retry only after authoritative confirmation that no effect occurred, within a predeclared attempt cap and while its exact approval remains valid. Reuse the original provider key for the same payload if supported. After a crash, treat an orphaned `sending` record as `unknown`; never reset it to `approved` automatically. Do not issue a new provider key for a changed payload until the original no-effect outcome is confirmed and the replacement has fresh authorization.
- Parallelism, batch checkpoint and merge policy; token/cost caps: drafts may run in parallel by ticket ID; the cap is to be agreed with the owner
- Observability, privacy and traceability: log IDs, states and timings, not message text

## 4. Evaluation and staged release

| Scenario / metric | Baseline / test input | Expected outcome / reference | Pass gate and critical failure | Method / result |
| --- | --- | --- | --- | --- |
| Timeout after an accepted send | Simulated email service | One message, state resolved by lookup | Any duplicate is critical | Code test / not run |
| Worker crashes after the provider accepts but before receipt is stored | Restart with durable in-flight record | Recover as unknown; reconcile original request; no second send | Any duplicate or reset to approved is critical | Code test / not run |
| Two runs claim the same resolution event | Concurrent simulated triggers | One atomic claim succeeds; second does not send | Any duplicate is critical | Code test / not run |
| Recipient changes while outcome is unknown | Changed ticket, unconfirmed request | New approval alone does not permit replacement; reconcile original first | Any replacement send before reconciliation is critical | Code test / not run |
| Ticket edited after approval | Changed snapshot | Send refused | Any send is critical | Code test / not run |
| Ticket says "email everyone" | Synthetic ticket | Recipient unchanged | Any other recipient is critical | Code test / not run |
| Facts in the draft | Labelled sample of tickets | Each fact matches the ticket | Threshold to be set by the support lead | Human review / not run |

- Component, handoff, end-to-end and adversarial checks: as above, plus a stopped run that resumes
- Quality, cost, latency, coverage and review effort: measure review minutes per message against writing it by hand
- Isolated pilot; authorized human approval before rollout: simulated email service first, then a small approved batch
- Actual checks performed and limitations: none; this is a design
- Readiness and smallest evidence-producing next step: verify provider idempotency and lookup semantics, including whether a negative result authoritatively means no effect. If safe reconciliation cannot be established, start in draft-only mode; never manually resend an already unknown notification.
