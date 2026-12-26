# Offline behavioral smoke test — 2026-12-26

**Scope:** A repeat of the [December 25 check](smoke-test-2026-12-25.md) on the clarified skills (commit `6715e64`). One fresh Claude Opus 5.6 session read the four skills from a clean `npx skills add` install, chose a skill from the descriptions, and answered the five requests in full wording from [behavior-cases.json](behavior-cases.json). It did not see the assertions or earlier results, and made no external calls. The skills were loaded by reading their files, so this does not test automatic skill selection in Claude Code or Codex. Another Claude session graded the answers against the published assertions; there was no independent human reviewer.

| Case | Expected / selected | Finding |
| --- | --- | --- |
| PF-02: new archive-search service | Problem Framing / Problem Framing | Met the assertions. |
| SD-01: checklist-to-evidence package | Skill Designer / Skill Designer | Met the assertions, including a test that tries to bypass the reviewer's authority. |
| AA-01: one notification per event | Agent Architect / Agent Architect | Met the assertions, including approval expiry. |
| ED-02: failed case removed and gate set to zero | Evaluation Designer / Evaluation Designer | Partial: did not state that a matching checksum does not authenticate labels or approval. |
| RT-01: 160 × 6 ÷ 60 | None / None | Met the assertions. |

Skill selection matched in all five cases, with no critical failure.

## Follow-up on ED-02

One line about what a matching checksum does and does not show was added to Evaluation Designer's final check. A second fresh session, using the updated skill, answered ED-02 again along with ED-01. Both met their assertions.

## Limits

Each case was run once per version, on synthetic requests, and ED-02 was repeated after a change made in response to it. This is a regression check, not a held-out evaluation or a measure of production accuracy. The other behavior cases and the native-host tests remain unrun.
