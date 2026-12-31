---
layout: default
lastmod: 2026-12-31
title: "Domain-Specific Notation Beyond Software"
description: "Notations made for one field before computers: names and formulas in chemistry, names of plants, mathematics, music, and notation as a tool of thought."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [DSL](/positioning/subjects/d/domain-specific-languages/) > Notation beyond software

# Domain-Specific Notation Beyond Software

Long before there were computers, chemists, botanists, mathematicians and musicians made notations for their own fields. Are these [domain-specific languages](/positioning/subjects/d/domain-specific-languages/) too? "Music notation constitutes a DSL for music", writes the computer scientist [David Wile](#wile-2001) (2001), for whom it hardly matters that a machine can now play it. Arie van Deursen and his colleagues keep the name for languages in which one can write programs that are carried out ([2000](#van-deursen-2000)). What such notations share with the languages of software is that they are restricted to one field, and say one kind of thing briefly. What are they like, and what do they do for those who use them?

---

## Chemistry

**Systematic names.** In the eighteenth century there were substances called *butter of antimony*, *oil of vitriol* and *flowers of zinc*, none of them butter, oil or flowers. Four French chemists proposed in [1787](#guyton-de-morveau-1787) that a name should say what a substance is made of. *Sulphuric* and *sulphurous* acid both have their name from sulphur, and the endings show that they contain different amounts of oxygen. Whoever knows the rules can then read a name never seen before. One cannot improve a science without improving its language, nor the language without the science, wrote [Antoine Lavoisier](#lavoisier-1790), one of the four.

**Formulas.** A sign can do more than name. [Jöns Jacob Berzelius](#berzelius-1814) (1814) proposed to write each element with the first letters of its Latin name, and to let the letter stand for a fixed amount of it. With numbers added, a formula such as today's H₂O shows in which proportions a substance is composed, and one can calculate with it.

**Line notation.** Such formulas can also be written in a single row of characters that a computer can read. In [SMILES](#daylight-smiles) `CCO` is ethanol, and `c1ccccc1` is benzene, a ring of six carbon atoms. A program can read such a row, check it and draw the molecule.

---

## Botany

**Binomial nomenclature.** A systematic name describes. A name can also merely label. The wild rose was once called *Rosa sylvestris inodora seu canina* by some and *Rosa sylvestris alba cum rubore, folio glabro* by others. These were descriptions, and each author could change them. [Carl Linnaeus](https://en.wikipedia.org/wiki/Carl_Linnaeus) used throughout a name of two words for each plant, here *Rosa canina*: one for the genus and one for the species. There had been such names before him, but he was the first to use them consistently ([University of California Museum of Paleontology](#ucmp-linnaeus)). The description of the plant is kept apart from its name, and so the name can stay when more becomes known.

---

## Mathematics

**Symbolic algebra.** Algebra was long written in words. The book by [al-Khwārizmī](https://en.wikipedia.org/wiki/Al-Khwarizmi) from which it has its name, of the ninth century, uses no symbols. From the 1590s François Viète, and after him [René Descartes](/positioning/persons/d/descartes/), wrote letters for numbers, known and unknown ([Cajori](#cajori-1928), 1928–29). A calculation can then be done by moving signs according to rules.

**Two notations for the calculus.** Newton and Leibniz wrote the same mathematics in different signs. [Newton](/positioning/persons/n/newton/) wrote the rate at which a quantity changes with a dot over the letter, and took little interest in signs. [Leibniz](/positioning/persons/l/leibniz/) tried out signs for some thirty years, and wrote to other mathematicians to hear which they preferred ([Cajori](#cajori-1928), 1928–29). In his *dy/dx* one sees which quantity changes with which, and one can often handle it like a fraction. His signs, with the long ∫ for the sum of infinitely many small parts, are the ones most used today.

---

## Music

**The staff.** The first signs over the words of a chant, *neumes*, showed that the voice goes up or down but not how far. They helped those who knew the tune already. Then lines were drawn, a red one for the note F and a yellow one for C, and later more. Towards the end of the tenth century this was under way, and [Guido of Arezzo](https://en.wikipedia.org/wiki/Guido_of_Arezzo) made a system of it in the eleventh ([Cesarino Ruini](#ruini-2016), 2016). Now singers could sing from the page what they had never heard.

**What a score fixes.** For [Nelson Goodman](/positioning/persons/g/goodman/) music has a *notational system* in a strict sense. Each sign stands for one kind of thing only, and by the score one can tell which performances are of the work and which are not. A performance with a single wrong note is then, strictly, not of the work. A word such as *allegro* says no exact speed, and so it does not belong to the notation in this sense ([1968](#goodman-1968)). This has met with much objection, as is told on Goodman's page.

---

## Notation as a tool of thought

**What a good notation does.** Can one think better in a better notation? [Kenneth Iverson](#iverson-1980) argued so in a lecture of 1979. A good notation lets one see connections, leave out details that do not matter at the moment, and prove things. He quotes [Alfred North Whitehead](/positioning/persons/w/whitehead/): by "relieving the brain of all unnecessary work", a good notation sets it free for harder problems. In Iverson's own language, APL, `+/⍳5` adds the numbers from one to five. He wanted it to have what mathematical notation has, and to run on a machine besides.

**Dijkstra on APL.** The tools we use shape how we think, held the computer scientist [Edsger Dijkstra](#dijkstra-1975) too, in a note of 1975, and so he feared bad ones. APL was for him a mistake, "carried through to perfection", and "it creates a new generation of coding bums".

**Cognitive dimensions.** A notation is not simply good or bad, but good for some things, and it depends on the tools around it. [Thomas Green](#green-1989) (1989) proposed a list of *cognitive dimensions* by which notations can be compared. One is *viscosity*, how much work a single change makes. If the sections of a book are numbered by hand and a new one is put in, all later numbers must be changed. With a program that does the numbering this is no trouble.

---

## Special and everyday language

**A script for one purpose.** [Gottlob Frege](/positioning/persons/f/frege/), who made a script for logic, compared everyday language with the eye and his script with a microscope. The microscope sees more sharply, and for that very reason is of no use for other things ([1879](#frege-1879)). More is told under [natural and formal languages](/positioning/subjects/l/language/formal-languages/natural-and-formal-languages/).

**Is language ever complete?** For [Ludwig Wittgenstein](/positioning/persons/w/wittgenstein/) it is like an old city to which new quarters are added. The signs of chemistry and of the calculus are such "suburbs of our language" ([1953](#wittgenstein-1953), §18). Was language incomplete before they were added? One might as well ask, he says, how many houses it takes before a town is a town.

---

## References

- <span id="berzelius-1814"></span>**[Berzelius, Jöns Jacob](https://en.wikipedia.org/wiki/J%C3%B6ns_Jacob_Berzelius)** (1814). [Essay on the cause of chemical proportions, and on some circumstances relating to them: together with a short and easy method of expressing them](https://web.lemoyne.edu/GIUNTA/berzelius.html). *Annals of Philosophy* 3 (excerpts).
- <span id="cajori-1928"></span>**[Cajori, Florian](https://en.wikipedia.org/wiki/Florian_Cajori)** (1928–29). *A History of Mathematical Notations*, [vol. 1](https://archive.org/details/b29980343_0001) and [vol. 2](https://archive.org/details/b29980343_0002). Chicago: Open Court.
- <span id="daylight-smiles"></span>**Daylight Chemical Information Systems** (n.d.). [SMILES: a simplified chemical language](https://www.daylight.com/dayhtml/doc/theory/theory.smiles.html). *Daylight Theory Manual*.
- <span id="dijkstra-1975"></span>**Dijkstra, Edsger W.** (1975). [How do we tell truths that might hurt?](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD498.html) EWD498, 18 June 1975.
- <span id="frege-1879"></span>**[Frege, Gottlob](/positioning/persons/f/frege/)** (1879). [*Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens*](https://archive.org/details/11388662). Halle: Louis Nebert.
- <span id="goodman-1968"></span>**[Goodman, Nelson](/positioning/persons/g/goodman/)** (1968). *Languages of Art: An Approach to a Theory of Symbols*. Indianapolis: Bobbs-Merrill.
- <span id="green-1989"></span>**Green, T. R. G.** (1989). Cognitive dimensions of notations. In Alistair Sutcliffe and Linda Macaulay (eds), *People and Computers V*, 443–460. Cambridge: Cambridge University Press.
- <span id="guyton-de-morveau-1787"></span>**[Guyton de Morveau, Louis-Bernard](https://en.wikipedia.org/wiki/Louis-Bernard_Guyton_de_Morveau)**, [Antoine Lavoisier](https://en.wikipedia.org/wiki/Antoine_Lavoisier), [Claude-Louis Berthollet](https://en.wikipedia.org/wiki/Claude_Louis_Berthollet) and [Antoine-François de Fourcroy](https://en.wikipedia.org/wiki/Antoine_Fran%C3%A7ois_de_Fourcroy) (1787). [*Méthode de nomenclature chimique*](https://archive.org/details/b2803806x). Paris: Cuchet.
- <span id="iverson-1980"></span>**[Iverson, Kenneth E.](https://en.wikipedia.org/wiki/Kenneth_E._Iverson)** (1980). [Notation as a tool of thought](https://doi.org/10.1145/358896.358899). *Communications of the ACM* 23(8): 444–465.
- <span id="lavoisier-1790"></span>**Lavoisier, Antoine** (1790). [*Elements of Chemistry*](https://www.gutenberg.org/ebooks/30775), tr. Robert Kerr. Edinburgh: William Creech.
- <span id="ruini-2016"></span>**Ruini, Cesarino** (2016). [Teaching medieval music today: new approaches to paleography and music history](https://musicadocta.unibo.it/article/download/6569/6366). *Musica Docta* 6: 69–76.
- <span id="ucmp-linnaeus"></span>**University of California Museum of Paleontology** (n.d.). [Carl Linnaeus](https://ucmp.berkeley.edu/history/linnaeus.html).
- <span id="van-deursen-2000"></span>**van Deursen, Arie**, Paul Klint and Joost Visser (2000). [Domain-specific languages: an annotated bibliography](https://doi.org/10.1145/352029.352035). *ACM SIGPLAN Notices* 35(6): 26–36.
- <span id="wile-2001"></span>**Wile, David S.** (2001). [Supporting the DSL spectrum](https://hrcak.srce.hr/file/69424). *Journal of Computing and Information Technology* 9(4): 263–287.
- <span id="wittgenstein-1953"></span>**[Wittgenstein, Ludwig](/positioning/persons/w/wittgenstein/)** (1953). [*Philosophical Investigations*](https://archive.org/details/philosophicalinv0000ludw), tr. [G. E. M. Anscombe](https://en.wikipedia.org/wiki/G._E._M._Anscombe). New York: Macmillan.
