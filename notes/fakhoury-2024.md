---
id: fakhoury-2024
title: "LLM-Based Test-Driven Interactive Code Generation: User Study and Empirical Evaluation (TiCoder)"
short_title: "Fakhoury et al. (2024) — TiCoder"
authors: [Sarah Fakhoury, Aaditya Naik, Georgios Sakkas, Saikat Chakraborty, Shuvendu K. Lahiri]
year: 2024
venue: "IEEE TSE 2024"
type: "User Study / SE"
status: to-read
starting_point: false
themes:
  - hitl-spec-elucidation
concepts:
  - intent-formalization
  - discriminative-tests
  - noisy-human-feedback
  - cognitive-load
paper_url: "https://arxiv.org/abs/2404.10100"
talk_url: "https://pnwplse.org/pnwplse-2023.html"
relations:
  - target: prasad-2026
    type: complements
  - target: lahiri-2026
    type: motivates
  - target: kasibatla-2026
    type: complements
---

# LLM-Based Test-Driven Interactive Code Generation: User Study and Empirical Evaluation (TiCoder)

**Authors:** Sarah Fakhoury, Aaditya Naik, Georgios Sakkas, Saikat Chakraborty, and Shuvendu K. Lahiri (IEEE TSE 2024)  
**Links:** [DOI: 10.1109/TSE.2024.3428972](https://doi.org/10.1109/TSE.2024.3428972) · [arXiv](https://arxiv.org/abs/2404.10100) · [PNW PLSE 2023 Talk Recording](https://pnwplse.org/pnwplse-2023.html)

## Reading Guide (Before Reading)
- **Why this is in the core list:** The closest general-purpose programming cousin to `PICK`—using discriminative unit tests to partially formalize user intent and prune candidate LLM programs, evaluated in a mixed-methods user study ($N=15$).
- **Questions to keep in mind:**
  1. Compare `TiCoder`'s two interaction modes (*pass/fail validation* vs. *writing the expected output*)—why did users make more mistakes on edge cases when supplying outputs?
  2. Look closely at the **noisy human feedback** risk: one mistaken user answer prunes all valid programs. How does this parallel `PICK`'s *Unsure* button and graceful zero-survivor exit?
- **What to skim vs. read closely:** Read the workflow design (Section IV) and the user study findings on accuracy, cognitive load, and noisy feedback closely; skim large-scale automated `pass@k@m` tables on MBPP/HumanEval.

## Core Thesis & Evidence *(fill in while reading)*
- **Method / Setup:**
- **Key Findings:**

## Connections & Tensions
- ...

## Summit Talk Takeaways
- ...
