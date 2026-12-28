---
id: prasad-2026
title: "Meaningful Human-in-the-Loop Checking of GenAI Synthesis for Restricted Languages (PICK)"
short_title: "Prasad et al. (2026) — PICK"
authors: [Siddhartha Prasad, Skyler Austen, Kathi Fisler, Shriram Krishnamurthi]
year: 2026
venue: "ECOOP 2026 + Brown PLT Blog"
type: "PL/HCI System + User Study"
status: reading
starting_point: true
themes:
  - hitl-spec-elucidation
  - specification-bottleneck
concepts:
  - spec-elucidation
  - independent-redundancy
  - witness-sampling
  - meaningful-and-moderate
paper_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECOOP.2026.22"
blog_url: "https://blog.brownplt.org/2026/06/09/pick.html"
talk_url: ""
relations:
  - target: dyer-2022
    type: builds-on
  - target: greenman-2023
    type: builds-on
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

## Core Thesis & Evidence *(fill in while reading)*
- **Method / Setup:**
- **Key Findings:**

## Connections & Tensions
- ...

## Summit Talk Takeaways
- ...
