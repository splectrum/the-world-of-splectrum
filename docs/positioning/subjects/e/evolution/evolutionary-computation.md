---
layout: default
lastmod: 2026-10-05
title: "Evolutionary Computation"
description: "Evolutionary computation, from Turing's child machine to evolutionary programming, evolution strategies, Holland's genetic algorithms, genetic programming."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Evolution](/positioning/subjects/e/evolution/) > Evolutionary computation

# Evolutionary Computation

In computing, "evolution" names a method: a population of candidate solutions is varied, the variants are scored, and the better ones are kept and varied again. It is the home of the word where every ingredient of the Darwinian recipe, heredity included, is chosen by the designer; its nearest neighbours, breeders' artificial selection and the directed evolution of molecules in the laboratory are built on purpose too but work with biological heredity.

## Origins

[Alan Turing](#turing-1950)'s "Computing Machinery and Intelligence" (1950) proposed educating a "child machine" by trial and improvement, and drew the comparison himself: "There is an obvious connection between this process and evolution", with the structure of the child machine as the hereditary material, changes to it as mutation, and "judgment of the experimenter" in the place of natural selection. He hoped it would be faster: "The survival of the fittest is a slow method for measuring advantages." Nils Aall Barricelli ran numerical simulations of evolving patterns at the Institute for Advanced Study in the early 1950s, and Alex Fraser simulated genetic systems later in the decade.

## Four methods

Four programmes grew up largely independently in the 1960s. [Lawrence Fogel](#fogel-1966)'s evolutionary programming, set out with [Owens and Walsh](#fogel-1966) in *Artificial Intelligence through Simulated Evolution* (1966), evolved finite-state machines that predicted sequences. Ingo Rechenberg and Hans-Paul Schwefel's evolution strategies, begun in Berlin in 1964, optimised engineering designs by mutation and selection. [John Holland](#holland-1975)'s genetic algorithms, formalised in *Adaptation in Natural and Artificial Systems* (1975), added recombination of strings and a theory of why it works, the schema theorem. John Koza's genetic programming (1992) evolved computer programs themselves. The umbrella term "evolutionary computation" came into use in the early 1990s, when the programmes began to share conferences and journals. How the genetic algorithm works is set out under [Complex adaptive systems: methods and uses](/positioning/subjects/c/complex-adaptive-systems/methods-and-uses/#genetic-algorithms).

## The apparatus by design

What sets this home apart is that the whole process is designed, heredity included. The designer chooses how faithfully a solution is copied, how often and how much it mutates, whether and how solutions recombine, and the fitness function by which they are scored. Turing's identification already put the experimenter's judgement where the environment stands in natural selection. The process has the ingredients [Lewontin](/positioning/persons/l/lewontin/)'s conditions name, variation, differential success and heredity, and has them by construction; the field's own questions are about which settings of those ingredients search well. The ingredients themselves are on [the criterion](/positioning/subjects/e/evolution/the-criterion/) page.

## References

- <span id="fogel-1966"></span>**[Fogel, Lawrence J.](https://en.wikipedia.org/wiki/Lawrence_J._Fogel)**, A. J. Owens and M. J. Walsh (1966). *Artificial Intelligence through Simulated Evolution*. New York: Wiley.
- <span id="holland-1975"></span>**[Holland, John H.](/positioning/persons/h/holland/)** (1975). [*Adaptation in Natural and Artificial Systems*](https://doi.org/10.7551/mitpress/1090.001.0001). Ann Arbor: University of Michigan Press (linked: the MIT Press reissue, 1992).
- <span id="turing-1950"></span>**[Turing, Alan M.](/positioning/persons/t/turing/)** (1950). [Computing machinery and intelligence](https://doi.org/10.1093/mind/LIX.236.433). *Mind* 59(236): 433–460.

---

See also: [Evolution](/positioning/subjects/e/evolution/) (the subject landing) · [Complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/)
