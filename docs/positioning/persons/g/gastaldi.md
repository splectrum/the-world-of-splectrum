---
layout: default
lastmod: 2026-12-24
title: "Juan Luis Gastaldi"
description: "Juan Luis Gastaldi, philosopher of language and formal science: structuralism behind word embeddings, types and tokenisation."
summary: 'Juan Luis Gastaldi is a philosopher who reads the way computers handle language through *structuralism*. Meaning, on his *structuralist hypothesis*, comes from a hidden structure in language, which also decides which words can stand where. Language is for him more like a game, with rules that fix the moves, than a tool. With Tai-Danae Bradley and John Terilla he argues that the mathematics of word tables supports a return to structuralism.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Gastaldi

# Juan Luis Gastaldi

{% include person-summary.html %}

[Gastaldi](https://www.giannigastaldi.com) took a degree in political science in Rosario, Argentina, in 2004, studied philosophy and mathematics in Paris and took his doctorate in philosophy at Bordeaux in 2014. He taught at the art school of Montpellier and was a research fellow at ETH Zurich, where he now works at the Institute for Machine Learning and is taking a second doctorate, in computer science ([his site](#gastaldi-2026b)).

---

## Meaning and structure

**The structuralist hypothesis**, as he calls it, is that the words around a word carry its meaning only because a hidden structure decides which meanings are possible. On this view units are not there first and then put together; they arise when a shapeless stream is cut up, sound and meaning at once ([2021a](#gastaldi-2021a)).

**What word embeddings show.** A *word embedding* gives each word a list of numbers, learned from the words around it. For *word2vec*, a well-known method, this amounts to compressing a table of words against their contexts, as [Omer Levy and Yoav Goldberg](#levy-2014) showed. Gastaldi asks what theory of meaning follows. His answer is not the usual one, that meaning is use, but [structuralism](/positioning/subjects/s/structuralism/), from [Harris](/positioning/persons/h/harris/) back to [Saussure](/positioning/persons/s/saussure/) and Hjelmslev ([2021a](#gastaldi-2021a); [Harris](#harris-1954), 1954).

**Game rather than tool.** Taking up [Wittgenstein](/positioning/persons/w/wittgenstein/)'s word, he calls language a *game*. It is less like a hammer, which each uses as they like, than like chess, where rules fix which moves count. Its rules are looser than those of chess, he adds, and play can make new ones ([2021a](#gastaldi-2021a)).

**Paradigms as types.** A *paradigm* is a class of units that can replace one another in a place, such as *me*, *you* and *her*. In logic a *type* can be defined by what its members combine with. With Luc Pellissier he proposes to treat paradigms as such types ([2021b](#gastaldi-2021b)).

---

## Mathematics

**Formal concepts.** A *formal concept* is a class of words together with the contexts they share, each fixing the other: the vowels among the letters, for instance. With [Bradley](/positioning/persons/b/bradley-td/) and [Terilla](/positioning/persons/t/terilla/) he draws such classes from a table of words and contexts, and the three argue that this supports a return to structuralism ([2024](#bradley-2024)). The mathematics is told under [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/#formal-concepts-from-the-nucleus).

**Types and nuclei.** In a preprint with Samantha Jarvis, Thomas Seiller and Terilla, types from logic and *nuclei*, the structures in category theory that yield formal concepts, turn out, in their setting, to be the same objects ([2026a](#gastaldi-2026a)). The paper uses no language data.

**Tokenisation** is the cutting of text into the pieces a language model works with. With others he sets out the conditions under which this keeps the statistics of the text right ([2025](#gastaldi-2025)).

**Signs and logic.** His doctorate argues that logic became mathematical by way of work on signs, with [Frege](/positioning/persons/f/frege/)'s project of a logic of content at its centre ([2014](#gastaldi-2014)).

---

## Criticism

**Form alone gives no meaning.** Meaning is the tie between words and what a speaker intends, so it cannot be learned from text alone, [Emily Bender and Alexander Koller](#bender-2020) argued in 2020 of language models in general. Gastaldi, Bradley and Terilla answer briefly that their mathematics supports the view that meaning cannot be separated from the formal structure of texts ([2024](#bradley-2024)).

---

## References

- <span id="bender-2020"></span>**[Bender, Emily M.](https://en.wikipedia.org/wiki/Emily_M._Bender)** and Alexander Koller (2020). [Climbing towards NLU: on meaning, form, and understanding in the age of data](https://doi.org/10.18653/v1/2020.acl-main.463). In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics*, 5185–5198.
- <span id="bradley-2024"></span>**[Bradley, Tai-Danae](/positioning/persons/b/bradley-td/)**, Juan Luis Gastaldi and [John Terilla](/positioning/persons/t/terilla/) (2024). [The structure of meaning in language: parallel narratives in linear algebra and category theory](https://doi.org/10.1090/noti2868). *Notices of the American Mathematical Society* 71(2).
- <span id="gastaldi-2014"></span>**Gastaldi, Juan Luis** (2014). [*Une archéologie de la logique du sens : arithmétique et contenu dans le processus de mathématisation de la logique au XIXe siècle*](https://theses.fr/2014BOR30035). PhD thesis, Université Bordeaux Montaigne.
- <span id="gastaldi-2021a"></span>**Gastaldi, Juan Luis** (2021a). [Why can computers understand natural language? The structuralist image of language behind word embeddings](https://doi.org/10.1007/s13347-020-00393-9). *Philosophy & Technology* 34(1): 149–214. Open copy: [HAL](https://shs.hal.science/halshs-03995271).
- <span id="gastaldi-2021b"></span>**Gastaldi, Juan Luis** and Luc Pellissier (2021b). [The calculus of language: explicit representation of emergent linguistic structure through type-theoretical paradigms](https://doi.org/10.1080/03080188.2021.1890484). *Interdisciplinary Science Reviews* 46(4): 569–590.
- <span id="gastaldi-2025"></span>**Gastaldi, Juan Luis**, John Terilla, Luca Malagutti, Brian DuSell, Tim Vieira and Ryan Cotterell (2025). [The foundations of tokenization: statistical and computational concerns](https://arxiv.org/abs/2407.11606). International Conference on Learning Representations (ICLR 2025).
- <span id="gastaldi-2026a"></span>**Gastaldi, Juan Luis**, Samantha Jarvis, Thomas Seiller and John Terilla (2026a). [A calculus of types in Isbell nuclei](https://arxiv.org/abs/2606.03369). Preprint, arXiv:2606.03369.
- <span id="gastaldi-2026b"></span>**Gastaldi, Juan Luis** (2026b). [Personal website](https://www.giannigastaldi.com).
- <span id="harris-1954"></span>**[Harris, Zellig S.](/positioning/persons/h/harris/)** (1954). [Distributional structure](https://doi.org/10.1080/00437956.1954.11659520). *Word* 10(2–3): 146–162. Reprinted in [*Papers in Structural and Transformational Linguistics*](https://doi.org/10.1007/978-94-017-6059-1_36), 775–794. Dordrecht: Reidel, 1970.
- <span id="levy-2014"></span>**Levy, Omer** and Yoav Goldberg (2014). [Neural word embedding as implicit matrix factorization](https://papers.nips.cc/paper/5477-neural-word-embedding-as-implicit-matrix-factorization). *Advances in Neural Information Processing Systems* 27.
