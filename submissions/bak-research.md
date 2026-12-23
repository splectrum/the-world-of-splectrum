# Bak — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/b/bak.md` (Per Bak). Target: life, then ideas tied to works, with named critics; body 900–1,400 words.

**Marks:** **[C]** checked against an opened source, named with the claim; "via" means quoted as that source gives it, the primary not opened. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **K1** Paczuski and Bak 1999, arXiv cond-mat/9906077. **K2** Bak and Paczuski 1996, "Mass extinctions vs. uniformitarianism", arXiv cond-mat/9602012 (first part).
- **K3** Chialvo and Bak 1999, arXiv adap-org/9707006. **K4** Abstracts of the 1987 and 1988 papers (PubMed), of Bak and Paczuski 1995 and Sneppen and others 1995 (Europe PMC).
- **K5** Newman 1996, arXiv adap-org/9607002. **K6** Watkins and others 2015, arXiv 1504.04991. **K7** Frette and others 1996, abstract at nature.com.
- **K8** Clauset, Shalizi and Newman 2009, arXiv 0706.1062.
- **K9** *New York Times* obituary, 29 October 2002 (mirror at Georgia Tech). **K10** *Physics World* obituary. **K11** Jensen, *Nature* 420: 284, preview only.

---

## 1. Findings status

| Finding | State |
|---|---|
| Critics unnamed; "assertive" tone; closing ruling (N24) | Open. Resolved: §4; cut the tone sentence and the ruling |
| Self-organized criticality told without a critic on other pages (N11) | Open: §5 |
| Rules between sections missing (N43) | Open |
| Cornell; Brookhaven "from 1977"; "visiting" at Imperial (new) | No source found for the first two; the third is wrong: §2 |
| Brain "to maximise its dynamic range" (new) | Not found in Bak. His argument is about memory: §3 no. 6 |
| Extinctions "show similar scaling", stated as fact (new) | Contested: §4 no. 1 |

## 2. Life

- Born in Brønderslev, Denmark [C, K9], 8 December 1948 [U: Wikipedia; K10 gives 1948, K11's title 1947, and K9's "54" at death fits 1947]. The page can keep 1948.
- Doctorate 1974, from the Technical University of Denmark [C, K9, K10]; K11 names the Risø National Laboratory.
- Then Brookhaven National Laboratory, New York, for most of his career, with periods in Copenhagen. [C, K9, K11] Trained on phase transitions in solids, the background to everything below. [C, K11]
- Later at the Niels Bohr Institute, Copenhagen; from 2000 **professor** at Imperial College London. [C, K9]
- Died in Copenhagen, 16 October 2002. [C, K9]

External link for the life: https://physicsworld.com/a/per-bak-1948-2002/

## 3. Key ideas

**1. The question.** "The basic laws of physics are simple, so why is the world complex?" [C, K1, opening] A crystal is ordered and dull; white noise is disordered and dull. The world is neither. [C, K1]

**2. The sandpile (1987, with Chao Tang and Kurt Wiesenfeld).** Drop sand on a table, grain by grain. At first grains stay where they land. The pile steepens; small slides begin; at last it stops steepening, because as much sand falls off as is added. From then on the next grain may do nothing, or start a slide of any size. [C, K1, K2; simplified]
- *What "critical" means.* At a phase transition, water turning to ice for instance, a system sits between two states, and a small change can run through all of it. Usually someone must set the temperature exactly. The pile sets itself. "Self-organized critical systems evolve toward a scale-free, or critical state naturally, without fine tuning any parameters." [C, K1; the water example is S]
- *Why it comes back.* Make the pile too steep and it "will cause a collapse of the entire system in one gigantic avalanche"; too flat, and grains stay until it is steep again. [C, K1; second half simplified]
- *Chain reaction.* Bak and Paczuski compare a nuclear one: above the critical point it explodes, below it dies out. "In the critical state, the activity is barely able to continue indefinitely." [C, K1]
- *The 1987 claim,* from the abstract: "dynamical systems with spatial degrees of freedom naturally evolve into a self-organized critical point." It was to explain two common things together: 1/f noise (a flicker with slow and fast swings mixed) and fractals (shapes that look alike at every scale). [C, K4]

