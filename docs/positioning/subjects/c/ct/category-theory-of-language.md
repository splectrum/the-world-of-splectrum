---
layout: default
lastmod: 2026-12-31
title: "Category Theory of Language"
description: "Category theory applied to language: grammar as types, meaning composed along a grammar, texts as an enriched category, and whether form gives meaning."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Category Theory](/positioning/subjects/c/ct/) > Category Theory of Language

# Category Theory of Language

A sentence is more than a row of words. Words fit together or do not, and together they mean something that none of them means alone. Category theory describes how things can be joined, and it has been applied to language along three lines. The first asks which words fit together, and calculates with *types*. The second puts the meaning of a sentence together along its grammar. The third starts from texts alone and asks what structure is in them. With it comes an old question: can one get meaning from form?

---

## Grammar as a calculus of types

**Categorial grammar** gives each word a type and finds out by calculation whether words form a sentence. *John* has the type of a name. *Works* has the type of something that needs a name on its left and then gives a sentence. So *John works* is a sentence, and *works John* is not. The idea goes back to [Kazimierz Ajdukiewicz](#ajdukiewicz-1935) (1935) and [Yehoshua Bar-Hillel](#bar-hillel-1953) (1953). [Joachim Lambek](/positioning/persons/l/lambek/) made it a full calculus ([1958](#lambek-1958)). *Category* here means a type of word. The categories of mathematics came in ten years later, when Lambek read each such calculation as an arrow ([1968](#lambek-1968)).

**Pregroups.** In Lambek's later and simpler version each type has a partner on the left and one on the right. Where a type meets its partner the two cancel out. *John likes Mary* is a name, something that waits for a name on both sides, and a name. The names cancel out with what waits for them, and *sentence* is left ([1999](#lambek-1999)). One can draw this, with a line from each word to the one that it needs, a simple kind of [string diagram](/positioning/subjects/c/ct/what-is-category-theory/#core-ideas).

**Limits of type grammars.** "All grammars leak", Lambek said with [Edward Sapir](/positioning/persons/s/sapir/) ([1958](#lambek-1958)). In Dutch and in Swiss German verbs and their nouns can cross, and types of this kind cannot follow them. More is told on [Lambek's page](/positioning/persons/l/lambek/#criticism).

---

## Composing meaning along a grammar

**DisCoCat.** A computer can describe the meaning of a word by the words that occur near it, as a long list of numbers (a *vector*). This works well for words, but whole sentences are too rare to be counted. Grammar has the opposite strength: it says how sentences are built, but not what the words mean. *DisCoCat* (distributional compositional categorical) joins the two ([Bob Coecke, Mehrnoosh Sadrzadeh and Stephen Clark](#coecke-2010), 2010). This is possible because the types of a grammar and the spaces of vectors form categories of the same kind, in which things can stand side by side and cancel out.

**From the grammar to the meaning.** A name becomes a vector, and a verb such as *likes* a table that takes in two of them. The lines that join the words in the grammar now say which numbers go where. The result is a vector for the sentence. All sentences, however they are built, end up in one space, and one can compare how near they are in meaning. The way leads through the grammar, and so the result depends heavily on which grammar one has chosen.

**DisCoCirc.** Who Alice is, one learns only in the course of a story. In *DisCoCirc* the meaning of a word is therefore not fixed. Each sentence is a step that changes the words that occur in it, and a text is a diagram of such steps ([Coecke](#coecke-2019), 2019).

---

## The enriched category of texts

**Texts and what they can become.** The third line takes no grammar and no meanings of words. Its objects are texts, short and long. An arrow leads from a text to every longer text that contains it, and it carries the probability that the one goes on as the other. This makes an [enriched category](/positioning/subjects/c/ct/enriched-category-theory/) ([Tai-Danae Bradley, John Terilla and Yiannis Vlassopoulos](#bradley-2022), 2022). Such probabilities are what a language model learns. The authors do not explain how it learns them. They ask what structure is in the texts from which it can learn so much.

**Meaning as all that can follow.** What does *red* mean? One can answer with everything in which it occurs: red ruby, red hot chili peppers, red army, red firetruck. If one adds how probable each is, one has the *profile* of the word. This the authors propose to take as its meaning. Nothing is lost in the step, by the [Yoneda lemma](/positioning/subjects/c/ct/enriched-category-theory/#the-enriched-yoneda-lemma). This is the opposite direction to DisCoCat. There the meaning of the whole comes from the parts. Here the meaning of a small text comes from the larger ones that contain it.

**A space of texts.** Probabilities can be read as [distances](/positioning/subjects/c/ct/enriched-category-theory/#values-on-the-arrows). A likely continuation is then near, an unlikely one far, and there is a way from *red* to *red firetruck*, but none back. What this space looks like is told on the page on [Yiannis Vlassopoulos](/positioning/persons/v/vlassopoulos/). One can also ask how large it is. This is told under [magnitude and diversity](/positioning/subjects/c/ct/probability-and-entropy/#magnitude-and-diversity).

---

## Formal concepts from the nucleus

**Classes out of a table.** A profile belongs to one word. To find whole classes of words one writes down in a large table which word occurs in which surroundings. The round trip of the [nucleus](/positioning/subjects/c/ct/enriched-category-theory/#isbell-conjugation-and-the-nucleus), from words to what they share and back, then gives classes of words together with the surroundings that they have in common. [Bradley, Juan Luis Gastaldi and Terilla](#bradley-2024) (2024) did this with real texts. Among the characters of Wikipedia the vowels came out as a class of their own, and so did the digits. Among common English words there was the class of *could*, *did* and *do*. The table had held nothing but counts of neighbours.

**Word embeddings and the nucleus.** Word embeddings, the lists of numbers from which language models begin, also come from such a table, by a calculation that finds the directions in which it varies most. The nucleus is its counterpart in category theory, as the three authors set out. Types too can be had in this way. In logic a type can be defined by what its members combine with, and such types can be got as the nucleus of a table that says which things go together ([Gastaldi, Samantha Jarvis, Thomas Seiller and Terilla](#gastaldi-2026a), 2026). A calculus like Lambek's comes out there without having been put in. The paper is pure mathematics and deals with no actual language.

---

## Meaning from form alone

**The structuralist hypothesis.** Why does it work at all to describe words by their neighbours? The usual answer is that meaning is use. [Juan Luis Gastaldi](/positioning/persons/g/gastaldi/) gives another, which he calls the *structuralist hypothesis*: "the idea that meaning is the effect of structure" ([2021](#gastaldi-2021a)). He finds it in the line from [Ferdinand de Saussure](/positioning/persons/s/saussure/) to [Zellig Harris](/positioning/persons/h/harris/), told under [structuralism](/positioning/subjects/s/structuralism/). That methods which count neighbours have their roots there had been said by [Magnus Sahlgren](#sahlgren-2008) (2008). Together with Bradley and Terilla, Gastaldi argues that the mathematics "supports the idea that meaning is inseparable from the multiple formal dimensions inherent in text data" ([2024](#bradley-2024)).

**Form and intent.** Meaning is for [Emily Bender and Alexander Koller](#bender-2020) (2020) "the relation between a linguistic form and communicative intent". Whoever sees only the form, they argue, has only one side of this relation, and cannot learn the other from it. Nor does it help, for them, to say that meaning is use. Use, they hold, is more than which words stand beside which in a collection of texts. This is the view against which Bradley, Gastaldi and Terilla write.

**Symbol grounding.** Behind this stands an older question, [Stevan Harnad](#harnad-1990)'s of 1990. Somebody who knows no Chinese looks up a Chinese word in a dictionary that is written in Chinese. Every word is explained by other words, and so they go round and round. How can signs have a meaning if they lead only to other signs? For Harnad some of them must be tied to what one can see and touch.

---

## Place among theories of meaning

**Holism.** That a word has its meaning only together with many others is called *meaning holism*, and that computers learn meanings from the distribution of words now counts among the arguments for it ([Henry Jackman](#jackman-2026), 2026). Bradley, Terilla and Vlassopoulos find their proposal in keeping with the view that meaning is use, and with *dynamic semantics*, for which the meaning of a sentence is what it changes in what we already know ([2022](#bradley-2022)).

**Other answers.** Many theories tie meaning to something outside the texts: to what makes a sentence true, or to what a speaker wants to bring about. These are told under [how words mean](/positioning/subjects/l/language/philosophy-of-language/how-words-mean/) and [natural and formal languages](/positioning/subjects/l/language/formal-languages/natural-and-formal-languages/).

---

## References

- <span id="ajdukiewicz-1935"></span>**[Ajdukiewicz, Kazimierz](https://en.wikipedia.org/wiki/Kazimierz_Ajdukiewicz)** (1935). Die syntaktische Konnexität. *Studia Philosophica* 1: 1–27.
- <span id="bar-hillel-1953"></span>**[Bar-Hillel, Yehoshua](https://en.wikipedia.org/wiki/Yehoshua_Bar-Hillel)** (1953). [A quasi-arithmetical notation for syntactic description](https://doi.org/10.2307/410452). *Language* 29(1): 47–58.
- <span id="bender-2020"></span>**[Bender, Emily M.](https://en.wikipedia.org/wiki/Emily_M._Bender)** and Alexander Koller (2020). [Climbing towards NLU: on meaning, form, and understanding in the age of data](https://doi.org/10.18653/v1/2020.acl-main.463). In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics*, 5185–5198.
- <span id="bradley-2022"></span>**[Bradley, Tai-Danae](/positioning/persons/b/bradley-td/)**, [John Terilla](/positioning/persons/t/terilla/) and [Yiannis Vlassopoulos](/positioning/persons/v/vlassopoulos/) (2022). [An enriched category theory of language: from syntax to semantics](https://doi.org/10.1007/s44007-022-00021-2). *La Matematica* 1(2): 551–580. Open copy: [arXiv:2106.07890](https://arxiv.org/abs/2106.07890) (2021).
- <span id="bradley-2024"></span>**[Bradley, Tai-Danae](/positioning/persons/b/bradley-td/)**, [Juan Luis Gastaldi](/positioning/persons/g/gastaldi/) and [John Terilla](/positioning/persons/t/terilla/) (2024). [The structure of meaning in language: parallel narratives in linear algebra and category theory](https://doi.org/10.1090/noti2868). *Notices of the American Mathematical Society* 71(2).
- <span id="coecke-2010"></span>**[Coecke, Bob](https://en.wikipedia.org/wiki/Bob_Coecke)**, [Mehrnoosh Sadrzadeh](https://en.wikipedia.org/wiki/Mehrnoosh_Sadrzadeh) and Stephen Clark (2010). [Mathematical foundations for a compositional distributional model of meaning](https://arxiv.org/abs/1003.4394). *Linguistic Analysis* 36: 345–384.
- <span id="coecke-2019"></span>**[Coecke, Bob](https://en.wikipedia.org/wiki/Bob_Coecke)** (2019). [The mathematics of text structure](https://arxiv.org/abs/1904.03478). arXiv:1904.03478.
- <span id="gastaldi-2021a"></span>**[Gastaldi, Juan Luis](/positioning/persons/g/gastaldi/)** (2021). [Why can computers understand natural language? The structuralist image of language behind word embeddings](https://doi.org/10.1007/s13347-020-00393-9). *Philosophy & Technology* 34(1): 149–214. Open copy: [HAL](https://shs.hal.science/halshs-03995271).
- <span id="gastaldi-2026a"></span>**[Gastaldi, Juan Luis](/positioning/persons/g/gastaldi/)**, Samantha Jarvis, Thomas Seiller and [John Terilla](/positioning/persons/t/terilla/) (2026). [A calculus of types in Isbell nuclei](https://arxiv.org/abs/2606.03369). Preprint, arXiv:2606.03369.
- <span id="harnad-1990"></span>**[Harnad, Stevan](https://en.wikipedia.org/wiki/Stevan_Harnad)** (1990). [The symbol grounding problem](https://doi.org/10.1016/0167-2789%2890%2990087-6). *Physica D: Nonlinear Phenomena* 42(1–3): 335–346.
- <span id="jackman-2026"></span>**Jackman, Henry** (2026). [Meaning holism](https://plato.stanford.edu/entries/meaning-holism/). *Stanford Encyclopedia of Philosophy* (first published 15 September 2014; substantive revision 28 October 2026).
- <span id="lambek-1958"></span>**[Lambek, Joachim](/positioning/persons/l/lambek/)** (1958). [The mathematics of sentence structure](https://doi.org/10.1080/00029890.1958.11989160). *The American Mathematical Monthly* 65(3): 154–170. Scan of the issue: [Internet Archive](https://archive.org/details/sim_american-mathematical-monthly_1958-03_65_3).
- <span id="lambek-1968"></span>**[Lambek, Joachim](/positioning/persons/l/lambek/)** (1968). [Deductive systems and categories I](https://doi.org/10.1007/BF01703261). *Mathematical Systems Theory* 2(4): 287–318.
- <span id="lambek-1999"></span>**[Lambek, Joachim](/positioning/persons/l/lambek/)** (1999). [Type grammar revisited](https://doi.org/10.1007/3-540-48975-4_1). In *Logical Aspects of Computational Linguistics* (Lecture Notes in Computer Science 1582), 1–27. Berlin: Springer.
- <span id="sahlgren-2008"></span>**[Sahlgren, Magnus](https://en.wikipedia.org/wiki/Magnus_Sahlgren)** (2008). [The distributional hypothesis](https://www.italian-journal-linguistics.com/app/uploads/2021/05/Sahlgren-1.pdf). *Italian Journal of Linguistics* 20(1): 33–53.
