# Theme 3: Human-in-the-Loop Spec Elucidation & Concrete Interaction Designs

## Core Questions
- If developers struggle to judge abstract formulas directly, what *can* they judge reliably?
- How can formal methods machinery (automata differencing, bounded model finding, discriminative tests) actively *drive* human-in-the-loop disambiguation?
- What happens when human feedback itself is noisy or uncertain ("Unsure" options, revocable decisions, graceful failure)?

## Core Works
- [Prasad, Austen, Fisler, & Krishnamurthi (2026) — `PICK` / Human Judgment as a Specification](../notes/prasad-2026.md) ⭐
- [Fakhoury et al. (2024) — `TiCoder`](../notes/fakhoury-2024.md)
- [Kasibatla et al. (2026) — Decision-Oriented Programming with `Aporia`](../notes/kasibatla-2026.md)

## Working Synthesis *(living section — update as you read)*
- Across three distinct formalisms—restricted formal languages (`PICK`), executable unit tests (`TiCoder`), and structured design decisions (`Aporia`)—the common pattern is **concrete recognition over abstract recall**.
- Crucially, human feedback is itself noisy: `PICK`'s *Unsure* option and *zero-survivor failure* and `TiCoder`'s finding on edge-case user errors show that human-in-the-loop formalization must be resilient to imperfect human answers.
