# Language meta subject: Sources sections (gap-filling)

Working note, 2026-12-21, **applied the same day** (see *Decisions* at the end; the pages, not this note, are now the record). It applies `process/page-structure.md` § "Sources at the bottom of the page" (gap-filling) to the ten pages under `docs/positioning/subjects/l/language/`. It contains no decisions and edits no page.

**Marks.** [C] means checked at a source I opened in this round, and the source is named. [U] means unverified.

**Method.** The references come from the research notes (`language-carrier-and-meaning-research.md`, `animal-communication-checks-research.md`, `signals-and-codes-research.md`, `music-cognition-research.md`, `linguistics-research.md`) and were then confirmed against Crossref records. I checked every DOI at doi.org: all returned 302 to the publisher's page for that DOI. Several publisher pages answer a scripted client with 403 (Science, PNAS, Royal Society, Wiley, UC Press, OUP, MIT Press, PeerJ, J. Neurosci., Chicago/BJPS) or 406 (eLife). These are bot walls, not dead links. A link marked [C] below therefore means one of two things: doi.org resolved to the publisher page and the Crossref record matched the authors, title and venue, or the non-DOI page was opened (HTTP 200, title matched). Wikipedia presence was checked through the en.wikipedia API by title lookup, with redirects followed and the variants named below. A prefix search was used where the API allowed it, but it was rate-limited (429), so an article under an unexpected title cannot be fully ruled out. Grep of `docs/` found none of the gap names anywhere else on the site. One name trap: `persons/g/gould` is Stephen Jay Gould, while James Gould on *Animal communication* correctly links to Wikipedia.

**Format.** The entries follow the rule's form. Authors are given in full when there are three or fewer, otherwise as lead plus "and colleagues". Entries are sorted by the lead's surname; *von Hippel* is sorted under V, as with `von-uexkull`. The in-text form is `[Name](#anchor)`.

---

## 1. Language (index.md): no Sources needed

Hockett, Weaver, Lewis and Skyrms appear only as labels in the summaries of the sub-pages. Kolchinsky and Wolpert are linked. There are no gaps.

## 2. What makes a language

```
## Sources

- <span id="endress-2016"></span>**Endress, Ansgar D.** and Roni Katzir (2016). [Linguistics, cognitive psychology, and the Now-or-Never bottleneck](https://doi.org/10.1017/S0140525X15000953). *Behavioral and Brain Sciences* 39: e71.
- <span id="holler-2019"></span>**Holler, Judith** and Stephen C. Levinson (2019). [Multimodal language processing in human communication](https://doi.org/10.1016/j.tics.2019.05.006). *Trends in Cognitive Sciences* 23(8): 639–652.
- <span id="loos-2022"></span>**Loos, Cornelia**, Austin German and Richard P. Meier (2022). [Simultaneous structures in sign languages: acquisition and emergence](https://doi.org/10.3389/fpsyg.2022.992589). *Frontiers in Psychology* 13: 992589.
- <span id="wacewicz-2015"></span>**Wacewicz, Sławomir** and Przemysław Żywiczyński (2015). [Language evolution: why Hockett's design features are a non-starter](https://doi.org/10.1007/s12304-014-9203-2). *Biosemiotics* 8(1): 29–46.
```

| Anchor | Text fragment → in-text link | Link |
|---|---|---|
| endress-2016 | "Ansgar Endress and Roni Katzir question" → `[Ansgar Endress and Roni Katzir](#endress-2016)` | [C] doi.org → cambridge.org 200 |
| holler-2019 | "Judith Holler and [Stephen Levinson](…) (2019)" → `[Judith Holler](#holler-2019)` | [C] doi.org → Elsevier 200 |
| loos-2022 | "(Loos, German and Meier, 2022)" → `([Loos, German and Meier](#loos-2022), 2022)` | [C] doi.org → frontiersin.org 200 |
| wacewicz-2015 | "Sławomir Wacewicz and Przemysław Żywiczyński (2015)" → `[Sławomir Wacewicz and Przemysław Żywiczyński](#wacewicz-2015)` | [C] doi.org → Springer 200 (issued online 2014; vol. 8 is 2015) |

None of the gap names has an English Wikipedia article (title lookup: Wacewicz, Żywiczyński, Holler, Loos, German, Richard P. Meier and "(linguist)", Endress, Katzir) [C].

