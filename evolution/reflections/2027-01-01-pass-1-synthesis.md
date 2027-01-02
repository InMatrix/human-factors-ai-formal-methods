# 2027-01-01 — Pass One Reflection

## Arc & Paper-by-Paper Reflections

Pass One was a useful introduction to the problem I'm trying to understand and articulate—what limiting factors there might be as formal methods are introduced into mainstream software development projects. With only four articles, Pass One closes a loop from framing the problem, to showing the evidence, to identifying solutions.

Starting the pass with [Kleppmann (2025)](../../notes/kleppmann-2025.md) helped me understand why formal methods became a hot topic recently. The author is right that it's increasingly infeasible to manually review every line of code written by AI agents, and shifting that human review budget to checking specs might provide the necessary oversight without overwhelming developers. This premise rests on two assumptions: AI can automate both spec and proof generation, and the human effort required to check specs is much more manageable than reviewing the implementation. Both seem questionable.

The next article, [Lahiri (2026)](../../notes/lahiri-2026.md), specifically calls out matching formal specs with human intent as a grand challenge. Lahiri draws a useful distinction between autoformalization and intent formalization based on the level of user involvement in the workflow. One particularly useful strategy Lahiri introduces is "pay-as-you-go," starting from eliciting human intent to improve the precision of tests—a benefit almost every developer can instantly appreciate.

Lahiri writes that "the user's intent exists only in the user's head." While this is a useful point to make in response to autoformalization, I found it to be a hypothesis in itself that requires testing. As the next two articles in Pass One suggest, users may need to construct specs in the course of working on their tasks and with the support of external aids in a distributed-cognition sense, rather than simply retrieving specs from their heads.

The third article, [Kaufman et al. (2026)](../../notes/kaufman-2026.md), presents empirical evidence of human cognitive limitations in reviewing specs—specifically, determining the correctness of assertions about program behavior—through a controlled experiment and a qualitative think-aloud study. The paper provides a useful methodological foundation we can build on to improve the validity of follow-up studies. For example, it would be helpful to run similar experiments on real-world programs instead of functions from HumanEval and use code owners as participants.

The last and most interesting article, [Prasad et al. (2026)](../../notes/prasad-2026.md), is where we start to examine strategies to address human cognitive limitations in checking specs. The intuition behind PICK is simple: it's easier for humans to work with concrete examples than abstract concepts (in this case, different kinds of formal specs). In addition to recognizing that fundamental human cognitive propensity, the paper incorporates key user-centered design ideas, such as explicitly calling out the user persona—the *Responsible Programmer*—that PICK was designed for. I also appreciate that the authors respond head-on to skepticism about a reduced need for the human in the loop as AI models become stronger: there are many questions without objectively correct answers.

Both the interaction design of PICK and the experiments validating its usefulness are great examples to build on. First, it would be interesting to explore how well a PICK-like approach generalizes to other kinds of formal specs and where its limitations show up. Second, a field trial of a PICK-like UI could be very useful for addressing open questions about how this technique interacts with other tools at the user's disposal, such as running the code and asking an LLM to explain the spec.

## Takeaways & Bigger Questions for Passes 2 & 3

Overall, I found the selection of articles in Pass One very helpful in building a coherent and compelling story about how the field has responded to the rising popularity of formal methods from a human-centric perspective, and the understanding I've built over this pass has given me anchor points to explore more deeply in both the problem and solution spaces. On the latter, both the "pay-as-you-go" philosophy advocated by Lahiri and the "show, don't tell" approach embodied by PICK are nice, pragmatic starting points.

Taking a step back from all four papers, I think there's an underappreciated question about whether formal methods are even worth trying in the first place. This question can be unpacked along three dimensions:
- Can formal methods find or prevent bugs that actually matter from a business-impact point of view?
- Can formal methods benefit those who build and maintain systems in addition to those who own them? In other words, their value might be asymmetric for the (human) agents versus their principals.
- Can formal methods—and techniques aimed at making them more approachable—match the rising abstraction levels of software development work enabled by AI agents?

Let's see if any of the works in the next two passes shed light on these questions.