**3. No typical size: earthquakes.** People have a typical height; earthquakes have no typical size. There are many small ones, fewer large ones, in a steady proportion (the Gutenberg–Richter law). Such a proportion is a power law. Bak's inference: "a common dynamical mechanism is responsible for all earthquakes, regardless of their size". [C, K2; height example from K8] A great earthquake needs no great cause: "No meteorite is needed in order to have large earthquakes, for instance." [C, K1] He sets this against a habit of thought: "Traditional scientific thinking is linear. Nothing happens without a reason. The bigger the impact, the stronger the response." [C, K1]

**4. Extinction as avalanche (1993, with Kim Sneppen).** Put species in a ring, each with a random fitness between 0 and 1. At each step remove the least fit and put a new one, with a random fitness, in its place. Its two neighbours lived with it, so they get new random fitnesses too. After a while nearly all stand above about 0.67. Then long quiet is broken by bursts, in which one replacement upsets the next. [C, K1]
- The reading: extinctions "can be viewed as co-evolutionary avalanches, where the death of one species causes the death (and birth) of other species, just as the toppling of one grain of rice in the rice pile leads to toppling of other grains". [C, K1]
- He links it to the punctuated equilibrium of [Gould](/positioning/persons/g/gould/) and [Eldredge](/positioning/persons/e/eldredge/): stasis broken by bursts. [C, K2]
- "Large bursts of apparently simultaneous evolutionary activity require no external cause." Mass extinctions "may be" a simple consequence of the ecosystem's own dynamics. [C, K4, 1995 abstract] He does not deny the meteor; he asks what happens without one. [C, K2]
- "The mechanism of evolution is 'extinction of the least fit' rather than 'survival of the fittest'!" And "being fit simply means being a self-consistent part of a complex structure". [C, K1]

**5. Traffic.** In Kai Nagel and Michael Schreckenberg's computer model, the road carries most cars exactly where there are "traffic jams of all sizes". "No cataclysmic triggering event, like a traffic accident, is needed to initiate large jams." Bak and Paczuski suggest, with a "perhaps", the same for an economy: the most efficient state may be one "with fluctuations of all sizes". [C, K1]

**6. The brain.** "In a sub-critical brain memories would be frozen. In a supercritical brain, the patterns would change all the time so no long term memory would be possible." So it must be in between. [C, K1] With Dante Chialvo he built a network that learns only from error: connections used in a mistake are weakened, success is not rewarded: "all stick and no carrot". Old answers are only slightly suppressed, so it relearns fast. [C, K1, K3]

**7. Why details may be left out.** Near a critical point the large-scale behaviour hardly depends on what the parts are ("universality"), so a toy model may speak about the world. The test is then statistical: such models "cannot be expected to reproduce any specific detail that may actually be observed in nature, such as humans or elephants". [C, K2]

**8. *How Nature Works* (1996)** gathers this for general readers. Book not opened: describe it by title and theme only. [U]

**Word test.** "Self-organized criticality", "avalanche" and "sandpile" are his and his co-authors' words. "Edge of chaos" is not (Langton, Packard).

## 4. Critics and replies

**1. M. E. J. Newman (1996): a power law does not name its cause.** The sizes of extinctions in the fossil record do fit a power law. But a model in which stresses on the ecosystem kill species, with no avalanches needed, gives the same law. So the fossils offer "no evidence … to support the notion of self-organized critical behaviour in evolution". [C, K5]

**2. The rice pile (Vidar Frette and others, 1996): how general is it?** Real sand gave no clear answer. Rice was tried: long grains gave avalanches of all sizes, rounder grains did not. Hence self-organized criticality "is not as 'universal' and insensitive to the details of a system as was initially supposed". [C, K7] Bak and Paczuski use the experiment as evidence for the idea. [C, K1]

**3. Nicholas Watkins, Gunnar Pruessner, Sandra Chapman, Norma Crosby and Henrik Jensen (2015): what is left after 25 years.** They separate the core claim (some systems tune themselves to a critical point), which stands, from the claims that it explains all fractals and all power laws, which "have long been known to be wrong". The last, they say, Bak never made, though readers of his book might infer it. Circularity is the danger: every fractal "becomes an instance of 'SOC at work'". The sandpile model itself "turns out not to display much of that notorious Criticality after all"; later models do. Their verdict: "a strong, relevant, scientific theory, even if it is not always 'how Nature works'". [C, K6]

*In one sentence, if wanted:* Clauset, Shalizi and Newman (2009) showed that a straight line on a logarithmic plot is "a necessary but by no means sufficient condition" for a power law; for earthquakes it is plausible only with a cut-off at the largest sizes. [C, K8]

## 5. What other pages attribute

