# Worked examples

All organizations, cases, values and outcomes below are fictional. These cases show how the method works, not measured business results or compliance advice.

## Example 1 — The answer is not "build an agent yet"

**Ask:** "Build an agent that reviews onboarding packets for missing information."

**Problem:** An operations team spends effort checking documents against an intake checklist and returning incomplete packets, before a reviewer makes a decision. The suggested solution is a document-review agent; the underlying need is earlier, more consistent detection of missing information.

**Sample input (illustrative estimates):** 8 reviewers; 160 eligible packets/month; 12 staff minutes per packet today, including normal review. All eligible packets are assumed to be included initially; adoption is unknown. New flow: candidate tool proposes gaps, human reviews and handles exceptions, estimated at 6 total minutes/packet. Monthly maintenance effort and model costs are unknown.

**Value:** 160 × (12 − 6) ÷ 60 = 16 gross hours/month of staff capacity released before recurring maintenance. If only half the eligible packets use the flow, 8 hours/month before maintenance. If new effort ranges from 4–8 minutes at full adoption, the estimate is 10.7–21.3 hours/month before maintenance. These are estimates, not verified savings or cash savings.

**Simpler alternative:** enforce required fields at submission and use a conventional checklist for exact fields. AI may be helpful only for interpreting differently worded or unstructured supporting documents. Start by separating the missing-field problem from the evidence interpretation problem.

| Step | Treatment | Check / failure path |
| --- | --- | --- |
| Required-field validation | Rules | Reject an incomplete structured form; offer a clear correction path. |
| Match variable supporting documents to checklist | AI reasoning | Return cited passages, item IDs and uncertainty; mark missing or ambiguous evidence for review. |
| Confirm discrepancy and decide next action | Human oversight | Reviewer verifies source and decides; no automatic rejection or communication. |

**Provisional decision: Validate.** No measured baseline, verified volume breakdown, data permission, or adoption evidence yet. Ask the process owner to confirm these and inspect a representative, permitted sample to determine whether missing information is mainly a form-design problem. 

**Illustrative pilot design if validated:** 40 representative historical or synthetic packets, including ambiguous, empty, and contradictory evidence. Pre-agree a case-level reference answer with a domain reviewer, compare the existing workflow, rule-only checklist, and assisted workflow on identical cases. Target at least 30% lower net human effort without reduced first-pass quality; no invented evidence, no missed known critical gap and no unreviewed decision in the test set. Stop or redesign on any critical failure. A small set cannot prove a zero real-world failure rate. Do not move beyond the pilot without authorization and results.

## Example 2 — Rules beat AI

**Ask:** "Make AI automatically remind staff about ten monthly deadlines."

**Problem:** Owners occasionally miss known due dates with no reminder. All dates and owners are already in a maintained calendar. There is no ambiguity to resolve.

**Decision: Stop / redirect the AI proposal.** Use a calendar automation or scheduled notification with owner, due date, escalation rule, and delivery log. Verify against missed-deadline counts and notification delivery. If dates or responsibilities change unpredictably, investigate that problem before introducing an AI component.

## Example 3 — Small reach, serious consequence

**Ask:** "Only two people perform a consequential evidence review. Is that too small for AI?"

**Response:** No. Reach is one factor; consequence and quality of decisions can matter more. Ask what errors look like, how often the review happens, whether evidence is accessible and what independent review means. If the need and measured primary-outcome baseline are evidenced, inputs are permitted, rule-based checks cannot cover interpretation, and all outputs remain traceable and subject to authorized review, a limited read-only pilot may be reasonable. Otherwise validate or redirect. Never assume a low-volume high-impact task is low risk.

## Example 4 — A new capability, not an improvement claim

**Ask:** "A small team has documented demand for an entirely new, read-only archive search service. There is no existing workflow to benchmark. We have permission to use a representative synthetic archive and a reviewer can label the expected answers. Is an experiment worth running?"

**Decision:** A bounded feasibility pilot may be justified if value and AI fit are credible and the owner agrees to absolute acceptance criteria (e.g., independently verified source matches, explicit abstention when evidence is absent, zero fabricated references in the selected test set) before the run. Compare against ordinary keyword search where useful. No claim of time saved, ROI or readiness to scale follows from this pilot. If demand, permissions, reviewer availability or acceptance criteria are actually missing, choose Validate instead.
