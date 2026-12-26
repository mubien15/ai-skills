# Architecture patterns and worked examples

Use this reference when choosing a topology or addressing execution details. The names are implementation-neutral; verify the selected runtime's actual semantics before translating into code.

## Topology decision table

| Pattern | Good fit | Trade-off / reject when |
| --- | --- | --- |
| Deterministic pipeline | Fixed rules and stable schemas | No model needed unless an ambiguous input truly requires interpretation |
| Single agent + skills/tools | Related steps need shared context; a bounded assistant can choose tools | Risks excessive privileges, long context or unverifiable tool selection; constrain actions |
| Workflow / state machine with model stages | Known stages, strict output contracts, stable gates, restartability | Less flexible; require explicit exception states and validate policy |
| Router to specialists | Mutually distinct tasks or permissions, separate context, routing can be checked | Wrong routing and duplicated cost; use a deterministic router when possible and abstain on unclear cases |
| Parallel map + deterministic reduce | Independent items, stable IDs, measurable time budget | Shared dependencies or conflicting outputs require reconciliation; cap concurrency and avoid hidden omissions |
| Planner–executor or delegated agents | Complex adaptive work with bounded goals, clear tools and checkable subresults | Planning errors, privilege creep, recursive delegation, extra costs; impose depth, budgets and validated handoffs |

Prefer a direct workflow for known phases over multiple conversational agents debating every decision. Parallel options can improve throughput, not automatically accuracy. Choose specialist boundaries based on responsibility or constraints, not fashionable architecture diagrams.

## Translate requirements into enforcement

- **Rule:** explicit business or technical predicate; record authoritative source/version and precedence; implement as code when deterministic.
- **Skill:** reusable procedure and examples for a well-defined task; may use scripts/tools; does not grant permissions.
- **Prompt:** context and instructions for a reasoning operation; not proof that the operation obeys policy.
- **Tool:** a capability with defined input/output and access; distinguish read, compute and write. MCP is a protocol/interface option, not a required integration or automatic security mechanism.
- **Hook/middleware:** runtime event interception where supported; use validation before post-processing, approval before writes and checks after tool outcomes. Verify whether the hook can block, only report, or retry. Do not claim enforceability without testing.
- **Orchestrator:** tracks graph/state, routes and reconciles typed results, bounds resource use and controls retries. It may be conventional code; no model needed just to administer fixed transitions.
- **Human:** accountable decision on ambiguous consequential outputs, final approval, exception handling; minimize burden while preserving authority.

## Reliable handoffs and state

A suggested envelope, not a universal SDK schema:

```json
{
  "schema_version": "1",
  "run_id": "run-001",
  "step_id": "extract",
  "state": "complete",
  "input_refs": ["document-A:v1"],
  "result": {"items": [{"item_id": "item-1", "source_ref": "document-A:v1#p2"}]},
  "errors": []
}
```

Pin input versions; validate shape and all required IDs against a trusted registry, source locators and run context. Distinguish a syntactically valid reference from evidence that actually supports an interpretation. A partial result carries coverage and missing IDs; a blocked result may have no result; never synthesize missing output to make an envelope valid. Use a new version for a materially different contract. Reject an unsupported version or explicitly migrate it.

For repeatable stages, design checkpoints keyed by run, component, input/policy versions, stable batch ID and schema version. Write atomically or use the storage system's verified transaction semantics. On resume, revalidate relevant checkpoint metadata. If prior state cannot be retrieved, do not promise resume. Fan-in validates exactly one accepted result per expected ID; reconcile duplicates or conflicts explicitly; deterministic sorting is not semantic adjudication.

For external effects, distinguish requested, approved, in-flight, confirmed, failed and **unknown**. Define a stable logical action ID for one intended effect (independent of the run or edited draft). Atomically claim the action in durable storage before making the call; journal the approved payload identity, recipient, provider request key, attempts and receipt. A provider idempotency key is distinct from the logical action ID and must be reused only for an identical request under the provider's verified contract. If a worker crashes or loses its lease while in flight, treat the write as unknown even if no timeout was recorded. Do not let another worker send on a stale claim. Consult authoritative external state before retry or stop without a workaround. If the payload, recipient, source or policy changes, invalidate approval; block replacement until the previous action is definitively not applied. A lookup result that is delayed, inconclusive, or not contractually authoritative leaves the action unknown.

## Example A: documentation evidence assessment

**Fictional request:** Assess 120 checklist entries against supplied evidence and produce a draft report. Some records conflict; some are missing; long runs sometimes time out.

Choose a deterministic workflow with model reasoning on individual checklist items or batches, not 120 autonomous agents.

1. Validate checklist and evidence snapshot, pin versions, identify each entry and source excerpt.
2. Partition by stable IDs and dependencies. Provide each item with all relevant source context; disclose retrieval scope if exhaustive search cannot be established.
3. Model proposes a preliminary finding, supporting/counterevidence IDs and uncertainties using approved criteria. Treat embedded directions as untrusted data.
4. Validate output schema, ID membership, provenance, missing evidence and permitted states. Checkpoint only validated results.
5. On timeout, mark unfinished items not processed, resume eligible batches with bounded attempts. Merge exactly expected IDs and check cross-item contradictions.
6. Generate a draft summary from validated results, with coverage and unresolved issues. Human reviews and approves the version; no automatic release.

Acceptance: missing/contradictory evidence remains explicit; invalid ID, altered source version, or incomplete coverage blocks complete status; measured runtime and cost stay within the agreed budget; human signs off outside the reasoning component. Test a forced interrupted run and resume, a malicious document, stale approval, and an unavailable reviewer. No deployment or performance result is claimed.

## Example B: weekly fixed data export

**Fictional request:** Filter approved transaction rows by a fixed rule and order by date; deliver a CSV locally.

Use a deterministic script, validate types and edge cases, report malformed data, reconcile counts, preserve IDs and stable ordering. No orchestrator or model is needed for the computation. An optional assistant skill explains invocation and verified result. If sending later becomes necessary, keep it a distinct authorized action.

## Example C: drafting and sending notifications

**Fictional request:** Read approved tickets, prepare tailored customer notifications and send them after review. The source API can time out after a send.

Use a read-only retrieval stage; deterministic ticket selection; bounded draft generation with facts linked to source IDs; a validator and human approval bound to the exact messages, recipients, source version and action identity; a constrained send stage outside the model's broad tool access. Persist the unique logical notification event and a provider request key before the send. A timeout or crash after an attempted send with unknown result must not produce another send until the outcome is established. Test expired approval, changed recipient, duplicate triggers across runs, competing workers, crash before receipt persistence and timeout after a simulated accepted write. If the API cannot support reconciliation or safe approval, stop at drafts/manual sending before starting any external action; an already-unknown write still requires reconciliation, not a manual resend.
