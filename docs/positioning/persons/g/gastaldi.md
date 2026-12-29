---
layout: default
lastmod: 2026-12-29
title: "Juan Luis Gastaldi"
description: "Juan Luis Gastaldi, philosopher of language and formal science: structuralism behind word embeddings, types and tokenisation."
summary: "Juan Luis Gastaldi is a philosopher who asks what the way computers handle language shows about language, and finds in it a hidden structure from which meaning comes."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Gastaldi

# Juan Luis Gastaldi

{% include person-summary.html %}

[Gastaldi](https://www.giannigastaldi.com) took a degree in political science in Rosario, Argentina, in 2004, studied philosophy and mathematics in Paris and took his doctorate in philosophy at Bordeaux in 2014. He taught at the art school of Montpellier and was a research fellow at ETH Zurich, where he now works at the Institute for Machine Learning and is taking a second doctorate, in computer science ([his site](#gastaldi-2026b)).

---

## Meaning and structure

**What word embeddings show.** A *word embedding* gives each word a list of numbers, learned from the words around it. Words with similar meanings receive similar numbers. For one well-known method this amounts to compressing a large table of words against their contexts, as [Omer Levy and Yoav Goldberg](#levy-2014) had shown. Gastaldi asks what theory of meaning follows from this success. The usual answer is that the meaning of a word is its use. His is [structuralism](/positioning/subjects/s/structuralism/), the line from [Ferdinand de Saussure](/positioning/persons/s/saussure/) and Louis Hjelmslev to [Zellig Harris](/positioning/persons/h/harris/) ([2021a](#gastaldi-2021a); [Harris](#harris-1954), 1954).

**The structuralist hypothesis**, as he calls it, says why the neighbours of a word tell us something about its meaning. They do so only because a hidden structure decides which words can stand where. On this view there are no finished units that are then put together. Units arise when a shapeless stream is cut up, and sound and meaning are cut at once ([2021a](#gastaldi-2021a)). The wider argument is told under [category theory of language](/positioning/subjects/c/ct/category-theory-of-language/).

**Language as a game.** One can think of words as tools that each speaker uses for their own ends. Gastaldi takes up another image, the *game* of [Ludwig Wittgenstein](/positioning/persons/w/wittgenstein/), and compares language to chess, where rules fix which moves count. What a piece is, one learns from the moves that it can make. The rules of language are looser than those of chess, he adds, and play can bring forth new ones ([2021a](#gastaldi-2021a)).

---

## Mathematics

**Paradigms as types.** A *paradigm* is a class of units that can replace one another in a place, such as *me*, *you* and *her*. It is a notion of the linguists. Logicians have a similar one, the *type*, which can be defined by what its members combine with. With Luc Pellissier Gastaldi proposes to treat paradigms as such types ([2021b](#gastaldi-2021b)). The structure of a language could then be written down in the form of a calculus, and would not remain hidden in a list of numbers.

**Formal concepts** are another way to make the structure visible. A *formal concept* is a class of words together with the contexts that they share, and each of the two fixes the other. Among the letters the vowels are such a class. With [Tai-Danae Bradley](/positioning/persons/b/bradley-td/) and [John Terilla](/positioning/persons/t/terilla/) he draws such classes from a table of words and contexts ([2024](#bradley-2024)). A later preprint with Samantha Jarvis, Thomas Seiller and Terilla brings the two ways together. In the setting of that paper, which is pure mathematics, the types of logic and the structures behind formal concepts are the same objects ([2026a](#gastaldi-2026a)).

**Tokenisation** is the cutting of text into the pieces with which a language model works. A model learns only from the pieces. With others Gastaldi asked whether the cutting spoils what is there to be learned, and set out the conditions under which the statistics of the text are kept ([2025](#gastaldi-2025)).

**Signs in the history of logic.** In the nineteenth century logic became a part of mathematics. His [doctorate](#gastaldi-2014) argues that this came about by way of work on signs. At its centre stands [Gottlob Frege](/positioning/persons/f/frege/), who wanted a logic of contents and not only of empty forms.

---

## Criticism

**Form and meaning.** Meaning is the tie between words and what a speaker intends, argued [Emily Bender and Alexander Koller](#bender-2020) (2020) of language models in general. It can therefore not be learned from text alone. Gastaldi, Bradley and Terilla answer briefly that their mathematics speaks for the other view, that meaning cannot be separated from the formal structure of texts ([2024](#bradley-2024)).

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
