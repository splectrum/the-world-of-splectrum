---
layout: default
lastmod: 2026-12-31
title: "Category Theory of Probability and Entropy"
description: "How category theory describes chance and information: random processes as arrows, entropy as what is lost along an arrow, magnitude as a measure of size."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Category Theory](/positioning/subjects/c/ct/) > Category Theory of Probability and Entropy

# Category Theory of Probability and Entropy

Category theory studies things through the arrows between them and the ways these arrows can be joined. Chance can be looked at in the same way. What matters then is less how probable a single outcome is than what happens when one uncertain step follows another, and how much of what was known at the beginning is still known at the end. The same way of looking also gives a general measure of size, and entropy turns up in it again. In [enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/) a probability is a value that an arrow carries. Here the arrow itself is the uncertain step.

---

## Random processes as arrows

**Markov kernels.** An ordinary function sends each point to exactly one point. A random step sends it to several possible points, each with its own probability: from today's weather to that of tomorrow, for instance. Such a step is now called a *Markov kernel*. Two of them can be taken one after the other, and the probabilities along the way combine into those of the whole. That is what a category asks for: arrows, and a way of joining them. Ordinary functions are then the special case in which nothing is left to chance. [F. William Lawvere](#lawvere-1962) set this out in a manuscript of 1962, under the name of *probabilistic mappings*.