**Wikipedia link instead of an entry.** "(Dingemanse and colleagues, 2015)": [Mark Dingemanse](https://en.wikipedia.org/wiki/Mark_Dingemanse) has an article [C, the Dutch linguist]. Link "Dingemanse" there.

**Co-author case (a call; see §11).** In "Vigliocco, Perniss and Vinson (2014)" the lead is linked, but Pamela Perniss and David Vinson have no article [C]. If they get an entry:
`- <span id="vigliocco-2014"></span>**Vigliocco, Gabriella**, Pamela Perniss and David Vinson (2014). [Language as a multimodal phenomenon: implications for language learning, processing and evolution](https://doi.org/10.1098/rstb.2013.0292). *Philosophical Transactions of the Royal Society B* 369(1651): 20130292.`
The link would go on "Pamela Perniss and David Vinson" (first mention, "The line"). The link is [C]: doi.org resolves to royalsocietypublishing.org, which returns 403 to scripts. Sandler, Aronoff, Meir and Padden (2011) have no gap: all four have articles [C], so Aronoff, Meir and Padden could take Wikipedia links (optional).

## 3. Animal communication

```
## Sources

- <span id="arnon-2025"></span>**Arnon, Inbal**, and colleagues (2025). [Whale song shows language-like statistical structure](https://doi.org/10.1126/science.adq7055). *Science* 387(6734): 649–653.
- <span id="begus-2025"></span>**Beguš, Gašper**, and colleagues (2025). [Vowel- and diphthong-like spectral patterns in sperm whale codas](https://doi.org/10.1162/opmi.a.252). *Open Mind* 9: 1849–1874.
- <span id="begus-2026"></span>**Beguš, Gašper**, and colleagues (2026). [The phonology of sperm whale coda vowels](https://doi.org/10.1098/rspb.2025.2994). *Proceedings of the Royal Society B* 293(2069): 20252994.
- <span id="berthet-2025"></span>**Berthet, Mélissa**, Martin Surbeck and Simon W. Townsend (2025). [Extensive compositionality in the vocal system of bonobos](https://doi.org/10.1126/science.adv1170). *Science* 388(6742): 104–108.
- <span id="berwick-2011"></span>**Berwick, Robert C.**, Kazuo Okanoya, Gabriël J. L. Beckers and Johan J. Bolhuis (2011). [Songs to syntax: the linguistics of birdsong](https://doi.org/10.1016/j.tics.2011.01.002). *Trends in Cognitive Sciences* 15(3): 113–121.
- <span id="bolhuis-2018"></span>**Bolhuis, Johan J.**, and colleagues (2018). [Meaningful syntactic structure in songbird vocalizations?](https://doi.org/10.1371/journal.pbio.2005157) *PLoS Biology* 16(6): e2005157.
- <span id="cartmill-2023"></span>**Cartmill, Erica A.** (2023). [Overcoming bias in the comparison of human language and animal communication](https://doi.org/10.1073/pnas.2218799120). *PNAS* 120(47): e2218799120.
- <span id="collier-2014"></span>**Collier, Katie**, and colleagues (2014). [Language evolution: syntax before phonology?](https://doi.org/10.1098/rspb.2014.0263) *Proceedings of the Royal Society B* 281(1788): 20140263.
- <span id="dong-2023"></span>**Dong, Shihao**, and colleagues (2023). [Social signal learning of the waggle dance in honey bees](https://doi.org/10.1126/science.ade1702). *Science* 379(6636): 1015–1018.
- <span id="engesser-2015"></span>**Engesser, Sabrina**, and colleagues (2015). [Experimental evidence for phonemic contrasts in a nonhuman vocal system](https://doi.org/10.1371/journal.pbio.1002171). *PLoS Biology* 13(6): e1002171.
- <span id="gruter-2008"></span>**Grüter, Christoph**, M. Sol Balbuena and Walter M. Farina (2008). [Informational conflicts created by the waggle dance](https://doi.org/10.1098/rspb.2008.0186). *Proceedings of the Royal Society B* 275(1640): 1321–1327.
- <span id="kirby-2026"></span>**Kirby, Simon**, and colleagues (2026). [Language-like statistical structure arises in learned signaling: evidence from birdsong](https://doi.org/10.1126/sciadv.aea3015). *Science Advances* 12(32): eaea3015.
- <span id="leroux-2023"></span>**Leroux, Maël**, and colleagues (2023). [Call combinations and compositional processing in wild chimpanzees](https://doi.org/10.1038/s41467-023-37816-y). *Nature Communications* 14: 2225.
- <span id="leroux-2025"></span>**Leroux, Maël**, and colleagues (2025). [Non-adjacent dependency processing (or lack thereof) in bonobos: an artificial grammar experiment](https://doi.org/10.1098/rsos.242173). *Royal Society Open Science* 12(4): 242173.
- <span id="riley-2005"></span>**Riley, Joseph R.**, and colleagues (2005). [The flight paths of honeybees recruited by the waggle dance](https://doi.org/10.1038/nature03526). *Nature* 435(7039): 205–207.
- <span id="schlenker-2024"></span>**Schlenker, Philippe**, and colleagues (2024). [Minimal compositionality versus bird implicatures: two theories of ABC-D sequences in Japanese tits](https://doi.org/10.1111/brv.13068). *Biological Reviews* 99(4): 1278–1297.
- <span id="sharma-2024"></span>**Sharma, Pratyusha**, and colleagues (2024). [Contextual and combinatorial structure in sperm whale vocalisations](https://doi.org/10.1038/s41467-024-47221-8). *Nature Communications* 15: 3617.
- <span id="suzuki-2016"></span>**Suzuki, Toshitaka N.**, David Wheatcroft and Michael Griesser (2016). [Experimental evidence for compositional syntax in bird calls](https://doi.org/10.1038/ncomms10986). *Nature Communications* 7: 10986.
- <span id="townsend-2018"></span>**Townsend, Simon W.**, and colleagues (2018). [Compositionality in animals and humans](https://doi.org/10.1371/journal.pbio.2006425). *PLoS Biology* 16(8): e2006425.
- <span id="wang-2023"></span>**Wang, Zhengwei**, and colleagues (2023). [Honey bees infer source location from the dances of returning foragers](https://doi.org/10.1073/pnas.2213068120). *PNAS* 120(12): e2213068120.
- <span id="wartel-2026"></span>**Wartel, Andreas**, and colleagues (2026). [Structure without semantics: no evidence for bonobo compositionality in Berthet et al. (2025)](https://doi.org/10.7717/peerj.21651). *PeerJ* 14: e21651.
- <span id="wenner-1969"></span>**Wenner, Adrian M.**, Patrick H. Wells and Dennis L. Johnson (1969). [Honey bee recruitment to food sources: olfaction or language?](https://doi.org/10.1126/science.164.3875.84) *Science* 164(3875): 84–86.
```

| Anchor | Text fragment → in-text link | Link |
|---|---|---|
| arnon-2025 | "Inbal Arnon, Simon Kirby and colleagues (2025)" → `[Inbal Arnon](#arnon-2025)` | [C] doi.org → science.org (403 to scripts) |
| begus-2025 / begus-2026 | "Gašper Beguš and colleagues report … (2025) and argue … (2026)" → `[Gašper Beguš](#begus-2025)` and `([2026](#begus-2026))` | [C] doi.org → direct.mit.edu / royalsocietypublishing.org (403) |
| berthet-2025 | "Mélissa Berthet, Martin Surbeck and Simon Townsend (2025)" → `[Mélissa Berthet](#berthet-2025)` | [C] doi.org → science.org (403) |
| berwick-2011 | First mention, "as Berwick and colleagues report them" → `[Berwick and colleagues](#berwick-2011)`. Alternative: the full-name sentence that follows. | [C] doi.org → Elsevier 200 |
| bolhuis-2018 | "Bolhuis and colleagues (2018) answered" → `[Bolhuis and colleagues](#bolhuis-2018)` | [C] PLoS 200 |
| cartmill-2023 | "Cartmill (2023) argues" → `[Cartmill](#cartmill-2023)` | [C] doi.org → pnas.org (403) |
| collier-2014 | "(Collier and colleagues, 2014)" → `([Collier and colleagues](#collier-2014), 2014)` | [C] doi.org → Royal Society (403) |
| dong-2023 | "(Dong and colleagues, 2023)" → `([Dong and colleagues](#dong-2023), 2023)` | [C] doi.org → science.org (403) |
| engesser-2015 | "Sabrina Engesser and colleagues (2015)" → `[Sabrina Engesser](#engesser-2015)` | [C] PLoS 200 |
| gruter-2008 | "(Grüter, Balbuena and Farina, 2008)" → `([Grüter, Balbuena and Farina](#gruter-2008), 2008)` | [C] doi.org → Royal Society (403) |
| kirby-2026 | "(Kirby, Okanoya and colleagues, 2026)" → `([Kirby, Okanoya and colleagues](#kirby-2026), 2026)` | [C] doi.org → science.org (403) |
| leroux-2023 | "which Leroux and colleagues (2023) propose" → `[Leroux and colleagues](#leroux-2023)` | [C] nature.com 200 |
| leroux-2025 | "(Leroux and colleagues, 2025)" → `([Leroux and colleagues](#leroux-2025), 2025)` | [C] doi.org → Royal Society (403) |
| riley-2005 | "Joseph Riley, [Randolf Menzel](…) and colleagues" → `[Joseph Riley](#riley-2005)` | [C] nature.com 200 |
| schlenker-2024 | "Philippe Schlenker and colleagues (2024)" → `[Philippe Schlenker](#schlenker-2024)` | [C] doi.org → Wiley (403) |
| sharma-2024 | "Pratyusha Sharma and colleagues (2024)" → `[Pratyusha Sharma](#sharma-2024)` | [C] nature.com 200 |
| suzuki-2016 | "Toshitaka Suzuki and colleagues (2016)" → `[Toshitaka Suzuki](#suzuki-2016)` | [C] nature.com 200 |
| townsend-2018 | "Simon Townsend and colleagues replied" → `[Simon Townsend](#townsend-2018)` | [C] PLoS 200 |
| wang-2023 | "(Wang and colleagues, 2023)" → `([Wang and colleagues](#wang-2023), 2023)` | [C] doi.org → pnas.org (403) |
| wartel-2026 | "(Wartel and colleagues)" → `([Wartel and colleagues](#wartel-2026))` | [C] doi.org → peerj.com (403) |
| wenner-1969 | "Adrian Wenner and colleagues concluded" → `[Adrian Wenner](#wenner-1969)` | [C] doi.org → science.org (403) |

No English Wikipedia article was found under any title tried for these names (title lookup; prefix search for Kirby, Berwick, Bolhuis and Schlenker) [C]. "Simon Kirby" and "Simon Townsend" are articles on other people, a politician and a journalist [C]. "Joe Riley" is a disambiguation page that lists no entomologist [C]. Two Crossref corrections to the notes: Berwick et al. runs to pp. 113–121, not 113–120; Collier et al. is article 20140263 [C, Crossref].

**Co-author case (a call).** In "Yossi Yovel and Oded Rechavi (2023)" the lead is linked and Rechavi has no article [C]:
`- <span id="yovel-2023"></span>**Yovel, Yossi** and Oded Rechavi (2023). [AI and the Doctor Dolittle challenge](https://doi.org/10.1016/j.cub.2023.06.063). *Current Biology* 33(15): R783–R787.` The link would go on "Oded Rechavi" [C, doi.org → Elsevier 200].

The 2025 law-of-abbreviation study names no author on the page, so it has no entry.

## 4. Signals and codes

```
## Sources

- <span id="cheong-2011"></span>**Cheong, Raymond**, and colleagues (2011). [Information transduction capacity of noisy biochemical signaling networks](https://doi.org/10.1126/science.1204553). *Science* 334(6054): 354–358.
- <span id="freeborn-2025"></span>**Freeborn, David** (2025). [Compositional understanding in signaling games](https://doi.org/10.1007/s11229-025-05184-3). *Synthese* 206(3): 116.
- <span id="huttegger-2007"></span>**Huttegger, Simon M.** (2007). [Evolution and the explanation of meaning](https://doi.org/10.1086/519477). *Philosophy of Science* 74(1): 1–27.
- <span id="huttegger-2010"></span>**Huttegger, Simon M.**, and colleagues (2010). [Evolutionary dynamics of Lewis signaling games: signaling systems vs. partial pooling](https://doi.org/10.1007/s11229-009-9477-0). *Synthese* 172(1): 177–191.
- <span id="levy-2011"></span>**Levy, Arnon** (2011). [Information in biology: a fictionalist account](https://doi.org/10.1111/j.1468-0068.2010.00792.x). *Noûs* 45(4): 640–657.
- <span id="paternotte-2010"></span>**Paternotte, Cédric** (2010). [Review of Brian Skyrms, *Signals: Evolution, Learning, and Information*](https://ndpr.nd.edu/reviews/signals-evolution-learning-and-information/). *Notre Dame Philosophical Reviews* 2010.11.13.
- <span id="planer-2021"></span>**Planer, Ronald J.** and David Kalkman (2021). [Arbitrary signals and cognitive complexity](https://doi.org/10.1093/bjps/axz018). *British Journal for the Philosophy of Science* 72(2): 563–586.
- <span id="purvis-2013"></span>**Purvis, Jeremy E.** and Galit Lahav (2013). [Encoding and decoding cellular information through signaling dynamics](https://doi.org/10.1016/j.cell.2013.02.005). *Cell* 152(5): 945–956.
- <span id="searls-2002"></span>**Searls, David B.** (2002). [The language of genes](https://doi.org/10.1038/nature01255). *Nature* 420(6912): 211–217.
- <span id="selimkhanov-2014"></span>**Selimkhanov, Jangir**, and colleagues (2014). [Accurate information transmission through dynamic biochemical signaling networks](https://doi.org/10.1126/science.1254933). *Science* 346(6215): 1370–1373.
- <span id="stegmann-2004"></span>**Stegmann, Ulrich E.** (2004). [The arbitrariness of the genetic code](https://doi.org/10.1023/B:BIPH.0000024412.82219.a6). *Biology and Philosophy* 19(2): 205–222.
- <span id="suderman-2017"></span>**Suderman, Ryan**, and colleagues (2017). [Fundamental trade-offs between information flow in single cells and cellular populations](https://doi.org/10.1073/pnas.1615660114). *PNAS* 114(22): 5755–5760.
- <span id="viera-2021"></span>**Viera, Gerardo** (2021). [Representation without informative signalling](https://doi.org/10.1086/718205). *British Journal for the Philosophy of Science* 76(1): 243–267 (online 2021, in print 2025).
```

| Anchor | Text fragment → in-text link | Link |
|---|---|---|
| cheong-2011 | "Raymond Cheong, Andre Levchenko and colleagues (2011)" → `[Raymond Cheong](#cheong-2011)` | [C] doi.org → science.org (403) |
| freeborn-2025 | "David Freeborn writes (2025, preprint)" → `[David Freeborn](#freeborn-2025)` | [C] doi.org → Springer 200 (article page behind a JS challenge) |
| huttegger-2007 | "(Huttegger, 2007)" → `([Huttegger](#huttegger-2007), 2007)` | [C] doi.org → cambridge.org 200 |
| huttegger-2010 | "(Huttegger, Skyrms, Smead and Zollman, 2010)" → `([Huttegger, Skyrms, Smead and Zollman](#huttegger-2010), 2010)` | [C] Springer 200 |
| levy-2011 | "Arnon Levy's fictionalism" → `[Arnon Levy](#levy-2011)'s fictionalism` | [C] doi.org → Wiley (403) |
| paternotte-2010 | "as quoted in Paternotte's review" → `as quoted in [Paternotte](#paternotte-2010)'s review` | [C] ndpr.nd.edu 200; reviewer "Cedric Paternotte, University of Bristol"; 2010.11.13 |
| planer-2021 | "Ronald Planer and David Kalkman (2021)" → `[Ronald Planer and David Kalkman](#planer-2021)` | [C] doi.org → uchicago.edu (403) |
| purvis-2013 | "(Purvis and Lahav, 2013)" → `([Purvis](#purvis-2013) and [Lahav](https://en.wikipedia.org/wiki/Galit_Lahav), 2013)`, or link both names to the entry | [C] doi.org → Elsevier 200 |
| searls-2002 | "David Searls observes" → `[David Searls](#searls-2002)` | [C] nature.com 200 |
| selimkhanov-2014 | "(Selimkhanov and colleagues, 2014)" → `([Selimkhanov and colleagues](#selimkhanov-2014), 2014)` | [C] doi.org → science.org (403) |
| stegmann-2004 | "Ulrich Stegmann defends arbitrariness" → `[Ulrich Stegmann](#stegmann-2004)` | [C] Springer 200 |
| suderman-2017 | "(Suderman and colleagues, 2017)" → `([Suderman and colleagues](#suderman-2017), 2017)` | [C] doi.org → pnas.org (403) |
| viera-2021 | "Viera (2021) argues" → `[Viera](#viera-2021) (2021)` | [C] doi.org → uchicago.edu (403) |

- **Stegmann: the work is pinned.** The page gives no year. SEP "Biological Information" says that Stegmann (2004) "defends the genetic code being arbitrary" and "also thinks this notion of arbitrariness does not imply that genes carry semantic information" [C, SEP-B, opened]. Option: add "(2004)" in the text.
- **Freeborn is now published.** The paper appeared in *Synthese* 206(3): 116 (22 August 2025, CC BY). Its abstract is word for word the arXiv one, including "the receivers do not interpret them compositionally" [C, Crossref abstract and arXiv 2507.15706]. The page's "(2025, preprint)" should become "(2025)".
- **Viera's year.** The page says 2021 (online). The issue is BJPS 76(1), March 2025 [C, Crossref]. The entry carries both.
- No English Wikipedia article for Huttegger, Freeborn, Cheong, Selimkhanov, Suderman, Arnon Levy, Viera, Stegmann, Planer, Kalkman or Paternotte (title lookup) [C]. "Jeremy Purvis" is a Scottish politician and "David Searls" redirects to Doc Searls, the journalist: both are name traps, so do not link them [C].

**Wikipedia links instead of entries (articles verified as the right person) [C]:**
- "Schiffer and Hawthorne" → [Stephen Schiffer](https://en.wikipedia.org/wiki/Stephen_Schiffer), [John Hawthorne](https://en.wikipedia.org/wiki/John_Hawthorne).
- "John Krebs" → [John Krebs](https://en.wikipedia.org/wiki/John_Krebs,_Baron_Krebs) (zoologist; the article is titled "John Krebs, Baron Krebs").
- "(Sarkar)" → [Sahotra Sarkar](https://en.wikipedia.org/wiki/Sahotra_Sarkar).
- "Barbieri's mechanical code biology" → [Marcello Barbieri](https://en.wikipedia.org/wiki/Marcello_Barbieri) (`biosemiotics` already links him externally).
- "Shea, Godfrey-Smith and Cao (2018)" → [Nicholas Shea](https://en.wikipedia.org/wiki/Nicholas_Shea) (British philosopher, Institute of Philosophy).
- Lahav (co-author) → [Galit Lahav](https://en.wikipedia.org/wiki/Galit_Lahav).

**Co-author case (a call).** If Rosa Cao (no article [C]) gets an entry:
`- <span id="shea-2018"></span>**Shea, Nicholas**, Peter Godfrey-Smith and Rosa Cao (2018). [Content in simple signalling systems](https://doi.org/10.1093/bjps/axw036). *British Journal for the Philosophy of Science* 69(4): 1009–1035.` The link would go on "Cao" [C, doi.org → uchicago.edu (403)].

## 5. Music and meaning (index.md): no Sources needed

Hanslick, Kivy, Jerrold Levinson, Meyer and Huron appear only as labels in the summaries of the sub-pages. Optionally, "Hanslick's" could take its internal link `/positioning/persons/h/hanslick/`.

## 6. Formalism and expression: no Sources needed

Every person named meaningfully is linked, internally or to Wikipedia.

## 7. Expectation, prediction and the brain

```
## Sources

- <span id="besson-2011"></span>**Besson, Mireille**, Aline Frey and Mitsuko Aramaki (2011). [Is the distinction between intra- and extra-musical meaning implemented in the brain?](https://doi.org/10.1016/j.plrev.2011.05.006) *Physics of Life Reviews* 8(2): 112–113.
- <span id="chen-2023"></span>**Chen, Xuanyi**, and colleagues (2023). [The human language system, including its inferior frontal component in "Broca's area," does not support music perception](https://doi.org/10.1093/cercor/bhad087). *Cerebral Cortex* 33(12): 7904–7929.
- <span id="cheung-2019"></span>**Cheung, Vincent K. M.**, and colleagues (2019). [Uncertainty and surprise jointly predict musical pleasure and amygdala, hippocampus, and auditory cortex activity](https://doi.org/10.1016/j.cub.2019.09.067). *Current Biology* 29(23): 4084–4092.
- <span id="chiappetta-2022"></span>**Chiappetta, Brianne**, Aniruddh D. Patel and Cynthia K. Thompson (2022). [Musical and linguistic syntactic processing in agrammatic aphasia: an ERP study](https://doi.org/10.1016/j.jneuroling.2021.101043). *Journal of Neurolinguistics* 62: 101043.
- <span id="gold-2019"></span>**Gold, Benjamin P.**, and colleagues (2019). [Predictability and uncertainty in the pleasure of music: a reward for learning?](https://doi.org/10.1523/JNEUROSCI.0428-19.2019) *Journal of Neuroscience* 39(47): 9397–9409.
- <span id="katz-2011"></span>**Katz, Jonah** and David Pesetsky (2011). [The identity thesis for language and music](https://ling.auf.net/lingbuzz/000959). Manuscript, LingBuzz 000959.
- <span id="kern-2022"></span>**Kern, Pius**, and colleagues (2022). [Cortical activity during naturalistic music listening reflects short-range predictions based on long-term experience](https://doi.org/10.7554/eLife.80935). *eLife* 11: e80935.
- <span id="kunert-2015"></span>**Kunert, Richard**, and colleagues (2015). [Music and language syntax interact in Broca's area: an fMRI study](https://doi.org/10.1371/journal.pone.0141069). *PLoS ONE* 10(11): e0141069.
- <span id="pearce-2018"></span>**Pearce, Marcus** (2018). [Statistical learning and probabilistic prediction in music cognition: mechanisms of stylistic enculturation](https://doi.org/10.1111/nyas.13654). *Annals of the New York Academy of Sciences* 1423: 378–395.
- <span id="schlenker-2017"></span>**Schlenker, Philippe** (2017). [Outline of music semantics](https://doi.org/10.1525/mp.2017.35.1.3). *Music Perception* 35(1): 3–37.
- <span id="slevc-2011"></span>**Slevc, L. Robert** and Aniruddh D. Patel (2011). [Meaning in music and language: three key differences](https://doi.org/10.1016/j.plrev.2011.05.003). *Physics of Life Reviews* 8(2): 110–111.
- <span id="slevc-2015"></span>**Slevc, L. Robert** and Brooke M. Okada (2015). [Processing structure in language and music: a case for shared reliance on cognitive control](https://doi.org/10.3758/s13423-014-0712-4). *Psychonomic Bulletin & Review* 22(3): 637–652.
- <span id="timmers-2014"></span>**Timmers, Renee** and Harriet Crook (2014). [Affective priming in music listening](https://doi.org/10.1525/mp.2014.31.5.470). *Music Perception* 31(5): 470–484.
- <span id="von-hippel-2000"></span>**von Hippel, Paul** and David Huron (2000). [Why do skips precede reversals? The effect of tessitura on melodic structure](https://doi.org/10.2307/40285901). *Music Perception* 18(1): 59–85.
- <span id="vuust-2022"></span>**Vuust, Peter**, and colleagues (2022). [Music in the brain](https://doi.org/10.1038/s41583-022-00578-5). *Nature Reviews Neuroscience* 23(5): 287–305.
```

| Anchor | Text fragment → in-text link | Link |
|---|---|---|
| besson-2011 | "Mireille Besson, Aline Frey and Mitsuko Aramaki accept" → `[Mireille Besson, Aline Frey and Mitsuko Aramaki](#besson-2011)` | [C] doi.org → Elsevier 200; vol./pp. from Europe PMC and HAL (hal-02437149) |
| chen-2023 | "Xuanyi Chen, [Evelina Fedorenko](…) and colleagues (2023)" → `[Xuanyi Chen](#chen-2023)` | [C] doi.org → OUP (403) |
| cheung-2019 | "Vincent Cheung and colleagues (2019)" → `[Vincent Cheung](#cheung-2019)` | [C] doi.org → Elsevier 200 |
| chiappetta-2022 | "(Chiappetta, Patel and Thompson, 2022)" → `([Chiappetta](#chiappetta-2022), Patel and Thompson, 2022)` | [C] doi.org → Elsevier 200 |
| gold-2019 | "Benjamin Gold, Robert Zatorre and colleagues (2019)" → `[Benjamin Gold](#gold-2019)` | [C] doi.org → jneurosci.org (403) |
| katz-2011 | "Jonah Katz and [David Pesetsky](…)'s Identity Thesis" → `[Jonah Katz](#katz-2011)` | [C] lingbuzz 200; authors and "January 2011" on the record |
| kern-2022 | "Kern, Heilbron, de Lange and Spaak (2022)" → `[Kern, Heilbron, de Lange and Spaak](#kern-2022)` | [C] doi.org → elifesciences.org (406 to scripts) |
| kunert-2015 | "Richard Kunert, Patel and colleagues (2015)" → `[Richard Kunert](#kunert-2015)` | [C] PLoS 200 |
| pearce-2018 | "Marcus Pearce (2018) credits Meyer" → `[Marcus Pearce](#pearce-2018) (2018)` | [C] doi.org → Wiley (403) |
| schlenker-2017 | "Philippe Schlenker (2017) proposes" → `[Philippe Schlenker](#schlenker-2017) (2017)` | [C] doi.org → UC Press (403) |
| slevc-2011 | "Slevc and Patel (2011) agreed" → `[Slevc and Patel](#slevc-2011) (2011)` | [C] doi.org → Elsevier 200 |
| slevc-2015 | "Robert Slevc and Brooke Okada (2015)" → `[Robert Slevc and Brooke Okada](#slevc-2015)` | [C] Springer 200 (online 2014, vol. 22 2015) |
| timmers-2014 | "(as Timmers and Crook quote him)" → `(as [Timmers and Crook](#timmers-2014) quote him)` | [C] doi.org → UC Press (403) |
| von-hippel-2000 | "experimental and statistical work by von Hippel" → `[von Hippel](#von-hippel-2000)` | [C] doi.org → UC Press (403); **the choice of work is open, see below** |
| vuust-2022 | "Peter Vuust and colleagues' review (2022)" → `[Peter Vuust](#vuust-2022) and colleagues' review` | [C] nature.com 200 |

- **Timmers and Crook title.** The block uses the title as Crossref gives it, "Affective priming in music listening" [C]. The publisher's URL slug shows a subtitle ("…ListeningEmotions-as-a…"), but it is cut off there, so the subtitle is [U] and stays out.
- **von Hippel: cited without a work.** Huron's sentence names "von Hippel" with no date. In *Sweet Anticipation* the gap-fill discussion cites several von Hippel works: von Hippel and Huron 2000 ("Why do skips precede reversals?", the regression-to-the-mean analysis whose figures Huron reproduces), von Hippel 2000b ("Questioning a melodic archetype: do listeners use gap-fill to classify melodies?", *Music Perception* 18(2): 139–153), and von Hippel 1998 and 2002 [C, archive.org full-text search of `sweetanticipatio0000huro`: notes "See von Hippel 2000b", "Von Hippel and Huron 2000", bibliography]. Which note belongs to the "overturned" sentence could not be read, because the full-text API gives no note anchors [U]. The proposal is von Hippel and Huron 2000, as the statistical work. It is a call.
- No English Wikipedia article for Timmers, von Hippel ("Paul von Hippel", "Paul T. von Hippel"), Pearce, Cheung, Benjamin Gold (the title goes to Ben Gold, the labour leader, a name trap), Kern, Vuust, Jonah Katz, Kunert, Xuanyi Chen, Chiappetta, Slevc, Okada, Besson, Frey, Aramaki or Schlenker [C, title lookup; prefix search for Pearce and Vuust]. "Robert Zatorre" returned no article under either title tried [C]. That is surprising, so worth a manual look; it does not affect the entry, since Gold is the lead.

**Wikipedia link instead of an entry [C].** "(Mehr and colleagues, 2018)" → [Samuel Mehr](https://en.wikipedia.org/wiki/Samuel_Mehr) (New Zealand cognitive scientist). Optional co-author links: [Floris de Lange](https://en.wikipedia.org/wiki/Floris_de_Lange) in the Kern sentence, and [Cynthia K. Thompson](https://en.wikipedia.org/wiki/Cynthia_K._Thompson) in the Chiappetta citation.

**Co-author case (a call).** In "Stefan Koelsch, Martin Rohrmeier and colleagues (2013)" Koelsch is linked and Rohrmeier has no article [C]:
`- <span id="koelsch-2013"></span>**Koelsch, Stefan**, and colleagues (2013). [Processing of hierarchical syntactic structure in music](https://doi.org/10.1073/pnas.1300272110). *PNAS* 110(38): 15443–15448.` The link would go on "Martin Rohrmeier" [C, doi.org → pnas.org (403)].

## 8. Linguistics (index.md): no Sources needed

There are no gaps, but three link fixes:
- "following Edward Sapir and Leonard Bloomfield": the first mention of Bloomfield is unlinked; the link appears only at the later "[Bloomfield](…)'s *Language*". Move the link, or duplicate it, to the first mention [C, article exists].
- "With Uriel Weinreich and Marvin Herzog": → [Marvin Herzog](https://en.wikipedia.org/wiki/Marvin_Herzog) (Yiddish linguist, Columbia) [C].
- "edited by Matthew Dryer and Martin Haspelmath": → [Matthew Dryer](https://en.wikipedia.org/wiki/Matthew_Dryer), [Martin Haspelmath](https://en.wikipedia.org/wiki/Martin_Haspelmath) [C]. Optional, since they are named as editors.

## 9. Functional and cognitive linguistics

```
## Sources

- <span id="tomlin-1990"></span>**Tomlin, Russell S.** (1990). [Functionalism in second language acquisition](https://doi.org/10.1017/S0272263100009062). *Studies in Second Language Acquisition* 12(2): 155–177.
```

| Anchor | Text fragment → in-text link | Link |
|---|---|---|
| tomlin-1990 | "(Russell Tomlin)" → `([Russell Tomlin](#tomlin-1990))` | [C] doi.org → cambridge.org 200 |

The SEP entry gives the quotation as "Tomlin 1990, quoted by Newmeyer (1991): 4" and lists Tomlin 1990 as above in its bibliography [C, SEP "Philosophy of Linguistics", opened]. The entry links the source of the words, not Newmeyer. Tomlin has no English Wikipedia article ("Russell Tomlin", "Russell S. Tomlin") [C].

**Co-author case (a call).** Alan Cruse, Croft's co-author, has no article ("Alan Cruse", "D. Alan Cruse") [C]:
`- <span id="croft-2004"></span>**Croft, William** and D. Alan Cruse (2004). [*Cognitive Linguistics*](https://doi.org/10.1017/CBO9780511803864). Cambridge: Cambridge University Press.` The link would go on "Alan Cruse" in "William Croft and Alan Cruse take" [C, doi.org → cambridge.org 200].

The names inside Bybee's quoted list ("Greenberg 1966, Givón 1979, Hopper & Thompson 1980") are labels inside a quotation, so they get no entry.

## 10. Psycholinguistics

```
## Sources

- <span id="attneave-1959"></span>**Attneave, Fred** (1959). [*Applications of Information Theory to Psychology: A Summary of Basic Concepts, Methods, and Results*](https://archive.org/details/applicationsofin0000fred). New York: Henry Holt.
- <span id="delong-2005"></span>**DeLong, Katherine A.**, Thomas P. Urbach and Marta Kutas (2005). [Probabilistic word pre-activation during language comprehension inferred from electrical brain activity](https://doi.org/10.1038/nn1504). *Nature Neuroscience* 8(8): 1117–1121.
- <span id="hale-2001"></span>**Hale, John** (2001). [A probabilistic Earley parser as a psycholinguistic model](https://aclanthology.org/N01-1021/). *Proceedings of the Second Meeting of the North American Chapter of the Association for Computational Linguistics* (NAACL 2001).
- <span id="levy-2008"></span>**Levy, Roger** (2008). [Expectation-based syntactic comprehension](https://doi.org/10.1016/j.cognition.2007.05.006). *Cognition* 106(3): 1126–1177.
- <span id="nieuwland-2018"></span>**Nieuwland, Mante S.**, and colleagues (2018). [Large-scale replication study reveals a limit on probabilistic prediction in language comprehension](https://doi.org/10.7554/eLife.33468). *eLife* 7: e33468.
```

| Anchor | Text fragment → in-text link | Link |
|---|---|---|
| attneave-1959 | "which he takes from Attneave (1959)" → `[Attneave](#attneave-1959) (1959)` | [C] archive.org 200; **a borrow-only lending copy, with no DOI** |
| delong-2005 | "Katherine DeLong, Thomas Urbach and Kutas (2005)" → `[Katherine DeLong, Thomas Urbach](#delong-2005) and Kutas` | [C] nature.com 200 |
| hale-2001 | "John Hale (2001) applied" → `[John Hale](#hale-2001) (2001)` | [C] aclanthology.org 200, title matches. The ACL Anthology page is preferred to DOI 10.3115/1073336.1073357, which goes to ACM (403). |
| levy-2008 | "Roger Levy (2008) showed" → `[Roger Levy](#levy-2008) (2008)` | [C] doi.org → Elsevier 200 |
| nieuwland-2018 | "(Mante Nieuwland and colleagues, 2018)" → `([Mante Nieuwland](#nieuwland-2018) and colleagues, 2018)` | [C] doi.org → elifesciences.org (406 to scripts) |

- No English Wikipedia article for Hale ("John Hale (linguist)", "John T. Hale"), Attneave, DeLong, Urbach or Nieuwland [C]. "Roger Levy" is a science-fiction writer, a name trap; "Roger Levy (linguist)" does not exist [C].
- **Wikipedia link instead of an entry [C].** "Kutas and Kara Federmeier (2011)" → [Kara Federmeier](https://en.wikipedia.org/wiki/Kara_Federmeier).
- **Co-author case (a call).** "Pickering and Simon Garrod (2013)": Pickering is linked and Garrod has no article [C]:
`- <span id="pickering-2013"></span>**Pickering, Martin J.** and Simon Garrod (2013). [An integrated theory of language production and comprehension](https://doi.org/10.1017/S0140525X12001495). *Behavioral and Brain Sciences* 36(4): 329–347.` The link would go on "Simon Garrod" [C, doi.org → cambridge.org 200].

---

## 11. Unresolved items

1. **The co-author rule.** When the lead author is linked (person page or Wikipedia), do unlinked co-authors get an entry? The rule's wording ("a person named meaningfully … gets an entry") says yes. Its intent (the name leads somewhere) is weaker when the work's lead already leads out. The entries are ready but kept out of the blocks: Perniss and Vinson (`vigliocco-2014`), Rechavi (`yovel-2023`), Cao (`shea-2018`), Rohrmeier (`koelsch-2013`), Cruse (`croft-2004`), Garrod (`pickering-2013`). This is Jules's call; once decided, it belongs in the rule.
2. **von Hippel.** The page cites him without a work. The proposed entry is von Hippel and Huron 2000 [U: which of his works Huron's sentence cites]. The alternative is von Hippel 2000b, "Questioning a melodic archetype". Settling it needs the printed note in *Sweet Anticipation* (the gap-fill passage; page not known).
3. **Attneave.** Is a provenance mention ("which he takes from Attneave") meaningful enough for an entry? The only link available is a borrow-only archive.org copy. Options: keep it, drop the name from the text, or drop the entry.
4. **Freeborn text.** "(2025, preprint)" should become "(2025)", since the paper is published in *Synthese* with an identical abstract.
5. **Viera year.** The page says 2021 and the print date is 2025. Keep 2021 in the text, with the entry noting both, or change the text to 2025.
6. **Timmers and Crook subtitle.** The publisher shows one, but it was only partly read, so the block leaves it out. Add it once it has been seen in full.
7. **Wikipedia links to add instead of entries.** Dingemanse; Mehr; Federmeier; Schiffer and Hawthorne; Krebs; Sarkar; Barbieri; Nicholas Shea; Herzog; Dryer and Haspelmath (optional); Bloomfield's first mention. Optional co-author links: Lahav, de Lange, Cynthia K. Thompson, Aronoff, Meir, Padden.
8. **Name traps to avoid when linking.** Simon Kirby and Simon Townsend (other people's articles); Jeremy Purvis (politician); David Searls (redirects to Doc Searls); Benjamin Gold (labour leader); Roger Levy (novelist); James Gould ≠ `persons/g/gould` (Stephen Jay Gould).
9. **Wikipedia absence is checked by title only.** The search API was rate-limited, so a manual look is worth it for Robert Zatorre (co-author only), Simon Kirby (linguist), Robert C. Berwick, Johan Bolhuis and Philippe Schlenker, whose absence is plausible but not certain.
10. **Publisher pages behind bot walls.** Every DOI resolved at doi.org. The landing pages of Science, PNAS, the Royal Society, Wiley, UC Press, OUP, MIT Press, PeerJ, J. Neurosci., Chicago (BJPS) and eLife refused a scripted client, so a browser check of those pages before committing is the remaining step under `process/check-before-commit.md`.

---

## Decisions and application (Jules, 2026-12-21)

- Co-author case (§11.1): one entry per work, several links to it; co-authors of a linked lead link to the work's entry (entries added: vigliocco-2014, yovel-2023, shea-2018, koelsch-2013, croft-2004, pickering-2013). An entry names every author the text names.
- von Hippel (§11.2): no entry; the name sits inside Huron's quotation. The von-hippel-2000 entry in §7 was not used.
- Attneave (§11.3): kept, for the link on "surprisal".
- Freeborn (§11.4): text now "(2025)". Viera (§11.5): entry gives both years. Wikipedia links (§11.7) applied, plus Thompson, Dryer, Haspelmath, Aronoff, Meir, Padden.
- Cold review applied: entries name the linked co-authors (Rohrmeier, Kern group, Huttegger group, Okanoya, Kirby, Levchenko, Zatorre); links for Surbeck, Townsend, the Berwick list; first names Viera, Attneave, Cartmill; PLOS spelling; a :target highlight for the jumped-to entry.
- Still open: a browser check of the publisher pages that block scripts (§11.10); the Timmers and Crook subtitle (§11.6).
