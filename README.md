# Human Factors in AI-Assisted Formal Methods for Software Engineering

A living literature review, structured reading-note repository, and interactive knowledge map synthesizing key human-factors questions in applying formal methods to software engineering—especially with AI assistance.

> **[Explore the Interactive Knowledge Graph & Mindmap →](https://inmatrix.github.io/human-factors-ai-formal-methods/)**  
> *(Auto-generated from [`notes/`](notes/) on every push via GitHub Pages.)*

---

## Core Tension & Motivation

As large language models (LLMs) and coding agents lower the cost of generating both **code** and **proof scripts**, the bottleneck in formal software engineering is shifting from *mechanizing proofs* to **eliciting, comprehending, and validating human intent**.

Two starting-point works anchor this review:
1. **The Reviewing Illusion ([Kaufman et al., 2026](notes/kaufman-2026.md)):** Shifting developer review from code to LLM-generated assertions runs into severe overconfidence—49% accuracy on incorrect assertions, ~4/5 confidence, and natural-language explanations that fail to help (or actively mislead).
2. **Independent Redundancy & Concrete Judgment ([Prasad et al., 2026](notes/prasad-2026.md)):** Verification ($P \models \varphi$) relies on *independent witnesses* to intent. Keeping humans meaningfully and moderately in the loop requires concrete scenario classification (`PICK`) rather than abstract formula inspection.

---

## Literature Map (Auto-Generated Overview)

> For filtering by subtopic/status, clickable reading guides, and an expandable Markmap mindmap, open the **[interactive site](https://inmatrix.github.io/human-factors-ai-formal-methods/)**.

<!-- MAP_START -->
```mermaid
flowchart LR
  subgraph specification_bottleneck["1. Specification Bottleneck & Redundancy"]
    lahiri_2026["Lahiri (2026) — Intent Formalization"]
    kleppmann_2025["Kleppmann (2025) — AI & Mainstream FV"]
    endres_2024["Endres et al. (2024) — nl2postcond"]
  end
  subgraph judgment_and_overreliance["2. Human Judgment, Bias & Overconfidence"]
    kaufman_2026["⭐ Kaufman et al. (2026) — Overconfident Judges"]
    bucinca_2021["Buçinca et al. (2021) — Cognitive Forcing"]
  end
  subgraph hitl_spec_elucidation["3. HITL Spec Elucidation & Interaction"]
    kasibatla_2026["Kasibatla et al. (2026) — Aporia"]
    prasad_2026["⭐ Prasad et al. (2026) — PICK"]
    fakhoury_2024["Fakhoury et al. (2024) — TiCoder"]
  end
  subgraph cognitive_foundations["4. Cognitive Foundations & Misconceptions"]
    greenman_2023["Greenman et al. (2023) — Little Tricky Logic"]
    dyer_2022["Dyer et al. (2022) — Model-Finding Output"]
    krishnamurthi_2019["Krishnamurthi & Nelson (2019) — Human in FM"]
  end
  subgraph workflows_and_adoption["5. Verification Workflows & Adoption"]
    shi_2025["Shi et al. (2025) — QED in Context"]
    garavel_2020["Garavel et al. (2020) — FM Expert Survey"]
    sadowski_2018["Sadowski et al. (2018) — Google Static Analysis"]
    newcombe_2015["Newcombe et al. (2015) — AWS TLA+"]
  end
  bucinca_2021 -->|"explains"| kaufman_2026
  bucinca_2021 -->|"complements"| prasad_2026
  dyer_2022 -->|"builds-on"| krishnamurthi_2019
  dyer_2022 -->|"motivates"| prasad_2026
  dyer_2022 -->|"complements"| kaufman_2026
  endres_2024 -->|"stress-tested-by"| kaufman_2026
  endres_2024 -->|"motivates"| lahiri_2026
  fakhoury_2024 -->|"complements"| prasad_2026
  fakhoury_2024 -->|"motivates"| lahiri_2026
  fakhoury_2024 -->|"complements"| kasibatla_2026
  garavel_2020 -->|"complements"| krishnamurthi_2019
  garavel_2020 -->|"complements"| newcombe_2015
  garavel_2020 -->|"complements"| sadowski_2018
  garavel_2020 -->|"motivates"| shi_2025
  greenman_2023 -->|"builds-on"| krishnamurthi_2019
  greenman_2023 -->|"motivates"| prasad_2026
  greenman_2023 -->|"complements"| kaufman_2026
  kasibatla_2026 -->|"complements"| prasad_2026
  kasibatla_2026 -->|"complements"| fakhoury_2024
  kasibatla_2026 -->|"complements"| shi_2025
  kaufman_2026 -->|"stress-tests"| endres_2024
  kaufman_2026 -->|"explained-by"| bucinca_2021
  kaufman_2026 -->|"motivates"| prasad_2026
  kleppmann_2025 -->|"contrasts-with"| prasad_2026
  kleppmann_2025 -->|"stress-tested-by"| kaufman_2026
  kleppmann_2025 -->|"complements"| shi_2025
  krishnamurthi_2019 -->|"motivates"| greenman_2023
  krishnamurthi_2019 -->|"motivates"| dyer_2022
  krishnamurthi_2019 -->|"motivates"| prasad_2026
  krishnamurthi_2019 -->|"complements"| garavel_2020
  lahiri_2026 -->|"builds-on"| endres_2024
  lahiri_2026 -->|"builds-on"| fakhoury_2024
  lahiri_2026 -->|"motivated-by"| kaufman_2026
  lahiri_2026 -->|"complements"| kleppmann_2025
  newcombe_2015 -->|"complements"| sadowski_2018
  newcombe_2015 -->|"complements"| garavel_2020
  newcombe_2015 -->|"complements"| kleppmann_2025
  prasad_2026 -->|"builds-on"| dyer_2022
  prasad_2026 -->|"builds-on"| greenman_2023
  prasad_2026 -->|"complements"| fakhoury_2024
  prasad_2026 -->|"complements"| kasibatla_2026
  sadowski_2018 -->|"complements"| newcombe_2015
  sadowski_2018 -->|"complements"| garavel_2020
  sadowski_2018 -->|"complements"| kaufman_2026
  shi_2025 -->|"nuances"| kleppmann_2025
  shi_2025 -->|"complements"| kasibatla_2026
  shi_2025 -->|"builds-on"| garavel_2020
```
<!-- MAP_END -->

---

## Core Bibliography (15 Works)

| # | Work | Subtopic | Status | Links |
|---:|---|---|---|---|
| 1 | [Lahiri (2026) — *Intent Formalization: A Grand Challenge*](notes/lahiri-2026.md) | [1. Spec Bottleneck](themes/01-specification-bottleneck.md) | `to-read` | [arXiv](https://arxiv.org/abs/2603.17150) · [Blog](https://risemsr.github.io/blog/2026-03-05-shuvendu-intent-formalization/) · [Keynote](https://conf.researchr.org/home/splash-issta-2026/specops-2026) |
| 2 | [Kleppmann (2025) — *AI Will Make Formal Verification Go Mainstream*](notes/kleppmann-2025.md) | [1. Spec Bottleneck](themes/01-specification-bottleneck.md) | `to-read` | [Essay](https://martin.kleppmann.com/2025/12/08/ai-formal-verification.html) · [🎥 Podcast @ 52:45](https://www.youtube.com/watch?v=SVOrURyOu_U) |
| 3 | [Endres et al. (2024) — `nl2postcond`](notes/endres-2024.md) | [1. Spec Bottleneck](themes/01-specification-bottleneck.md) | `to-read` | [arXiv](https://arxiv.org/abs/2310.01831) · [Slides](https://www.microsoft.com/en-us/research/wp-content/uploads/2023/10/FSE-24-nl2postcond-final-slides.pdf) |
| 4 | ⭐ [Kaufman et al. (2026) — *Poor & Overconfident Judges*](notes/kaufman-2026.md) | [2. Judgment & Bias](themes/02-judgment-and-overreliance.md) | `reading` | [arXiv](https://arxiv.org/abs/2607.08885v1) · [PDF](https://arxiv.org/pdf/2607.08885v1) |
| 5 | [Buçinca et al. (2021) — *Cognitive Forcing Functions*](notes/bucinca-2021.md) | [2. Judgment & Bias](themes/02-judgment-and-overreliance.md) | `to-read` | [arXiv](https://arxiv.org/abs/2102.09692) · [🎥 CSCW Talk](https://www.youtube.com/watch?v=pS04c9VgTXw) |
| 6 | ⭐ [Prasad et al. (2026) — `PICK` / *Human Judgment as a Specification*](notes/prasad-2026.md) | [3. HITL Elucidation](themes/03-hitl-spec-elucidation.md) | `reading` | [Blog](https://blog.brownplt.org/2026/06/09/pick.html) · [ECOOP '26](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECOOP.2026.22) |
| 7 | [Fakhoury et al. (2024) — `TiCoder`](notes/fakhoury-2024.md) | [3. HITL Elucidation](themes/03-hitl-spec-elucidation.md) | `to-read` | [arXiv](https://arxiv.org/abs/2404.10100) · [🎥 PNW PLSE Talk](https://pnwplse.org/pnwplse-2023.html) |
| 8 | [Kasibatla et al. (2026) — *Decision-Oriented Programming with Aporia*](notes/kasibatla-2026.md) | [3. HITL Elucidation](themes/03-hitl-spec-elucidation.md) | `to-read` | [arXiv](https://arxiv.org/abs/2604.05203) · [🎥 Co-author Talk](https://www.youtube.com/watch?v=4E0a-bZyIpM) |
| 9 | [Krishnamurthi & Nelson (2019) — *The Human in Formal Methods*](notes/krishnamurthi-2019.md) | [4. Cognitive Foundations](themes/04-cognitive-foundations.md) | `to-read` | [PDF](https://tnelson.github.io/publications/kn-fm19-invited.pdf) · [🎥 FM '19](https://www.youtube.com/watch?v=UCwyOSHRBi0) · [🎥 Stanford '24](https://www.youtube.com/watch?v=wBRtEQ02-HI) |
| 10 | [Greenman et al. (2023) — *Little Tricky Logic (LTL)*](notes/greenman-2023.md) | [4. Cognitive Foundations](themes/04-cognitive-foundations.md) | `to-read` | [arXiv](https://arxiv.org/abs/2211.01677) · [🎥 VardiFest](https://www.youtube.com/watch?v=AXemoZfS4IU) |
| 11 | [Dyer et al. (2022) — *Cognitive Principles for Model-Finding Output*](notes/dyer-2022.md) | [4. Cognitive Foundations](themes/04-cognitive-foundations.md) | `to-read` | [PDF](https://tnelson.github.io/publications/dnfk-cogprin-oopsla22.pdf) · [🎥 Stanford '24](https://www.youtube.com/watch?v=wBRtEQ02-HI) |
| 12 | [Shi et al. (2025) — *QED in Context*](notes/shi-2025.md) | [5. Workflows & Adoption](themes/05-workflows-and-adoption.md) | `to-read` | [PDF](https://andrewhead.info/assets/pdf/qed-in-context.pdf) · [🎥 OOPSLA '25](https://www.youtube.com/watch?v=nlbho5X9uNE) |
| 13 | [Newcombe et al. (2015) — *How AWS Uses Formal Methods*](notes/newcombe-2015.md) | [5. Workflows & Adoption](themes/05-workflows-and-adoption.md) | `to-read` | [Paper](https://www.amazon.science/publications/how-amazon-web-services-uses-formal-methods) · [Slides](https://conf.tlapl.us/2012/newcombe-slides.pdf) · [🎥 Lamport Intro](https://lamport.azurewebsites.net/video/intro.html) |
| 14 | [Sadowski et al. (2018) — *Static Analysis Tools at Google*](notes/sadowski-2018.md) | [5. Workflows & Adoption](themes/05-workflows-and-adoption.md) | `to-read` | [PDF](https://storage.googleapis.com/gweb-research2023-media/pubtools/4365.pdf) |
| 15 | [Garavel et al. (2020) — *2020 Expert Survey on Formal Methods*](notes/garavel-2020.md) | [5. Workflows & Adoption](themes/05-workflows-and-adoption.md) | `to-read` | [PDF](https://www.fmeurope.org/documents/Garavel-terBeek-vandePol-20.pdf) |

---

## Repository Structure

- [`notes/`](notes/) — One structured Markdown note per work (with YAML frontmatter, reading guide, and typed cross-paper relations). Copy [`notes/_template.md`](notes/_template.md) to add a new work.
- [`themes/`](themes/) — Living cross-cutting synthesis pages for the 5 subtopics.
- [`evolution/`](evolution/) — [`beliefs-log.md`](evolution/beliefs-log.md) and dated [`reflections/`](evolution/reflections/) tracking how our hypotheses and mental models evolve over time.
- [`talk/outline.md`](talk/outline.md) — Working outline and provocations for the cross-disciplinary verification summit talk.
- [`bibliography.bib`](bibliography.bib) — Ready-to-cite BibTeX for all 15 works.
- [`scripts/build_site.py`](scripts/build_site.py) & [`site/`](site/) — Zero-dependency generator + interactive Graph & Mindmap site deployed to GitHub Pages.

## Local Workflow

After editing or adding a note in `notes/`, run:

```bash
python3 scripts/build_site.py
```

Push to `main`, and GitHub Actions automatically rebuilds and redeploys the interactive Graph & Mindmap on GitHub Pages.
