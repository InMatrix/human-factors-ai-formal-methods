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

## 2027-01-01 — Post-Pass 1 Revision (v0.2)

*(Companion reflection: [2027-01-01-pass-1-synthesis.md](reflections/2027-01-01-pass-1-synthesis.md))*

**How My Mental Model Shifted (v0.1 → v0.2):**
- **Intent is *constructed in situ*, not merely retrieved from the user's head:** Challenging [Lahiri's (2026)](../notes/lahiri-2026.md) framing (*"exists only in the user's head"*), users often form specs in the course of doing the work—supported by external aids (**distributed cognition**, **situated action**, **satisficing**).
- **From "spec review fails" to "unassisted static review is a baseline to beat":** [Kaufman et al. (2026)](../notes/kaufman-2026.md) shows **acceptance bias** (49% recall on buggy assertions, ~62.5% accept rate, flat ~4/5 confidence) and a **processing-fluency trap** with under-specified NL comments—while also highlighting ecological-validity gaps (HumanEval toys, non-owners, no IDE/REPL) and clues for interactive tooling (negative examples, execution trace visualization).
- **Two pragmatic solution anchors:** [Lahiri's (2026)](../notes/lahiri-2026.md) **"pay-as-you-go"** gentle slope (starting from tests) and [Prasad et al.'s (2026)](../notes/prasad-2026.md) **"show, don't tell"** concrete scenario classification designed for the *Responsible Programmer* persona—while preserving independent redundancy ($P \models \varphi$) even as models get stronger.

**Bigger Meta-Questions Opened for Passes 2 & 3 (and Summit Framing):**
1. **Business impact:** Can formal methods find or prevent bugs that actually matter from a business-impact point of view (and how should triage/materiality work)?
2. **Principal–agent asymmetry:** Can formal methods benefit the engineers who build and maintain systems—not just the businesses that own them?
3. **Abstraction-level fit:** Can formal methods (and approachable HITL techniques like PICK) keep pace with the rising abstraction levels of AI-agent software development?
4. **Ecological validity & workflow integration:** How do PICK-like UIs behave in real codebases alongside running code, IDE/REPLs, and LLM explanations—and *when* in a session should spec elucidation fire?

---

*(Add a new dated section after each reading pass or whenever a paper forces a revision in your mental model.)*

