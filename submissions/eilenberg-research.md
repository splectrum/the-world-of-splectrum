# Eilenberg — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/e/eilenberg.md`. Target: a short life, then ideas reported and tied to works, with named critics; body 900–1,400 words.

**Marks:** **[C]** checked against a source that was opened, named with the claim; "via" means the words are quoted as that source gives them, the primary not opened. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **E1** Jean-Pierre Marquis, "Category Theory", SEP, https://plato.stanford.edu/entries/category-theory/.
- **E2** MacTutor, "Samuel Eilenberg", https://mathshistory.st-andrews.ac.uk/Biographies/Eilenberg/. It quotes Mac Lane, Bass and Hochschild.
- **E3** Lawvere and Schanuel, *Conceptual Mathematics*, 2nd ed., publisher's excerpt, https://assets.cambridge.org/97805217/19162/excerpt/9780521719162_excerpt.pdf.
- **E4** Allen Hatcher, *Algebraic Topology*, author's copy, https://pi.math.cornell.edu/~hatcher/AT/AT.pdf.
- **E5** John Baez and Aaron Lauda, "A Prehistory of n-Categorical Physics", https://arxiv.org/abs/0908.2469.
- **E6** Tom Leinster, *Basic Category Theory*, https://arxiv.org/abs/1612.09375.
- **E7** Jean-Éric Pin, *Mathematical Foundations of Automata Theory*, author's copy, https://www.irif.fr/~jep/PDF/MPRI/MPRI.pdf.
- **E8** Interview with Lawvere (2007), http://www.mat.uc.pt/~picado/lawvere/interview.pdf.
- **E9** Feferman (1977), author's copy, https://math.stanford.edu/~feferman/papers/Cat_founds.pdf.
- **E10** Wikipedia, "Abstract nonsense", https://en.wikipedia.org/wiki/Abstract_nonsense.

**Access.** Neither founding paper, nor any of Eilenberg's books, could be opened. His own words come through E1 only.

---

## 1. Findings status

| Finding | State |
|---|---|
| N24 founding papers dated to Columbia | Fixed: the page dates each collaboration by work |
| N101 the page's own praise ("far more general", "power is its generality", "indispensable", "categorical instinct", "connoisseur's eye") | Open. Cut; §3 gives reports instead |
| N122 the page tells the subject's apparatus and afterlife | Open. Keep the origin and what is his; point to `/positioning/subjects/c/ct/what-is-category-theory/` for the rest |
| N160 "three axioms", two named; art "primarily from India" | Open. Say: arrows compose, grouping makes no difference, each object has an identity arrow. Art line: §2 |
| P34, queue l.165: "abstract nonsense" and "standard criticism" have no name | Open. Resolved: §4 |
| "known among mathematicians as 'Professor'" | **Wrong.** He was "Sammy … as Eilenberg was always called"; it was the art world that knew him as "Professor" [C, E2] |

## 2. Life

- Born 30 September 1913, Warsaw. Doctorate at Warsaw, 1936, in topology; Borsuk was among his teachers. To the United States in 1939. [C, E2]
- University of Michigan from 1940, where he met Mac Lane that year; Indiana 1946; Columbia from 1947 for the rest of his career. [C, E2] The end dates on the page (1945, 1982) are [U].
- About fifteen papers with Mac Lane up to about 1954; in the Bourbaki group until 1966. Much of his work was done with others. [C, E2]
- Wolf Prize 1986. Died 30 January 1998, New York. [C, E2]
- Collected Southeast Asian art; gave much of it to the Metropolitan Museum in 1987. [C, E2] One clause at most.

The emigration "cohort" and killed colleagues: not in the sources opened; cut.

## 3. Key ideas

