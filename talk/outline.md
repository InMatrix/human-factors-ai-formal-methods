# Summit Talk Outline (Working Draft)

**Audience:** Cross-disciplinary summit with experts in software verification, formal methods, PL, and AI.  
**Working Thesis:** *AI is rapidly lowering the cost of proof mechanics, which does not eliminate the human bottleneck in formal methods—it concentrates it in **intent formalization, judgment calibration, and socio-technical workflow design**.*

---

## Proposed 5-Act Arc

1. **The Promise (and the Trap):** Why AI coding agents make formal verification newly attractive ([Kleppmann 2025](../notes/kleppmann-2025.md); [Lahiri 2026](../notes/lahiri-2026.md))—and why letting an LLM generate both $P$ and $\varphi$ destroys verification's independent redundancy ([Prasad et al. 2026](../notes/prasad-2026.md)).
2. **The Reviewing Illusion:** Why "have the human review the AI-generated spec" fails empirically—overconfidence, asymmetric bug detection, and backfiring natural-language explanations ([Kaufman et al. 2026](../notes/kaufman-2026.md); [Buçinca et al. 2021](../notes/bucinca-2021.md)).
3. **Cognitive Foundations Beneath the Surface:** Even without AI, formal notations trigger systematic misconceptions among experts ([Greenman et al. 2023](../notes/greenman-2023.md)), and solver outputs need cognitive-science design such as negative/contrasting examples ([Dyer et al. 2022](../notes/dyer-2022.md); [Krishnamurthi & Nelson 2019](../notes/krishnamurthi-2019.md)).
4. **Designing Meaningful & Moderate Human-in-the-Loop Workflows:** How formal machinery (set-difference witness sampling, discriminative tests, decision banks) can elicit intent concretely ([Prasad et al. 2026](../notes/prasad-2026.md); [Fakhoury et al. 2024](../notes/fakhoury-2024.md); [Kasibatla et al. 2026](../notes/kasibatla-2026.md)).
5. **Meeting Real Workflows & Adoption Reality:** What proof writers and industry engineers actually need—iterative spec revision mid-proof, tight false-positive budgets, and honest abstraction boundaries ([Shi et al. 2025](../notes/shi-2025.md); [Newcombe et al. 2015](../notes/newcombe-2015.md); [Sadowski et al. 2018](../notes/sadowski-2018.md); [Garavel et al. 2020](../notes/garavel-2020.md)).

---

## Open Provocations for Summit Q&A
- *If an LLM writes a 10,000-line proof for a 50-line spec, how do we measure and audit the human's confidence in those 50 lines?*
- *Which formal verification toolchains today have the closure/witness properties needed for PICK-style human-in-the-loop elucidation?*
- *What is the "effective false-positive budget" for AI-assisted verification before engineers stop trusting it?*
