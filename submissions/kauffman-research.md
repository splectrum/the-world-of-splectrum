# Kauffman — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/k/kauffman.md`. Body of the page: 900–1,400 words.

**Marks:** **[C]** checked against an opened source, named by key; "via" means quoted as that source gives it. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **S1** MacArthur Foundation, https://www.macfound.org/fellows/class-of-1987/stuart-alan-kauffman. The biography link. **S2** Dartmouth, https://montgomery.dartmouth.edu/people/stuart-kauffman-61.
- **S3** Kauffman, "Order for free", in Brockman, *The Third Culture* (1995), with comments by others, https://www.edge.org/conversation/stuart_a_kauffman-chapter-20-order-for-free.
- **S4** Kauffman, "The adjacent possible" (2003), https://www.edge.org/conversation/stuart_a_kauffman-the-adjacent-possible.
- **S5** Kauffman, "Beyond reductionism: reinventing the sacred" (2006), https://www.edge.org/conversation/stuart_a_kauffman-beyond-reductionism-reinventing-the-sacred.
- **S6** Longo, Montévil and Kauffman (2012), https://arxiv.org/abs/1201.2069.
- **S7** Aldana, Coppersmith and Kadanoff, review of Boolean networks (2002), https://arxiv.org/abs/nlin/0204062. **S8** Samuelsson and Troein (2003), https://arxiv.org/abs/cond-mat/0211020. **S9** Balleza and others (2008), https://doi.org/10.1371/journal.pone.0002456. **S10** Daniels and others (2018), abstract.
- **S11** Hordijk, Steel and Kauffman (2012), https://arxiv.org/abs/1205.0584. **S12** Vasas, Szathmáry and Santos (2010), https://pmc.ncbi.nlm.nih.gov/articles/PMC2824406/. **S13** Vasas and others, Kauffman among them (2012), abstract. **S14** Vaidya and others (2012), abstract.
- **S15** Maynard Smith, "Life at the edge of chaos?" (1995), https://www.nybooks.com/articles/1995/03/02/life-at-the-edge-of-chaos/.
- **S16** Newman and Palmer, "Models of extinction: a review", §4 (NK model), https://arxiv.org/abs/adap-org/9908002.
- **S17** Gershenson, https://tendrel.binghamton.edu/unam/doc/Investigations.pdf. **S18** Cortês and others, https://arxiv.org/abs/2204.14115.
- **S19** Kauffman, PBS interview, https://www.pbs.org/lifebeyondearth/resources/intkauffmanpop.html. **S20** Wikipedia, for dates.

---

## 1. Findings status

From the site review of 2026-12-24 and the queue (l.67, 534); nothing in `scheduled-tasks.md`.

| Finding | State |
|---|---|
| Quotation "There is 'order for free' out there … with no need for natural selection" (P1, queue) | **No source found, and it contradicts his own words.** Cut. §3 no. 2 |
| "Both hypotheses have accumulated experimental support" (N21) | **Wrong for the first.** The square-root result failed in the model; criticality has named studies. §3 nos. 1, 3 |
| Autocatalytic sets "realised experimentally" (N21) | True with named studies. §3 no. 4 |
| "Edge of chaos" phrase (N7) | He credits Langton |
| TAP work missing; "Recent work" with Patra (N8, N17) | One sentence on TAP; Patra not checked, cut |
| House words (N27, N28) | Cut |
| Gershenson called "reviewer" (queue) | His text opens "This is not a review". Say "comments" |
| Residency in emergency medicine | No source found. Cut |
| No critic, See also, fragments, biography link (N30, N39–N41) | Open. §4; §8; S1 |

## 2. Life

- Born 28 September 1939. [C, S20 only] BA at Dartmouth, Marshall Scholar at Oxford, medical degree at the University of California, San Francisco, 1968. [C, S20]
- Taught at the University of Chicago from 1969, then at the University of Pennsylvania, 1975–95, as professor of biochemistry and biophysics. [C, S2, S20]
- At the Santa Fe Institute from 1986 to 1997. MacArthur Fellow 1987. [C, S1, S20]
- Later at Calgary and Seattle. [C, S20]

## 3. Key ideas

**1. Order for free: networks of switches (from 1969).** Genes switch one another on and off.
- **His example:** ten thousand light bulbs, each with inputs from two others. "You pick the inputs to each bulb at random … and then assign one of the possible switching rules to each of the light bulbs at random". "That intuition is fundamentally wrong. The fact that it's wrong is what I call 'order for free.'" The network settles into a small, repeating set of patterns. [C, S3, S7]
- **Cell types:** he read each settled pattern ("attractor") as a type of cell. [C, S7]
- **The square root:** in his simulations the number of patterns grew as the square root of the number of genes, and so, roughly, did the number of cell types in organisms. [C, S7] **In 2003 Björn Samuelsson and Carl Troein proved that in his model the number grows faster than any power of the size.** The earlier figure came from too small a sample. [C, S8]

