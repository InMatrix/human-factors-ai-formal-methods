---
id: greenman-2023
title: "Little Tricky Logic: Misconceptions in the Understanding of LTL"
short_title: "Greenman et al. (2023) — Little Tricky Logic"
authors: [Ben Greenman, Sam Saarinen, Tim Nelson, Shriram Krishnamurthi]
year: 2023
venue: "‹Programming› 2023"
type: "Empirical Study"
status: to-read
starting_point: false
themes:
  - cognitive-foundations
concepts:
  - ltl-misconceptions
  - notation-semantics
  - nl-to-formal
  - expert-errors
paper_url: "https://arxiv.org/abs/2211.01677"
talk_url: "https://www.youtube.com/watch?v=AXemoZfS4IU"
relations:
  - target: krishnamurthi-2019
    type: builds-on
  - target: prasad-2026
    type: motivates
  - target: kaufman-2026
    type: complements
---

# Little Tricky Logic: Misconceptions in the Understanding of LTL

**Authors:** Ben Greenman, Sam Saarinen, Tim Nelson, and Shriram Krishnamurthi (*The Art, Science, and Engineering of Programming*, 2023)  
**Links:** [DOI: 10.22152/programming-journal.org/2023/7/7](https://doi.org/10.22152/programming-journal.org/2023/7/7) · [arXiv](https://arxiv.org/abs/2211.01677) · [VardiFest 2022 Talk (YouTube)](https://www.youtube.com/watch?v=AXemoZfS4IU)  
*(See also the [FM 2024 follow-up](https://cs.brown.edu/people/sk/Publications/Papers/Published/gpdzdkmnz-miscon-finite-infinite-ltl/) on finite-trace $\text{LTL}_f$.)*

## Reading Guide (Before Reading)
- **Why this is in the core list:** Proves empirically that even a tiny, standard logic (LTL)—and even among trained formal-methods researchers—harbors deep, systematic semantic misconceptions, especially in the critical **English → LTL** authoring direction.
- **Questions to keep in mind:**
  1. Why do these misconceptions matter *even more* with LLMs? (Hint: LLMs are trained on human-written formulas and prose, so they can embed the same misconceptions—and users who share them won't spot the error during review!)
  2. Notice how the findings led to concrete syntax changes in Alloy 6 / Electrum—a great example of human factors improving formal-language design.
- **What to skim vs. read closely:** Watch the short VardiFest talk, then read the misconception codebook (Section 5) and the comparison across LTL→English, English→LTL, and Trace Satisfaction; skim individual survey round logistics.

## Core Thesis & Evidence *(fill in while reading)*
- **Method / Setup:**
- **Key Findings:**

## Connections & Tensions
- ...

## Summit Talk Takeaways
- ...
