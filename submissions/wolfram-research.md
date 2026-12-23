# Wolfram — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/w/wolfram.md`. Living person: sourced statements only, neutrally put. Target: a short life, then ideas explained with his own examples and tied to works, with named critics; body 900–1,400 words.

**Marks:** **[C]** checked in an opened source, named; "via" means as that source gives it, the primary not opened. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **W1** https://www.stephenwolfram.com/about/ (the biography link; written by himself, so used for facts only).
- **W2** *A New Kind of Science* (2002), free online page by page from https://www.wolframscience.com/nks/; page numbers below are the book's.
- **W3** "Universality and complexity in cellular automata" (1984), https://content.wolfram.com/sw-publications/2020/07/universality-complexity-cellular-automata.pdf.
- **W4** "Undecidability and intractability in theoretical physics" (1985), https://content.wolfram.com/sw-publications/2020/07/undecidability-intractability-theoretical-physics.pdf.
- **W5** His essay of 14 April 2020 announcing the Physics Project (link in §6).
- **W6** Cook 2004, abstract, https://www.complex-systems.com/abstracts/v15_i01_a01/. **W7** Gorard 2020, arXiv:2004.14810.
- **W8** Weinberg 2002, *New York Review of Books*. **W9** Israeli and Goldenfeld 2004, arXiv:nlin/0309047. **W10** Aaronson 2002, arXiv:quant-ph/0206089. **W11** Becker, *Scientific American*, 2020.

---

## 1. Findings status

All are open on the page.

| Finding | Resolved here |
|---|---|
| Critics unnamed; Gorard without a work (queue l.268, l.339, l.549) | §4; §3 no. 6 |
| Four classes without an entry; proof of Rule 110 unnamed; no predecessors (N15) | §3 nos. 1–3 |
| "The universe is a hypergraph" in the page's voice (N31) | §3 no. 6: his proposal, and no rule found yet |
| Reception verdicts, such as "ambitious and contested" (N34) | Cut |
| Life in two paragraphs (N42) | §2 |
| See also Turing, by affinity only (N43) | §8 |

**Also wrong or missing.** The **Principle of Computational Equivalence**, the thesis of the 2002 book, is not on the page: §3 no. 5. Rule 30, his own central example, is missing. The page makes "the universe is a computation" his flat claim; in 2002 he asks it as a question and says "if I am correct". Gorard is his collaborator, in 2020 a consultant at Wolfram Research [C, W11]. Irreducibility is stated as fact; for nature it is his conjecture.

## 2. Life

[C, W1] unless marked.

- Born 1959, London. Eton, Oxford, Caltech; first paper at fifteen; PhD in theoretical physics, Caltech, 1979, aged twenty.
- MacArthur Fellowship 1981. Posts at Caltech, the Institute for Advanced Study in Princeton, and from 1986 the University of Illinois (physics, mathematics, computer science).
- Founded the journal *Complex Systems*, and in 1987 the company Wolfram Research: Mathematica (1988), Wolfram|Alpha (2009), the Wolfram Language (2014).
- *A New Kind of Science*, May 2002, after ten years' work. The Physics Project, from April 2020.

## 3. Key ideas

**1. Simple rules, complicated behaviour: rule 30.**
- A cellular automaton: a row of black and white cells. Each new row is worked out from the one above; a cell's colour depends on the cell over it and that cell's two neighbours. There are 256 such rules. [C, W2: 24, and notes p. 876]
- One rule, from a single black cell, gives a plain black triangle; another a chequerboard. **Rule 30** says: if a cell and its right-hand neighbour were both white, take the colour the left-hand neighbour had; otherwise take the opposite of that colour. [C, W2: 24–27] The result has some regular stripes on one side and looks random elsewhere. He followed the centre column for a million steps and "it never repeats". [C, W2: 28]
- "… even though the underlying rules for a system are simple, and even though the system is started from simple initial conditions, the behavior that the system shows can nevertheless be highly complex." [C, W2: 28]
- He holds that this is where most of the complexity in nature comes from. Examples: pigment patterns on mollusc shells look like the output of such automata (p. 423). **Snowflakes** (pp. 370–71): a new piece of ice gives off heat that hinders freezing next to it, so let a cell freeze only if exactly one neighbour is frozen. The shapes come out much like real ones, and the model predicts that branching and faceted stages alternate. "But inevitably there are many details that it does not capture." [C, W2]
- Before him: von Neumann, on a suggestion of Ulam's, and Conway's Game of Life (1970), both in his own historical notes. [C, W2: 876]

