---
id: kaufman-2026
title: "Programmers Are Poor and Overconfident Judges of LLM-Generated Assertions"
short_title: "Kaufman et al. (2026) — Overconfident Judges"
authors: [Zhanna Kaufman, Yuriy Brun, Adithya Murali, Madeline Endres]
year: 2026
venue: "arXiv:2607.08885v1"
type: "Controlled Experiment + Think-Aloud"
status: reading
starting_point: true
themes:
  - judgment-and-overreliance
  - specification-bottleneck
concepts:
  - overconfidence
  - automation-bias
  - nl-explanations
  - postconditions
paper_url: "https://arxiv.org/abs/2607.08885v1"
talk_url: ""
relations:
  - target: endres-2024
    type: stress-tests
  - target: bucinca-2021
    type: explained-by
  - target: prasad-2026
    type: motivates
---

# Programmers Are Poor and Overconfident Judges of LLM-Generated Assertions ⭐

**Authors:** Zhanna Kaufman, Yuriy Brun, Adithya Murali, and Madeline Endres (July 2026)  
**Links:** [arXiv Abstract](https://arxiv.org/abs/2607.08885v1) · [PDF](https://arxiv.org/pdf/2607.08885v1)

## Reading Guide (Before Reading)
- **Why this is in the core list:** **Starting Point 1.** Provides the sharpest empirical challenge to the assumption that shifting developer review from code to LLM-generated specifications solves reliability.
- **Questions to keep in mind:**
  1. Why is there such a stark accuracy gap between judging correct (74%) vs. incorrect (49%) assertions despite identical confidence (~4/5)?
  2. What are the *five reasoning strategies* from the think-aloud study (RQ4), and notice how often participants spontaneously reached for **negative examples**—how does that connect to [Dyer et al. (2022)](./dyer-2022.md) and [Prasad et al. (2026)](./prasad-2026.md)?
  3. Why did low-quality natural-language comments *lower* accuracy while *raising* confidence?
- **What to skim vs. read closely:** Read RQ1, RQ2, and RQ4 (think-aloud strategies) in full; skim mixed-effects regression appendix details unless needed for Q&A.

## Core Thesis & Evidence *(fill in while reading)*
- **Method / Setup:** Controlled experiment ($N=86$ Python programmers) + think-aloud study ($N=10$).
- **Key Findings:** 74% vs. 49% accuracy ($p < 0.001$, $\text{OR} = 2.94$); flat ~4/5 confidence; NL comments gave no overall accuracy boost, and low-quality comments hurt accuracy ($p = 0.037$) while boosting confidence ($p = 0.005$).

## Connections & Tensions
- ...

## Summit Talk Takeaways
- ...
