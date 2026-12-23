# Barabási — research for the rebuild of the person page

Research note, 2026-12-23, for `docs/positioning/persons/b/barabasi.md` (Albert-László Barabási). Target: life, then ideas tied to works, with named critics; body 900–1,400 words.

**Marks:** **[C]** checked against an opened source, named with the claim; "via" means quoted as that source gives it, the primary not opened. **[U]** unverified. **[S]** suggestion.

**Sources opened**
- **A1** Barabási and Albert 1999, arXiv cond-mat/9910332. **A2** Albert, Jeong and Barabási 2000, arXiv cond-mat/0008064.
- **A3** Bianconi and Barabási 2001, arXiv cond-mat/0011029. **A4** Jeong and others 2001, arXiv cond-mat/0105306. **A5** Dezső and Barabási 2002, arXiv cond-mat/0107420.
- **A6** *Network Science*, chapters 1, 4, 5, 6 and 8, networksciencebook.com. **A7** Goh and others 2007, abstract (Europe PMC).
- **A8** Clauset, Shalizi and Newman 2009, arXiv 0706.1062. **A9** Broido and Clauset 2019, nature.com. **A10** Barabási, "Love is all you need", 2018 (copy at Bowdoin College). **A11** Holme 2019, nature.com.
- **A12** Li and others 2005, arXiv cond-mat/0501169.
- **A13** Curriculum vitae, Academia Europaea. **A14** Profile, Central European University (CEU). **A15** Staff page, Network Science Institute.

---

## 1. Findings status

| Finding | State |
|---|---|
| Ubiquity stated as found; description too (N19, N33, N41) | Open. Resolved: §3 no. 1, §4 no. 1 |
| Internet example contested, no source (N19) | Open. Resolved: §4 no. 2 |
| "Showed"; Barabási's reply not named (N19) | Open. Resolved: §4 no. 1 |
| "Some critics argue" (N24, N26) | Open. Cut the "Disciplinary scope" paragraph: no critic found for it |
| Rules between sections missing (N43) | Open |
| Academy election, institute directorship, place of birth (new) | Wrong or unsettled: §2 |
| Fitness offered as a rival to preferential attachment (new) | Wrong: his own extension, §3 no. 4 |
| Robustness shown "computationally and analytically" (new) | The 2000 paper is simulation |

## 2. Life