**2. Four classes (1984).** Started from random rows, automata fall into four kinds. [C, W2: 231–35; W3]
1. Everything settles to one uniform state.
2. Simple structures remain, fixed or repeating.
3. It goes on looking random.
4. "A mixture of order and randomness": small structures that move about and collide in complicated ways.

In 1984 he compared the first three to limit points, limit cycles and chaotic attractors, and guessed the fourth "is probably capable of universal computation". [C, W3] The sorting was first by eye, on "general visual appearance". [C, W2: 231]

**3. Rule 110 (conjectured 1985; proof published 2004).** An equally small rule of class 4. Matthew Cook proved, while Wolfram's assistant, that it can carry out any computation, given the right starting row; a sketch is in the 2002 book. [C, W6; W2: 675] Full computing power needs no elaborate machine.

**4. Computational irreducibility (1985; 2002, ch. 12).**
- A planet's place in a million years comes from a formula; nobody has to follow every orbit. That is a reducible process. [C, W2: 737]
- For others, "there can be no way to predict how the system will behave except by going through almost as many steps of computation as the evolution of the system itself". [C, W2: 739]
- The argument: a system able to do any computation cannot be outrun in general, since a predictor that could would "also have to be able to outrun itself". [C, W2: 742] So it is proved only for such systems; that it is common in nature is his conjecture: "Computational reducibility may well be the exception rather than the rule". [C, W4]
- It differs from chaos. There prediction fails because the starting state is not known exactly; here everything is known and there is still no short cut. [C, W2: ch. 12]
- Free will: he takes this to be "the ultimate origin of the apparent freedom of human will": the rules are fixed, but nobody can work out ahead what follows. [C, W2: 750]
- *Later use, optional.* On ChatGPT (2023): learning compresses regularities, so a network cannot learn what is irreducible; "the more it's fundamentally trainable, the less it's going to be able to do sophisticated computation". [C, essay of February 2023, link in §6]

**5. The Principle of Computational Equivalence (2002).** He calls it "a bold hypothesis". Every process can be seen as a computation, and there is "essentially just one highest level of computational sophistication, and this is achieved by almost all processes that do not seem obviously simple". [C, W2: 715–17] So weather, a brain and rule 110 would be equals as computers. It explains irreducibility: we cannot outrun nature because we are no more powerful than what we watch. [C, W2: 737]

**6. The universe from a rule.**
- 2002, as a question: "could it even be that underneath all the complex phenomena we see in physics there lies some simple program which, if run for long enough, would reproduce our universe in every detail?" [C, W2: 465]
- 2020, the Physics Project. Start with bare relations between points, {x,y}, {x,z}: a network. One rule replaces a small piece by another, again and again. Space is the network seen from far off, as water seems smooth though made of molecules; "time is just the progressive application of rules". [C, W5]
- *His example of order not mattering:* take BBBAAA and keep swapping BA to AB. Whichever pair is swapped first, all routes end at AAABBB. He calls the general property causal invariance, and rests relativity on it. All possible orders together form a branching graph, from which he wants to get quantum mechanics. [C, W5]
- Jonathan Gorard (2020) derives discrete forms of special and general relativity, *assuming* causal invariance and that the network keeps a fixed dimension. [C, W7]
- "We don't (yet) know an actual rule that represents our universe." [C, W5]

## 4. Critics and replies

- **Steven Weinberg, "Is the Universe a Computer?" (2002): what does it explain?** The principle "has not even been stated in a form that could be proved. What does Wolfram mean by complex?" As far as he can tell, "there is not one real-world complex phenomenon that has been convincingly explained by Wolfram's computer experiments". On the snowflake: the automaton adds a few hundred molecules, a real one has "more than a thousand billion billion". He grants that a precise, proven version "would be of real interest". [C, W8] Wolfram claims the main features, not the details (§3 no. 1). [S]
- **Navot Israeli and Nigel Goldenfeld (2004): a short cut for those who ask less.** Irreducible systems "can be predictable and even computationally reducible at a coarse-grained level of description". Group the cells into blocks and many complicated rules turn into simple ones; it works even for rule 110, "however trivial" the result. Physics mostly wants only the coarse picture, so irreducibility "is not a good measure of physical complexity". [C, W9] It limits the idea without denying it. [S]
- **The physics (2020).** Daniel Harlow: "The successes he claims are, at best, qualitative." Scott Aaronson: an "infinitely flexible philosophy" that can be fitted to whatever is found. Gorard's answer: they are fitting for now, "so we can actually go and do a systematized search". [C, W11] Aaronson's 2002 proof that a deterministic network cannot meet both relativity and Bell's theorem concerns the 2002 model, not the branching one of 2020. [C, W10; the scope is S]

