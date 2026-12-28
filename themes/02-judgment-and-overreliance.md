# Theme 2: Human Judgment, Automation Bias & Overconfidence

## Core Questions
- Can developers actually spot subtle flaws in machine-generated assertions, invariants, or formal specs?
- Why do natural-language explanations of formal artifacts fail—or actively create dangerous *illusions of understanding*?
- How do we design verification UIs that disrupt System-1 rubber-stamping without destroying adoption?

## Core Works
- [Kaufman, Brun, Murali, & Endres (2026) — Poor and Overconfident Judges](../notes/kaufman-2026.md) ⭐
- [Buçinca, Malaya, & Gajos (2021) — Cognitive Forcing Functions](../notes/bucinca-2021.md)

## Working Synthesis *(living section — update as you read)*
- Shifting developer review from code to compact assertions does not automatically yield reliable oversight: developers show sharp correctness asymmetry (74% on correct vs. 49% on incorrect assertions) with flat, high confidence (~4/5).
- HCI research on AI-assisted decision-making explains why: passive explanations are processed heuristically. **Cognitive forcing functions** reduce overreliance, but trade off against subjective user preference—directly echoing the "meaningful vs. moderate" design tension in [Prasad et al. (2026)](../notes/prasad-2026.md).