**2. Self-organisation together with selection (*The Origins of Order*, 1993).**
- Of Darwin: "I have no doubt that natural selection is an overriding, brilliant idea and a major force in evolution". [C, S3]
- "[I]f there's order for free, then some of the order you see in organisms is not due to selection. It's due to something somehow inherent in the building blocks". [C, S3]
- **Example:** a snow crystal has six-sided order, and it "didn't require natural selection". Evolution "is a marriage of natural selection and self-organization". [C, S19]

**3. The edge of chaos.** Networks with few connections freeze; with many, one small change spreads everywhere. He proposed that systems "on the boundary between order and chaos are those best able to adapt by mutation and selection". He adds: "It's a very pretty idea. It may be right, too." and credits Chris Langton with the same point. [C, S3; S7]
- **Evidence:** in 2008 he and colleagues found networks of five organisms "close to criticality". [C, S9] A survey of 67 network models in 2018, he a co-author, found all of them near critical. [C, S10]

**4. Autocatalytic sets: life without a first self-copier (from 1971).** One molecule helps to make another; that one helps to make the first. Neither copies itself; the pair does. So life need not have begun with a template such as RNA. [C, S19]
- **Why expect it? His example:** scatter ten thousand buttons and tie random pairs with thread. At first one lifts a button and gets it alone, then three or four. With a few more threads nearly all hang together, suddenly, as water freezes. In the same way, with enough kinds of molecules, a set that makes itself becomes likely. [C, S19]
- His own caution: "nobody knows how life started on Earth". [C, S19]
- **In the laboratory:** RNA fragments that form cooperative cycles by themselves (Vaidya and others, 2012). [C, S14]

**5. NK landscapes (with Simon Levin, 1987; with Edward Weinberger, 1989).** Picture fitness as height on a landscape. N is the number of genes; K is how many others each gene's effect depends on. With K = 0, each gene can be improved alone and there is one peak. With K at its largest, any change alters the effect of every gene: many peaks, most of them low, and adaptation stops early on a poor one. [C, S16]

**6. The autonomous agent (*Investigations*, 2000).** A bacterium swimming up a glucose gradient is "acting on its own behalf". An autonomous agent is "something that can both reproduce itself and do at least one thermodynamic work cycle". It "may be an adequate definition of life". [C, S4]
- **Work and constraint:** in a steam engine, cylinder and piston turn the steam's random motion into movement one way. "[I]t takes work to make constraints and it takes constraints to make work". A cell builds its own constraints, and so a copy of itself. [C, S4]
- **Carlos Gershenson's comment:** worker ants and mules are alive and do not reproduce. [C, S17]

**7. The adjacent possible, and no law for what comes next.** The adjacent possible is what is one step away from what exists. [C, S4]
- **Example:** some lungfish got water into their lungs. A sac with air and water in it could become a swim bladder, which lets a fish hover at a depth. Once there were swim bladders, a worm or bacterium might come to live in one. The bladder did not cause that; it *enabled* it. [C, S6]
- Could one have listed all such uses beforehand? "No, we can't. That means that we don't know what the configuration space of the biosphere is". [C, S4] Hence "no law entails the evolution of the biosphere". [C, S6]
- **Limit he sets:** this does not remove "reductive explanations" of an organism that already exists. [C, S6]
- With Marina Cortês, Andrew Liddle and Lee Smolin he studies an equation for such growth, in which new things are made by combining existing ones. [C, S18]

**8. The sacred (*Reinventing the Sacred*, 2008).** He does not believe in a creator. He proposes "God" as a name for "the vast ceaseless creativity of the only universe we know of". [C, S5]

## 4. Critics and replies

**John Maynard Smith (1995), on complex-systems biology in general, not on a book by Kauffman.** "Its devotees are practicing fact-free science. A fact for them is, at best, the output of a computer simulation". Of Kauffman he says that order may come "for free", and that Kauffman "would not deny the role of selection". **His case:** the fly embryo has regular stripes. Alan Turing had shown how chemicals could form stripes by themselves. But the fly makes each stripe separately. Whether development uses free order "is, ultimately, an empirical question". [C, S15]

**Vera Vasas, Eörs Szathmáry and Mauro Santos (2010), on life starting from metabolism.** They tested a related model by Doron Lancet and colleagues, not Kauffman's own. Copying of a mixture's composition is so inexact that fitter mixtures "cannot be maintained by selection"; the system "lacks evolvability". [C, S12]
- **What followed:** in 2012 the same three, with Chrisantha Fernando and Kauffman, looked at his kind of set. They could not confirm that such sets evolve "in any interesting sense by themselves". They can if a network holds several self-sustaining cores, gained and lost by rare events, inside compartments. [C, S13] **The best critic for the page: the objection changed the idea, with him as co-author. [S]**

