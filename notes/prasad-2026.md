---
id: prasad-2026
title: "Meaningful Human-in-the-Loop Checking of GenAI Synthesis for Restricted Languages (PICK)"
short_title: "Prasad et al. (2026) — PICK"
authors: [Siddhartha Prasad, Skyler Austen, Kathi Fisler, Shriram Krishnamurthi]
year: 2026
venue: "ECOOP 2026 + Brown PLT Blog"
type: "PL/HCI System + User Study"
status: read
starting_point: true
themes:
  - hitl-spec-elucidation
  - specification-bottleneck
  - cognitive-foundations
concepts:
  - spec-elucidation
  - independent-redundancy
  - witness-sampling
  - meaningful-and-moderate
  - contrasting-cases
  - distributed-cognition
  - active-learning-hci
  - developer-personas
paper_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECOOP.2026.22"
blog_url: "https://blog.brownplt.org/2026/06/09/pick.html"
talk_url: ""
relations:
  - target: dyer-2022
    type: builds-on
  - target: greenman-2023
    type: builds-on
  - target: kleppmann-2025
    type: contrasts-with
  - target: lahiri-2026
    type: complements
  - target: kaufman-2026
    type: motivated-by
  - target: fakhoury-2024
    type: complements
  - target: kasibatla-2026
    type: complements
---

# Meaningful Human-in-the-Loop Checking of GenAI Synthesis for Restricted Languages (PICK) ⭐

