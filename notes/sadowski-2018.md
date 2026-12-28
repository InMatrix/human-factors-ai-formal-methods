---
id: sadowski-2018
title: "Lessons from Building Static Analysis Tools at Google"
short_title: "Sadowski et al. (2018) — Google Static Analysis"
authors: [Caitlin Sadowski, Edward Aftandilian, Alex Eagle, Liam Miller-Cushon, Ciera Jaspan]
year: 2018
venue: "Communications of the ACM (2018)"
type: "Industry Experience Report"
status: to-read
starting_point: false
themes:
  - workflows-and-adoption
concepts:
  - workflow-integration
  - false-positive-budget
  - developer-trust
  - actionable-feedback
paper_url: "https://storage.googleapis.com/gweb-research2023-media/pubtools/4365.pdf"
talk_url: ""
relations:
  - target: newcombe-2015
    type: complements
  - target: garavel-2020
    type: complements
  - target: kaufman-2026
    type: complements
---

# Lessons from Building Static Analysis Tools at Google

**Authors:** Caitlin Sadowski, Edward Aftandilian, Alex Eagle, Liam Miller-Cushon, and Ciera Jaspan (CACM, April 2018)  
**Links:** [PDF (Google Research)](https://storage.googleapis.com/gweb-research2023-media/pubtools/4365.pdf)

## Reading Guide (Before Reading)
- **Why this is in the core list:** Distills hard-won human-factors rules for deploying automated analysis at massive scale—rules that apply directly to AI-assisted verification tools competing for developer attention and trust.
- **Questions to keep in mind:**
  1. Look at Google's **effective false-positive budget** (<10% at code review; 0% at compile time). What is the analogous "noise budget" for LLM-generated specs, assertions, or verification warnings before engineers start ignoring them?
  2. Why did integrating checks into *code review* (Tricorder) succeed where standalone dashboards failed?
- **What to skim vs. read closely:** Short CACM article—read in full (15 min), focusing on developer trust, workflow integration, and feedback loops ("Not useful" buttons).

## Core Thesis & Evidence *(fill in while reading)*
- **Context & Tools:**
- **Key Principles:**

## Connections & Tensions
- ...

## Summit Talk Takeaways
- ...
