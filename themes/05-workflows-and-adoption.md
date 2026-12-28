# Theme 5: Real-World Verification Workflows, Proof Assistant Usability & Adoption

## Core Questions
- What do people *actually do* during formal verification (and why is it rarely a linear "spec first, then prove" pipeline)?
- What socio-technical factors—false-positive budgets, workflow integration, learning curves, organizational incentives—determine whether verification tools survive in industry?
- Where does AI assistance fit into real proof engineering and industrial verification workflows without eroding developer trust?

## Core Works
- [Shi et al. (2025) — QED in Context](../notes/shi-2025.md)
- [Newcombe et al. (2015) — How AWS Uses Formal Methods](../notes/newcombe-2015.md)
- [Sadowski et al. (2018) — Lessons from Static Analysis at Google](../notes/sadowski-2018.md)
- [Garavel, ter Beek, & van de Pol (2020) — 2020 Expert Survey on Formal Methods](../notes/garavel-2020.md)

## Working Synthesis *(living section — update as you read)*
- Real proof engineering is iterative and exploratory: proof writers routinely revise specifications mid-proof and value maintainability and comprehension, not just "getting to QED" ([Shi et al., 2025](../notes/shi-2025.md)).
- Industrial survival depends on tight workflow integration, strict effective false-positive budgets ([Sadowski et al., 2018](../notes/sadowski-2018.md)), and clear ROI (finding deep bugs *and* enabling confident optimizations, [Newcombe et al., 2015](../notes/newcombe-2015.md)).
