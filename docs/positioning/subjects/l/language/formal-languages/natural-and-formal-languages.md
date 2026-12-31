---
layout: default
lastmod: 2026-12-31
title: "Natural and Formal Languages"
description: "Natural and formal languages: should an exact language replace ours, vague and ambiguous words, truth, Montague grammar, and programs in English."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Language](/positioning/subjects/l/language/) > [Formal languages and computing](/positioning/subjects/l/language/formal-languages/) > Natural and formal languages

# Natural and Formal Languages

A *natural* language grew among the people who speak it. A *formal* language was made, and exact rules say what belongs to it. Should the second kind replace the first where it matters? Is it a tool beside it, or a picture of it? And how much of English can be caught in rules?

---

## Should an exact language replace ours?

**The ideal of an exact language** is that every mistake should show, as it does in a sum. *No child should work. Every person is a child of someone. Therefore no one should work.* Here the word *child* has changed its meaning on the way ([Sorensen](#sorensen-2022), 2022). [Leibniz](/positioning/persons/l/leibniz/) hoped for a script in which this could not happen.

**Frege's microscope.** [Gottlob Frege](/positioning/persons/f/frege/) ([1879](#frege-1879)) made such a script for proofs, the *Begriffsschrift*. He compared it with a microscope and ordinary language with the eye. The eye can be used for far more, but the microscope is better where sharp sight is needed. So he would not replace the language of everyday life, though he has been counted among those who would ([Shapiro and Kouri Kissel](#shapiro-2026), 2026). To philosophy too the script could be of use, he hoped, where words lead our thinking astray.

**Regimentation** is to rewrite single sentences in a cleaner form when it matters. *Nobody is in the room* sounds as if it spoke of someone called Nobody. Rewritten it says: it is not the case that there is someone in the room. [W. V. O. Quine](/positioning/persons/q/quine/) ([1960](#quine-1960)) wanted the language of science treated in this way.

**Logical form.** *Every boy loves a girl* can mean that there is one girl whom all of them love, or that each loves some girl or other. In a formula the two look different. On one view the formula shows a form that the sentence had all along, hidden under its surface. The best-known case is told under [descriptions](/positioning/subjects/l/language/philosophy-of-language/how-words-mean/#words-and-things).

**Formal languages as models.** On another view the formula reveals nothing hidden and replaces nothing. It is a *model*, as a map is of a country: it shows some features and leaves others out ([Shapiro and Kouri Kissel](#shapiro-2026), 2026).

**Ordinary language philosophy.** Every sentence of our language is in order as it is, wrote the later [Wittgenstein](/positioning/persons/w/wittgenstein/) (*Philosophical Investigations*, [1953](#wittgenstein-1953), §98). *Stand roughly here* does its work, though nobody can say to the centimetre where. And a sentence by itself is neither true nor false, held [P. F. Strawson](#strawson-1950) (1950): only what somebody says with it on some occasion is. This movement is told under [making thought clear](/positioning/subjects/m/metaphilosophy/making-thought-clear/).

---

## Vague and ambiguous words

**Vagueness.** Take one grain from a heap of sand, and it is still a heap. Take away one after another, and at last a single grain would be a heap. Words such as *heap*, *tall* and *bald* have cases at the edge that no measuring can settle. Perhaps there is a sharp edge after all, and we cannot know where it lies: this is *epistemicism*, held by [Timothy Williamson](/positioning/persons/w/williamson/). For Frege such words had no place in a science. Others answer that vagueness can be useful, because it lets us decide later ([Sorensen](#sorensen-2022), 2022).

**Ambiguity** is something else: one expression with two meanings. *Old men and women* can mean that all are old or only the men. A formal language has brackets for this: *old (men and women)*, *(old men) and women* ([Sennet](#sennet-2021), 2021). But ambiguity is no fault, hold [Steven Piantadosi, Harry Tily and Edward Gibson](#piantadosi-2012) (2012): where the context makes clear what is meant, short and easy words can serve for more than one meaning.

---

## Truth in a formal language

**The liar paradox.** "This sentence is false" is true if it is false, and false if it is true. A language that can speak of the truth of its own sentences runs into this.

**Object language and metalanguage.** [Alfred Tarski](/positioning/persons/t/tarski/) ([1935](#tarski-1935), [1944](#tarski-1944)) therefore defined truth for one language, the *object language*, in a second and richer one, the *metalanguage*. "*Schnee ist weiß* is true exactly if snow is white" says in English when a German sentence is true. For this one must know exactly what belongs to the first language. Everyday language has no such exact build, he held, so that for it truth can be defined only roughly, by way of a formal language that comes close to it. How this became a theory of meaning is told under [how words mean](/positioning/subjects/l/language/philosophy-of-language/how-words-mean/#truth-and-composition).

---

## Can English be calculated?

**Montague grammar.** Whoever knows *every*, *dog*, *cat* and *barks* understands *every dog barks*, and also *every cat barks*, which hardly anybody has ever said. [Richard Montague](#montague-1970) (1970) worked out the meaning of English sentences from their parts, as in logic. Between the languages that people speak and those of logicians there is no important theoretical difference, he held ([Janssen and Zimmermann](#janssen-2025), 2025).

**Compositionality** is the principle behind this: the meaning of a whole depends only on the meanings of its parts and on how they are joined. Many who work in this way take it as a rule of method. If a sentence seems to break it, one looks for finer meanings or for another way of joining, until it fits ([Janssen and Zimmermann](#janssen-2025), 2025).

**Two things to compare?** To ask whether formal languages can catch natural ones, one must take a natural language as a finished thing with a build of its own, which only waits to be described. It may be this picture that is wrong, suggests [Martin Stokhof](#stokhof-2018) (2018), and not one of the answers.

---

## How much machinery does a grammar need?

[Formal language theory](/positioning/subjects/l/language/formal-languages/) orders grammars by how much one must remember to follow them. Where in this order do natural languages stand?

**Nested sentences.** In English *if … then* and *either … or* can stand inside one another: *if either Ann or Bob comes, then we can start*. A machine with a fixed memory cannot keep track of all such sentences, argued [Noam Chomsky](/positioning/persons/c/chomsky/) ([1956](#chomsky-1956)). Nobody nests them ten deep. But that is for want of memory, he holds, and not of grammar.

**Crossed dependencies.** Swiss German goes further. In its sentence for *we helped Hans paint the house* the two nouns come first and the two verbs after them, in the same order: *Hans, the house, helped, paint*. Each noun has the form that its own verb asks for, so that the links cross. The next class of grammars, the *context-free*, cannot do this for sentences of any length, showed [Stuart Shieber](#shieber-1985) (1985).

**Mildly context-sensitive grammars** are only a little stronger. With them, held [Aravind Joshi](#joshi-1985) (1985), one can describe what is found in natural languages ([Jäger and Rogers](#jager-2012), 2012).

---

## Programming in plain English

**Exactness.** *Send the customers who complained a letter with their order.* Which order, and what if there are two? That formal signs must be exact is a convenience and no burden, held [Edsger Dijkstra](#dijkstra-1979) (1979), for they rule out nonsense that is hard to avoid in one's native tongue.

**Programs from descriptions.** *Large language models*, programs that have learned from very much text what is likely to come next, can turn a description in English into a program. An early one solved less than a third of its test tasks at the first attempt, and most of them when it could try a hundred times ([Chen and others](#chen-2021), 2021). With a hundred attempts somebody or something must then pick out the right one.

**Understanding.** Whether such models understand what they write is told under [machine translation](/positioning/subjects/t/translation-theory/machine-translation/).

**Programs in the brain.** Is a program read like a text? In the brain it is not, found [Anna Ivanova, Evelina Fedorenko and others](#ivanova-2020) (2020). Reading a program draws on the areas for hard thinking of any kind, and little or not at all on those for language.

---

## References

- <span id="chen-2021"></span>**Chen, Mark**, and colleagues (2021). [Evaluating large language models trained on code](https://arxiv.org/abs/2107.03374). arXiv:2107.03374.
- <span id="chomsky-1956"></span>**[Chomsky, Noam](/positioning/persons/c/chomsky/)** (1956). [Three models for the description of language](https://doi.org/10.1109/TIT.1956.1056813). *IRE Transactions on Information Theory* 2(3): 113–124.
- <span id="dijkstra-1979"></span>**[Dijkstra, Edsger W.](https://en.wikipedia.org/wiki/Edsger_W._Dijkstra)** (1979). [On the foolishness of "natural language programming"](https://doi.org/10.1007/BFb0014656). In *Program Construction*, Lecture Notes in Computer Science 69, 51–53. Berlin: Springer. [Open text (EWD667)](https://www.cs.utexas.edu/~EWD/transcriptions/EWD06xx/EWD667.html).
- <span id="frege-1879"></span>**[Frege, Gottlob](/positioning/persons/f/frege/)** (1879). [*Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens*](https://archive.org/details/11388662). Halle: Louis Nebert.
- <span id="ivanova-2020"></span>**Ivanova, Anna A.**, [Evelina Fedorenko](/positioning/persons/f/fedorenko/) and colleagues (2020). [Comprehension of computer code relies primarily on domain-general executive brain regions](https://doi.org/10.7554/eLife.58906). *eLife* 9: e58906.
- <span id="janssen-2025"></span>**Janssen, Theo M. V.** and Thomas Ede Zimmermann (2025). [Montague semantics](https://plato.stanford.edu/entries/montague-semantics/). *Stanford Encyclopedia of Philosophy* (first published 7 November 2011; substantive revision 5 February 2025).
- <span id="joshi-1985"></span>**[Joshi, Aravind K.](https://en.wikipedia.org/wiki/Aravind_Joshi)** (1985). [Tree adjoining grammars: how much context-sensitivity is required to provide reasonable structural descriptions?](https://doi.org/10.1017/CBO9780511597855.007) In David R. Dowty, Lauri Karttunen and Arnold M. Zwicky (eds), *Natural Language Parsing*, 206–250. Cambridge: Cambridge University Press.
- <span id="jager-2012"></span>**Jäger, Gerhard** and James Rogers (2012). [Formal language theory: refining the Chomsky hierarchy](https://doi.org/10.1098/rstb.2012.0077). *Philosophical Transactions of the Royal Society B* 367(1598): 1956–1970.
- <span id="montague-1970"></span>**[Montague, Richard](https://en.wikipedia.org/wiki/Richard_Montague)** (1970). [Universal grammar](https://doi.org/10.1111/j.1755-2567.1970.tb00434.x). *Theoria* 36(3): 373–398.
- <span id="piantadosi-2012"></span>**Piantadosi, Steven T.**, Harry Tily and Edward Gibson (2012). [The communicative function of ambiguity in language](https://doi.org/10.1016/j.cognition.2011.10.004). *Cognition* 122(3): 280–291.
- <span id="quine-1960"></span>**[Quine, W. V. O.](/positioning/persons/q/quine/)** (1960). [*Word and Object*](https://archive.org/details/wordobject0000quin). Cambridge, MA: Technology Press of the Massachusetts Institute of Technology; [new edition](https://doi.org/10.7551/mitpress/9636.001.0001), MIT Press, 2013.
- <span id="sennet-2021"></span>**Sennet, Adam** (2021). [Ambiguity](https://plato.stanford.edu/entries/ambiguity/). *Stanford Encyclopedia of Philosophy* (first published 16 May 2011; substantive revision 22 May 2021).
- <span id="shapiro-2026"></span>**[Shapiro, Stewart](https://en.wikipedia.org/wiki/Stewart_Shapiro)** and Teresa Kouri Kissel (2026). [Classical logic](https://plato.stanford.edu/entries/logic-classical/). *Stanford Encyclopedia of Philosophy* (first published 16 September 2000; substantive revision 17 June 2026).
- <span id="shieber-1985"></span>**Shieber, Stuart M.** (1985). [Evidence against the context-freeness of natural language](https://doi.org/10.1007/BF00630917). *Linguistics and Philosophy* 8(3): 333–343.
- <span id="sorensen-2022"></span>**Sorensen, Roy** (2022). [Vagueness](https://plato.stanford.edu/entries/vagueness/). *Stanford Encyclopedia of Philosophy* (first published 8 February 1997; substantive revision 16 June 2022).
- <span id="stokhof-2018"></span>**[Stokhof, Martin](https://en.wikipedia.org/wiki/Martin_Stokhof)** (2018). [Can natural language be captured in a formal system?](https://doi.org/10.1007/978-3-319-77434-3_12) In Sven Ove Hansson and Vincent F. Hendricks (eds.), *Introduction to Formal Philosophy*, 273–288. Cham: Springer.
- <span id="strawson-1950"></span>**[Strawson, P. F.](https://en.wikipedia.org/wiki/P._F._Strawson)** (1950). [On referring](https://doi.org/10.1093/mind/LIX.235.320). *Mind* 59(235): 320–344.
- <span id="tarski-1935"></span>**[Tarski, Alfred](/positioning/persons/t/tarski/)** (1935). Der Wahrheitsbegriff in den formalisierten Sprachen. *Studia Philosophica* 1: 261–405 (Polish original 1933). English: "The concept of truth in formalized languages", in *Logic, Semantics, Metamathematics*, 2nd edition, 152–278. Hackett, 1983.
- <span id="tarski-1944"></span>**[Tarski, Alfred](/positioning/persons/t/tarski/)** (1944). [The semantic conception of truth and the foundations of semantics](https://doi.org/10.2307/2102968). *Philosophy and Phenomenological Research* 4(3): 341–376.
- <span id="wittgenstein-1953"></span>**[Wittgenstein, Ludwig](/positioning/persons/w/wittgenstein/)** (1953). [*Philosophical Investigations*](https://archive.org/details/philosophicalinv0000ludw), tr. [G. E. M. Anscombe](https://en.wikipedia.org/wiki/G._E._M._Anscombe). New York: Macmillan.