## 5. What other pages attribute

- CAS *Core concepts* (l.34): quotation "We may be at home in the universe in ways we have hardly begun to comprehend". [U] Not found.
- CAS, two "camps": see the Holland note.
- *Assembly theory, other reception* (l.50), "extends assembly theory's framework": not backed.
- *Prigogine* (l.40), "inherits the self-organisation insight": no source found.
- *Life: definitions*, *Chemical evolution*, *Mutualism and biology*: consistent.

## 6. References ready to paste

Existing, unchanged: `gershenson-nd`, `kauffman-1993`, `-1995`, `-2000`, `-2008`, `-2019` (on the page); `kauffman-1969` (CAS *Formation and roots*); `kauffman-2003` (*Life: definitions*); `cortes-2023`. New:

- <span id="balleza-2008"></span>**Balleza, Enrique**, and others, Stuart Kauffman among them (2008). [Critical dynamics in genetic regulatory networks: examples from four kingdoms](https://doi.org/10.1371/journal.pone.0002456). *PLoS ONE* 3(6): e2456.
- <span id="daniels-2018"></span>**Daniels, Bryan C.**, and others, Stuart Kauffman among them (2018). [Criticality distinguishes the ensemble of biological regulatory networks](https://doi.org/10.1103/PhysRevLett.121.138102). *Physical Review Letters* 121(13): 138102.
- <span id="kauffman-1989"></span>**Kauffman, Stuart A.** and Edward D. Weinberger (1989). [The NK model of rugged fitness landscapes and its application to maturation of the immune response](https://doi.org/10.1016/S0022-5193%2889%2980019-0). *Journal of Theoretical Biology* 141(2): 211–245.
- <span id="kauffman-1995b"></span>**Kauffman, Stuart A.** (1995). [Order for free](https://www.edge.org/conversation/stuart_a_kauffman-chapter-20-order-for-free). In John Brockman, *The Third Culture: Beyond the Scientific Revolution*. New York: Simon & Schuster.
- <span id="longo-2012"></span>**[Longo, Giuseppe](https://en.wikipedia.org/wiki/Giuseppe_Longo)**, Maël Montévil and Stuart Kauffman (2012). [No entailing laws, but enablement in the evolution of the biosphere](https://arxiv.org/abs/1201.2069). *Proceedings of the 14th Annual Conference Companion on Genetic and Evolutionary Computation*, 1379–1392.
- <span id="maynard-smith-1995b"></span>**[Maynard Smith, John](/positioning/persons/m/maynard-smith/)** (1995). [Life at the edge of chaos?](https://www.nybooks.com/articles/1995/03/02/life-at-the-edge-of-chaos/) *The New York Review of Books*, 2 March 1995.
- <span id="samuelsson-2003"></span>**Samuelsson, Björn** and Carl Troein (2003). [Superpolynomial growth in the number of attractors in Kauffman networks](https://arxiv.org/abs/cond-mat/0211020). *Physical Review Letters* 90(9): 098701.
- <span id="vaidya-2012"></span>**Vaidya, Nilesh**, and others (2012). [Spontaneous network formation among cooperative RNA replicators](https://doi.org/10.1038/nature11549). *Nature* 491: 72–77.
- <span id="vasas-2010"></span>**Vasas, Vera**, [Eörs Szathmáry](https://en.wikipedia.org/wiki/E%C3%B6rs_Szathm%C3%A1ry) and Mauro Santos (2010). [Lack of evolvability in self-sustaining autocatalytic networks constraints metabolism-first scenarios for the origin of life](https://doi.org/10.1073/pnas.0912628107). *Proceedings of the National Academy of Sciences* 107(4): 1470–1475.
- <span id="vasas-2012"></span>**Vasas, Vera**, Chrisantha Fernando, Mauro Santos, Stuart Kauffman and Eörs Szathmáry (2012). [Evolution before genes](https://doi.org/10.1186/1745-6150-7-1). *Biology Direct* 7: 1.

## 7. Open checks and blocked

- [U] The "at home in the universe" quotation; the residency.
- None of the books was opened. Life dates rest largely on Wikipedia.
- **Blocked:** his institute's page.

## 8. Placement and discard

**Placement options [S]**
- Keep the order of §3; each critic beside its idea, or last.
- See also: CAS and *Chemical evolution*; drop *Assembly theory* and *Mutualism*.

**Discard:** consciousness and quantum proposals; BiosGroup; economics, the Devereaux paper included; network mathematics.
