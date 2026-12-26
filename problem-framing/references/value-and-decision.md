# Value and decision guidance

Use this reference when comparing use cases, sizing value, selecting metrics, or deciding whether to proceed. Avoid false precision: a spreadsheet can be useful without being a business case.

## Evidence quality

For each material claim use one of these labels:

- **Observed:** substantiated by identifiable, inspectable records, samples, or direct observation. Include period/sample, source and limitations; assess whether a supplied measurement artifact actually supports the claim.
- **Reported:** stated by a process owner or user without inspectable supporting evidence, including a claim that an otherwise unavailable measurement was performed.
- **Estimated:** calculated using explicit stated assumptions; show the units and range.
- **Unknown:** no basis. State how to learn it.

Treat synthetic demonstration numbers as illustrative estimates, never as observed evidence about a real organization. Never count planned users as adopted users. If a source is inaccessible, label it rather than claim verification.

## Value model

Start with use frequency and process reach, not the maximum theoretical addressable audience. Calculate per successful case; define a common period and consistent units.

### Time and capacity

- Eligible cases per period = total cases × fraction that fit the proposed scope.
- Adopted eligible cases = eligible cases × expected adoption (or actual usage once measured).
- Baseline effort per case = time spent by staff today, including ordinary review and rework.
- New effort per case = remaining manual work + review + expected exception/retry handling + additional handoffs. Include effort per role where material; never subtract overlapping effort twice.
- Net staff hours released per period = adopted eligible cases × (baseline minutes − new minutes) ÷ 60 − recurring staff hours for operation/maintenance.
- If values are ranges, show low/base/high scenarios. Keep the case count and time period clear; avoid presenting annualized early estimates as actual savings.

Distinguish staff time from elapsed cycle time (e.g., a request that waits two days but needs only ten minutes of work). Quantify labor cost/capacity only using an approved or user-supplied cost rate, and distinguish capacity released from realized savings. Do not treat every minute freed as headcount or payroll reduction.

### Quality and risk

Choose measures tied to the failure mode: first-pass accuracy, omission rate, evidence coverage, false positives, false negatives, rework, exceptions, or consistency across reviewers. Denominator, sample mix, and measurement method matter. For consequential outputs, include critical-error gates; a high average can hide a severe failure. Define an independent comparison/reference answer, not just model confidence. Sample review should never excuse an uncontrolled high-impact error.

Do not assign money to risk reduction without a defensible basis. A risk reduction or avoidance claim must remain conditional until measured; include residual risk and oversight.

### Revenue

Specify the driver (conversion, throughput, retention, capacity to serve), baseline, target, attributable increment, and costs. Where supported, incremental contribution = incremental revenue × contribution margin − incremental costs (do not subtract the same cost twice). Do not claim that a product's usage will turn into revenue without demand evidence.

### Costs and trade-offs

Consider one-time build effort; model/tool per-case cost; engineering and maintenance time; workflow integration; change management; privacy, security, and human review. Keep currencies and units explicit; include both direct expenses and effort rather than forcing all value into money. A high-value use case may still fail a hard constraint.

## Example measurement design

1. Define representative inputs and variations, including missing, conflicting, difficult, and out-of-scope cases. Use synthetic/redacted material until approved real data is available.
2. Record current effort, outcome quality and exception handling for the same case mix.
3. Set acceptance criteria **before** running the pilot: minimum meaningful improvement, non-regression checks, maximum permitted critical errors, and conditions that trigger review/stop.
4. Compare the candidate workflow to the baseline and simplest credible alternative using the same evaluation method. Include human review, retries and cost in results.
5. Document sample size, bias, failures, uncertainty, and whether more evidence is needed. Small pilots reveal failure modes; they do not prove rare failure rates or justify blanket deployment.

## Decision gates (not a numerical score)

| Gate | Question | If not established |
|---|---|---|
| Real problem | Is there recurring pain or a substantial consequence, with identified affected users and process owner? | Validate or redirect. |
| Measurement basis | Is the primary outcome's baseline Observed? If genuinely novel, are the lack of meaningful baseline and absolute feasibility criteria documented? | Validate: measure a representative sample or establish defensible feasibility criteria first. |
| Worth solving | Does credible net value justify the effort relative to alternatives? | Validate, stop, or choose simpler process improvement. |
| AI fit | Does AI reasoning materially help beyond a simpler fixed workflow? | Redirect to rules, workflow or ordinary software. |
| Feasibility | Can we lawfully and appropriately access the inputs, use the required tools, and measure the result? | Resolve constraints or stop. |
| Accountable and testable | Is the output verifiable, oversight appropriate to consequence, exceptions bounded, and the pilot acceptance criteria defined? | Validate or redesign before pilot. |

- **Stop / redirect** when a simple alternative clearly wins, the problem is not material, or an unresolved hard constraint makes the proposed route inappropriate. Say why and suggest a different path if there is one.
- **Validate** when a decision-critical fact is uncertain but a cheap experiment could resolve it. Specify the evidence required and how it will change the decision.
- **Pilot** only when all gates are sufficiently evidenced for a small, reversible experiment. An improvement pilot requires an Observed baseline; a genuinely novel feasibility pilot may establish whether defined absolute criteria can be met without claiming improvement or savings. State unresolved risks, scope limits, approval requirements and stop conditions. Pilot is not deployment.

A single small high-impact use case can pass; broad reach is helpful, not an absolute threshold. Compare options with differing types of benefit in words when a combined numerical score would disguise uncertainty.
