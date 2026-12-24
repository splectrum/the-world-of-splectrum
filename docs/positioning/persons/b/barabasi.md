---
layout: default
lastmod: 2026-12-24
title: "Albert-László Barabási (1967–)"
description: "Albert-László Barabási, physicist: scale-free networks, preferential attachment, hubs, robustness and vulnerability, and network medicine."
summary: 'Albert-László Barabási is the physicist who, with Réka Albert, proposed an explanation of why a few points in many networks have so many links. Such networks grow, they argued, and whoever comes new joins those who are well connected already (*preferential attachment*). So a few *hubs* arise, and most points have few links. They called such networks *scale-free*. A network with hubs, they showed, bears accidents well and attacks badly. He carried the idea over to diseases (*network medicine*) and wrote a textbook of *network science*. How common scale-free networks really are is disputed.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Barabási

# Albert-László Barabási (1967–)

{% include person-summary.html %}

[Barabási](https://people.ceu.edu/albert-laszlo_barabasi) was born in Transylvania, Romania, in 1967, to a Hungarian family. He studied in Bucharest and Budapest and took his doctorate at Boston University in 1994. He taught at the University of Notre Dame from 1995, and since 2007 he has led a centre for network research at Northeastern University in Boston. For general readers he wrote [*Linked*](#barabasi-2002) (2002).

---

## Networks with hubs

**Network science** studies networks of every kind by the same means, from the cell to the web. Barabási's textbook, [*Network Science*](#barabasi-2016) (2016), can be read free online.

**Scale-free networks** are networks in which most points have few links and a few, the *hubs*, have very many ([Barabási and Réka Albert](#barabasi-1999), 1999). The share of points with a given number of links falls slowly, by what is called a *power law*. No number of links is typical, and hence the name. A map of airlines looks like this, and a map of motorways does not ([*Network Science*](#barabasi-2016)). Barabási and Albert found this pattern among film actors who had played together, pages on the web, and papers that quote each other, and held that it does not depend on what the network consists of.

**Random networks** are networks whose points are joined by chance, the older model of [Paul Erdős and Alfréd Rényi](#erdos-1959) (1959). In these every point has about the average number of links, and there are no hubs. *Small-world networks*, by [Duncan Watts and Steven Strogatz](#watts-1998) (1998), have a few long links that make all paths short, but they have no hubs either.

**Growth and preferential attachment** together bring forth hubs in the model of [1999](#barabasi-1999). Real networks keep adding points (*growth*), and a new point more often joins one that already has many links (*preferential attachment*). The authors call this "rich-gets-richer". Without the preference no hubs arise in their model, and without growth the pattern does not last. Nobody plans the hubs, the authors hold. Hubs arise by *self-organisation*, from the choices that each point makes for itself. The idea has forerunners, among them [Derek de Solla Price](#price-1976) (1976), who called it *cumulative advantage*.

**Fitness** is how well a point attracts links, apart from its age. It explains how a latecomer can win: a fitter point that comes late can overtake the older ones ([Ginestra Bianconi and Barabási](#bianconi-2001), 2001). Google did this on the web ([*Network Science*](#barabasi-2016)).

---

## What follows from hubs

**Robust and vulnerable.** A scale-free network bears accidents well and attacks badly ([Albert, Hawoong Jeong and Barabási](#albert-2000), 2000). In a computer model they removed five points in a hundred by lot, and the paths between the others stayed as short as before, since chance mostly hits small points. When they removed the five in a hundred with the most links, the paths became twice as long. A map of the internet's larger parts gave a similar result.

**Epidemics.** In a scale-free network even a weak virus can spread ([Romualdo Pastor-Satorras and Alessandro Vespignani](#pastor-satorras-2001), 2001). If treatment goes mostly to the hubs, it may be stopped, as a model by [Zoltán Dezső and Barabási](#dezso-2002) (2002) shows.

**Network medicine** studies diseases as disturbances in the network that links genes, tissues and organs. A disease seldom comes from a fault in a single gene, Barabási and others hold ([2011](#barabasi-2011)). A map that joins diseases with a gene in common shows that many have a common origin. Most of the genes in question are not hubs in the network of proteins, but lie at its edge ([Kwang-Il Goh and others](#goh-2007), 2007).

---

## Criticism

**Scale-free networks may be rare.** Other curves can look almost the same as a power law, warned [Aaron Clauset, Cosma Shalizi and M. E. J. Newman](#clauset-2009) (2009), and proposed a stricter test. [Anna Broido and Clauset](#broido-2019) (2019) used such a test on nearly a thousand networks. Only four in a hundred gave the strongest evidence, and often another curve fitted as well or better. A pure power law belongs only to the simple model, Barabási [answered](#barabasi-2018b). In real networks, he holds, growth and preference make the hubs, and other causes bend the curve. The two sides mean different things by *scale-free*, finds [Petter Holme](#holme-2019) (2019): one an ideal, and the other the networks that there are.

**The middle of the internet has few links.** The machines in the middle of the internet are fast and have few links, and those with many links are at its edge, object [Lun Li, John Doyle and others](#li-2005) (2005). They map single machines, where Albert, Jeong and Barabási had mapped larger parts. If one of the machines at the edge fails, the whole goes on. Two networks can have the same number of links at each point and still be built quite differently, they show.

---

## References

- <span id="albert-2000"></span>**[Albert, Réka](https://en.wikipedia.org/wiki/R%C3%A9ka_Albert)**, Hawoong Jeong and Albert-László Barabási (2000). [Error and attack tolerance of complex networks](https://doi.org/10.1038/35019019). *Nature* 406(6794): 378–382.
- <span id="barabasi-1999"></span>**Barabási, Albert-László** and [Réka Albert](https://en.wikipedia.org/wiki/R%C3%A9ka_Albert) (1999). [Emergence of scaling in random networks](https://doi.org/10.1126/science.286.5439.509). *Science* 286(5439): 509–512.
- <span id="barabasi-2002"></span>**Barabási, Albert-László** (2002). *Linked: The New Science of Networks*. Cambridge, MA: Perseus.
- <span id="barabasi-2011"></span>**Barabási, Albert-László**, Natali Gulbahce and Joseph Loscalzo (2011). [Network medicine: a network-based approach to human disease](https://doi.org/10.1038/nrg2918). *Nature Reviews Genetics* 12(1): 56–68.
- <span id="barabasi-2016"></span>**Barabási, Albert-László** (2016). [*Network Science*](http://networksciencebook.com/). Cambridge: Cambridge University Press.
- <span id="barabasi-2018b"></span>**Barabási, Albert-László** (2018). [Love is all you need: Clauset's fruitless search for scale-free networks](https://tildesites.bowdoin.edu/~mirfan/files/barabasi-loveisallyouneed.pdf). 6 March.
- <span id="bianconi-2001"></span>**[Bianconi, Ginestra](https://en.wikipedia.org/wiki/Ginestra_Bianconi)** and Albert-László Barabási (2001). [Competition and multiscaling in evolving networks](https://doi.org/10.1209/epl/i2001-00260-6). *Europhysics Letters* 54(4): 436–442.
- <span id="broido-2019"></span>**Broido, Anna D.** and [Aaron Clauset](https://en.wikipedia.org/wiki/Aaron_Clauset) (2019). [Scale-free networks are rare](https://doi.org/10.1038/s41467-019-08746-5). *Nature Communications* 10: 1017.
- <span id="clauset-2009"></span>**[Clauset, Aaron](https://en.wikipedia.org/wiki/Aaron_Clauset)**, [Cosma Rohilla Shalizi](https://en.wikipedia.org/wiki/Cosma_Shalizi) and [M. E. J. Newman](https://en.wikipedia.org/wiki/Mark_Newman) (2009). [Power-law distributions in empirical data](https://doi.org/10.1137/070710111). *SIAM Review* 51(4): 661–703.
- <span id="dezso-2002"></span>**Dezső, Zoltán** and Albert-László Barabási (2002). [Halting viruses in scale-free networks](https://doi.org/10.1103/PhysRevE.65.055103). *Physical Review E* 65(5): 055103.
- <span id="erdos-1959"></span>**[Erdős, Paul](https://en.wikipedia.org/wiki/Paul_Erd%C5%91s)** and [Alfréd Rényi](https://en.wikipedia.org/wiki/Alfr%C3%A9d_R%C3%A9nyi) (1959). [On random graphs. I](https://doi.org/10.5486/PMD.1959.6.3-4.12). *Publicationes Mathematicae Debrecen* 6(3–4): 290–297.
- <span id="goh-2007"></span>**Goh, Kwang-Il**, Michael E. Cusick, David Valle, Barton Childs, Marc Vidal and Albert-László Barabási (2007). [The human disease network](https://doi.org/10.1073/pnas.0701361104). *Proceedings of the National Academy of Sciences* 104(21): 8685–8690.
- <span id="holme-2019"></span>**Holme, Petter** (2019). [Rare and everywhere: perspectives on scale-free networks](https://doi.org/10.1038/s41467-019-09038-8). *Nature Communications* 10: 1016.
- <span id="li-2005"></span>**Li, Lun**, David Alderson, Reiko Tanaka, [John C. Doyle](https://en.wikipedia.org/wiki/John_Doyle_%28engineer%29) and Walter Willinger (2005). [Towards a theory of scale-free graphs: definition, properties, and implications](https://arxiv.org/abs/cond-mat/0501169). *Internet Mathematics* 2(4): 431–523.
- <span id="pastor-satorras-2001"></span>**Pastor-Satorras, Romualdo** and [Alessandro Vespignani](https://en.wikipedia.org/wiki/Alessandro_Vespignani) (2001). [Epidemic spreading in scale-free networks](https://doi.org/10.1103/PhysRevLett.86.3200). *Physical Review Letters* 86(14): 3200–3203.
- <span id="price-1976"></span>**[Price, Derek J. de Solla](https://en.wikipedia.org/wiki/Derek_J._de_Solla_Price)** (1976). [A general theory of bibliometric and other cumulative advantage processes](https://doi.org/10.1002/asi.4630270505). *Journal of the American Society for Information Science* 27(5): 292–306.
- <span id="watts-1998"></span>**[Watts, Duncan J.](https://en.wikipedia.org/wiki/Duncan_J._Watts)** and [Steven H. Strogatz](https://en.wikipedia.org/wiki/Steven_Strogatz) (1998). [Collective dynamics of 'small-world' networks](https://doi.org/10.1038/30918). *Nature* 393(6684): 440–442.

---

See also: [Complex adaptive systems](/positioning/subjects/c/complex-adaptive-systems/)
