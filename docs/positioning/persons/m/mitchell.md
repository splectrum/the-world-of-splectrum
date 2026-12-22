---
layout: default
title: "Melanie Mitchell"
description: "American computer scientist and complexity researcher: genetic algorithms, Copycat and analogy-making, Complexity: A Guided Tour, and a sober view of AI."
lastmod: 2026-05-25
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Mitchell

# Melanie Mitchell

Melanie Mitchell, the complexity researcher and author of [*Complexity: A Guided Tour*](#mitchell-2009), was born in Los Angeles. She studied at Brown University and received her PhD in computer science from the University of Michigan (1990), with a dissertation on Copycat supervised by [Douglas Hofstadter](https://en.wikipedia.org/wiki/Douglas_Hofstadter), while also working with [John Holland](/positioning/persons/h/holland/)'s group. Both shaped her work: Hofstadter's focus on analogy and abstraction, Holland's on adaptive systems and evolutionary computation. She was research professor at the [Santa Fe Institute](https://www.santafe.edu) (1992–1999) and professor at Portland State University (2004–2020); since 2020 she has been professor at the Santa Fe Institute (James B. Alley, Jr. Professor).

## Copycat and analogy-making

Mitchell's doctoral work with Hofstadter produced [Copycat](#mitchell-1993) — a computational model of analogy-making in a micro-domain of letter-string puzzles. The question: how does a system recognise that "abc is to abd as ijk is to ijl" — and what happens when the analogies get harder, ambiguous, or context-dependent?

Copycat operates through a population of semi-autonomous agents ("codelets") that explore the problem space stochastically, building and breaking structures as they go. The architecture is explicitly non-deterministic: the same problem presented multiple times produces different solutions with different frequencies, modelling the variability of human analogy-making. The system does not search a fixed space of possibilities; it constructs the space as it works.

The contribution is not the micro-domain but the architecture. Copycat demonstrated that analogy — typically treated as a high-level cognitive feat — can be modelled as a self-organising process in a population of simple agents, without a central executive or fixed representation. The connection to CAS is direct: macro-level cognitive structure (the analogy) emerges from micro-level agent interaction (the codelets).

## Genetic algorithms

Mitchell's work on genetic algorithms extended Holland's framework with attention to when and why GAs work — and when they don't. [*An Introduction to Genetic Algorithms*](#mitchell-1996) (MIT Press, 1996) is the standard technical introduction: accessible, honest about the limitations, careful about the gap between theory (the schema theorem) and practice (real-world GA performance).

Her [Royal Road experiments](#mitchell-1992) (with [Holland](#mitchell-1992) and [Stephanie Forrest](#mitchell-1992)) tested the building-blocks hypothesis directly — designing fitness landscapes where GAs should excel if the schema theorem's account is correct, and observing where the prediction holds and where it breaks down. The work showed that the relationship between landscape structure and GA effectiveness is subtler than the standard theory suggests.

## Complexity: A Guided Tour

[*Complexity: A Guided Tour*](#mitchell-2009) (Oxford University Press, 2009) is the field's best contemporary synthesis. The book covers dynamics and chaos, information and computation, evolution and genetics, network science, and agent-based modeling — pulling together what the Santa Fe tradition has produced across three decades. It won the Phi Beta Kappa Science Book Award.

What makes the book distinctive is its combination of technical honesty and readable prose. Mitchell does not flatten complexity into metaphor; she presents the formal content (power laws, cellular automata, genetic algorithms, network measures) and then asks directly what has been achieved and what hasn't. The closing chapters address the definitional problem (what does "complexity" mean?), the metaphor critique (Horgan's charge that complexity science produces "ironic science"), and the question of whether a unified science of complexity is possible — concluding that it might be, but isn't yet: *"If there is a general science of complexity, it is still in its extreme infancy."*

## Artificial Intelligence

[*Artificial Intelligence: A Guide for Thinking Humans*](#mitchell-2019) (Farrar, Straus and Giroux, 2019) extends the complexity perspective into the AI debate. Mitchell's central argument: current AI systems are powerful pattern-matchers that lack the conceptual understanding — the ability to form abstractions, recognise analogies, and transfer knowledge across domains — that human intelligence relies on. The book connects back to Copycat: the kind of flexible, context-sensitive reasoning that analogy requires is precisely what deep learning systems do not do.

The position places Mitchell in a specific camp within the AI discourse: neither dismissive of current achievements nor credulous about their implications. She takes seriously what neural networks accomplish and is precise about what they do not.

---

## References

- <span id="mitchell-1992"></span>**Mitchell, Melanie**, [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) and [John H. Holland](/positioning/persons/h/holland/) (1992). The royal road for genetic algorithms: fitness landscapes and GA performance. In Francisco J. Varela and Paul Bourgine (eds), *Toward a Practice of Autonomous Systems: Proceedings of the First European Conference on Artificial Life*, 245–254. Cambridge, MA: MIT Press.
- <span id="mitchell-1993"></span>**Mitchell, Melanie** (1993). *Analogy-Making as Perception: A Computer Model*. Cambridge, MA: MIT Press.
- <span id="mitchell-1996"></span>**Mitchell, Melanie** (1996). [*An Introduction to Genetic Algorithms*](https://doi.org/10.7551/mitpress/3927.001.0001). Cambridge, MA: MIT Press.
- <span id="mitchell-2009"></span>**Mitchell, Melanie** (2009). *Complexity: A Guided Tour*. New York: Oxford University Press.
- <span id="mitchell-2019"></span>**Mitchell, Melanie** (2019). *Artificial Intelligence: A Guide for Thinking Humans*. New York: Farrar, Straus and Giroux.

---

See also: [Complex Adaptive Systems](/positioning/subjects/c/complex-adaptive-systems/)
