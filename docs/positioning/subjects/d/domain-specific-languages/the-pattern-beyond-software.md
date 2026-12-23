---
layout: default
lastmod: 2026-12-23
title: "The Pattern Beyond Software"
description: "Languages made for one purpose, long before computers: chemists' names, Linnaeus's rose, Newton's dot, lines for the voice, and whether notation helps us think."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [DSL](/positioning/subjects/d/domain-specific-languages/) > The Pattern Beyond Software

# The Pattern Beyond Software

A chemist writes `CCO` and means alcohol. A musician sees five lines with dots and hears a tune. A botanist says *Rosa canina*, and another in another country knows which rose is meant. Programmers call a small computer language made for one task a *domain-specific language*. People made such languages for one purpose long before there were computers. To call these by the same name is a comparison.

## Butter of antimony

In the eighteenth century there were substances called *butter of antimony*, *oil of vitriol* and *flowers of zinc*. None of them had anything to do with butter, oil or flowers. In 1787 four French chemists drew up new names ([Guyton de Morveau and others](#guyton-de-morveau-1787)). A name should say what a substance is made of. *Sulphuric* and *sulphurous* acid both contain sulphur, and the ending says that they contain different amounts of oxygen. One cannot improve a science without improving its language, and one cannot improve the language without the science, wrote [Antoine Lavoisier](#lavoisier-1790) in 1789. He had this from the philosopher Condillac.

Today a computer must be able to read the names too. In *SMILES* `CCO` is alcohol, and `c1ccccc1` is benzene, a ring of six carbon atoms. In another system, *InChI*, each substance has one label only, so that one can look it up.

## One rose, many names

The wild rose was once called *Rosa sylvestris inodora seu canina* by some and *Rosa sylvestris alba cum rubore, folio glabro* by others. These were not so much names as descriptions. And anyone could change them. [Carl Linnaeus](https://en.wikipedia.org/wiki/Carl_Linnaeus) called it *Rosa canina*. Two words are enough to name it. What it is like stands elsewhere.

## Newton's dot and Leibniz's *d*

How fast does something change? [Newton](/positioning/persons/n/newton/) put a dot over a letter for this. For him it was not important how one writes it. [Leibniz](/positioning/persons/l/leibniz/) tried out signs for a long time, and asked others what they thought of them. He wrote *dx* and *dy*. So one can see *what* changes. Both ways are still in use. Before there were such signs one wrote algebra in words. Al-Khwārizmī, from whose book algebra has its name, used no signs at all. [Florian Cajori](#cajori-1928) (1928) tells the history of all these signs.

## Lines for the voice

At first singers had signs over the words that said only that the voice goes up or down here. Whoever did not know the tune could not learn it from them. In the tenth century one drew a red line for one note, and then a yellow one for another. In the end it became the staff.

What does such a score lay down? Which notes are to be played, says [Nelson Goodman](/positioning/persons/g/goodman/) ([1968](#goodman-1968)). Whoever plays a single wrong note has strictly not played the work. How fast *allegro* is, the score does not say so exactly.

## Does notation help us to think?

**Yes.** [Kenneth Iverson](#iverson-1980) gave a lecture on this in 1979. `+/⍳5` means: add up the numbers from one to five. With good signs one sees connections that one would otherwise not see. They let one leave out what does not matter at the moment, and one can prove something with them. But the signs of mathematics mean different things in different fields and to different authors. Programming languages are clear, and a machine can carry them out, but most of them are poor tools for thinking. He wanted to join the advantages of both in a single language.

**It can also do harm.** The tools we use shape how we think, wrote the computer scientist [Edsger Dijkstra](#dijkstra-1975) in 1975. In the same note he called Iverson's language, APL, a mistake, "carried through to perfection".

**It depends on what else one has.** Somebody has numbered the sections of a book by hand and now puts in another one. All later numbers must be changed. If a program does the numbering, this is no trouble. So one cannot judge a notation without the tools for it, says [Thomas Green](#green-1989) (1989).

## What a special language cannot do

[Gottlob Frege](/positioning/persons/f/frege/) ([1879](#frege-1879)) made a script for logic alone. It is to everyday language as the microscope is to the eye. With it one sees much more sharply, and for that very reason it is no use for anything else. For [Ludwig Wittgenstein](/positioning/persons/w/wittgenstein/) ([1953](#wittgenstein-1953), §18) the signs of chemistry and of the calculus are "suburbs of our language". They have straight streets, and they were built on to an old city.

---

## References

- <span id="cajori-1928"></span>**[Cajori, Florian](https://en.wikipedia.org/wiki/Florian_Cajori)** (1928–29). *A History of Mathematical Notations*, [vol. 1](https://archive.org/details/b29980343_0001) and [vol. 2](https://archive.org/details/b29980343_0002). Chicago: Open Court.
- <span id="dijkstra-1975"></span>**Dijkstra, Edsger W.** (1975). [How do we tell truths that might hurt?](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD498.html) EWD498, 18 June 1975.
- <span id="frege-1879"></span>**[Frege, Gottlob](/positioning/persons/f/frege/)** (1879). [*Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens*](https://archive.org/details/11388662). Halle: Louis Nebert.
- <span id="goodman-1968"></span>**[Goodman, Nelson](/positioning/persons/g/goodman/)** (1968). *Languages of Art: An Approach to a Theory of Symbols*. Indianapolis: Bobbs-Merrill.
- <span id="green-1989"></span>**Green, T. R. G.** (1989). Cognitive dimensions of notations. In Alistair Sutcliffe and Linda Macaulay (eds), *People and Computers V*, 443–460. Cambridge: Cambridge University Press.
- <span id="guyton-de-morveau-1787"></span>**[Guyton de Morveau, Louis-Bernard](https://en.wikipedia.org/wiki/Louis-Bernard_Guyton_de_Morveau)**, [Antoine Lavoisier](https://en.wikipedia.org/wiki/Antoine_Lavoisier), [Claude-Louis Berthollet](https://en.wikipedia.org/wiki/Claude_Louis_Berthollet) and [Antoine-François de Fourcroy](https://en.wikipedia.org/wiki/Antoine_Fran%C3%A7ois_de_Fourcroy) (1787). [*Méthode de nomenclature chimique*](https://archive.org/details/b2803806x). Paris: Cuchet.
- <span id="iverson-1980"></span>**[Iverson, Kenneth E.](https://en.wikipedia.org/wiki/Kenneth_E._Iverson)** (1980). [Notation as a tool of thought](https://doi.org/10.1145/358896.358899). *Communications of the ACM* 23(8): 444–465.
- <span id="lavoisier-1790"></span>**Lavoisier, Antoine** (1790). [*Elements of Chemistry*](https://www.gutenberg.org/ebooks/30775), tr. Robert Kerr. Edinburgh: William Creech.
- <span id="wittgenstein-1953"></span>**[Wittgenstein, Ludwig](/positioning/persons/w/wittgenstein/)** (1953). [*Philosophical Investigations*](https://archive.org/details/philosophicalinv0000ludw), tr. [G. E. M. Anscombe](https://en.wikipedia.org/wiki/G._E._M._Anscombe). New York: Macmillan.
