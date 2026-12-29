# Evaluation Designer

[Back to all skills](../README.md)

A polished demonstration is not an evaluation. Evaluation Designer turns claims about an AI system into observable acceptance tests and evidence-based readiness decisions.

It:

1. Maps requirements and risks to verifiable assertions and independent references.
2. Defines representative, adversarial and regression cases, leakage-resistant held-out data and frozen evaluation conditions.
3. Separates deterministic checks, semantic judgments, human review and critical failures.
4. Specifies denominators, coverage, slice metrics, cost, latency and baseline comparisons before testing.
5. Designs an offline evaluation, reviews existing evidence, or scores observed results; reports failure, incompleteness and sample-limited passes honestly.

## Install

```sh
npx skills add mubien15/ai-skills --skill evaluation-designer --agent codex --global
npx skills add mubien15/ai-skills --skill evaluation-designer --agent claude-code --global
```

Or copy the complete `evaluation-designer` folder to your host's supported skills directory. The optional binary results scorer uses Python 3 standard library only; model-based evaluation may use the host's normal usage allowance.

## Try it

> Design an evaluation for a maintenance-report classification assistant that occasionally abstains. Urgent cases are rare, reviewers disagree, and the sponsor wants to claim 95% accuracy. Our existing 300-ticket dataset was used to tune prompts. What independent evidence would justify the claim?

## What's inside

```text
evaluation-designer/
├── SKILL.md
├── LICENSE
├── agents/openai.yaml
├── assets/
│   ├── evaluation-plan.md
│   ├── example-manifest.json
│   └── example-results.json
├── references/evaluation-guide.md
└── scripts/score_results.py
```

- [Skill instructions](../evaluation-designer/SKILL.md): claim-to-test workflow, grading and reporting.
- [Evaluation plan](../evaluation-designer/assets/evaluation-plan.md): reusable protocol, test cases, observed results and gates.
- [Evaluation guide](../evaluation-designer/references/evaluation-guide.md): metrics, rubric, worked example, frozen-manifest scorer contract and runnable separate example files.
- [Binary results scorer](../evaluation-designer/scripts/score_results.py): calculate gate decisions from a separately frozen manifest and already-adjudicated results, verified against a trusted pre-run SHA-256. Missing or blocked cases prevent a pass; critical failures override averages; zero thresholds are invalid; strict positive overall and slice gates use exact arithmetic.

Try the fictional, sample-limited binary gate from a repository clone:

```sh
python3 evaluation-designer/scripts/score_results.py \
  evaluation-designer/assets/example-manifest.json \
  evaluation-designer/assets/example-results.json \
  --manifest-sha256 c6c801892a877758aed7ace2267c640d95582c4f6c8683ba5c58a56690991ad8
```

For a real evaluation, record the exact manifest's SHA-256 independently before observing results. Pass that trusted digest along with the frozen manifest and the separate results file. The checksum detects changes relative to the trusted value; it does not prove prior approval or authenticate the evaluation evidence. See the [scorer contract](../evaluation-designer/references/evaluation-guide.md) for the full procedure.

## Initial validation

The package passes the structural checker with no warnings. The scorer is covered by [automated tests](../tests/test_score_results.py): inclusive thresholds, exact decimals, slice failures, critical-failure override, blocked/missing results, zero-threshold rejection, warning on ungated failing slices, frozen manifest tampering, mismatched evaluation IDs and digests, duplicate/unknown IDs, malformed JSON, invalid values and wrong commands.

An independent design session proposed new disjoint-building acceptance data rather than reusing the tuned dataset, separated urgent-case errors, abstention and coverage from aggregate accuracy, required independently calibrated reviewers and a predeclared gate, and blocked automatic dispatch without independent evidence and approval. The combined deterministic CSV workflow case also distinguished planned cases from actual outcomes and rejected a universal accuracy claim.

This is initial synthetic design and executable scorer QA, not evidence of deployed model accuracy, host installation compatibility, or production readiness. The scorer does not grade raw AI outputs or establish statistical validity.
