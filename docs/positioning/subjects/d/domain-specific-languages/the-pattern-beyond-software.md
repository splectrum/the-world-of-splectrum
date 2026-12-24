---
layout: default
lastmod: 2026-12-24
title: "Notation beyond software"
description: "Specialised notations outside computing: chemical and botanical names, mathematical and musical notation, and whether notation shapes thought."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [DSL](/positioning/subjects/d/domain-specific-languages/) > Notation beyond software

# Notation beyond software

A **domain-specific language** is, for Martin Fowler, a computer language made for one kind of problem, and not for every kind ([2019](#fowler-dsl)). Specialised notations were made for single fields long before there were computers; to call them by the same name extends the word.

---

## Chemical nomenclature

In the eighteenth century there were substances called *butter of antimony*, *oil of vitriol* and *flowers of zinc*, none of them butter, oil or flowers. In 1787 four French chemists proposed a **systematic nomenclature**, in which a name says what a substance is made of ([Guyton de Morveau and others](#guyton-de-morveau-1787)): *sulphuric* and *sulphurous* acid both have their name from sulphur, and the endings show that they contain different amounts of oxygen. One cannot improve a science without improving its language, nor the language without the science, wrote [Antoine Lavoisier](#lavoisier-1790) in 1789, following the philosopher Condillac. Systematic names today follow the recommendations of IUPAC, the International Union of Pure and Applied Chemistry.

For computers there are *line notations*, which write a molecule as a row of characters. In [SMILES](#daylight-smiles) `CCO` is ethanol and `c1ccccc1` benzene, a ring of six carbon atoms. [InChI](#inchi) gives each structure a unique label, so that it can be looked up.

---

## Binomial nomenclature

The wild rose was once called *Rosa sylvestris inodora seu canina* by some and *Rosa sylvestris alba cum rubore, folio glabro* by others: descriptions rather than names, which anyone could change. [Carl Linnaeus](https://en.wikipedia.org/wiki/Carl_Linnaeus) called it *Rosa canina* ([UCMP](#ucmp-linnaeus)). Such a **binomial name** gives genus and species; what the plant is like is said elsewhere.

---

## Mathematical notation

Algebra was long written in words; al-Khwārizmī, from whose book it has its name, used no symbols. For the rate at which a quantity changes, [Newton](/positioning/persons/n/newton/) put a dot over a letter, and for him the sign was a minor matter. [Leibniz](/positioning/persons/l/leibniz/) tried out signs for a long time and asked others about them. His *dx* and *dy* show *what* changes, and with the long ∫ for the **integral** they are the signs most used today. [Florian Cajori](#cajori-1928) (1928) tells the history of mathematical notation.

---

## Musical notation

The first signs over the words of a chant, **neumes**, showed that the voice goes up or down, but did not fix how far: one master sang the same marks as thirds, another as fourths. In the tenth century a red line was drawn for the note F, then a yellow one for C, and from such lines came the **staff** ([*Encyclopædia Britannica*](#britannica-1911), 1911). For [Nelson Goodman](/positioning/persons/g/goodman/) a score fixes which performances are of the work, so that one with a single wrong note is, strictly, not of it; tempo words such as *allegro* are not part of the notation in this strict sense ([1968](#goodman-1968)).

---

## Notation as a tool of thought

**Iverson.** A good notation lets one see connections, leave out details that do not matter at the moment, and prove things, argued [Kenneth Iverson](#iverson-1980) in his Turing Award lecture of 1979, *Notation as a Tool of Thought*. In his language APL `+/⍳5` adds the numbers from one to five. Mathematical notation is not uniform, he held, and cannot be run by a machine, while most programming languages are poor tools of thought; he wanted to join the advantages of both in one language.

**Dijkstra.** The tools we use shape how we think, wrote the computer scientist [Edsger Dijkstra](#dijkstra-1975) (1975), and in the same note he called APL a mistake, "carried through to perfection".

**Viscosity.** A notation cannot be judged without the tools around it, argued [Thomas Green](#green-1989) (1989). One of his *cognitive dimensions* is *viscosity*, how much work a single change makes: number the sections of a book by hand, put in a new one, and all later numbers must be changed. With a program that does the numbering this is no trouble.

---

## Special and everyday language

[Gottlob Frege](/positioning/persons/f/frege/) made a script for logic alone. Everyday language is like the eye, he wrote, and his script like a microscope: it sees more sharply, and for that very reason is no use for other things ([1879](#frege-1879)). For [Ludwig Wittgenstein](/positioning/persons/w/wittgenstein/) language is like an old city to which new quarters are added; the signs of chemistry and of the calculus are such "suburbs of our language" ([1953](#wittgenstein-1953), §18).

---

## References

- <span id="cajori-1928"></span>**[Cajori, Florian](https://en.wikipedia.org/wiki/Florian_Cajori)** (1928–29). *A History of Mathematical Notations*, [vol. 1](https://archive.org/details/b29980343_0001) and [vol. 2](https://archive.org/details/b29980343_0002). Chicago: Open Court.
- <span id="daylight-smiles"></span>**Daylight Chemical Information Systems** (n.d.). [SMILES: a simplified chemical language](https://www.daylight.com/dayhtml/doc/theory/theory.smiles.html). *Daylight Theory Manual*.
- <span id="dijkstra-1975"></span>**Dijkstra, Edsger W.** (1975). [How do we tell truths that might hurt?](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD498.html) EWD498, 18 June 1975.
- <span id="britannica-1911"></span>**Encyclopædia Britannica** (1911). [Musical notation](https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica/Musical_Notation). 11th edition.
- <span id="fowler-dsl"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2019). [Domain-specific languages guide](https://martinfowler.com/dsl.html).
- <span id="frege-1879"></span>**[Frege, Gottlob](/positioning/persons/f/frege/)** (1879). [*Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens*](https://archive.org/details/11388662). Halle: Louis Nebert.
- <span id="goodman-1968"></span>**[Goodman, Nelson](/positioning/persons/g/goodman/)** (1968). *Languages of Art: An Approach to a Theory of Symbols*. Indianapolis: Bobbs-Merrill.
- <span id="green-1989"></span>**Green, T. R. G.** (1989). Cognitive dimensions of notations. In Alistair Sutcliffe and Linda Macaulay (eds), *People and Computers V*, 443–460. Cambridge: Cambridge University Press.
- <span id="guyton-de-morveau-1787"></span>**[Guyton de Morveau, Louis-Bernard](https://en.wikipedia.org/wiki/Louis-Bernard_Guyton_de_Morveau)**, [Antoine Lavoisier](https://en.wikipedia.org/wiki/Antoine_Lavoisier), [Claude-Louis Berthollet](https://en.wikipedia.org/wiki/Claude_Louis_Berthollet) and [Antoine-François de Fourcroy](https://en.wikipedia.org/wiki/Antoine_Fran%C3%A7ois_de_Fourcroy) (1787). [*Méthode de nomenclature chimique*](https://archive.org/details/b2803806x). Paris: Cuchet.
- <span id="inchi"></span>**InChI Trust** (n.d.). [About the IUPAC InChI Standard](https://www.inchi-trust.org/about-the-inchi-standard/).
- <span id="iverson-1980"></span>**[Iverson, Kenneth E.](https://en.wikipedia.org/wiki/Kenneth_E._Iverson)** (1980). [Notation as a tool of thought](https://doi.org/10.1145/358896.358899). *Communications of the ACM* 23(8): 444–465.
- <span id="lavoisier-1790"></span>**Lavoisier, Antoine** (1790). [*Elements of Chemistry*](https://www.gutenberg.org/ebooks/30775), tr. Robert Kerr. Edinburgh: William Creech.
- <span id="ucmp-linnaeus"></span>**University of California Museum of Paleontology** (n.d.). [Carl Linnaeus](https://ucmp.berkeley.edu/history/linnaeus.html).
- <span id="wittgenstein-1953"></span>**[Wittgenstein, Ludwig](/positioning/persons/w/wittgenstein/)** (1953). [*Philosophical Investigations*](https://archive.org/details/philosophicalinv0000ludw), tr. [G. E. M. Anscombe](https://en.wikipedia.org/wiki/G._E._M._Anscombe). New York: Macmillan.
