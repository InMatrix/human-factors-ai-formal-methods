---
id: kaufman-2026
title: "Programmers Are Poor and Overconfident Judges of LLM-Generated Assertions"
short_title: "Kaufman et al. (2026) — Overconfident Judges"
authors: [Zhanna Kaufman, Yuriy Brun, Adithya Murali, Madeline Endres]
year: 2026
venue: "arXiv:2607.08885v1"
type: "Controlled Experiment + Think-Aloud"
status: read
starting_point: true
themes:
  - judgment-and-overreliance
  - specification-bottleneck
  - cognitive-foundations
concepts:
  - overconfidence
  - automation-bias
  - acceptance-bias
  - nl-explanations
  - processing-fluency
  - negative-examples
  - postconditions
  - trace-visualization
paper_url: "https://arxiv.org/abs/2607.08885v1"
talk_url: ""
relations:
  - target: endres-2024
    type: stress-tests
  - target: kleppmann-2025
    type: stress-tests
  - target: lahiri-2026
    type: stress-tests
  - target: bucinca-2021
    type: explained-by
  - target: dyer-2022
    type: complements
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

## Core Thesis & Evidence
- **Method / Setup:**
  - **Study 1 (Controlled Experiment, $N = 86$ Python programmers, 66.3% professional devs):** 26 HumanEval functions × 2 assertion correctness conditions (correct / logically incorrect) × 5 comment conditions (`exact`, `over-specified`, `under-specified`, `incorrect`, `no-comment`) = 260 stimuli, 10 per participant on Qualtrics. RQ2 was pre-registered on OSF expecting NL comments to help—data falsified the hypothesis.
  - **Study 2 (Qualitative Think-Aloud, $N = 10$, 7 professionals):** 5 curated functions (top 3 and bottom 2 by correct-vs-incorrect accuracy gap), 50 verbalized evaluations.
- **Key Findings:**
  - **RQ1 (Asymmetry & Acceptance Bias, not random guessing):** Developers correctly identified **73.9%** of correct assertions vs. **49.0%** of incorrect assertions ($p < 0.001$, $\text{OR} = 2.94$; extreme case `common`: 92.3% vs. 10.0%). Backed out on the balanced 50/50 stimuli (treating buggy assertion as positive class): **49.0% recall**, **26.1% false-positive rate**, **~65.2% precision**, and an overall **62.5% "accept" rate**—showing a systematic **acceptance bias** rather than random coin-flipping.
  - **Overconfidence & Speed:** Self-reported confidence was flat (~3.98–4.14 / 5, $p > 0.1$) regardless of whether the assertion or judgment was right. Catching an incorrect assertion took significantly longer (**123.0 s**) than falsely accepting it (**97.1 s**, interaction $p = 0.002$).
  - **RQ2 (NL Comments Backfire):** Even *exact* NL comments gave no accuracy benefit ($p > 0.1$) while increasing response time (114.5 s vs. 94.3 s, $p = 0.022$). **Under-specified comments** significantly lowered accuracy vs. exact comments ($p = 0.037$, $\text{OR} = 0.58$; 54.3% vs. 62.7% with no comment) while *raising* confidence vs. no comment ($p = 0.005$, 4.25/5 vs. 3.99/5).
  - **RQ3 (Structure & Silver Lining):** Developers' completeness ratings correlated with mutation-based bug-completeness ($\rho = 0.18, p < 0.001$). Cyclomatic complexity did not mediate the RQ1 gap ($p = 0.50$), but logical structure mattered: type checks ($\text{OR} = 2.10$) and arithmetic equalities ($\text{OR} = 2.07$) helped, whereas **implications** ($\text{OR} = 0.69, p = 0.05$) and **element-property assertions** ($\text{OR} = 0.66, p = 0.07$) hurt. Demographics (experience, Python skill, assertion writing, LLM use) did not predict accuracy.
  - **RQ4 (Five Think-Aloud Reasoning Strategies):** Majority read top-down (31/50). Five strategies: (1) *Clause Comparison*, (2) *Logic Walk-through*, (3) *Positive Examples*, (4) *Negative Examples*, (5) *Intuition*. Crucially, **negative examples appeared in 18/29 cases** where participants identified an incorrect assertion (typically confirming a hunch from clause comparison/intuition, 14/18).