**Authors:** Siddhartha Prasad, Skyler Austen, Kathi Fisler, and Shriram Krishnamurthi (ECOOP 2026)  
**Links:** [Brown PLT Blog: *Human Judgment as a Specification*](https://blog.brownplt.org/2026/06/09/pick.html) · [ECOOP 2026 Paper (LIPIcs)](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECOOP.2026.22) · [Artifact](https://drops.dagstuhl.de/entities/document/10.4230/DARTS.12.1.7)

## Reading Guide (Before Reading)
- **Why this is in the core list:** **Starting Point 2.** Demonstrates how classical formal-language properties (closure under negation/intersection + witness sampling) can power a *meaningful and moderate* human-in-the-loop spec elucidation workflow across regexes, LTL, and ABAC.
- **Questions to keep in mind:**
  1. Why is the **two-scenario presentation** cognitively important (Section 6), and how does the *Unsure* option + *asymmetric accept/reject scoring* prevent false convergence?
  2. Where are the boundaries of PICK—what happens when we move from bounded/decidable formalisms to richer program specs (e.g., Dafny, Verus, Lean)?
  3. Notice the argument about **independent redundancy** in verification ($P \models \varphi$) vs. synthesis ($\varphi \Rightarrow P$)—a killer framing for verification experts!
- **What to skim vs. read closely:** Read the blog post for high-level framing, then read Sections 1–2 (algorithm & design choices) and Section 6 (cognitive-science rationale & study results) of the ECOOP paper closely; skim per-domain encoding details unless presenting one as an example.

## Core Thesis & Evidence
- **Core Framing & Target Persona:**
  - **Independent Redundancy ($P \models \varphi$ vs. $\varphi \Rightarrow P$):** Verification is informative only because $P$ and $\varphi$ are written *independently*. Synthesis ($\varphi \Rightarrow P$) is correct-by-construction—which means **incorrect-by-construction** when $\varphi$ is wrong. *"More models give you more agreement, faster. They do not necessarily give you more redundancy."* PICK recovers an independent witness via **human judgment on concrete scenarios** (*spec elucidation*): *"The user arrives with a vague intent; PICK helps sharpen it... not by interrogating them about formulae but by forcing them to commit on questions the prompt leaves implicit."*
  - **Target Persona ("Responsible Programmer" ≈ Microsoft's *Elvis*):** Explicitly designs for pragmatic programmers who care about quality yet are busy and satisficing—not the *Einstein* formal-methods specialist or stereotyped careless *Mort*. Interaction must be both **meaningful** (concrete, impactful decisions—not rubber-stamping formulas or security alerts) and **moderate** (fast convergence, few clicks).
  - **Future-proof against stronger LLMs:** Smarter models do not make user intent more articulate (e.g., whether "countries of North America" includes the Caribbean); they make candidate generation faster, shifting effort *toward* elucidation.
- **Algorithm & Design Mechanics (Sections 2–3):**
  - **Domain-independent controller** instantiated across **Regex**, **LTL**, and **ABAC policies**, requiring only **closure under negation & intersection** and **decidable membership + fast witness sampling** (sophomore theory of computation / bounded SAT/SMT).
  - **Candidate pool (~4):** Agnostic to candidate source—supports multiple models, higher-temperature sampling of a single model for different readings, or syntactic/misconception-driven mutants. **Semantic equivalence clustering** collapses candidates whose symmetric difference $(L(f_i) \setminus L(f_j)) \cup (L(f_j) \setminus L(f_i)) = \emptyset$ (via DFA equivalence, Spot Büchi automata, or SAT/SMT `UNSAT`).
  - **Language overlap & multi-candidate voting:** Each candidate $f$ defines a set of accepted scenarios $L(f)$; because candidates from the same prompt overlap heavily, one human classification casts an Upvote/Downvote across *all* candidates simultaneously.
  - **Asymmetric, error-tolerant scoring & Unsure:** Early pilots with a Downvote threshold of **1** caused large percentages of participants to eliminate *all* candidates (showing **noisy human judgment on tricky edge cases**, not a contradiction with [Kaufman et al.'s](kaufman-2026.md) acceptance bias on abstract formulas). Raising elimination to **2 Downvotes** adds error tolerance; requiring **≥1 Upvote** prevents passive selection; **Unsure** allows non-blocking exploration; zero survivors **usefully fails** rather than shipping a bad candidate.
  - **Interaction pacing & cognitive science (Sections 2.3 & 6):** Shows **two scenarios side-by-side** grounded in **contrasting cases** (Schwartz et al., 2011; Rittle-Johnson & Star, 2007/2009), **variation theory** (Marton, 2014), perceptual differentiation, and negative information ([Dyer et al., 2022](dyer-2022.md)). Caps scenario generation at **~1 second**, prioritizing *sustaining a snappy, clarifying interaction* over computing an information-theoretically optimal partition—echoing **Don Norman's *Emotional Design* (Visceral/Behavioral levels)** and suggesting room for **meaningful epistemic gamification** (e.g., live candidate elimination / edge-case hunting without encouraging rush-to-green).
  - **Connection to Programming by Example (PbE):** PICK flips classical PbE into **active, LLM-seeded discriminative PbE** (recognition over recall), while letting users amend machine-generated scenarios to author their own situated examples.
- **Empirical Studies & Methodological Observations (Sections 4–5):**
  - **Three unmoderated studies** with participants recruited from a crowdsourcing platform (Regex: Control / With List / Without List, $N=50$ each; ABAC: same 3 conditions; LTL: Without List vs. historical baselines `P23` and `FM24`). Both PICK modes significantly outperformed static candidate reading and helped catch no-match cases. On LTL `RedOnce`, novices with PICK outperformed prior trained cohorts (**Fisher's exact test** $p < 0.001, \text{OR} \approx 6.3$—used instead of $\chi^2$ due to small/skewed 2×2 cells and external cohort comparisons).
  - **Self-reported preference caveat (Sec 4.2.2):** In both `With List` and `Without List`, 44/50 rated seeing candidates "somewhat" or "very useful" (and among advanced regex users, 8/10 `With List` and 9/14 `Without List` said seeing candidates *was / would be* "very useful"). Treat cautiously: `Without List` is a **hypothetical** self-report ("more info must be better"), and `With List` reflects classic **preference–performance dissociation** (felt transparency/control without guaranteed accuracy gain).
  - **Subset/superset vs. overlapping errors in ABAC Control (Sec 4.3.2):** Control users who picked a wrong policy strongly favored subset/superset policies over overlapping ones. Likely cognitive mechanism: subsets and supersets make **one-sided errors** (100% pass on either positive-case checking or negative-case checking, plus omission neglect), whereas overlapping policies expose **two error surfaces** and fail both mental heuristics.
  - **Threats to validity & Distributed Cognition (Sec 5):** Because the studies were unmoderated online, Control participants (and P23/FM24 cohorts) were unobserved regarding **external cognitive aids** (scratch paper, `regex101`, REPLs). Viewed through **Distributed Cognition** (Hutchins, 1995; Zhang & Norman, 1994), PICK re-architects the human–tool cognitive division of labor—turning the formal solver into an **external imagination engine** that surfaces adversarial boundary cases humans fail to recall on scratch paper.
  - **Unstudied dimension — Workflow Timing (Situated Action):** PICK runs synchronously at synthesis time; it did not study *when* elucidation should fire (too early → unformed intent; too late → sunk-cost bias; just-in-time / revisitable commitments needed).
- **Boundaries, Industrial Landscape & Research Opportunities:**
  - **Formal boundaries:** Expressive specs (Dafny, Verus, Lean with quantifiers/heaps/concurrency) lack decidable ~1 s witness sampling; complex system witnesses require trace visualization / simulated environments; correlated LLM misconceptions shared by *all* candidates can escape set-difference sampling unless misconception mutants are injected.
  - **Real-world adoption status:** No large-scale industrial deployment of PICK itself yet (beyond the `PICK:Regex` VS Code extension); closest industrial cousins are **AWS Zelkova / IAM Access Analyzer / Cedar** (SMT policy-difference witnesses) and **Excel FlashFill / PROSE** (example-based disambiguation). Policy/config languages look like the clearest near-term beachhead.
  - **Opportunities to extend the LTL study (domains with empirical misconception catalogs & human baselines, Sec 4.4.1):**
    - **SQL:** Validated misconception catalog & instrument (`MSMI1`, Miedema et al., ICER 2021, ICER 2023, Koli Calling '23/2024: `NULL`, `GROUP BY`, `JOIN` fan-out, `HAVING` vs. `WHERE`) + SMT-checkable bounded SQL equivalence (`Cosette` / `QED`).
    - **Regular Expressions:** Empirical error studies (Michael et al., ASE 2019; Okuboyejo et al., 2021).
    - **Relational Logic (Alloy / Forge):** Class-sourced modeling misconceptions (Prasad et al., Koli Calling 2022) & conceptual mutation testing (Prasad et al., ‹Programming› 2024).
    - **Rust Ownership / Borrow Checking:** Empirical misconception inventories & grounded conceptual models (Crichton et al., OOPSLA 2023, OOPSLA 2024).
    - **High-impact gap to build:** IAM/Cedar, firewall rules, JSON Schema / TypeScript types, Cron/YAML—decidable/bounded industrial languages that currently lack empirical misconception catalogs.
  - **HCI Literature on Information-Driven / Active-Learning Interaction (Sec 6):** Beyond PL venues (Ji et al., PLDI 2020; Tiwari et al., 2020), HCI venues extensively studied active querying—**Mayer et al. (UIST 2015, `FlashProg`)**, **Zhang et al. (UIST 2020; CHI 2021)**, **Amershi et al. (UIST 2009; CHI 2010; *AI Magazine* 2014)**, **Cakmak, Chao, & Thomaz (*IEEE T-AMD* 2010; Chao et al., HRI 2010)**, **Kulesza et al. (CHI 2014, Structured Labeling; IUI 2015, Explanatory Debugging)**, **Ghai et al. (PACMHCI CSCW 2021, Explainable Active Learning)**, **Dudley & Kristensson (ACM TiiS 2018)**, and **Huang et al. (NIPS 2016, *Active Learning with Oracle Epiphany*)**. Core HCI lesson (with model-training implications): *maximally informative* boundary queries are often the *hardest and most frustrating* for humans—systems and training objectives must jointly optimize **information gain × human answerability / intent-clarification value**.

## Connections & Tensions
- **Contrasts with [Kleppmann (2025)](kleppmann-2025.md):** Exposes why letting AI generate both $P$ and $\varphi$ collapses verification's independent redundancy, while offering a concrete middle ground for the *Elvis* ("responsible programmer") persona.
- **Complements [Lahiri (2026)](lahiri-2026.md):** Operationalizes "show, don't tell" and grounds the spec-validation regress in concrete human judgment—showing how intent is *elucidated* (co-constructed) rather than passively extracted.
- **Motivated by [Kaufman et al. (2026)](kaufman-2026.md):** Bypasses formula-reading acceptance bias and NL-comment fluency traps by hiding formulas (`Without List`) and mechanically generating negative/contrasting examples.
- **Builds on [Greenman et al. (2023)](greenman-2023.md) and [Dyer et al. (2022)](dyer-2022.md):** Uses empirical LTL misconceptions to seed candidates/baselines and cognitive-science principles of contrasting & negative examples to design the 2-scenario UI.
- **Complements [Fakhoury et al. (2024)](fakhoury-2024.md) and [Kasibatla et al. (2026)](kasibatla-2026.md):** Shares discriminative example querying with `TiCoder` and motivates persistent, revisitable decision workflows (`Aporia`) to address PICK's open workflow-timing question.

## Summit Talk Takeaways
- **Act 1 & Act 4 anchor — Independent Redundancy:** Contrast $P \models \varphi$ (needs independent witnesses) vs. $\varphi \Rightarrow P$ (incorrect-by-construction when $\varphi$ is wrong), and quote: *"More models give you more agreement, faster. They do not necessarily give you more redundancy."*
- **Design for *Elvis*, not *Einstein*:** Introduce **"meaningful and moderate"** as the two-axis HCI benchmark for formal methods tools—and frame PICK through **Distributed Cognition** as turning formal solvers into *external imagination engines*.
- **Why pure math isn't enough for HITL:** Highlight PICK's pragmatic relaxations (2-downvote error tolerance, `Unsure`, 1 s cap over optimal info-gain partitions, two contrasting scenarios) and link them to HCI's active-learning lessons (*Oracle Epiphany*, Amershi et al., Cakmak & Thomaz).
- **Open provocations for verification experts:** (1) *Which verification languages beyond regex/LTL/ABAC can support fast contrasting-witness elucidation (e.g., SQL, Cedar/IAM)?* (2) *Where do we build empirical misconception catalogs next?* (3) *When in an agentic workflow should elucidation fire so it supports situated intent without interrupting flow?*

