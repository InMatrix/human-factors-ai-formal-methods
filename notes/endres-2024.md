---
id: endres-2024
title: "Can Large Language Models Transform Natural Language Intent into Formal Method Postconditions?"
short_title: "Endres et al. (2024) — nl2postcond"
authors: [Madeline Endres, Sarah Fakhoury, Saikat Chakraborty, Shuvendu K. Lahiri]
year: 2024
venue: "FSE 2024"
type: "Empirical / SE"
status: to-read
starting_point: false
themes:
  - specification-bottleneck
concepts:
  - postconditions
  - nl-to-formal
  - discriminative-power
  - mutation-testing
paper_url: "https://arxiv.org/abs/2310.01831"
talk_url: "https://www.microsoft.com/en-us/research/wp-content/uploads/2023/10/FSE-24-nl2postcond-final-slides.pdf"
relations:
  - target: kaufman-2026
    type: stress-tested-by
  - target: lahiri-2026
    type: motivates
---

# Can Large Language Models Transform Natural Language Intent into Formal Method Postconditions?

**Authors:** Madeline Endres, Sarah Fakhoury, Saikat Chakraborty, and Shuvendu K. Lahiri (FSE 2024)  
**Links:** [arXiv](https://arxiv.org/abs/2310.01831) · [FSE '24 Slides (PDF)](https://www.microsoft.com/en-us/research/wp-content/uploads/2023/10/FSE-24-nl2postcond-final-slides.pdf)

## Reading Guide (Before Reading)
- **Why this is in the core list:** Establishes the `nl2postcond` paradigm—generating executable postconditions from natural language docstrings—which directly supplies both the motivation and the stimuli for [Kaufman et al. (2026)](./kaufman-2026.md).
- **Questions to keep in mind:**
  1. How do the authors operationalize specification quality (*correctness* vs. *discriminative power* via mutants)?
  2. Where do LLM-generated postconditions fail subtly (e.g., incomplete or overly weak assertions that still look plausible)?
- **What to skim vs. read closely:** Read the problem formulation, metrics (Section 2–3), and qualitative error analysis closely; skim prompt-engineering ablation tables.

## Core Thesis & Evidence *(fill in while reading)*
- **Method / Setup:**
- **Key Findings:**

## Connections & Tensions
- ...

## Summit Talk Takeaways
- ...
