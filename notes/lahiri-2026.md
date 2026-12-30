---
id: lahiri-2026
title: "Intent Formalization: A Grand Challenge for Reliable Coding in the Age of AI Agents"
short_title: "Lahiri (2026) — Intent Formalization"
authors: [Shuvendu K. Lahiri]
year: 2026
venue: "arXiv:2603.17150"
type: "Vision / Survey"
status: read
starting_point: false
themes:
  - specification-bottleneck
  - hitl-spec-elucidation
concepts:
  - intent-formalization
  - spec-validation
  - ai-agents
  - vacuous-specs
  - pay-as-you-go-spectrum
  - gentle-slope
  - situated-intent
  - satisficing
  - show-dont-tell
paper_url: "https://arxiv.org/abs/2603.17150"
blog_url: "https://risemsr.github.io/blog/2026-03-05-shuvendu-intent-formalization/"
talk_url: "https://conf.researchr.org/home/splash-issta-2026/specops-2026"
relations:
  - target: endres-2024
    type: builds-on
  - target: fakhoury-2024
    type: builds-on
  - target: kaufman-2026
    type: stress-tested-by
  - target: kleppmann-2025
    type: extends
  - target: prasad-2026
    type: complements
  - target: shi-2025
    type: complements
---

# Intent Formalization: A Grand Challenge for Reliable Coding in the Age of AI Agents