## 5. What other pages attribute to him

- `persons/l/langton.md` l.24, l.30, l.44: the four classes, 1984. Backed.
- `subjects/c/complex-adaptive-systems/adjacent-traditions.md` l.36; `subjects/e/emergence/the-paradigm-cases.md` l.40; `subjects/e/emergence/the-overviews.md` l.20: backed as far as they go.
- `persons/index.md` l.512: fits.

## 6. References, ready to paste

Keep from the page: `wolfram-1994`, `wolfram-2002`, `wolfram-2020`. Copy `wolfram-1984` from `langton.md` l.44, with his name bold and unlinked. New (DOIs confirmed at Crossref):

- <span id="becker-2020"></span>**[Becker, Adam](https://en.wikipedia.org/wiki/Adam_Becker)** (2020). [Physicists criticize Stephen Wolfram's "theory of everything"](https://www.scientificamerican.com/article/physicists-criticize-stephen-wolframs-theory-of-everything/). *Scientific American*.
- <span id="cook-2004"></span>**[Cook, Matthew](https://en.wikipedia.org/wiki/Matthew_Cook)** (2004). [Universality in elementary cellular automata](https://doi.org/10.25088/ComplexSystems.15.1.1). *Complex Systems* 15(1): 1–40.
- <span id="gorard-2020"></span>**Gorard, Jonathan** (2020). [Some relativistic and gravitational properties of the Wolfram model](https://doi.org/10.25088/ComplexSystems.29.2.599). *Complex Systems* 29(2): 599–654.
- <span id="israeli-2004"></span>**Israeli, Navot** and [Nigel Goldenfeld](https://en.wikipedia.org/wiki/Nigel_Goldenfeld) (2004). [Computational irreducibility and the predictability of complex physical systems](https://doi.org/10.1103/PhysRevLett.92.074105). *Physical Review Letters* 92(7): 074105.
- <span id="weinberg-2002"></span>**[Weinberg, Steven](https://en.wikipedia.org/wiki/Steven_Weinberg)** (2002). [Is the universe a computer?](https://www.nybooks.com/articles/2002/10/24/is-the-universe-a-computer/) *The New York Review of Books*, 24 October.
- <span id="wolfram-1985"></span>**Wolfram, Stephen** (1985). [Undecidability and intractability in theoretical physics](https://doi.org/10.1103/PhysRevLett.54.735). *Physical Review Letters* 54(8): 735–738.
- <span id="wolfram-2020b"></span>**Wolfram, Stephen** (2020). [Finally we may have a path to the fundamental theory of physics… and it's beautiful](https://writings.stephenwolfram.com/2020/04/finally-we-may-have-a-path-to-the-fundamental-theory-of-physics-and-its-beautiful/). *Stephen Wolfram Writings*, 14 April.
- <span id="wolfram-2023"></span>**Wolfram, Stephen** (2023). [What is ChatGPT doing … and why does it work?](https://writings.stephenwolfram.com/2023/02/what-is-chatgpt-doing-and-why-does-it-work/) *Stephen Wolfram Writings*, February.

If Aaronson's 2002 review is cited on its own: *Quantum Information and Computation* 2(5): 410–423, https://doi.org/10.26421/QIC2.5-7.

## 7. Open checks and blocked sources

- Cook's paper read in abstract only; Gorard's in abstract and introduction. Whether the 2020 derivations are rigorous is not judged here.
- **Blocked:** *Notices of the AMS*, 403.

## 8. Placement and discard

**Options [S].** (a) Rule 30, snowflake, four classes, rule 110, irreducibility, equivalence, the universe; critics: Weinberg, then Israeli and Goldenfeld, then one sentence on 2020. (b) The same, the Physics Project in one paragraph. Link von Neumann and Langton in the text. See also: Langton, not Turing.

**Discard:** the lawsuit over Cook's proof, quarrels over credit and peer review, sales and self-publishing, "solitary work", Shalizi's review, the ruliad, company products beyond one line.