- **Cognitive-Science Anchors for the Under-Specified Comment Trap:**
  - **Processing Fluency / Fluency Heuristic** (Schwarz, 2004; Alter & Oppenheimer, 2009), **Illusion of Explanatory Depth** (Rozenblit & Keil, 2002), and **Confirmation / Automation Bias**: humans use *felt ease of processing / familiarity* as a shortcut for *truth and safety*. Cross-domain parallels: law (*Story Model* of jurors, Pennington & Hastie 1992; *unconscious transference*; *illusory truth*), finance (*familiarity bias*, Huberman 2001; *name fluency*, Alter & Oppenheimer 2006), medicine/aviation (fluent clinical AI rationales & automation complacency).
- **Ecological-Validity Caveats & Constructive Framing:**
  - **Non-self-authored toy tasks:** Participants did not own the code or task; higher motivation and intent familiarity on self-owned work could improve performance (though vibe-coded implementations remain non-self-authored).
  - **No IDE/REPL execution (lab-flattening of experience):** The null effect of experience (§6.3.1) may reflect a mismatch between Qualtrics static reading and how experienced devs actually verify assertions in the wild (running code/tests).
  - **Opposing differences from real vericoding:** Kaufman's setup is *easier* than Kleppmann's vericoding because a trusted reference implementation was shown alongside the assertion, yet *harder* because tasks were unfamiliar and lacked execution tools.
  - **Constructive takeaway:** Rather than claiming NL ↔ formal risk is *unmanageable*, Kaufman et al. establish a baseline showing unassisted static review fails—and provide rich RQ4 clues for **tooling interventions** (e.g., an interactive assertion-evaluation UI combining **PythonTutor-style execution trace visualization** with **automated negative-example generation**).

## Connections & Tensions
- **Stress-tests [Kleppmann (2025)](kleppmann-2025.md) and [Lahiri (2026)](lahiri-2026.md):** Shows NL ↔ formal translation risk is far more subtle than Kleppmann suggests, and directly challenges Lahiri's §4 proposal for natural-language explanations of formal properties—motivating tooling interventions instead of static prose comments.
- **Stress-tests [Endres et al. (2024)](endres-2024.md):** Uses the `nl2postcond` dataset to test the unexamined human-review assumption behind LLM-generated postconditions.
- **Explained by [Buçinca et al. (2021)](bucinca-2021.md):** Classic overreliance/automation-bias dynamic where fluent explanations increase trust without improving accuracy.
- **Complements [Dyer et al. (2022)](dyer-2022.md) and motivates [Prasad et al. (2026)](prasad-2026.md):** RQ4's finding that negative examples unlock error detection directly motivates automated counterexample / scenario-classification interfaces.

## Summit Talk Takeaways
- **Present the metrics cleanly:** Emphasize **acceptance bias** (49% recall on buggy assertions, 62.5% overall "accept" rate, flat ~4/5 confidence, and slower detection vs. fast acceptance: 123 s vs. 97 s)—not "random guessing."
- **The fluency-trust trap (with cross-domain punch):** Pair the under-specified comment result (accuracy drops, confidence jumps 3.99 → 4.25) with **Processing Fluency** and brief law/finance/medicine parallels (juror Story Model, familiarity bias, clinical AI rationales).
- **Bridge constructively to Act 4 (Tooling Interventions):** Frame Kaufman et al. as a *baseline to beat*. Highlight RQ4's negative-example strategy and pitch interactive tooling—such as pairing **automated negative-example generation** with **PythonTutor-style execution trace visualization**—so developers don't have to mentally simulate logic on static text.