**1. Arrows and composition: what a category is.** With Mac Lane, "General theory of natural equivalences" (1945).
- Plain statement: whenever we study mathematical things of some sort, "we should also study the structure-preserving maps between these gadgets" [C, E5]. The things are objects, the maps arrows (morphisms). Arrows that meet end to end can be composed.
- **Best example, a bird in flight** (Lawvere and Schanuel, Session 1). A flight is a map from time to space. The bird's shadow gives a map from space to the ground; its height gives a map from space to a line. "We get two simpler motions by 'composing' the flight map with the shadow and level maps", and from the two "you can reconstruct the entire flight of the bird!" [C, E3]
- **Arrows need not be functions.** Take numbers, with an arrow from p to q whenever p ≤ q: there is then at most one arrow between any two. [C, E1] [S] Composition is then just: if p ≤ q and q ≤ r, then p ≤ r.
- The objects can be dropped: the authors remark that they "play a secondary role and could be entirely omitted from the definition" (E1's paraphrase), though less conveniently. [C, E1]

**2. Functor: a translation that keeps the connections.** Named in "Natural isomorphisms in group theory" (1942) [C, E2]; the word was taken from Carnap, "category" from Aristotle, Kant and Peirce [C, E1].
- A functor sends objects to objects and arrows to arrows, and respects composition. [C, E5]
- **Example from their own field.** Topology studies shapes by attaching algebra to them. Hatcher calls functors the "'lanterns' of algebraic topology": they "form images not only of spaces but also of maps", so that "topologically related spaces have algebraically related images". [C, E4, ch. 1, opening]
- **What that buys** (E5's example). Can a disc be pulled back onto its rim, leaving the rim fixed? Translate into groups: the rim gives the whole numbers, the disc gives only zero. Passing through zero, the whole numbers cannot come back; so the pull-back is impossible. [C, E5]
- **Everyday-sized example.** Send each set to the set of all its subsets; a function between two sets then carries subsets to subsets. [C, E1]

**3. Natural transformation: the notion the rest was made for.** Named 1945 (*natural isomorphism* already in 1942). [C, E2]
- Their own ranking (1945): "the whole concept of a category is essentially an auxiliary one; our basic concepts are essentially those of a functor and of natural transformation". [C, via E1, citing p. 247]
- The need: there were many recipes for the homology groups of a space, and they wanted to say that these agree not only in result but "naturally", in step with every map. [C, E5]
- **Simplest example.** Send each element x to the set {x} that has x as its only member. It is done the same way in every set, with no choice made. And order does not matter: first wrap, then apply a function, or first apply the function, then wrap; the result is the same. [C, E1] That agreement is what "natural" means.
- **The classic contrast**, vector spaces: a space matches its double dual without any choice, but its single dual only after a choice of coordinates. In Leinster's textbook [C, E6]. That the 1945 paper itself opens with it is [U].

**4. The Eilenberg–Steenrod axioms.** Announced 1945, book 1952.
- Mac Lane: "At that time there were many different and confusing versions of homology theory, some singular some cellular. The book used categories to show that they all could be described conceptually as presenting homology functors". [C, via E2]
- Plainly: say what a homology theory must *do*, not how it is built. One axiom, homotopy: maps that can be deformed into each other give the same algebra. [C, E4, §2.3]
- **The fruit of one axiom dropped.** The "dimension axiom" says that a single point has homology only in dimension zero. "At the time there were no interesting homology theories known for which the dimension axiom did not hold, but soon thereafter topologists began studying" one, bordism. [C, E4, §2.3] The list thus showed where to look for others. [S]
- "Seven axioms": number [U]. "Essentially unique" needs its limits: for spaces built from cells, a theory that satisfies the dimension axiom is fixed by its value at a point; in general, theories are not so fixed. [C, E4, p. 161]

**5. Homological algebra.** With Cartan, *Homological Algebra* (1956; manuscript ready by 1953). They coined the title. Hochschild's review: it makes the algebra "independent of its original habitat in topology", part of a trend "to supplement the study of the anatomy of any mathematical entity with an analysis of its behaviour under the maps belonging to the larger mathematical system". [C, via E2]

**6. Closed categories.** With Kelly (1966): the arrows between two objects may themselves form an object of the category, rather than a bare set. One sentence, with a pointer to `/positioning/subjects/c/ct/enriched-category-theory/`. [C, Lawvere 1969b reprint, p. 2]

**7. Automata.** *Automata, Languages, and Machines* (1974, 1976), written alone; an interest from 1966. [C, E2] A finite automaton reads a word letter by letter with a fixed, finite number of states and accepts or rejects it. Example: words with an even number of b's; two states suffice [S; the set is in an exercise in E7]. Volume B (1976) gives his variety theorem: families of such languages correspond one to one with families of finite algebraic structures. [C, E7, introduction]

## 4. Critics and replies

- **"General abstract nonsense."** Joseph Rotman (1996): "The self-deprecating phrase general abstract nonsense (due to Steenrod) was promulgated by Eilenberg and Mac Lane". [C, via E10] So the label is the founders' own, not a hostile critic's: correct the page. Grothendieck on the complaint: "The introduction of the cipher 0 or the group concept was general nonsense too". [C, via E10; date U]
- **Is there content in it?** The referee of the 1945 paper, George Mackey, let it through "despite initial skepticism", by Lawvere's account. [C, via E8] The authors themselves saw a convenient language; SEP says that remained the status of the theory for about fifteen years. [C, E1]
- **Solomon Feferman** (1977), the serious objection: arrows and composition already presuppose something. "When explaining the general notion of structure and of particular kinds of structures such as groups, rings, categories, etc. we implicitly presume as understood the ideas of operation and collection" (p. 150). [C, E9] His target is category theory as a foundation, which Eilenberg and Mac Lane did not claim in 1945; keep it short here and tell it on the Lawvere page.

## 5. What other pages attribute to him

| Place | Wording | Backed? |
|---|---|---|
| ct/what-is-category-theory.md:16–18; ct/index.md:21, 57 | Origin in naturality; 1945 | Yes |
| ct/enriched-category-theory.md:16 | "Closed Categories", 1965/66 | Yes |
| mac-lane.md:22 | "Eilenberg moved on to other projects" after the founding papers | Thin: joint papers until about 1954 |
| rosen-r.md:12 | His algebra course "was really a course in Category Theory" | Rosen's report; not checked |
| persons/index.md:136 | Created category theory with Mac Lane | Yes |

**Own page:** "1942–45 papers introduced categories, functors, and natural transformations" needs splitting: functor 1942, category and natural transformation 1945.

## 6. References, ready to paste

Existing entries stay as they are: cartan-1956, eilenberg-1942, -1945, -1952, -1966, -1974. New:

- <span id="eilenberg-1945b"></span>**Eilenberg, Samuel** and [Norman Steenrod](https://en.wikipedia.org/wiki/Norman_Steenrod) (1945). [Axiomatic approach to homology theory](https://doi.org/10.1073/pnas.31.4.117). *Proceedings of the National Academy of Sciences* 31(4): 117–120.
- <span id="feferman-1977"></span>**[Feferman, Solomon](https://en.wikipedia.org/wiki/Solomon_Feferman)** (1977). [Categorical foundations and foundations of category theory](https://math.stanford.edu/~feferman/papers/Cat_founds.pdf). In R. E. Butts and J. Hintikka (eds), *Logic, Foundations of Mathematics, and Computability Theory*, 149–169. Dordrecht: Reidel.
- <span id="hatcher-2002"></span>**[Hatcher, Allen](https://en.wikipedia.org/wiki/Allen_Hatcher)** (2002). [*Algebraic Topology*](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf). Cambridge: Cambridge University Press.
- <span id="lawvere-1997"></span>**[Lawvere, F. William](/positioning/persons/l/lawvere/)** and [Stephen H. Schanuel](https://en.wikipedia.org/wiki/Stephen_Schanuel) (1997). *Conceptual Mathematics: A First Introduction to Categories*. Cambridge: Cambridge University Press. Second edition, [2009](https://doi.org/10.1017/CBO9780511804199).
- <span id="marquis-2019"></span>**Marquis, Jean-Pierre** (2019). [Category theory](https://plato.stanford.edu/entries/category-theory/). *Stanford Encyclopedia of Philosophy* (first published 6 December 1996; substantive revision 29 August 2019).

External link for the life: E2.

## 7. Open checks and blocked sources

- Blocked: the 1942 paper (PNAS) and the 1945 paper (AMS); the *Notices* memorial of 1998 (https://www.ams.org/notices/199810/mem-eilenberg.pdf); both National Academy memoirs; Columbia's notice; Weibel's history of homological algebra.
- A search result says the 1945 text is at https://people.math.osu.edu/cogdell.1/6112-Eilenberg&MacLane-www.pdf; not opened, since the publisher's copy was refused.
- [U]: number of axioms in 1952; Columbia end date; Hatcher's print details.

## 8. Placement and discard

**Options.** (a) One rebuilt page in the order: arrows, functor, natural transformation, axioms, then homological algebra and automata in a paragraph; critics last. (b) The same, with closed categories left to the subject page. (c) The bird example here or on the Lawvere page, not both; it is Lawvere and Schanuel's.

**Discard:** Grothendieck's algebraic geometry, computer science and physics as afterlife (subject page); Eilenberg–Mac Lane spaces; the art collection beyond a clause.
