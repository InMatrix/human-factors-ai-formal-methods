# Theme 4: Cognitive Foundations — Misconceptions & Solver Output Comprehension

## Core Questions
- Which human errors in formal methods are *intrinsic to formal notations* (even without AI), and how do LLMs inherit or amplify them?
- Why do technically appealing solver outputs (e.g., single minimal models, raw counterexamples) often fail to help real users?
- What cognitive-science principles (contrasting cases, negative examples, variation theory) should guide verification tool output?

## Core Works
- [Krishnamurthi & Nelson (2019) — The Human in Formal Methods](../notes/krishnamurthi-2019.md)
- [Greenman et al. (2023) — Little Tricky Logic (LTL Misconceptions)](../notes/greenman-2023.md)
- [Dyer et al. (2022) — Applying Cognitive Principles to Model-Finding Output](../notes/dyer-2022.md)

## Working Synthesis *(living section — update as you read)*
- Human-factors breakdowns in formal methods predate LLMs: even formal-methods researchers harbor systematic misconceptions in small logics like LTL, especially in the authoring direction (English → formal).
- Grounding tool output in cognitive science (e.g., showing *negative* / constraint-violating instances alongside positive ones) measurably improves mental models and directly informs modern AI-assisted spec elucidation tools.
