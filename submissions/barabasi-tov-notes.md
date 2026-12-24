# Barabási — checked material for the rework

2026-12-24. The page is Albert-László Barabási (1967–), physicist and network scientist. Checked at the source named unless marked UNCHECKED. **B99** = `barabasi-1999`, **A00** = `albert-2000`, **D02** = `dezso-2002` (read on arXiv); **NS** = `barabasi-2016`, read for the earlier note. That note (`git show f8b77218:submissions/barabasi-research.md`) stands.

## Inbound: what linking pages rely on

- `adjacent-traditions`: motorways and airlines; film actors, web pages, papers; newcomers join the well connected; Broido and Clauset; his answer that growth and preference make the hubs and other things bend the curve. **Held.** If the maps or the stone and feather go, keep the *answer* in a sentence.
- `applications`: *scale-free networks*, beside the *small-world networks* of Watts and Strogatz. **Half held**: small-world networks are not named.
- `methodologies`: *power law*; most have few links, a few *hubs* have many; *growth* and *preferential attachment*, "in their model". **Held.**
- `methodologies`: random networks (Erdős–Rényi) as the baseline. **Held.**
- `methodologies`: "How common such networks are is disputed", linked to this page. **Held**; the dispute must stay.

## Names to restore

- **Network science**: the study of networks of every kind, from cells to the web, by the same means. He did not found it alone; write "one of the leading figures of" (UNCHECKED), or say that he wrote its textbook, *Network Science* (2016).
- **Random graphs** (Erdős and Rényi, 1959): points joined by lot with the same probability. The number of links per point then lies close to the average (a *Poisson distribution*), and very well connected points are "practically absent" (B99).
- **Scale-free networks** (B99, with Réka Albert). The share of points with *k* links falls off as a *power law*, so a few *hubs* have very many. "Scale-free" because no number of links is typical. Found in the web, film actors and citations; B99 claims it "independent of the system". For citations it cites Sidney Redner's finding.
- **Growth.** Real networks keep adding points; the older models start with all of them (B99).
- **Preferential attachment.** New points join well-connected ones with greater probability: "a 'rich-gets-richer' phenomenon" (B99). Growth and preference together are now called the *Barabási–Albert model* (name UNCHECKED at a reference work).
- **Small-world networks** (Watts and Strogatz, 1998): a few long-range links make all paths short. B99 sets its own model against this one: it too has no hubs.
- **Before them.** NS names Yule (1925), Simon (1955), Merton (1968) and Derek de Solla Price, whose "cumulative advantage" (1976) is the same mechanism for citations. So write "proposed".
- **Fitness**: with Ginestra Bianconi (`bianconi-2001`); a fitter latecomer can overtake.
- **Robustness to failure, vulnerability to attack** (A00). In a simulated scale-free network, losing 5% of the points at random leaves the paths between the rest unchanged; losing the 5% best connected doubles their length. Shown by simulation, and on a map of the internet.
- **Epidemics** (D02). Pastor-Satorras and Vespignani had shown in 2001 that on such a network even a weak virus can spread (the *epidemic threshold* vanishes). D02: curing mostly the hubs brings a threshold back. A model, not a tried policy.
- **Network medicine.** A disease is "rarely a consequence of an abnormality in a single gene" but a disturbance of the network that links genes, tissues and organs (Barabási, Gulbahce and Loscalzo, 2011, abstract). The *human disease network* (`goh-2007`) joins disorders that share a gene. "The vast majority of disease genes" are not hubs (abstract).

## Critics

- `broido-2019`: nearly 1,000 networks; the strongest evidence in 4 of 100; often a log-normal curve fits as well or better. It aims at the claim that scale-free networks are everywhere, not at the model.
- His reply (`barabasi-2018b`, to the preprint): a pure power law belongs to the simple model; in real networks other effects bend the curve. One sentence.

## Present statements to watch

- "Nobody has planned the hubs": B99 says "self-organization due to the local decisions made by the individual vertices". Right; keep it as his view, since Li, Doyle and others hold that the internet was built differently.

## References to add

- <span id="barabasi-2011"></span>**Barabási, Albert-László**, Natali Gulbahce and Joseph Loscalzo (2011). [Network medicine: a network-based approach to human disease](https://doi.org/10.1038/nrg2918). *Nature Reviews Genetics* 12(1): 56–68. (Abstract.)
- <span id="erdos-1959"></span>**[Erdős, Paul](https://en.wikipedia.org/wiki/Paul_Erd%C5%91s)** and [Alfréd Rényi](https://en.wikipedia.org/wiki/Alfr%C3%A9d_R%C3%A9nyi) (1959). [On random graphs. I](https://doi.org/10.5486/PMD.1959.6.3-4.12). *Publicationes Mathematicae Debrecen* 6(3–4): 290–297. (Crossref record.)
- <span id="pastor-satorras-2001"></span>**Pastor-Satorras, Romualdo** and [Alessandro Vespignani](https://en.wikipedia.org/wiki/Alessandro_Vespignani) (2001). [Epidemic spreading in scale-free networks](https://doi.org/10.1103/PhysRevLett.86.3200). *Physical Review Letters* 86(14): 3200–3203. (Through D02.)
- <span id="price-1976"></span>**[Price, Derek J. de Solla](https://en.wikipedia.org/wiki/Derek_J._de_Solla_Price)** (1976). [A general theory of bibliometric and other cumulative advantage processes](https://doi.org/10.1002/asi.4630270505). *Journal of the American Society for Information Science* 27(5): 292–306. (Through NS.)
- `watts-1998`: copy from `subjects/c/complex-adaptive-systems/methodologies.md`, same id.

## Linking pages

- No contradiction. `applications` names Barabási alone; the paper is also Réka Albert's.