| Page | Says | Verdict |
|---|---|---|
| CAS, Key persons, l. 26 | The 1996 book "made the case that" it is ubiquitous | Backed as his claim; add a clause on Newman or Watkins |
| CAS, Core concepts, l. 54 | Small perturbations, events of any size | Backed; no critic named |
| CAS index l. 31; Under other names l. 20; Phase transitions l. 51; persons index l. 39 | Pointers | Fine |

Seed and glossary: no mention.

## 6. References, ready to paste

Keep `bak-1987`, `bak-1988`, `bak-1996` as printed, but encode the brackets in Chao Tang's link: `https://en.wikipedia.org/wiki/Tang_Chao_%28physicist%29`.

- <span id="bak-1993"></span>**Bak, Per** and Kim Sneppen (1993). [Punctuated equilibrium and criticality in a simple model of evolution](https://doi.org/10.1103/PhysRevLett.71.4083). *Physical Review Letters* 71(24): 4083–4086.
- <span id="chialvo-1999"></span>**[Chialvo, Dante R.](https://en.wikipedia.org/wiki/Dante_R._Chialvo)** and Per Bak (1999). [Learning from mistakes](https://arxiv.org/abs/adap-org/9707006). *Neuroscience* 90(4): 1137–1148.
- <span id="clauset-2009"></span>**[Clauset, Aaron](https://en.wikipedia.org/wiki/Aaron_Clauset)**, [Cosma Rohilla Shalizi](https://en.wikipedia.org/wiki/Cosma_Shalizi) and [M. E. J. Newman](https://en.wikipedia.org/wiki/Mark_Newman) (2009). [Power-law distributions in empirical data](https://doi.org/10.1137/070710111). *SIAM Review* 51(4): 661–703.
- <span id="frette-1996"></span>**Frette, Vidar**, Kim Christensen, Anders Malthe-Sørenssen, Jens Feder, Torstein Jøssang and Paul Meakin (1996). [Avalanche dynamics in a pile of rice](https://doi.org/10.1038/379049a0). *Nature* 379(6560): 49–52.
- <span id="newman-1996"></span>**[Newman, M. E. J.](https://en.wikipedia.org/wiki/Mark_Newman)** (1996). [Self-organized criticality, evolution and the fossil extinction record](https://doi.org/10.1098/rspb.1996.0235). *Proceedings of the Royal Society B* 263(1376): 1605–1610.
- <span id="paczuski-1999"></span>**[Paczuski, Maya](https://en.wikipedia.org/wiki/Maya_Paczuski)** and Per Bak (1999). [Self-organization of complex systems](https://arxiv.org/abs/cond-mat/9906077). arXiv: cond-mat/9906077.
- <span id="bak-1996b"></span>**Bak, Per** and [Maya Paczuski](https://en.wikipedia.org/wiki/Maya_Paczuski) (1996). [Mass extinctions vs. uniformitarianism in biological evolution](https://arxiv.org/abs/cond-mat/9602012). arXiv: cond-mat/9602012.
- <span id="sneppen-1995"></span>**Sneppen, Kim**, Per Bak, Henrik Flyvbjerg and Mogens H. Jensen (1995). [Evolution as a self-organized critical phenomenon](https://doi.org/10.1073/pnas.92.11.5209). *Proceedings of the National Academy of Sciences* 92(11): 5209–5213.
- <span id="watkins-2015"></span>**Watkins, Nicholas W.**, Gunnar Pruessner, Sandra C. Chapman, Norma B. Crosby and Henrik J. Jensen (2015). [25 years of self-organized criticality: concepts and controversies](https://doi.org/10.1007/s11214-015-0155-x). *Space Science Reviews* 198(1–4): 3–44.

## 7. Open checks and blocked sources

- Birth date (1947 or 1948): sources disagree; not settled.
- Not opened: *How Nature Works*; full text of the 1987, 1988 and 1993 papers. The account of the models rests on Bak's own 1999 review.
- Roman Frigg's philosophical critique (2003), "Self-organised criticality: what it is and what it isn't": blocked everywhere tried; not used. [U]

## 8. Placement and discard

- **Order [S]:** question; sandpile; no typical size; extinction; traffic and brain, short; critics.
- **Pointers [S]:** to [Barabási](/positioning/persons/b/barabasi/) on testing power laws, and back; to [Langton](/positioning/persons/l/langton/), whose 1990 paper discusses Bak's idea; See also as printed.
- **Discard:** anecdotes; his manner; exponents; later sandpile models by name; market crashes (no source opened).
