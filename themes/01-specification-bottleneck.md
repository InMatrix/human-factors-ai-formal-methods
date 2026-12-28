# Theme 1: The Specification Bottleneck & Independent Redundancy in the AI Era

## Core Questions
- When AI makes *proof generation* cheap, why does *specification* become the primary failure mode (vacuous, weakened, or misaligned specs)?
- Why can't "more LLMs" or LLM-as-a-judge replace independent human intent?
- What is the difference between *verifying code against a spec* and *validating that a spec captures human intent*?

## Core Works
- [Lahiri (2026) — Intent Formalization: A Grand Challenge](../notes/lahiri-2026.md)
- [Kleppmann (2025) — AI Will Make Formal Verification Go Mainstream](../notes/kleppmann-2025.md)
- [Endres et al. (2024) — `nl2postcond`](../notes/endres-2024.md)
- *Cross-links:* [Prasad et al. (2026)](../notes/prasad-2026.md) (independent redundancy), [Kaufman et al. (2026)](../notes/kaufman-2026.md) (human auditing limits)

## Working Synthesis *(living section — update as you read)*
- Verification ($P \models \varphi$) is informative only when $P$ and $\varphi$ encode independent witnesses of intent. If an LLM generates both from a lossy natural-language prompt, shared priors and misconceptions collapse that redundancy.
- Mutation-based *discriminative power* (`nl2postcond`) and semi-automated spec quality metrics (Lahiri 2026) help detect vacuous specs, but cannot resolve ambiguity that exists only in the human's head.