**The Giry monad.** The same thing can be said with ordinary functions only, if the uncertainty is put into the place where the arrow ends. From a set of outcomes one makes a second one, whose members are all the ways of spreading chance over the first. A random step is then a function into this second set. [Lawvere's manuscript](#lawvere-1962) already has it; [Michèle Giry](#giry-1982) set the construction out in full in 1982, and it carries her name. It is a *monad*: a chance over chances, such as a coin drawn at random and then thrown, can always be reduced to a single chance.

**Random programs.** The same steps occur in computing. A program may draw a random number, and it may also draw a whole function at random. For the second, the usual theory of probability has no general place, since the functions from one of its spaces to another do not always form such a space themselves. *Quasi-Borel spaces* are made so that they do ([Chris Heunen and others](#heunen-2017), 2017).

---

## Markov categories

**Copying and discarding.** To speak of probability, more is needed than joining arrows. How probable is it that it rains and someone carries an umbrella? One takes the probability of rain, and that of an umbrella given rain, and so uses the rain twice: once as an outcome of its own and once as the condition for the umbrella. Whoever then asks only about umbrellas leaves the rain out. A *Markov category* is a category of processes in which every value can be copied and discarded in this way. Conditional probability and *Bayesian inversion*, the step back from the umbrella to the rain, can be defined in these terms and drawn as diagrams, as [Kenta Cho and Bart Jacobs](#cho-2019) (2019) showed, after earlier work by [Peter Golubtsov](#golubtsov-1999) (1999).

**Deterministic arrows.** Copying also tells chance and certainty apart. Throw a die and copy the result, and there are two equal numbers. Throw it twice instead, and the numbers will mostly differ. Without chance, doing a thing once and copying the result comes to the same as doing it twice, and an arrow for which this holds is called *deterministic*. The definition says nothing of how probability is measured.

**Synthetic probability.** Dice have a few outcomes, measurements a continuous range of them, and each kind has its own mathematics. What is proved from copying and discarding, sometimes with a further condition or two, holds for every kind that meets them. Several classical theorems of statistics can be recovered in this way, about when a summary of the data keeps all that they say about the question asked (a *sufficient statistic*). So can de Finetti's theorem: if in an endless run of observations the order does not matter, they behave like repeated throws of one coin whose bias is unknown ([Tobias Fritz and others](#fritz-2021), 2021). [Fritz](#fritz-2020) (2020) sees here a possible new foundation for probability and statistics, and adds that the axioms are not yet settled.

---

## Entropy

**Information loss.** [Claude Shannon](/positioning/persons/s/shannon/)'s [entropy](/positioning/subjects/e/entropy/) measures how uncertain an outcome is. It is usually told of one distribution; here it is told of an arrow. Take a process without chance that merges outcomes, as when someone reports only that a fair coin has been thrown, and not how it fell. What the report leaves out has been lost, here one *bit*. Such a process can merge outcomes but never split them, so that along it entropy can fall but never rise.

**What singles out Shannon's entropy.** Suppose that losses are to be measured by a number. In two steps one after the other the losses should add up. If a coin decides which of two processes is carried out, the loss should be the average of the two, weighted by the coin. And a small change in the process should change the loss only a little. Then no choice is left but the fall in Shannon's entropy, apart from the unit, as [John Baez, Fritz and Tom Leinster](#baez-2011) (2011) proved, building on a result of [Dmitry Faddeev](#faddeev-1956) (1956). Shannon's formula is built on the logarithm. Nothing in the three conditions mentions it, and yet it comes out. If the coin's weights in the second condition are raised to a power, a whole family comes out, the *Tsallis entropies*, of which Shannon's is one.

**Relative entropy** measures how much one learns when a guess is replaced by the truth. It belongs to an arrow as well: a measurement, together with a hypothesis about what lies behind each result. Here too a few conditions are enough to single it out, one of them that nothing is learned when the hypothesis was already right ([Baez and Fritz](#baez-2014), 2014).

**Information cohomology** is a third way to arrive at entropy, by way of the study of shapes. Topology describes a shape by what remains the same when it is bent or stretched, and *cohomology* is a way of calculating it. The same calculation can be set up for observations in place of the parts of a shape. Then entropy need not be put in: it comes out at the first level of the calculation, so that it can be looked at as a feature of how observations hang together ([Pierre Baudot and Daniel Bennequin](#baudot-2015), 2015). The Tsallis entropies come out as well ([Juan Pablo Vigneaux](#vigneaux-2020), 2020).

**Distance between processes.** Two random steps can differ a little or a lot. When the arrows of a Markov category carry such a distance, one can ask how far a process is from being deterministic, or two outcomes from being independent, and entropy and *mutual information*, what one outcome tells about the other, appear as answers ([Paolo Perrone](#perrone-2024), 2024). This joins the subject to [enriched category theory](/positioning/subjects/c/ct/enriched-category-theory/), where arrows carry values.

---

## Magnitude and diversity

**Diversity.** Entropy is also used to measure variety. How many species does a forest really have, when nearly all its trees are of one kind? Ecologists answer with an *effective number of species*, and it is made from entropy, as [Lou Jost](#jost-2006) (2006) proposes ([entropy in ecology](/positioning/subjects/e/entropy/#ecology-biology-economics)). A forest with ten equally common species has a diversity of ten; if one of them crowds out the others, it falls towards one. How fast depends on how much rare species are made to count, and so there is a family of such measures, the *Hill numbers*, which can disagree on which of two forests is the more diverse. Species can also be more or less alike, and [Leinster and Christina Cobbold](#leinster-2012) (2012) extended the measures to take this into account.

**Magnitude** is a general measure of size. A set has a number of elements, and many finite categories can be given a number that extends this and takes its arrows into account ([Leinster](#leinster-2008), 2008). Applied to points with distances between them, it gives something like the *effective number of points* ([2013](#leinster-2013)). Two points far apart count as nearly two; the closer they come, the more they count as one.

**Maximum diversity** is where the two meet. For a given set of species there is a mixture that is the most diverse by all the measures at once, and how diverse it is depends only on how alike the species are. In important cases this number is the magnitude of the set, with likeness taken as nearness ([Leinster](#leinster-2021), 2021). Leinster adds that a measure of biological diversity has to be justified by biology, and not by the authority of mathematics.

**Texts.** A language model gives probabilities for how a text may go on, and from these a space of texts can be made, with distances. Its magnitude turns out to be made up of entropies, one for each text that can be continued, together with the number of possible outputs ([Tai-Danae Bradley and Vigneaux](#bradley-2025a), 2025). It says how open the texts are to going on in different ways. How such a space is made is told under [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/#the-enriched-category-of-texts).

---

## References

- <span id="baez-2011"></span>**[Baez, John C.](https://en.wikipedia.org/wiki/John_C._Baez)**, Tobias Fritz and [Tom Leinster](https://en.wikipedia.org/wiki/Tom_Leinster) (2011). [A characterization of entropy in terms of information loss](https://doi.org/10.3390/e13111945). *Entropy* 13(11): 1945–1957.
- <span id="baez-2014"></span>**[Baez, John C.](https://en.wikipedia.org/wiki/John_C._Baez)** and Tobias Fritz (2014). [A Bayesian characterization of relative entropy](http://www.tac.mta.ca/tac/volumes/29/16/29-16abs.html). *Theory and Applications of Categories* 29(16): 421–456.
- <span id="baudot-2015"></span>**Baudot, Pierre** and [Daniel Bennequin](https://en.wikipedia.org/wiki/Daniel_Bennequin) (2015). [The homological nature of entropy](https://doi.org/10.3390/e17053253). *Entropy* 17(5): 3253–3318.
- <span id="bradley-2025a"></span>**[Bradley, Tai-Danae](/positioning/persons/b/bradley-td/)** and Juan Pablo Vigneaux (2025). [The magnitude of categories of texts enriched by language models](https://arxiv.org/abs/2501.06662). *Theory and Applications of Categories* 44(37): 1256–1281.
- <span id="cho-2019"></span>**Cho, Kenta** and Bart Jacobs (2019). [Disintegration and Bayesian inversion via string diagrams](https://doi.org/10.1017/S0960129518000488). *Mathematical Structures in Computer Science* 29(7): 938–971.
- <span id="faddeev-1956"></span>**[Faddeev, D. K.](https://en.wikipedia.org/wiki/Dmitry_Faddeev)** (1956). On the concept of entropy of a finite probabilistic scheme (in Russian). *Uspekhi Matematicheskikh Nauk* 11(1): 227–231.
- <span id="fritz-2020"></span>**Fritz, Tobias** (2020). [A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics](https://doi.org/10.1016/j.aim.2020.107239). *Advances in Mathematics* 370: 107239.
- <span id="fritz-2021"></span>**Fritz, Tobias**, Tomáš Gonda and Paolo Perrone (2021). [De Finetti's theorem in categorical probability](https://doi.org/10.31390/josa.2.4.06). *Journal of Stochastic Analysis* 2(4).
- <span id="giry-1982"></span>**Giry, Michèle** (1982). [A categorical approach to probability theory](https://doi.org/10.1007/BFb0092872). In B. Banaschewski (ed.), *Categorical Aspects of Topology and Analysis* (Lecture Notes in Mathematics 915), 68–85. Berlin: Springer.
- <span id="golubtsov-1999"></span>**Golubtsov, Peter V.** (1999). Axiomatic description of categories of information converters. *Problems of Information Transmission* 35(3): 259–274. Russian original in *Problemy Peredachi Informatsii* 35(3): 80–98. As listed in Fritz (2020).
- <span id="heunen-2017"></span>**[Heunen, Chris](https://en.wikipedia.org/wiki/Chris_Heunen)**, Ohad Kammar, Sam Staton and Hongseok Yang (2017). [A convenient category for higher-order probability theory](https://doi.org/10.1109/LICS.2017.8005137). In *2017 32nd Annual ACM/IEEE Symposium on Logic in Computer Science (LICS)*, 1–12.
- <span id="jost-2006"></span>**Jost, Lou** (2006). [Entropy and diversity](https://doi.org/10.1111/j.2006.0030-1299.14714.x). *Oikos* 113(2): 363–375.
- <span id="lawvere-1962"></span>**[Lawvere, F. William](/positioning/persons/l/lawvere/)** (1962). [The category of probabilistic mappings, with applications to stochastic processes, statistics, and pattern recognition](https://lawverearchives.com/wp-content/uploads/2025/07/1962.probmap.pdf). Manuscript; published by the Lawvere Archive, 2025.
- <span id="leinster-2008"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** (2008). [The Euler characteristic of a category](https://doi.org/10.4171/DM/240). *Documenta Mathematica* 13: 21–49.
- <span id="leinster-2012"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** and Christina A. Cobbold (2012). [Measuring diversity: the importance of species similarity](https://doi.org/10.1890/10-2402.1). *Ecology* 93(3): 477–489.
- <span id="leinster-2013"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** (2013). [The magnitude of metric spaces](https://doi.org/10.4171/DM/415). *Documenta Mathematica* 18: 857–905.
- <span id="leinster-2021"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** (2021). [*Entropy and Diversity: The Axiomatic Approach*](https://doi.org/10.1017/9781108963558). Cambridge: Cambridge University Press.
- <span id="perrone-2024"></span>**Perrone, Paolo** (2024). [Markov categories and entropy](https://doi.org/10.1109/TIT.2023.3328825). *IEEE Transactions on Information Theory* 70(3): 1671–1692.
- <span id="vigneaux-2020"></span>**Vigneaux, Juan Pablo** (2020). [Information structures and their cohomology](http://www.tac.mta.ca/tac/volumes/35/38/35-38abs.html). *Theory and Applications of Categories* 35(38): 1476–1529.