**Authors:** Shuvendu K. Lahiri (2026)  
**Links:** [arXiv](https://arxiv.org/abs/2603.17150) · [Microsoft Research RISE Blog](https://risemsr.github.io/blog/2026-03-05-shuvendu-intent-formalization/) · [SpecOps 2026 Keynote Page](https://conf.researchr.org/home/splash-issta-2026/specops-2026)

## Reading Guide (Before Reading)
- **Why this is in the core list:** Frames *intent formalization*—translating informal human intent into validated formal artifacts—as the central bottleneck for AI coding agents.
- **Questions to keep in mind:**
  1. Which parts of specification validation does Lahiri believe can be automated (e.g., mutation/completeness metrics), and where is a human strictly irreplaceable?
  2. How does this vision respond to the overconfidence trap shown in [Kaufman et al. (2026)](./kaufman-2026.md)?
- **What to skim vs. read closely:** Read the problem formulation, taxonomy of specification quality failure modes (weak/vacuous specs), and the human-in-the-loop agenda closely; skim individual system summaries you'll read separately (`TiCoder`, `nl2postcond`).

## Core Thesis & Evidence
- **Key Arguments:**
  - **The Intent Gap amplified by AI:** *"AI-generated code is plausible by construction, not correct by construction."* Vibe coding and coding agents bypass human code review (*scale without scrutiny*) while hiding subtle errors behind fluent code (*plausibility without correctness*).
  - **Pay-as-you-go spectrum (a "gentle slope"):** Unlike *autoformalization* (translating a complete NL spec) or informal *spec-driven development* (e.g., GitHub Spec Kit, uncheckable), intent formalization offers a 4-level spectrum of checkable artifacts: (1) **Tests** (I/O examples, e.g., `TiCoder`), (2) **Code Contracts** (executable assertions, pre/postconditions, class invariants, e.g., `nl2postcond`, `ClassInvGen`—properties that can be checked via unit tests, runtime monitoring, or property-based testing), (3) **Logical Contracts** (Dafny/F*/Verus with quantifiers and ghost state, e.g., `Auto-Verus`, `VeriStruct`), and (4) **DSLs** compiled into provably correct code (`3DGen` + `EverParse` → 20 verified protocol parsers: DNS, TLS, QUIC).
  - **Automating spec quality without code:** Defines **soundness** (holds on valid I/O tests $(i, o) \in T$) and **completeness** (rejects mutated outputs $o'$, extended symbolically for non-executable Dafny/Verus quantifiers). On a GPT-4 Dafny benchmark (Misu et al., 2024), automated completeness caught a missing bi-implication (`==>` instead of `<==>`, allowing the empty list trivially) that *expert human reviewers* had labeled "strong" (plus 3 mislabeled and 2 inconsistent specs overall). Filtering with these metrics boosted `Auto-Verus` proof accuracy 3.6× over GPT-4o zero-shot.
  - **Interactive disambiguation (`TiCoder`):** Prioritizing tests where candidate implementations disagree (`Yes / No / Undef`) raised developers' correct evaluation of AI code from 40% to 84% and significantly lowered cognitive load ($p = 0.007$, $N = 15$).
- **Open Challenges Highlighted (7 in §4):**
  - Scaling beyond self-contained algorithmic benchmarks to real-world systems (mutable state, async/concurrency, dependencies); *change intent* and compositionality over existing codebases; cost-effectively identifying *what* to clarify by bug-prevention value; automated spec-validation metrics; rich logics/quantifiers; human-AI interaction for specification; workflow integration (issues, code review, CI/CD).
- **Blind Spots & Human-Factors Critiques:**
  - **The "Pre-Existing Spec" fallacy (Situated Action & Satisficing):** Lahiri writes that *"the user's intent exists only in the user's head."* In practice, *complete* intent rarely exists upfront at the start of an agentic session—specs aren't a natural phenomenon waiting to be extracted. HCI theories of **situated action** (Suchman: intent is co-constructed in response to concrete situations/artifacts) and **satisficing** (Simon: developers stop refining once behavior is good enough for their context) explain why interactive tools must *scaffold intent formation*, not just extract a pre-formed spec.
  - **Burden-shifting regress ("where does this end?"):** Code → specs → tests to validate specs risks an infinite verification regress. The regress only bottoms out at **human judgment over concrete, observable behavior**.
  - **Model behavior vs. inherent LLM limitation:** Treating ambiguity resolution ("remove duplicates") as something humans solve via conversation while LLMs guess conflates *default RLHF behavior* with an inherent limitation—though conversational answers still need to be crystallized into checkable artifacts.
  - **Semantic usefulness ≠ human-aligned abstraction:** LLM postconditions catching 1-in-8 Defects4J bugs proves semantic utility, not that those specs match the abstraction level at which humans naturally reason.
  - **NL explanations blind spot vs. "Show, don't tell":** In §4, Lahiri proposes *"natural language explanations of formal properties"* for human-AI interaction—directly colliding with [Kaufman et al. (2026)](kaufman-2026.md). A more effective HCI paradigm is **"show, don't tell"**: showing concrete behaviors (and, for real-world systems beyond function-level postconditions, using **simulated deployment environments**) to elicit grounded user feedback.
  - **Expert reviewer vs. actual user:** Open empirical question whether the *actual user* (with task context) would spot Listing 3's `==>` vs. `<==>` bug better than an outside expert reviewer, or whether concrete failing witnesses (`result = []`) are still needed.

## Connections & Tensions
- **Extends [Kleppmann (2025)](kleppmann-2025.md):** Turns Kleppmann's "manageable risk" into the central Grand Challenge, and answers our "expertise vs. vibe-coding" tension with a **pay-as-you-go / gentle-slope** spectrum.
- **Stress-tested by [Kaufman et al. (2026)](kaufman-2026.md):** Directly challenges Lahiri's §4 proposal for natural-language explanations of formal properties and tests whether programmers can reliably judge LLM-generated assertions.
- **Complements [Prasad et al. (2026)](prasad-2026.md):** Answers our "where does the regress end?" question by grounding specs in concrete scenario classification (*Human Judgment as a Specification*)—embodying **"show, don't tell"** and situated intent formation.
- **Builds on [Endres et al. (2024)](endres-2024.md) and [Fakhoury et al. (2024)](fakhoury-2024.md):** Draws its core empirical evidence from `nl2postcond` and `TiCoder`.
- **Complements [Shi et al. (2025)](shi-2025.md):** Real proof writers revising specs mid-proof empirically illustrates our *situated intent* critique.

## Summit Talk Takeaways
- **Quotable framing for Act 1:** *"AI-generated code is plausible by construction, not correct by construction"* and *"closing the intent gap will determine whether AI makes software more reliable or merely more abundant."*
- **Adopt "pay-as-you-go / gentle slope"** as the constructive bridge between vibe coding and full formal verification—teams reap immediate value from lightweight specs and climb only where risk warrants it.
- **Challenge the "spec-in-the-head" premise:** Use **situated action** and **satisficing** to argue that complete intent isn't sitting in the developer's head waiting to be extracted; verification tools must help humans *form* intent through concrete feedback.
- **Design principle for Act 4 — "Show, don't tell":** Contrast Lahiri's §4 call for NL explanations of formal properties against showing concrete witnesses and **simulated deployment environments** for system-level postconditions.
- **Use Listing 3 (`==>` vs. `<==>`)** to show both the value of automated completeness checks *and* how easily abstract formulas fool even expert reviewers.

