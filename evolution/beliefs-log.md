# Beliefs & Revisions Log

A chronological record of how our mental model, hypotheses, and summit-talk thesis evolve as we read through the literature.

---

## 2026-12-28 — Initial Framing (v0.1)

**Starting Hypothesis:**
- As LLMs make code and proof generation cheap, formal verification becomes mainstream—shifting the primary human job from writing code/proofs to writing and reviewing specifications.

**Early Tension Surfaced by Starting Points:**
- **[Kaufman et al. (2026)](../notes/kaufman-2026.md)** shows that shifting human review to LLM-generated assertions runs straight into an *overconfidence trap* (49% accuracy on incorrect assertions, ~4/5 confidence, and natural-language explanations don't help).
- **[Prasad et al. (2026)](../notes/prasad-2026.md)** shows that verification ($P \models \varphi$) depends on *independent redundancy*, and that keeping humans meaningfully and moderately in the loop requires concrete scenario classification rather than abstract formula inspection.

**Open Questions Driving Pass 1 & Pass 2:**
1. Which formal languages and verification workflows can support *meaningful and moderate* human-in-the-loop spec elucidation beyond regex/LTL/ABAC?
2. How do cognitive forcing functions ([Buçinca et al., 2021](../notes/bucinca-2021.md)) translate to interactive theorem provers and deductive verifiers?
3. Which adoption barriers from pre-LLM industrial FM ([Newcombe et al., 2015](../notes/newcombe-2015.md); [Sadowski et al., 2018](../notes/sadowski-2018.md); [Garavel et al., 2020](../notes/garavel-2020.md)) does AI actually solve, and which ones does it leave untouched or worsen?

---

*(Add a new dated section after each reading pass or whenever a paper forces a revision in your mental model.)*
