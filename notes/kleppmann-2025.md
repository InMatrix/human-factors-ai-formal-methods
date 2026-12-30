---
id: kleppmann-2025
title: "Prediction: AI will make formal verification go mainstream"
short_title: "Kleppmann (2025) — AI & Mainstream FV"
authors: [Martin Kleppmann]
year: 2025
venue: "Blog Essay (Dec 2025)"
type: "Essay / Blog"
status: read
starting_point: false
themes:
  - specification-bottleneck
  - workflows-and-adoption
concepts:
  - proof-automation
  - trusted-kernel
  - spec-bottleneck
  - mainstream-adoption
  - economic-triage
  - incentive-mismatch
  - expertise-vs-vibecoding
paper_url: "https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html"
talk_url: "https://www.youtube.com/watch?v=SVOrURyOu_U"
relations:
  - target: lahiri-2026
    type: extended-by
  - target: prasad-2026
    type: contrasts-with
  - target: kaufman-2026
    type: stress-tested-by
  - target: shi-2025
    type: complements
  - target: sadowski-2018
    type: stress-tested-by
---

# Prediction: AI will make formal verification go mainstream

**Author:** Martin Kleppmann (December 8, 2025)  
**Links:** [Blog Post](https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html) · [Pragmatic Engineer Podcast (Formal verification @ 52:45)](https://www.youtube.com/watch?v=SVOrURyOu_U)

## Reading Guide (Before Reading)
- **Why this is in the core list:** Captures the optimistic thesis many verification experts at your summit will already hold: AI makes proof search cheap while proof checkers stay small and trusted, freeing humans to focus on *what* the system should do.
- **Questions to keep in mind:**
  1. What assumptions does Kleppmann make about how easy it is for humans to write and validate the specification once proofs are automated?
  2. How can you use his compiler/assembly analogy as a constructive setup in your talk before introducing the human-factors catch?
- **What to skim vs. read closely:** Short essay—read in full (10 min), and listen to the 52:45–1:00:12 segment of his Pragmatic Engineer interview for additional nuance on engineering trade-offs.

## Core Thesis & Evidence
- **Key Arguments:**
  - **Economic inflection point:** Historically, formal verification (Rocq, Isabelle, Lean, F*, Agda) was uneconomical—e.g., the 2009 seL4 microkernel (8,700 LOC C) took 20 person-years and 200,000 LOC of Isabelle (~23 lines of proof and 0.5 person-days per LOC), doable by only "a few hundred people in the world."
  - **Three converging forces:** (1) LLM-assisted proof search ("vericoding" benchmarks; Lean provers such as Aristotle, Logical Intelligence, DeepSeek-Prover-V2) will make verification vastly cheaper; (2) AI-generated code creates demand for FV so humans can skip reviewing code; (3) proof search is an ideal LLM use case because hallucinations are harmless—a small, itself-verified trusted proof checker deterministically rejects invalid proofs and forces retries.
  - **Compiler/assembly analogy:** Humans will specify high-level declarative properties and "vibe code" the implementation + proof, ignoring AI-generated code the way engineers ignore compiler-emitted machine code.
  - **Mainstream prediction:** Soon the limiting factor will not be technology, but "the culture change required for people to realise that formal methods have become viable in practice."
- **Assumptions to Stress-Test:**
  - **Spec-writing is treated as strictly easier and NL ↔ formal translation as a "manageable risk":** Kleppmann acknowledges the bottleneck shifts to defining specs, but asserts writing specs is "vastly easier" than proofs and that subtleties lost when AI translates between formal and natural language are a "manageable risk." In reality, formal specs precise enough to verify code often require *lower-level, more exhaustive detail* (frame conditions, invariants, environment assumptions) than most developers want to work in.
  - **Counter-trend to agentic coding ("expertise and careful thought" vs. vibe coding):** Kleppmann admits formal specs still require "expertise and careful thought"—the exact cognitive costs that agentic coding tools are explicitly marketed to reduce. As the developer population shifts toward lower formal expertise and less willingness for dense upfront reasoning, classical formal specification pulls *against* the macro trend. This raises a core design question: *what is the middle ground?* (e.g., concrete-first elucidation, partial/targeted invariants, budgeted cognitive forcing).
  - **Incomplete cost–benefit & triage economics:** Even if proof cost drops toward zero, formal methods surface many bugs whose *value of fixing is questionable* (exotic edge cases, over-constrained spec artifacts). Unconditional agentic auto-fixing is dangerous because a violation $P \not\models \varphi$ doesn't reveal whether $P$ or $\varphi$ is wrong and still incurs maintenance/behavioral risk—meaning a human **triage/materiality process** remains necessary.
  - **Mischaracterization of bug externalities (Principal–Agent mismatch):** Bugs are not purely a negative externality borne only by users; businesses *do* internalize bug costs via user churn and support burden. The real friction is intra-organizational: the business bears churn, whereas individual engineers bear immediate attention/opportunity cost and need a bug to cross a significance threshold to warrant action.

## Connections & Tensions
- **Extended by [Lahiri (2026)](lahiri-2026.md):** Elevates the spec problem Kleppmann calls a "manageable risk" into the central Grand Challenge (*Intent Formalization*).
- **Stress-tested by [Kaufman et al. (2026)](kaufman-2026.md):** Empirically stress-tests the "manageable risk" assumption—showing NL ↔ formal review risk is far more complex than implied (acceptance bias, flat overconfidence, backfiring under-specified comments) and establishing a baseline for tooling interventions.
- **Contrasts with [Prasad et al. (2026)](prasad-2026.md):** Letting AI help generate *both* spec and implementation + proof undermines independent redundancy ($P \models \varphi$); concrete scenario classification offers a concrete middle ground to the "expertise vs. vibe-coding" tension.
- **Stress-tested by [Sadowski et al. (2018)](sadowski-2018.md):** Industrial static analysis experience (effective false-positive budgets, developer attention thresholds) explains why rational individual-engineer incentives—not mere "culture change"—govern whether FM findings get fixed.
- **Complements [Shi et al. (2025)](shi-2025.md):** Proof automation changes economics, but real proof writers iteratively revise specs mid-proof rather than writing a clean upfront spec once.

## Summit Talk Takeaways
- **Act 1 steelman opener:** Validate the audience's excitement using Kleppmann's small-trusted-kernel argument and punchy phrases (*"handcrafted code (with all its artisanal bugs)"*).
- **The rhetorical pivot ("Spec as the new source code"):** We ignore assembly not just because compilers are sound, but because the *source language* matches human mental models. When formal specs become the new source code, any human-judgment failure at the spec boundary gets wrapped in a stronger stamp of false confidence.
- **Foil quote for Act 2:** Quote his line that NL ↔ formal translation loss *"seems like a manageable risk"* right before presenting Kaufman et al.'s empirical results.
- **Economic & socio-technical framing:** Push beyond `cost(proof) < cost(bugs)` to include **triage cost** (which FM bugs are worth fixing?), **principal–agent incentives** (company churn vs. engineer attention), and the **population-level tension** between FM's demand for "expertise and careful thought" and agentic coding's push toward lower cognitive friction.