- Born 30 March 1967 in Transylvania, Romania, to a Hungarian family. [U: Wikipedia, which gives the village of Cârța (Karcfalva), not the page's Csíkszereda] Say "in Transylvania".
- Physics and engineering in Bucharest, 1986–89; master's degree at Eötvös Loránd University, Budapest, 1991, with Tamás Vicsek; doctorate at Boston University, 1994, with H. Eugene Stanley. [C, A13]
- A postdoctoral year at IBM's Watson research centre, where a library book on algorithms turned him to networks. [C, A13, A6]
- University of Notre Dame, 1995–2007; since 2007 at Northeastern University, Boston, where he directs the Center for Complex Network Research. [C, A13]
- He did **not** become director of the Network Science Institute: its director is Alessandro Vespignani. [C, A15]
- Visiting professor at CEU since 2008; National Academy of Sciences **2024**, not 2020. [C, A14]

External link for the life: https://people.ceu.edu/albert-laszlo_barabasi

## 3. Key ideas

**1. Roads and airlines: two kinds of network.** The older theory, of Paul Erdős and Alfréd Rényi, joins points at random. Then nearly all points have about the same number of links. "A random network looks a bit like the national highway network": cities joined by a few roads each, none by hundreds. "A scale-free network looks like the air-traffic network": most airports are tiny, and "we have a few very large airports, like Chicago or Los Angeles, that act as major hubs". [C, A6 ch. 4]
- *The finding (1999, with Réka Albert).* Film actors, linked when they appear in one film, web pages, and scientific papers with their citations all have hubs. The share of points with many links falls off slowly, by a power law. [C, A1]
- *Why "scale-free".* In a random network the average tells you what to expect of any point; the average is its scale. With hubs there is no typical point. [C, A6 ch. 4, simplified]
- *The claim as made.* The law holds "independent of the system and the identity of its constituents"; "large networks self-organize into a scale-free state". [C, A1]
- *Limits he states.* Where the number of links is capped there can be no hubs: a carbon atom has at most four bonds. The electric power grid, on the 1999 list with a less clear pattern, is in the textbook "not scale-free". [C, A1, A6 ch. 4]

**2. Growth and preferential attachment (1999).** Older models took a fixed set of points and linked them blindly. Real networks differ in two ways. [C, A1]
- *They grow.* New actors, pages and papers keep arriving. [C, A1]
- *Newcomers prefer the well connected.* "A new actor is cast most likely in a supporting role, with more established, well known actors." A new page links to pages already known; a new paper cites papers already much cited. [C, A1]
- *Both are needed.* Take away the preference and hubs do not form. Take away the growth and the pattern does not last. [C, A1]
- *The result* is "a 'rich-gets-richer' phenomenon": old points gain at the cost of young ones. [C, A1]
- *What it says about order.* Nobody designs the hubs. They are "the inevitable consequence of self-organization due to the local decisions made by the individual vertices, based on information that is biased towards the more visible (richer) vertices". [C, A1] ("Vertices": the points.)

**3. Earlier forms.** The textbook itself names them: George Udny Yule (1925), Herbert Simon (1955), Derek de Solla Price (1976) and Robert Merton (1968). [C, A6 ch. 5] One sentence will do.

**4. How a latecomer wins: fitness (2001, with Ginestra Bianconi).** If the rich always got richer, the oldest would always lead. But Google came to search six years after the web was born, behind Alta Vista and Inktomi, and by 2000 was its biggest hub; in 2011 Facebook overtook it. [C, A6 ch. 6] So give each point a fitness, its power to turn a chance meeting into a link. Then "fitter nodes … overcome the more connected but less fit ones": "fitter-gets-richer". [C, A3]

**5. Strong against accident, weak against attack (2000, with Albert and Hawoong Jeong).** In a simulated network with hubs, remove points at random, even 5 in 100: the paths between the rest stay as short as before. Most points are small, so accident mostly hits small ones. Now remove the 5 in 100 with most links: path length doubles. [C, A2] In a map of the internet's larger parts (not single machines), losing 2.5 in 100 at random changed nothing; losing the top 2.5 in 100 more than tripled it. [C, A2] "Error tolerance comes at a high price." [C, A2] Their example of an attacker is a drug designed to kill a bacterium. [C, A2]
- *Cells (2001).* In yeast, of the proteins with five links or fewer about 21 in 100 are essential to life; of those with more than fifteen, about 62 in 100. [C, A4]
- *Epidemics (2002, with Zoltán Dezső).* If cures are few, giving them mostly to the hubs can stop a virus that random curing cannot. [C, A5]

**6. Diseases as a network (2007, with Kwang-Il Goh and others).** Link disorders that share a gene. The map points to "the common genetic origin of many diseases". One surprise: most disease genes are not hubs; they lie at the network's edge. [C, A7]

**7. Books.** *Linked* (2002), for general readers; *Network Science* (2016), the textbook, free online; *The Formula* (2018), on success. [C as titles, A14] Contents of the first and third not opened: one clause each. [U]

**Word test.** "Scale-free" and "preferential attachment" are the authors' words in 1999.

## 4. Critics and replies

**1. Are they really everywhere? Aaron Clauset and Anna Broido.**
- With Cosma Shalizi and M. E. J. Newman (2009), Clauset argued that a straight line on a logarithmic plot is "a necessary but by no means sufficient condition" for a power law, and gave a proper test. Of 24 data sets, 17 passed, though other curves often fit as well; web links and one metabolic network failed. [C, A8]
- Broido and Clauset (2019) tested nearly 1,000 networks. About 4 in 100 showed the strongest evidence. In 88 in 100 a rival curve, the log-normal, fitted as well or better. Social networks were weakly scale-free at best; some biological and technical ones strongly. The spread fits the view that "no single universal mechanism explains the wide diversity". [C, A9]
- **Reply (2018, to the preprint).** The model "only aims to explain the mechanism". "A pure power law only emerges in simple idealized models." Drop a rock and a feather from an eleventh-floor window: neither falls as Newton's law alone says, because of air. Gravity is not refuted; friction must be added. So with networks: hubs come from growth and preference, and other effects bend the curve. What matters is the very uneven spread of links. [C, A10]
- **What it shows.** Petter Holme (2019) sees two camps: for one, scale-free networks are ideal objects; for the other, "concrete objects belonging to the real world". [C, A11] A good closing sentence: the dispute is about what a law of networks is.

**2. Is the internet weak at its hubs? Lun Li, David Alderson, Reiko Tanaka, John Doyle and Walter Willinger (2005).** Engineers built the core of the internet from fast machines with *few* links; those with many links sit at the edge, where they serve homes and offices. So the best connected are not an "Achilles' heel". And two networks with the same count of links per point can be built quite differently. [C, A12; "homes and offices" S] They speak of single machines; the test of 2000 used larger units. [C, A2, A12] Shows: the count of links alone does not tell how a network works, or how it came about.

## 5. What other pages attribute

| Page | Says | Verdict |
|---|---|---|
| CAS, Methodologies, l. 40 | Scale-free networks follow a power law; "Preferential attachment generates the pattern" | Fine as definition and model; add "in their model" |
| CAS, Applications l. 38; Adjacent traditions l. 52 | Peer field | Fine |
| Persons index, l. 41 | Showed their robustness | Backed (A2) |

Seed and glossary: no mention.

## 6. References, ready to paste

Keep as printed on the page: `albert-2000`, `barabasi-1999`, `barabasi-2002`, `barabasi-2016`, `barabasi-2018`, `clauset-2009`, `goh-2007`, `price-1976`, `simon-1955`. Add:

- <span id="barabasi-2018b"></span>**Barabási, Albert-László** (2018). [Love is all you need: Clauset's fruitless search for scale-free networks](https://tildesites.bowdoin.edu/~mirfan/files/barabasi-loveisallyouneed.pdf). 6 March.
- <span id="bianconi-2001"></span>**[Bianconi, Ginestra](https://en.wikipedia.org/wiki/Ginestra_Bianconi)** and Albert-László Barabási (2001). [Competition and multiscaling in evolving networks](https://doi.org/10.1209/epl/i2001-00260-6). *Europhysics Letters* 54(4): 436–442.
- <span id="broido-2019"></span>**Broido, Anna D.** and [Aaron Clauset](https://en.wikipedia.org/wiki/Aaron_Clauset) (2019). [Scale-free networks are rare](https://doi.org/10.1038/s41467-019-08746-5). *Nature Communications* 10: 1017.
- <span id="dezso-2002"></span>**Dezső, Zoltán** and Albert-László Barabási (2002). [Halting viruses in scale-free networks](https://doi.org/10.1103/PhysRevE.65.055103). *Physical Review E* 65(5): 055103.
- <span id="holme-2019"></span>**Holme, Petter** (2019). [Rare and everywhere: perspectives on scale-free networks](https://doi.org/10.1038/s41467-019-09038-8). *Nature Communications* 10: 1016.
- <span id="jeong-2001"></span>**Jeong, Hawoong**, Sean P. Mason, Albert-László Barabási and Zoltán N. Oltvai (2001). [Lethality and centrality in protein networks](https://doi.org/10.1038/35075138). *Nature* 411(6833): 41–42.
- <span id="li-2005"></span>**Li, Lun**, David Alderson, Reiko Tanaka, [John C. Doyle](https://en.wikipedia.org/wiki/John_Doyle_%28engineer%29) and Walter Willinger (2005). [Towards a theory of scale-free graphs: definition, properties, and implications](https://arxiv.org/abs/cond-mat/0501169). *Internet Mathematics* 2(4): 431–523.

## 7. Open checks and blocked sources

- Birthplace and date: Wikipedia only.
- The reply's own address (barabasilab.com) answers 404; the entry links the Bowdoin copy. Tanaka is an author on arXiv; Crossref's record omits her.
- Blocked: full text of Goh 2007 and of Doyle and others 2005 (PMC); the National Academy's page (its 2024 date rests on CEU).

## 8. Placement and discard

- **Order [S]:** roads and airlines; growth and preference; fitness; accident and attack; disease network, short; critics.
- **Description [S]:** "who proposed that many real networks have hubs and grow by preferential attachment", not "found that".
- **Pointer [S]:** to and from [Bak](/positioning/persons/b/bak/), for the shared question of what a power law proves.
- **Discard:** prizes and chair titles; exponents; "extends the brand"; "the standard reference".
