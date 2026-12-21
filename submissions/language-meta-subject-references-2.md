# Language meta subject: References, second round

Working note, 2026-12-21. It applies `process/page-structure.md` § "References at the bottom of the page" and `tone-of-voice/positioning-section.md` ("Names go through their work") to the cited works the first round left alone. These are mostly works by people who have a direct internal or Wikipedia link in the text. The first round is `submissions/language-meta-subject-sources.md`, and its decisions stand: one entry per work; co-authors link to that entry; names inside quotations stay unlinked, so von Hippel stays out. The note contains no decisions and edits no page.

**Marks.** [C] means checked in this round at a source I opened, and the source is named. [U] means unverified.

**Method.** Each DOI was checked twice. Its Crossref record (`api.crossref.org/works/<doi>`) had to match the authors, title, venue, volume and pages. The DOI also had to resolve at doi.org: every one returned 302 to the publisher. Publisher landing pages were then fetched. Science, OUP, Royal Society, MIT Press (direct.mit.edu), Annual Reviews, Chicago, Taylor & Francis and SAGE answer scripts with 403. These are bot walls, not dead links, so they are still to be checked in a browser. Cambridge Core, Elsevier, Springer, Nature, JSTOR and scientificamerican.com returned 200. Archive.org records were checked through the metadata API and their pages (200). Where a quotation's wording matters, it was confirmed with archive.org full-text search, restricted to that item. SEP entries were fetched live: authors, dates, the cited passages and the bibliography. Wikipedia articles were checked by title through the en.wikipedia API, with redirects followed. Person pages were checked by `ls docs/positioning/persons/`.

**Form.** As on the pages: `- <span id="surname-year"></span>**Surname, First**, Co-author (year). [Title](link). *Venue* vol(issue): pages.` A Wikipedia or person link goes on the author's name. Article titles are in sentence case, book titles italic. A DOI that contains parentheses is percent-encoded (`%28`, `%29`); the encoded forms resolve [C]. Anchors use the year of the original publication, with the translation named in the entry: `saussure-1916`, `hanslick-1854`, `dahlhaus-1978`. A blocks list only the new entries, to be merged into the page's existing list.

---

## 1. Language (index.md, landing)

Works cited here:
- Von Frisch's Nobel lecture, cited by title and year: "[Karl von Frisch](wiki) titled his Nobel lecture 'Decoding the Language of the Bee' (1973)".
- Shannon "found written English about half redundant". This is Shannon 1948 ("The redundancy of ordinary English … is roughly 50%"). [C], archive.org full text of the 1949 Shannon and Weaver book, `mathematicaltheo00shan`. The Shannon person page already states it ("English has roughly 50% redundancy"), so the link there reads as a pointer.
- "Kolchinsky and Wolpert's semantic information". Both have person pages, and their 2018 paper is treated there, so this is a pointer too.

The rest are labels or pointers (Hockett, Weaver, Lewis, Skyrms in the summaries; "told under" links).

**Options (landing rule: no headings).**
- (a) **No References here (proposed).** Keep the von Frisch sentence as an illustration of how the word is used, with its Wikipedia link; the lecture's entry lives on *Animal communication*. Shannon and Kolchinsky/Wolpert stay pointers.
- (b) A one-entry References list. It would bring a heading onto the landing just for von Frisch.

## 2. What makes a language

```
- <span id="christiansen-2016"></span>**[Christiansen, Morten H.](https://en.wikipedia.org/wiki/Morten_H._Christiansen)** and [Nick Chater](https://en.wikipedia.org/wiki/Nick_Chater) (2016). [The Now-or-Never bottleneck: a fundamental constraint on language](https://doi.org/10.1017/S0140525X1500031X). *Behavioral and Brain Sciences* 39: e62.
- <span id="dingemanse-2015"></span>**[Dingemanse, Mark](https://en.wikipedia.org/wiki/Mark_Dingemanse)**, and colleagues (2015). [Arbitrariness, iconicity, and systematicity in language](https://doi.org/10.1016/j.tics.2015.07.013). *Trends in Cognitive Sciences* 19(10): 603–615.
- <span id="hauser-2002"></span>**[Hauser, Marc D.](https://en.wikipedia.org/wiki/Marc_Hauser)**, [Noam Chomsky](/positioning/persons/c/chomsky/) and [W. Tecumseh Fitch](https://en.wikipedia.org/wiki/W._Tecumseh_Fitch) (2002). [The faculty of language: what is it, who has it, and how did it evolve?](https://doi.org/10.1126/science.298.5598.1569) *Science* 298(5598): 1569–1579.
- <span id="hockett-1958"></span>**[Hockett, Charles F.](https://en.wikipedia.org/wiki/Charles_F._Hockett)** (1958). [*A Course in Modern Linguistics*](https://archive.org/details/courseinmodernli0000hock). New York: Macmillan.
- <span id="hockett-1960"></span>**[Hockett, Charles F.](https://en.wikipedia.org/wiki/Charles_F._Hockett)** (1960). [The origin of speech](https://doi.org/10.1038/scientificamerican0960-88). *Scientific American* 203(3): 88–96.
- <span id="levelt-1981"></span>**[Levelt, Willem J. M.](https://en.wikipedia.org/wiki/Willem_Levelt)** (1981). [The speaker's linearization problem](https://doi.org/10.1098/rstb.1981.0142). *Philosophical Transactions of the Royal Society of London B* 295(1077): 305–315.
- <span id="martinet-1960"></span>**[Martinet, André](https://en.wikipedia.org/wiki/Andr%C3%A9_Martinet)** (1960). [*Éléments de linguistique générale*](https://archive.org/details/elementsdelingui0000andr). Paris: Armand Colin (revised edition 1980).
- <span id="sandler-2011"></span>**[Sandler, Wendy](https://en.wikipedia.org/wiki/Wendy_Sandler)**, [Mark Aronoff](https://en.wikipedia.org/wiki/Mark_Aronoff), [Irit Meir](https://en.wikipedia.org/wiki/Irit_Meir) and [Carol Padden](https://en.wikipedia.org/wiki/Carol_Padden) (2011). [The gradual emergence of phonological form in a new language](https://doi.org/10.1007/s11049-011-9128-2). *Natural Language & Linguistic Theory* 29(2): 503–543.
- <span id="saussure-1916"></span>**[Saussure, Ferdinand de](/positioning/persons/s/saussure/)** (1916). [*Course in General Linguistics*](https://archive.org/details/courseingenerall00saus), tr. Wade Baskin. New York: Philosophical Library, 1959.
- <span id="senghas-2004"></span>**[Senghas, Ann](https://en.wikipedia.org/wiki/Ann_Senghas)**, [Sotaro Kita](https://en.wikipedia.org/wiki/Sotaro_Kita) and [Aslı Özyürek](https://en.wikipedia.org/wiki/Asl%C4%B1_%C3%96zy%C3%BCrek) (2004). [Children creating core properties of language: evidence from an emerging sign language in Nicaragua](https://doi.org/10.1126/science.1100199). *Science* 305(5691): 1779–1782.
- <span id="stokoe-1960"></span>**[Stokoe, William C.](https://en.wikipedia.org/wiki/William_Stokoe)** (1960). [Sign Language Structure: An Outline of the Visual Communication Systems of the American Deaf](https://doi.org/10.1093/deafed/eni001). *Studies in Linguistics, Occasional Papers* 8; reprinted in *Journal of Deaf Studies and Deaf Education* 10(1) (2005): 3–37.
```

| Anchor | Fragment now → replacement | Check |
|---|---|---|
| hockett-1958 | `[Charles Hockett](https://en.wikipedia.org/wiki/Charles_F._Hockett) first named seven` → `[Charles Hockett](#hockett-1958) first named seven` | [C] archive.org 200; full text has "bee dancing has no duality" |
| hockett-1960 | `In "The Origin of Speech" (1960)` → `In ["The Origin of Speech"](#hockett-1960) (1960)` | [C] Crossref; scientificamerican.com 200 |
| sandler-2011 | `[Wendy Sandler](https://en.wikipedia.org/wiki/Wendy_Sandler) and colleagues (2011) note` → `[Wendy Sandler and colleagues](#sandler-2011) (2011) note` | [C] Crossref; Springer 200 |
| sandler-2011 | `(Sandler, [Aronoff](…), [Meir](…) and [Padden](…), 2011)` → `([Sandler, Aronoff, Meir and Padden](#sandler-2011), 2011)`. The three Wikipedia links move into the entry. | as above |
| martinet-1960 | `[André Martinet](https://en.wikipedia.org/wiki/Andr%C3%A9_Martinet) made two features definitional` → `[André Martinet](#martinet-1960) made…`. Option: `(*Éléments de linguistique générale*, §1-14)` → `(*Éléments de linguistique générale*, 1960, §1-14)` (the "How it is written" rule asks for the year). | [C] archive.org 200; the definition's wording "doublement articulé et de manifestation vocale" is in the full text of the 1965 and 1967 printings. Edition: see flags |
| hauser-2002 | `[Marc Hauser](…), [Noam Chomsky](/positioning/persons/c/chomsky/) and [Tecumseh Fitch](…) (2002)` → `[Marc Hauser, Noam Chomsky and Tecumseh Fitch](#hauser-2002) (2002)`. Chomsky needs no other link: the same paragraph points to `nativism`. | [C] Crossref; science.org bot wall |
| saussure-1916 | `was [Saussure](/positioning/persons/s/saussure/)'s second principle` → `was [Saussure](#saussure-1916)'s second principle` | [C] archive.org 200; full text "the whole mechanism of language depends upon it" |
| levelt-1981 | `[Willem Levelt](https://en.wikipedia.org/wiki/Willem_Levelt) (1981) moved the line` → `[Willem Levelt](#levelt-1981) (1981) moved the line` | [C] Crossref; Royal Society bot wall |
| stokoe-1960, sandler-2011 | `[William Stokoe](https://en.wikipedia.org/wiki/William_Stokoe) showed in 1960, as Sandler and colleagues put it,` → `[William Stokoe](#stokoe-1960) showed in 1960, as [Sandler and colleagues](#sandler-2011) put it,` | [C] Crossref for the 2005 reprint (JDSDE 10(1): 3–37); OUP bot wall. The 1960 series details are [U] |
| senghas-2004 | `[Ann Senghas](https://en.wikipedia.org/wiki/Ann_Senghas) and colleagues (2004)` → `[Ann Senghas and colleagues](#senghas-2004) (2004)`. Optional: `(as Loos and colleagues report it)` → `(as [Loos and colleagues](#loos-2022) report it)` | [C] Crossref; science.org bot wall |
| christiansen-2016 | `[Morten Christiansen](…) and [Nick Chater](…) (2016)` → `[Morten Christiansen and Nick Chater](#christiansen-2016) (2016)` | [C] Crossref (e62, online 2015); Cambridge 200 |
| vigliocco-2014 (exists) | `(Vigliocco, Perniss and Vinson, 2014)` → `([Vigliocco, Perniss and Vinson](#vigliocco-2014), 2014)` | n/a |
| dingemanse-2015 | `([Dingemanse](https://en.wikipedia.org/wiki/Mark_Dingemanse) and colleagues, 2015)` → `([Dingemanse and colleagues](#dingemanse-2015), 2015)` | [C] Crossref (five authors); Elsevier 200 |

Stays as it is: the Hjelmslev link (see flags); "Martinet grounded it the same way"; the closing feature list; "Sandler and colleagues count…" in the last paragraph. These are repeat mentions, and linking them is optional.

Wikipedia [C], with the right person in each case: Kita ("Japanese psycholinguist"), Özyürek ("Turkish cognitive scientist"). Dingemanse's co-authors Blasi, Lupyan and Monaghan have no article [C]. They are not named in the text, so the entry gives "and colleagues".

**Flags.**
- **Martinet edition.** The research note quoted the "nouvelle édition remaniée" of 1980. I cannot tell which archive.org item that was. Item `lmentsdelinguist0000andr` (a 1982 Colin printing) is not full-text indexed [C, search returned 0]. The proposed link goes to `elementsdelingui0000andr` (Colin, 1967): its full text carries the §1-14 definition word for word, and a "Préface à la nouvelle édition" [C]. The alternative is to link the 1982 item. The first edition year, 1960, is [U] (memory). This closes the old open check only in part.
- **Hjelmslev**: "[Hjelmslev](wiki)'s account … is told under [semiotics]". The idea comes from a work (*Prolegomena*, 1943), but the sentence is a pointer to the subject that tells it. Proposed: keep it as it is.

## 3. Animal communication

```
- <span id="gould-1976"></span>**[Gould, James L.](https://en.wikipedia.org/wiki/James_L._Gould)** (1976). [The dance-language controversy](https://doi.org/10.1086/409309). *Quarterly Review of Biology* 51(2): 211–244.
- <span id="hockett-1958"></span>**[Hockett, Charles F.](https://en.wikipedia.org/wiki/Charles_F._Hockett)** (1958). [*A Course in Modern Linguistics*](https://archive.org/details/courseinmodernli0000hock). New York: Macmillan.
- <span id="von-frisch-1973"></span>**[von Frisch, Karl](https://en.wikipedia.org/wiki/Karl_von_Frisch)** (1973). [Decoding the language of the bee](https://www.nobelprize.org/prizes/medicine/1973/frisch/lecture/). Nobel lecture, 12 December 1973; printed in *Science* 185(4152) (1974): 663–668.
```
Optional (judgement, below):
```
- <span id="sebeok-1980"></span>**[Sebeok, Thomas A.](/positioning/persons/s/sebeok/)** and Jean Umiker-Sebeok (eds) (1980). [*Speaking of Apes: A Critical Anthology of Two-Way Communication with Man*](https://archive.org/details/isbn_0306402793). New York: Plenum Press.
- <span id="tomasello-2008"></span>**[Tomasello, Michael](/positioning/persons/t/tomasello/)** (2008). [*Origins of Human Communication*](https://doi.org/10.7551/mitpress/7551.001.0001). Cambridge, MA: MIT Press.
```
Sorting puts `von-frisch-1973` under V, after Townsend and before Wang, as with `von-hippel` in the first round.

| Anchor | Fragment now → replacement | Check |
|---|---|---|
| von-frisch-1973 | `[Karl von Frisch](https://en.wikipedia.org/wiki/Karl_von_Frisch) titled his Nobel lecture` → `[Karl von Frisch](#von-frisch-1973) titled his Nobel lecture` | [C] nobelprize.org lecture page 200: title, "held on 12 December 1973"; lecture PDF (`/uploads/2018/06/frisch-lecture.pdf`) 200; *Science* reprint per Crossref |
| von-frisch-1973 | optional: `Von Frisch described the dances from the 1920s` → `[Von Frisch](#von-frisch-1973) described…`. The section's two quotations, the dates and the scent channel all come from the lecture. | [C] in the earlier notes (VF) |
| hockett-1958 | `[Charles Hockett](https://en.wikipedia.org/wiki/Charles_F._Hockett) counted the dance productive` → `[Charles Hockett](#hockett-1958) counted…` | [C] full text "has no duality" |
| gould-1976 | `[James Gould](https://en.wikipedia.org/wiki/James_L._Gould)'s experiments in the 1970s` → `[James Gould](#gould-1976)'s experiments…` | [C] Crossref; Chicago bot wall. **Title:** Crossref gives "The Dance-Language Controversy". The animal note's "Honey bee recruitment: the dance-language controversy" is the 1975 *Science* paper's title. Name trap: `persons/g/gould` is Stephen Jay Gould |
| sebeok-1980 (option) | `drew Sebeok's objection that the animals might be reading unwitting cues` → `drew [Sebeok](#sebeok-1980)'s objection…`. Or, as a pointer: `[Sebeok](/positioning/persons/s/sebeok/)'s objection`, since the Sebeok page tells it ("Against ape language", Clever Hans) | [C] archive.org metadata (Plenum 1980; editors Sebeok and Umiker-Sebeok); full text discusses Clever Hans. Which chapter carries Sebeok's own objection is [U] |
| tomasello-2008 (option) | `On Tomasello's account, what apes do not do` → `On [Tomasello](#tomasello-2008)'s account…`. Or a pointer: the Tomasello page lists *Origins of Human Communication* (2008) for pointing and cooperative communication | [C] Crossref; MIT bot wall |

Stays as it is: Sebeok and Tomasello in the opening paragraph (pointers), the Maynard Smith pointer, Project CETI and David Gruber (labels), the repeat Hockett mention in the duality section, Bolhuis's second mention.

**Flags.**
- **Marler.** "[Peter Marler](wiki)'s terms, as [Berwick and colleagues](#berwick-2011) report them". The terms come from Marler 1977, "The structure of animal communication sounds", in Bullock (ed.), *Recognition of Complex Acoustic Signals*, pp. 17–35 (Berwick ref. 28, [C] in the animal note). No online copy was found (animal note), and the page cites the terms through Berwick. Proposed: keep Marler as a Wikipedia label. The alternative is an entry for Marler 1977 with no link to the work.
- **The Nobel lecture's delivery.** The nobelprize.org page says the lecture was given by Professor Otto von Frisch because Karl von Frisch "was unable to be present" [C]. "Titled his Nobel lecture" still holds. This is detail, so no change.

## 4. Signals and codes

```
- <span id="artiga-2024"></span>**Artiga, Marc** (2024). [Biological information](https://plato.stanford.edu/entries/information-biological/). *Stanford Encyclopedia of Philosophy* (first published 19 July 2024).
- <span id="carnap-1952"></span>**[Carnap, Rudolf](/positioning/persons/c/carnap/)** and [Yehoshua Bar-Hillel](https://en.wikipedia.org/wiki/Yehoshua_Bar-Hillel) (1952). [An outline of a theory of semantic information](https://dspace.mit.edu/handle/1721.1/4821). Technical Report 247, Research Laboratory of Electronics, Massachusetts Institute of Technology.
- <span id="crick-1968"></span>**[Crick, Francis H. C.](/positioning/persons/c/crick/)** (1968). [The origin of the genetic code](https://doi.org/10.1016/0022-2836%2868%2990392-6). *Journal of Molecular Biology* 38(3): 367–379.
- <span id="dawkins-1978"></span>**[Dawkins, Richard](/positioning/persons/d/dawkins/)** and [John R. Krebs](https://en.wikipedia.org/wiki/John_Krebs,_Baron_Krebs) (1978). [Animal signals: information or manipulation?](https://archive.org/details/behaviouralecolo0000unse_y7f3) In John R. Krebs and Nicholas B. Davies (eds), *Behavioural Ecology: An Evolutionary Approach*, 282–309. Sunderland, MA: Sinauer Associates.
- <span id="dretske-1981"></span>**[Dretske, Fred I.](https://en.wikipedia.org/wiki/Fred_Dretske)** (1981). [*Knowledge and the Flow of Information*](https://archive.org/details/knowledgeflowofi0000dret). Cambridge, MA: MIT Press.
- <span id="godfrey-smith-2000a"></span>**[Godfrey-Smith, Peter](/positioning/persons/g/godfrey-smith/)** (2000a). [Information, arbitrariness, and selection: comments on Maynard Smith](https://doi.org/10.1086/392770). *Philosophy of Science* 67(2): 202–207.
- <span id="godfrey-smith-2000b"></span>**[Godfrey-Smith, Peter](/positioning/persons/g/godfrey-smith/)** (2000b). [On the theoretical role of "genetic coding"](https://doi.org/10.1086/392760). *Philosophy of Science* 67(1): 26–44.
- <span id="godfrey-smith-2011"></span>**[Godfrey-Smith, Peter](/positioning/persons/g/godfrey-smith/)** (2011). [Review of *Signals: Evolution, Learning, and Information*, by Brian Skyrms](https://doi.org/10.1093/mind/fzs002). *Mind* 120(480): 1288–1297.
- <span id="godfrey-smith-2014"></span>**[Godfrey-Smith, Peter](/positioning/persons/g/godfrey-smith/)** (2014). [Sender–receiver systems within and between organisms](https://doi.org/10.1086/677686). *Philosophy of Science* 81(5): 866–878.
- <span id="kolchinsky-2018"></span>**[Kolchinsky, Artemy](/positioning/persons/k/kolchinsky/)** and [David H. Wolpert](/positioning/persons/w/wolpert/) (2018). [Semantic information, autonomous agency and non-equilibrium statistical physics](https://doi.org/10.1098/rsfs.2018.0041). *Interface Focus* 8(6): 20180041.
- <span id="lewis-1969"></span>**[Lewis, David](https://en.wikipedia.org/wiki/David_Lewis_%28philosopher%29)** (1969). [*Convention: A Philosophical Study*](https://archive.org/details/conventionphilos0000unse). Cambridge, MA: Harvard University Press.
- <span id="maynard-smith-2000"></span>**[Maynard Smith, John](/positioning/persons/m/maynard-smith/)** (2000). [The concept of information in biology](https://doi.org/10.1086/392768). *Philosophy of Science* 67(2): 177–194.
- <span id="millikan-1984"></span>**[Millikan, Ruth Garrett](https://en.wikipedia.org/wiki/Ruth_Millikan)** (1984). [*Language, Thought, and Other Biological Categories: New Foundations for Realism*](https://doi.org/10.7551/mitpress/4124.001.0001). Cambridge, MA: MIT Press.
- <span id="rescorla-2024"></span>**Rescorla, Michael** (2024). [Convention](https://plato.stanford.edu/entries/convention/). *Stanford Encyclopedia of Philosophy* (first published 6 September 2007; substantive revision 22 February 2024).
- <span id="sarkar-2000"></span>**[Sarkar, Sahotra](https://en.wikipedia.org/wiki/Sahotra_Sarkar)** (2000). [Information in genetics and developmental biology: comments on Maynard Smith](https://doi.org/10.1086/392771). *Philosophy of Science* 67(2): 208–213.
- <span id="sequoiah-grayson-2022"></span>**Sequoiah-Grayson, Sebastian** and [Luciano Floridi](https://en.wikipedia.org/wiki/Luciano_Floridi) (2022). [Semantic conceptions of information](https://plato.stanford.edu/entries/information-semantic/). *Stanford Encyclopedia of Philosophy* (first published 5 October 2005; substantive revision 14 January 2022).
- <span id="shannon-1948"></span>**[Shannon, Claude E.](/positioning/persons/s/shannon/)** (1948). [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal* 27(3): 379–423 and 27(4): 623–656.
- <span id="skyrms-1996"></span>**[Skyrms, Brian](https://en.wikipedia.org/wiki/Brian_Skyrms)** (1996). [*Evolution of the Social Contract*](https://doi.org/10.1017/CBO9780511806308). Cambridge: Cambridge University Press.
- <span id="skyrms-2010"></span>**[Skyrms, Brian](https://en.wikipedia.org/wiki/Brian_Skyrms)** (2010). [*Signals: Evolution, Learning, and Information*](https://doi.org/10.1093/acprof:oso/9780199580828.001.0001). Oxford: Oxford University Press.
- <span id="tkacik-2016"></span>**[Tkačik, Gašper](https://en.wikipedia.org/wiki/Ga%C5%A1per_Tka%C4%8Dik)** and [William Bialek](https://en.wikipedia.org/wiki/William_Bialek) (2016). [Information processing in living systems](https://doi.org/10.1146/annurev-conmatphys-031214-014803). *Annual Review of Condensed Matter Physics* 7: 89–117.
- <span id="weaver-1949"></span>**[Weaver, Warren](https://en.wikipedia.org/wiki/Warren_Weaver)** (1949). [Recent contributions to the mathematical theory of communication](https://archive.org/details/mathematicaltheo00shan). In Claude E. Shannon and Warren Weaver, *The Mathematical Theory of Communication*. Urbana: University of Illinois Press.
```
Optional (Schiffer and Hawthorne; judgement, below):
```
- <span id="hawthorne-1990"></span>**[Hawthorne, John](https://en.wikipedia.org/wiki/John_Hawthorne)** (1990). [A note on "Languages and Language"](https://doi.org/10.1080/00048409012340233). *Australasian Journal of Philosophy* 68(1): 116–118.
- <span id="schiffer-1993"></span>**[Schiffer, Stephen](https://en.wikipedia.org/wiki/Stephen_Schiffer)** (1993). [Actual-language relations](https://doi.org/10.2307/2214124). *Philosophical Perspectives* 7: 231–258.
```

| Anchor | Fragment now → replacement | Check |
|---|---|---|
| godfrey-smith-2011 | `[Peter Godfrey-Smith](/positioning/persons/g/godfrey-smith/) gives the sender–receiver framework` → `[Peter Godfrey-Smith](#godfrey-smith-2011) gives…`. "Shannon (1948) and Lewis (1969)" is inside the quotation, so it stays. | [C] Crossref (print 2011, online 2012); OUP bot wall. The quotations are [C] in the signals note (PGS) |
| shannon-1948 | `In [Shannon](/positioning/persons/s/shannon/)'s theory` → `In [Shannon](#shannon-1948)'s theory` | [C] Crossref, both parts; IEEE 202. Both quotations are also in the full text of the 1949 book ("selected from a set of possible messages"; "semantic aspects of communication are irrelevant") |
| weaver-1949 | `[Warren Weaver](https://en.wikipedia.org/wiki/Warren_Weaver)'s introduction to the 1949 book` → `[Warren Weaver](#weaver-1949)'s introduction…`. See flag on "introduction". | [C] archive.org 200; full text: the title, "information must not be confused with meaning", "semantic receiver … a second decoding" |
| lewis-1969, rescorla-2024 | `[David Lewis](https://en.wikipedia.org/wiki/David_Lewis_%28philosopher%29)'s *Convention* (1969) gives, in the words of the *Stanford Encyclopedia*'s entry on convention,` → `[David Lewis](#lewis-1969)'s *Convention* (1969) gives, in the words of the *Stanford Encyclopedia*'s [entry on convention](#rescorla-2024),` | [C] archive.org 200 (Harvard 1969); SEP: author Michael Rescorla, dates as in the entry |
| godfrey-smith-2011 | `Godfrey-Smith adds that Lewis` → `[Godfrey-Smith](#godfrey-smith-2011) adds…` | as above |
| skyrms-2010 | `[Brian Skyrms](https://en.wikipedia.org/wiki/Brian_Skyrms) (*Signals*, 2010)` → `[Brian Skyrms](#skyrms-2010) (*Signals*, 2010)` | [C] Crossref; OUP bot wall |
| artiga-2024 | `in the words of the encyclopedia's entry on biological information,` → `…the encyclopedia's [entry on biological information](#artiga-2024),` (first mention; later mentions optional) | [C] SEP: author Marc Artiga, first published 19 July 2024 |
| skyrms-1996 | `Which system wins, Skyrms had written in 1996,` → `Which system wins, [Skyrms](#skyrms-1996) had written in 1996,` | [C] Crossref; Cambridge 200. The quotation is at p. 93, as SEP-CV gives it [C] |
| godfrey-smith-2011 | `Godfrey-Smith's review finds` → `[Godfrey-Smith's review](#godfrey-smith-2011) finds` | as above |
| dawkins-1978 | `[Richard Dawkins](/positioning/persons/d/dawkins/) and [John Krebs](https://en.wikipedia.org/wiki/John_Krebs,_Baron_Krebs) (1978)` → `[Richard Dawkins and John Krebs](#dawkins-1978) (1978)` | [C] archive.org 200 (Sinauer 1978); full text "result of selection to influence the sense organs of another animal". Chapter and pages from the SEP-B bibliography [C] |
| dretske-1981 | `[Fred Dretske](https://en.wikipedia.org/wiki/Fred_Dretske) (1981)` → `[Fred Dretske](#dretske-1981) (1981)` | [C] archive.org 200 (MIT 1981); SEP-SI bibliography |
| millikan-1984 | `[Ruth Millikan](https://en.wikipedia.org/wiki/Ruth_Millikan) (1984)` → `[Ruth Millikan](#millikan-1984) (1984)` | [C] Crossref; MIT bot wall |
| godfrey-smith-2011 | `Godfrey-Smith counts both as a "second generation"` → `[Godfrey-Smith](#godfrey-smith-2011) counts…` | as above |
| carnap-1952, sequoiah-grayson-2022 | `[Yehoshua Bar-Hillel](…) and [Rudolf Carnap](/positioning/persons/c/carnap/) (1952)` → `[Yehoshua Bar-Hillel and Rudolf Carnap](#carnap-1952) (1952)`; `the encyclopedia's entry on semantic conceptions of information` → `…[entry on semantic conceptions of information](#sequoiah-grayson-2022)` | SEP-SI bibliography and its "available online" link to dspace [C]. dspace answers scripts with 405 (human verification, as in the signals note), so check it in a browser. SEP-SI authors: Sequoiah-Grayson and Floridi [C] |
| kolchinsky-2018 | `([Kolchinsky](/positioning/persons/k/kolchinsky/) and [Wolpert](/positioning/persons/w/wolpert/))` → `([Kolchinsky and Wolpert](#kolchinsky-2018), 2018)` | [C] Crossref; Royal Society bot wall |
| tkacik-2016 | `[Gašper Tkačik](…) and [William Bialek](…) write that` → `[Gašper Tkačik and William Bialek](#tkacik-2016) write (2016) that` | [C] Crossref, which **closes the signals note's [U]** (ARCMP 7: 89–117). Annual Reviews bot wall |
| godfrey-smith-2014 | `It reports Godfrey-Smith (2014) warning` → `It reports [Godfrey-Smith](#godfrey-smith-2014) (2014) warning` | [C] Crossref; Cambridge 200. SEP-B's only Godfrey-Smith 2014 item is this paper [C] |
| sarkar-2000 | `instrumentalism ([Sarkar](https://en.wikipedia.org/wiki/Sahotra_Sarkar))` → `instrumentalism ([Sarkar](#sarkar-2000), 2000)` | [C] SEP-B: "(e.g., Sarkar 2000)" for instrumentalism; Crossref; Cambridge 200 |
| maynard-smith-2000 | `Maynard Smith read it semiotically (2000)` → `[Maynard Smith](#maynard-smith-2000) read it semiotically (2000)`. The pointer "told under [John Maynard Smith]" stays. | [C] Crossref (which inverts the name as "Smith, John Maynard"); Cambridge 200 |
| crick-1968 | `[Crick](/positioning/persons/c/crick/)'s "frozen accident"` → `[Crick](#crick-1968)'s "frozen accident"` (or keep it as a pointer: the Crick page tells "the frozen-accident hypothesis (1968)") | [C] Crossref; Elsevier 200. The phrase in Crick's text is [U] (no abstract online); the page quotes it as SEP-B relates it |
| godfrey-smith-2000a | `Godfrey-Smith's comments on Maynard Smith raised the worry` → `[Godfrey-Smith's comments on Maynard Smith](#godfrey-smith-2000a) raised the worry` | [C] Crossref; Cambridge 200 |
| godfrey-smith-2000b | `in a paper of the same year (2000) he held` → `in [a paper of the same year](#godfrey-smith-2000b) (2000) he held` | [C] Crossref; Cambridge 200 |
| godfrey-smith-2014 | `Godfrey-Smith later read the genome as` → `[Godfrey-Smith](#godfrey-smith-2014) later read…` | as above |

Stays as it is: "told under [John Maynard Smith]" (a pointer); [Barbieri]'s mechanical code biology (a label in the biosemiotics sentence: no work named, and the subject holds the dispute); "Shannon (1948) and Lewis (1969)" inside the quotation.

**Flags.**
- **Schiffer and Hawthorne (judgement).** SEP-CV §7.2.2 ascribes the productivity objection to "Stephen Schiffer (1993, 2006), John Hawthorne (1990, 1993), and many other philosophers" [C]. The words the page quotes ("a potential infinity…", "the conventional link between words and their meanings") are Rescorla's, not theirs [C]. Options: (a) keep their Wikipedia links as labels, since the work is the SEP entry, which is linked on "the entry on convention"; (b) the two entries above, for the first work the SEP names for each, so that `[Schiffer](#schiffer-1993) and [Hawthorne](#hawthorne-1990)`. I propose (a), since the page reports the objection through the entry. Crossref and doi.org are [C] for both; JSTOR returns 200, Taylor & Francis has a bot wall.
- **"Weaver's introduction to the 1949 book".** In the 1949 Illinois printing, the contents line reads "…Claude E. Shannon, Bell Telephone Laboratories Recent Contributions to the Mathematical Theory of Communication … 94 Warren Weaver". On that reading Weaver's essay comes after Shannon's paper. In the 1964 printing it comes first [C, archive.org full text of both items; the page order is read from the contents line, not seen]. Option: "Weaver's essay in the 1949 book". Worth a browser look before changing.
- **Author order.** The page says "Bar-Hillel and Carnap"; the report lists Carnap first (SEP-SI bibliography) [C]. The anchor follows the work (`carnap-1952`). The text may keep its order, since the entry names both.
- **Tkačik and Bialek wording.** The quotation was checked in arXiv v1 (signals note), and the entry links the journal version, whose wording is [U]. Alternative link: https://arxiv.org/abs/1412.8752.
- **Crick.** He has a person page that tells the hypothesis, so a pointer is defensible. The entry is proposed because the page quotes the phrase.

## 5. Music and meaning (index.md, landing)

Hanslick, Kivy, Jerrold Levinson, Meyer and Huron appear only as labels in the summaries. No References are needed. (The first round's optional internal link for "Hanslick's" is still open.)

## 6. Formalism and expression (new References section)

```
## References

- <span id="cooke-1959"></span>**[Cooke, Deryck](https://en.wikipedia.org/wiki/Deryck_Cooke)** (1959). [*The Language of Music*](https://archive.org/details/languageofmusic0000cook_q0c2). London: Oxford University Press.
- <span id="dahlhaus-1978"></span>**[Dahlhaus, Carl](https://en.wikipedia.org/wiki/Carl_Dahlhaus)** (1978). *Die Idee der absoluten Musik*. Kassel: Bärenreiter. English: [*The Idea of Absolute Music*](https://archive.org/details/ideaofabsolutemu0000dahl), tr. Roger Lustig. Chicago: University of Chicago Press, 1989.
- <span id="hanslick-1854"></span>**[Hanslick, Eduard](/positioning/persons/h/hanslick/)** (1854). [*Vom Musikalisch-Schönen: Ein Beitrag zur Revision der Ästhetik der Tonkunst*](https://archive.org/details/VomMusikalischSchnen1tea1854). Leipzig: Rudolph Weigel. English: *On the Musically Beautiful*, tr. Geoffrey Payzant. Indianapolis: Hackett, 1986.
- <span id="kivy-1980"></span>**[Kivy, Peter](https://en.wikipedia.org/wiki/Peter_Kivy)** (1980). [*The Corded Shell: Reflections on Musical Expression*](https://archive.org/details/cordedshellrefle0000kivy). Princeton: Princeton University Press.
- <span id="kivy-1990"></span>**[Kivy, Peter](https://en.wikipedia.org/wiki/Peter_Kivy)** (1990). [*Music Alone: Philosophical Reflections on the Purely Musical Experience*](https://archive.org/details/musicalonephilos00kivy). Ithaca, NY: Cornell University Press.
- <span id="langer-1942"></span>**[Langer, Susanne K.](/positioning/persons/l/langer/)** (1942). [*Philosophy in a New Key: A Study in the Symbolism of Reason, Rite, and Art*](https://archive.org/details/philosophyinnewk0000susa_o2s9). Cambridge, MA: Harvard University Press.
- <span id="langer-1953"></span>**[Langer, Susanne K.](/positioning/persons/l/langer/)** (1953). [*Feeling and Form: A Theory of Art*](https://archive.org/details/feelingform00susa). New York: Charles Scribner's Sons.
- <span id="levinson-1996"></span>**[Levinson, Jerrold](https://en.wikipedia.org/wiki/Jerrold_Levinson)** (1996). [Musical expressiveness](https://archive.org/details/pleasuresofaesth00levi). In *The Pleasures of Aesthetics: Philosophical Essays*. Ithaca, NY: Cornell University Press.
- <span id="levinson-1997"></span>**[Levinson, Jerrold](https://en.wikipedia.org/wiki/Jerrold_Levinson)** (1997). [*Music in the Moment*](https://archive.org/details/musicinmoment0000levi). Ithaca, NY: Cornell University Press.
- <span id="meyer-1956"></span>**[Meyer, Leonard B.](https://en.wikipedia.org/wiki/Leonard_B._Meyer)** (1956). [*Emotion and Meaning in Music*](https://archive.org/details/emotionmeaningin0000meye). Chicago: University of Chicago Press.
```

| Anchor | Fragment now → replacement | Check |
|---|---|---|
| hanslick-1854 | `[Eduard Hanslick](/positioning/persons/h/hanslick/) gave it its founding statement in *On the Musically Beautiful* (1854)` → `[Eduard Hanslick](#hanslick-1854) gave…`. "with Hanslick as critic" later stays as a label. | [C] archive.org 200; metadata "Leipzig, 1. Auflg. 1854 bei Rudolph Weigel", public-domain mark. The full text is not indexed (Fraktur), so "tönend bewegte Formen" was not searched. Payzant and Hackett 1986 are [U] (memory) |
| kivy-1980, kivy-1990 | `the philosopher [Peter Kivy](https://en.wikipedia.org/wiki/Peter_Kivy) renewed formalism in the analytic key` → `the philosopher [Peter Kivy](#kivy-1990) renewed formalism in the analytic key`. Add the works: "… a heard *contour* ([*The Corded Shell*](#kivy-1980), 1980)" and "renewed formalism (*[Music Alone](#kivy-1990)*, 1990)" | [C] archive.org 200 for both; *Corded Shell* full text has "the contour theory" / "CONTOUR AND CONVENTION". Which book the page's formalism sentence rests on is my reading [U] |
| cooke-1959 | `[Deryck Cooke](https://en.wikipedia.org/wiki/Deryck_Cooke)'s *The Language of Music* (1959)` → `[Deryck Cooke](#cooke-1959)'s *The Language of Music* (1959)` | [C] archive.org 200 (OUP 1959) |
| levinson-1996, levinson-1997 | `[Jerrold Levinson](https://en.wikipedia.org/wiki/Jerrold_Levinson) has argued that music's expressiveness is heard as the utterance of an imagined *persona*` → `[Jerrold Levinson](#levinson-1996) has argued (1996) that…`; `…following it moment to moment` → `…following it moment to moment ([*Music in the Moment*](#levinson-1997), 1997)` | [C] archive.org 200 for both; *Pleasures* full text has the essay "Musical Expressiveness" and the work's "persona". The essay's page range is [U], so the entry gives none |
| langer-1953, langer-1942 | `[Susanne Langer](/positioning/persons/l/langer/), building on…` → `[Susanne Langer](#langer-1953), building on…`, and give the works: "a *presentational symbol*" and "*unconsummated* symbol" ([1942](#langer-1942)); "tonal analogue of emotive life" ([1953](#langer-1953)) | [C] archive.org full text: *Feeling and Form* (1953): "Music is a tonal analogue of emotive life"; *Philosophy in a New Key* (1942, Harvard): "music an unconsummated symbol". **Quotation fix below** |
| meyer-1956 | `[Leonard B. Meyer](https://en.wikipedia.org/wiki/Leonard_B._Meyer) drew two distinctions` → `[Leonard B. Meyer](#meyer-1956) drew two distinctions` | [C] archive.org 200 (Chicago 1956). The quotations are [C] in the music note's cold check (1962 printing, `emotionmeaningin00meye`) |
| dahlhaus-1978 | `[Carl Dahlhaus](https://en.wikipedia.org/wiki/Carl_Dahlhaus), in *The Idea of Absolute Music*,` → `[Carl Dahlhaus](#dahlhaus-1978), in *The Idea of Absolute Music* (1978),` | [C] archive.org 200 (Chicago 1989; "Translation of: Die Idee der absoluten Musik"). Bärenreiter 1978 and the translator, Roger Lustig, are [C as stated on de/en Wikipedia] |

Stays as it is: Cassirer and symbolic forms (pointers); Brahms, Liszt and Berlioz (labels); Wagner (see flags).

**Flags.**
- **Langer quotation, must fix.** The source reads "Music is *a* tonal analogue of emotive life" [C, `feelingform00susa` full text]. The page has "the tonal analogue of emotive life" inside the quotation marks. Fix: `"a tonal analogue of emotive life"`, or take "the" out of the quotation. **Ripple:** `docs/positioning/persons/l/langer.md` line 26 has the same "the" ("Music she called "the tonal analogue of emotive life"").
- **Floating attributions on this page.** Both need a source or rewording under "How it is written": Cooke's claim "widely judged to overreach" has no critic named, and Wagner "held that music reaches a limit and must hand over to the word" names no work (*Oper und Drama*, 1851, is the likely one [U]). Neither is a References item until it is sourced. Proposed: leave Wagner as a label in the composers' list, and send Cooke's reception to the queue.
- **A References heading on this page** is new: the first round found "no Sources needed" here, because every name had a direct link.

## 7. Expectation, prediction and the brain

```
- <span id="huron-2006"></span>**[Huron, David](https://en.wikipedia.org/wiki/David_Huron)** (2006). [*Sweet Anticipation: Music and the Psychology of Expectation*](https://doi.org/10.7551/mitpress/6575.001.0001). Cambridge, MA: MIT Press.
- <span id="jackendoff-2006"></span>**[Jackendoff, Ray](https://en.wikipedia.org/wiki/Ray_Jackendoff)** and [Fred Lerdahl](https://en.wikipedia.org/wiki/Fred_Lerdahl) (2006). [The capacity for music: what is it, and what's special about it?](https://doi.org/10.1016/j.cognition.2005.11.005) *Cognition* 100(1): 33–72.
- <span id="koelsch-2004"></span>**[Koelsch, Stefan](https://en.wikipedia.org/wiki/Stefan_Koelsch)**, and colleagues (2004). [Music, language and meaning: brain signatures of semantic processing](https://doi.org/10.1038/nn1197). *Nature Neuroscience* 7(3): 302–307.
- <span id="koelsch-2011a"></span>**[Koelsch, Stefan](https://en.wikipedia.org/wiki/Stefan_Koelsch)** (2011a). [Towards a neural basis of processing musical semantics](https://doi.org/10.1016/j.plrev.2011.04.004). *Physics of Life Reviews* 8(2): 89–105.
- <span id="koelsch-2011b"></span>**[Koelsch, Stefan](https://en.wikipedia.org/wiki/Stefan_Koelsch)** (2011b). [Transitional zones of meaning and semantics in music and language](https://doi.org/10.1016/j.plrev.2011.05.011). *Physics of Life Reviews* 8(2): 125–128.
- <span id="koelsch-2019"></span>**[Koelsch, Stefan](https://en.wikipedia.org/wiki/Stefan_Koelsch)**, Peter Vuust and [Karl Friston](/positioning/persons/f/friston/) (2019). [Predictive processes and the peculiar case of music](https://doi.org/10.1016/j.tics.2018.10.006). *Trends in Cognitive Sciences* 23(1): 63–77.
- <span id="lerdahl-1983"></span>**[Lerdahl, Fred](https://en.wikipedia.org/wiki/Fred_Lerdahl)** and [Ray Jackendoff](https://en.wikipedia.org/wiki/Ray_Jackendoff) (1983). [*A Generative Theory of Tonal Music*](https://archive.org/details/generativetheory0000lerd). Cambridge, MA: MIT Press.
- <span id="mehr-2018"></span>**[Mehr, Samuel A.](https://en.wikipedia.org/wiki/Samuel_Mehr)**, and colleagues (2018). [Form and function in human song](https://doi.org/10.1016/j.cub.2017.12.042). *Current Biology* 28(3): 356–368.e5.
- <span id="meyer-1956"></span>**[Meyer, Leonard B.](https://en.wikipedia.org/wiki/Leonard_B._Meyer)** (1956). [*Emotion and Meaning in Music*](https://archive.org/details/emotionmeaningin0000meye). Chicago: University of Chicago Press.
- <span id="patel-2003"></span>**[Patel, Aniruddh D.](https://en.wikipedia.org/wiki/Aniruddh_D._Patel)** (2003). [Language, music, syntax and the brain](https://doi.org/10.1038/nn1082). *Nature Neuroscience* 6(7): 674–681.
```

| Anchor | Fragment now → replacement | Check |
|---|---|---|
| meyer-1956 | `[Leonard Meyer](https://en.wikipedia.org/wiki/Leonard_B._Meyer)'s, from the start of the line` → `[Leonard Meyer](#meyer-1956)'s, from…`; optional: `Meyer (*Emotion and Meaning in Music*, 1956) distinguished` → `[Meyer](#meyer-1956) (…) distinguished` | as in §6 |
| huron-2006 | `[David Huron](https://en.wikipedia.org/wiki/David_Huron) (*Sweet Anticipation*, 2006)` → `[David Huron](#huron-2006) (*Sweet Anticipation*, 2006)`. "von Hippel" stays inside the quotation. | [C] Crossref; MIT bot wall. Open copy: `archive.org/details/sweetanticipatio0000huro` (the copy the music note used) |
| mehr-2018 | `([Mehr](https://en.wikipedia.org/wiki/Samuel_Mehr) and colleagues, 2018)` → `([Mehr and colleagues](#mehr-2018), 2018)` | [C] Crossref (five authors); Elsevier 200 |
| koelsch-2019 | `(Koelsch, Vuust and Friston, 2019)` → `([Koelsch, Vuust and Friston](#koelsch-2019), 2019)`. The Friston pointer ("told under [Friston]") stays. | [C] Crossref; Elsevier 200 |
| lerdahl-1983 | `[Fred Lerdahl](…) and [Ray Jackendoff](…) gave music a generative grammar` → `[Fred Lerdahl and Ray Jackendoff](#lerdahl-1983) gave…` | [C] archive.org 200 (MIT 1983), the copy where the quotation was checked (music note). See flag on the link |
| jackendoff-2006 | `"such as the structure of tonal systems and the contours of melodic tension and relaxation" (2006)` → `… ([2006](#jackendoff-2006))`; `Jackendoff and Lerdahl (2006) had drawn the line` → `[Jackendoff and Lerdahl](#jackendoff-2006) (2006) had drawn the line` | [C] Crossref; Elsevier 200 |
| patel-2003 | `[Aniruddh Patel](https://en.wikipedia.org/wiki/Aniruddh_D._Patel)'s shared syntactic integration resource hypothesis` → `[Aniruddh Patel](#patel-2003)'s…` | [C] Crossref; nature.com 200 |
| koelsch-2004 | `[Koelsch](https://en.wikipedia.org/wiki/Stefan_Koelsch) and colleagues (2004)` → `[Koelsch and colleagues](#koelsch-2004) (2004)` | [C] Crossref (six authors); nature.com 200 |
| koelsch-2011a | `Koelsch (2011) mapped` → `[Koelsch](#koelsch-2011a) (2011) mapped`; optional: `agreed with Koelsch` → `agreed with [Koelsch](#koelsch-2011a)` | [C] Crossref; Europe PMC: *Phys Life Rev* 8(2): 89–105 |
| koelsch-2011b | `Koelsch replied in the same issue ("Transitional zones…")` → `[Koelsch replied](#koelsch-2011b) in the same issue (…)` | [C] DOI and title (Crossref); Elsevier 200. **The issue and pages 8(2): 125–128 are [U]**: Crossref has no volume, and ScienceDirect blocks scripts |

**Flags.**
- **GTTM link.** The archive.org record is the 1983 edition, a lending copy. The DOI `10.7551/mitpress/12513.001.0001` resolves, but Crossref dates it 1996, the reissue [C]. Proposed: archive.org, to keep the year consistent. The DOI is the alternative.
- Meyer gets an entry on both music pages (one References section per page, by design).

## 8. Linguistics (index.md, landing)

This landing cites many works: the SEP entry (five times), Sapir 1921, Bloomfield 1933, Trubetzkoy 1939, Hopper and Thompson 1993, Chomsky 1995, Labov (1963/1966), Eckert 2025, Weinreich, Labov and Herzog 1968, Greenberg 1963, WALS (Dryer 2013), Evans and Levinson 2009, and Pinker and Jackendoff 2009.

**The structural question (for Jules).** The landing rule says "no headings", while the References rule says "a positioning page ends with a References section". Options:
- (a) Allow `## References` on landings as the one heading: apparatus, not content. This is the simplest, and it keeps every name on the site going through its work.
- (b) An unheaded list after a closing line ("References:" in bold), which keeps the letter of the no-headings rule.
- (c) Move the cited material down. The typology and sociolinguistics entries would become field summaries without citations until their subsection pages exist. Since "field entries are turned into subsections one by one", the entries would travel with them.

I lean to (a). The rule's intent (no section structure on a landing) is not touched by a reference list.

Entries, if (a) or (b):
```
- <span id="bloomfield-1933"></span>**[Bloomfield, Leonard](https://en.wikipedia.org/wiki/Leonard_Bloomfield)** (1933). [*Language*](https://archive.org/details/language0000leon). New York: Henry Holt.
- <span id="chomsky-1995"></span>**[Chomsky, Noam](/positioning/persons/c/chomsky/)** (1995). [Language and nature](https://doi.org/10.1093/mind/104.413.1). *Mind* 104(413): 1–61.
- <span id="dryer-2013"></span>**[Dryer, Matthew S.](https://en.wikipedia.org/wiki/Matthew_Dryer)** (2013). [Order of subject, object and verb](https://wals.info/chapter/81). In Matthew S. Dryer and [Martin Haspelmath](https://en.wikipedia.org/wiki/Martin_Haspelmath) (eds), *WALS Online*.
- <span id="eckert-2025"></span>**[Eckert, Penelope](https://en.wikipedia.org/wiki/Penelope_Eckert)** (2025). [William (Bill) Labov (1927–2024)](https://doi.org/10.1017/S0047404525000168). *Language in Society* 54(3): 409–415.
- <span id="evans-2009"></span>**[Evans, Nicholas](https://en.wikipedia.org/wiki/Nicholas_Evans_%28linguist%29)** and [Stephen C. Levinson](https://en.wikipedia.org/wiki/Stephen_Levinson) (2009). [The myth of language universals: language diversity and its importance for cognitive science](https://doi.org/10.1017/S0140525X0999094X). *Behavioral and Brain Sciences* 32(5): 429–448.
- <span id="greenberg-1963"></span>**[Greenberg, Joseph H.](https://en.wikipedia.org/wiki/Joseph_Greenberg)** (1963). [Some universals of grammar with particular reference to the order of meaningful elements](https://archive.org/details/universalsoflang00unse). In Joseph H. Greenberg (ed.), *Universals of Language*, 58–90. Cambridge, MA: MIT Press.
- <span id="hopper-1993"></span>**[Hopper, Paul J.](https://en.wikipedia.org/wiki/Paul_J._Hopper)** and [Sandra A. Thompson](https://en.wikipedia.org/wiki/Sandra_Thompson_%28linguist%29) (1993). [Language universals, discourse pragmatics, and semantics](https://doi.org/10.1016/0388-0001%2893%2990009-H). *Language Sciences* 15(4): 357–376.
- <span id="labov-1963"></span>**[Labov, William](https://en.wikipedia.org/wiki/William_Labov)** (1963). [The social motivation of a sound change](https://doi.org/10.1080/00437956.1963.11659799). *Word* 19(3): 273–309.
- <span id="labov-1966"></span>**[Labov, William](https://en.wikipedia.org/wiki/William_Labov)** (1966). [*The Social Stratification of English in New York City*](https://doi.org/10.1017/CBO9780511618208). Washington, DC: Center for Applied Linguistics; 2nd edition Cambridge University Press, 2006.
- <span id="pinker-2009"></span>**[Pinker, Steven](/positioning/persons/p/pinker/)** and [Ray Jackendoff](https://en.wikipedia.org/wiki/Ray_Jackendoff) (2009). [The reality of a universal language faculty](https://doi.org/10.1017/S0140525X09990720). *Behavioral and Brain Sciences* 32(5): 465–466.
- <span id="sapir-1921"></span>**[Sapir, Edward](https://en.wikipedia.org/wiki/Edward_Sapir)** (1921). [*Language: An Introduction to the Study of Speech*](https://www.gutenberg.org/ebooks/12629). New York: Harcourt, Brace.
- <span id="scholz-2026"></span>**[Scholz, Barbara C.](https://en.wikipedia.org/wiki/Barbara_Scholz)**, Francis Jeffry Pelletier, [Geoffrey K. Pullum](https://en.wikipedia.org/wiki/Geoffrey_K._Pullum) and Ryan Nefdt (2026). [Philosophy of linguistics](https://plato.stanford.edu/entries/linguistics/). *Stanford Encyclopedia of Philosophy* (first published 21 September 2011; substantive revision 30 October 2026).
- <span id="trubetzkoy-1939"></span>**[Trubetzkoy, Nikolai S.](https://en.wikipedia.org/wiki/Nikolai_Trubetzkoy)** (1939). *Grundzüge der Phonologie*. Prague. English: [*Principles of Phonology*](https://archive.org/details/principlesofphon00trub). Berkeley: University of California Press, 1969.
- <span id="weinreich-1968"></span>**[Weinreich, Uriel](https://en.wikipedia.org/wiki/Uriel_Weinreich)**, [William Labov](https://en.wikipedia.org/wiki/William_Labov) and [Marvin I. Herzog](https://en.wikipedia.org/wiki/Marvin_Herzog) (1968). [Empirical foundations for a theory of language change](https://archive.org/details/directionsforhis0000unse). In Winfred P. Lehmann and Yakov Malkiel (eds), *Directions for Historical Linguistics: A Symposium*, 95–195. Austin: University of Texas Press.
```

| Anchor | Fragment now → replacement | Check |
|---|---|---|
| sapir-1921, bloomfield-1933, scholz-2026 | `Linguists, following [Edward Sapir](…) and [Leonard Bloomfield](…), divide form, as the *Stanford Encyclopedia* puts it,` → `Linguists, following [Edward Sapir](#sapir-1921) and [Leonard Bloomfield](#bloomfield-1933), divide form, as the [*Stanford Encyclopedia*](#scholz-2026) puts it,` | SEP-LING: "following both Sapir (1921) and Bloomfield (1933)" [C]. Gutenberg 12629 title matches [C]; archive.org `language0000leon` (Holt 1933) 200 [C] |
| scholz-2026 | optional, second paragraph: `the authors of its entry on the philosophy of linguistics` → `the authors of its [entry on the philosophy of linguistics](#scholz-2026)` | [C] SEP: authors Scholz, Pelletier, Pullum, Nefdt; first published 21 Sep 2011, substantive revision 30 Oct 2026 |
| trubetzkoy-1939 | `[Nikolai Trubetzkoy](https://en.wikipedia.org/wiki/Nikolai_Trubetzkoy)'s *Grundzüge der Phonologie* (1939)` → `[Nikolai Trubetzkoy](#trubetzkoy-1939)'s…` | [C] archive.org 200 (UC Press 1969, "Translation of Grundzuge der Phonologie"). No open copy of the German was found. The series (TCLP 7) and the translator (Baltaxe) are [U] and left out of the entry |
| bloomfield-1933 | `structuralism from Bloomfield's *Language* (1933)` → `structuralism from [Bloomfield](#bloomfield-1933)'s *Language* (1933)` | as above |
| hopper-1993 | `as the *Stanford Encyclopedia* quotes [Paul Hopper](…) and [Sandra Thompson](…),` → `as the *Stanford Encyclopedia* quotes [Paul Hopper and Sandra Thompson](#hopper-1993) (1993),` | SEP: "(Hopper and Thompson 1993: 372)" [C]. Crossref, Elsevier 200 [C]. **SEP's bibliography says "Linguistic Sciences"; the journal is *Language Sciences* (Crossref). Do not copy the SEP** |
| chomsky-1995 | `while Chomsky, in the entry's reading,` → `while [Chomsky](#chomsky-1995) (1995), in the entry's reading,` | SEP: "(Chomsky 1995: 26)", bibliography "Language and nature", *Mind* 104: 1–61 [C]. Crossref [C]; OUP bot wall |
| labov-1966 (option) | `[William Labov](https://en.wikipedia.org/wiki/William_Labov)'s work from the 1960s examined how social class shapes variation` → `[William Labov](#labov-1966)'s work from the 1960s…` | SEP: "Labov (1966) … examines the influence of social class on language variation" [C, research note; SEP bibliography]. DOI of the 2006 2nd edition: Crossref and Cambridge 200 [C] |
| eckert-2025, labov-1963 | `[Penelope Eckert](https://en.wikipedia.org/wiki/Penelope_Eckert) writes that his Martha's Vineyard study` → `[Penelope Eckert](#eckert-2025) writes (2025) that his [Martha's Vineyard study](#labov-1963)`; optional: `as Eckert quotes him` → `as [Eckert](#eckert-2025) quotes him` | [C] Crossref for both; Cambridge 200 (Eckert); T&F bot wall (Labov). Eckert's quotations are [C] in the linguistics note (ECK25) |
| weinreich-1968 | `With [Uriel Weinreich](…) and [Marvin Herzog](…) he set out, in 1968,` → `With [Uriel Weinreich and Marvin Herzog](#weinreich-1968) he set out, in 1968,` | [C] archive.org 200 (Texas 1968); full text: contents line and chapter head "Empirical Foundations for a Theory of Language Change, Uriel Weinreich, William…". The pages 95–195 are [U]; the contents show Benveniste's chapter at 83 just before |
| greenberg-1963 | `[Joseph Greenberg](https://en.wikipedia.org/wiki/Joseph_Greenberg)'s universals (*Universals of Language*, 1963)` → `[Joseph Greenberg](#greenberg-1963)'s universals (…)` | [C] archive.org 200; full text has "given x in a particular language", "overwhelmingly greater than chance frequency", and chapter 5's title. Pages 58–90 are from the linguistics cold check (GREEN63) |
| dryer-2013 | `edited by [Matthew Dryer](…) and [Martin Haspelmath](…), maps such features…; its map of the order of subject, object and verb codes 1,376 of them` → `edited by [Matthew Dryer and Martin Haspelmath](#dryer-2013), maps…`, or put the link on "its map of the order of subject, object and verb". The WALS title keeps its Wikipedia link as the name of the resource. | [C] wals.info/chapter/81 200; its cite box reads "Matthew S. Dryer. 2013. Order of Subject, Object and Verb. In: Dryer, Matthew S. & Haspelmath, Martin (eds.) WALS Online (v2020.6)"; 1376 is on the page |
| evans-2009 | `[Nicholas Evans](…) and [Stephen Levinson](…) (2009) argued` → `[Nicholas Evans and Stephen Levinson](#evans-2009) (2009) argued` | [C] Crossref; Cambridge 200 |
| pinker-2009 | `[Steven Pinker](/positioning/persons/p/pinker/) and [Ray Jackendoff](…) answered` → `[Steven Pinker and Ray Jackendoff](#pinker-2009) answered (2009)` | [C] Crossref; Cambridge 200 |

Stays as it is: Saussure, Jakobson, Chomsky in the generative entry, Austin, Searle, Sperber, Tomasello, Schleicher and Darwin (pointers); Hjelmslev ("told under semiotics"); Tesnière, Harris and Grice (labels in the branch descriptions: no work cited, and structuralism or semantics hold them). The other SEP mentions ("on the *Stanford Encyclopedia*'s account" and so on) may stay unlinked once the first is linked.

Wikipedia [C]: Barbara Scholz ("American philosopher of science (1947–2011)", reached through the redirect from "Barbara C. Scholz"), Geoffrey K. Pullum. Pelletier and Nefdt have no article. **Name trap:** "Jeff Pelletier" is an ultramarathon runner.

## 9. Functional and cognitive linguistics

```
- <span id="bybee-2006"></span>**[Bybee, Joan](https://en.wikipedia.org/wiki/Joan_Bybee)** (2006). [From usage to grammar: the mind's response to repetition](https://doi.org/10.1353/lan.2006.0186). *Language* 82(4): 711–733.
- <span id="goldberg-2003"></span>**[Goldberg, Adele E.](https://en.wikipedia.org/wiki/Adele_Goldberg_%28linguist%29)** (2003). [Constructions: a new theoretical approach to language](https://doi.org/10.1016/S1364-6613%2803%2900080-9). *Trends in Cognitive Sciences* 7(5): 219–224.
- <span id="newmeyer-1991"></span>**[Newmeyer, Frederick J.](https://en.wikipedia.org/wiki/Frederick_Newmeyer)** (1991). [Functional explanation in linguistics and the origins of language](https://doi.org/10.1016/0271-5309%2891%2990011-J). *Language & Communication* 11(1–2): 3–28.
- <span id="scholz-2026"></span>(as in §8)
- <span id="van-valin-1991"></span>**[Van Valin, Robert D., Jr.](https://en.wikipedia.org/wiki/Robert_Van_Valin_Jr.)** (1991). [Functionalist linguistic theory and language acquisition](https://doi.org/10.1177/014272379101103102). *First Language* 11(31): 7–40.
```
Sorting: Bybee, Croft, Goldberg, Newmeyer, Scholz, Tomlin, Van Valin.

| Anchor | Fragment now → replacement | Check |
|---|---|---|
| goldberg-2003 | `[Adele Goldberg](https://en.wikipedia.org/wiki/Adele_Goldberg_%28linguist%29) (2003) describes` → `[Adele Goldberg](#goldberg-2003) (2003) describes` | [C] Crossref; Elsevier 200 |
| bybee-2006 | `[Joan Bybee](https://en.wikipedia.org/wiki/Joan_Bybee), in her address` → `[Joan Bybee](#bybee-2006), in her address` | [C] Crossref; Cambridge 200. "Greenberg 1966 …" stays inside the quotation |
| scholz-2026 | `as the *Stanford Encyclopedia*'s entry on the philosophy of linguistics quotes its representatives` → `…'s [entry on the philosophy of linguistics](#scholz-2026) quotes…` | [C] SEP |
| van-valin-1991 | `([Robert Van Valin](https://en.wikipedia.org/wiki/Robert_Van_Valin_Jr.))` → `([Robert Van Valin](#van-valin-1991))` | SEP: "(Van Valin 1991, quoted in Newmeyer 1991: 4)"; bibliography *First Language* 11: 7–40 [C]. Crossref [C] (the guessable DOI …03101 is Budwig's introduction; the right one is …03102). SAGE bot wall. This follows the first round's Tomlin decision: the entry is the source of the words, not Newmeyer |
| newmeyer-1991 | `[Frederick Newmeyer](https://en.wikipedia.org/wiki/Frederick_Newmeyer) distinguishes several "nonequivalent autonomy of form theses"` → `[Frederick Newmeyer](#newmeyer-1991) distinguishes…` | SEP: "Newmeyer (1991: 3) talks about five formulations of the thesis" [C]. Crossref; Elsevier 200 [C] |

Stays as it is: Langacker, Lakoff, Johnson, Talmy, Fillmore, Fauconnier, Turner and Halliday (labels in the list of main lines); Croft's second mention; the pointers to Saussure, Chomsky and Tomasello; "Langacker's slogan" (inside a quotation).

**Flag.** "Nonequivalent autonomy of form theses" is the SEP authors' phrase, not Newmeyer's [C, SEP-LING §1.2]. As written ("Newmeyer distinguishes several '…'"), it reads as his words. Option: "Newmeyer (1991) distinguishes several autonomy theses, 'nonequivalent' ones as the entry puts it", or attribute the quotation to the entry.

## 10. Psycholinguistics

```
- <span id="kutas-1980"></span>**[Kutas, Marta](https://en.wikipedia.org/wiki/Marta_Kutas)** and [Steven A. Hillyard](https://en.wikipedia.org/wiki/Steven_A._Hillyard) (1980). [Reading senseless sentences: brain potentials reflect semantic incongruity](https://doi.org/10.1126/science.7350657). *Science* 207(4427): 203–205.
- <span id="kutas-2011"></span>**[Kutas, Marta](https://en.wikipedia.org/wiki/Marta_Kutas)** and [Kara D. Federmeier](https://en.wikipedia.org/wiki/Kara_Federmeier) (2011). [Thirty years and counting: finding meaning in the N400 component of the event-related brain potential (ERP)](https://doi.org/10.1146/annurev.psych.093008.131123). *Annual Review of Psychology* 62: 621–647.
- <span id="levelt-1989"></span>**[Levelt, Willem J. M.](https://en.wikipedia.org/wiki/Willem_Levelt)** (1989). [*Speaking: From Intention to Articulation*](https://doi.org/10.7551/mitpress/6393.001.0001). Cambridge, MA: MIT Press.
- <span id="levelt-1995"></span>**[Levelt, Willem J. M.](https://en.wikipedia.org/wiki/Willem_Levelt)** (1995). [The ability to speak: from intentions to spoken words](https://doi.org/10.1017/S1062798700001290). *European Review* 3(1): 13–23.
```

| Anchor | Fragment now → replacement | Check |
|---|---|---|
| levelt-1995, levelt-1989 | `In [Willem Levelt](https://en.wikipedia.org/wiki/Willem_Levelt)'s model (1995, after the full statement in *Speaking: From Intention to Articulation*, 1989)` → `In [Willem Levelt](#levelt-1995)'s model (1995, after the full statement in [*Speaking: From Intention to Articulation*](#levelt-1989), 1989)` | [C] Crossref for both; Cambridge 200 (1995); MIT bot wall (1989). The content of the 1989 book is not opened [U]; it is cited only as the full statement |
| kutas-1980 | `[Marta Kutas](…) and [Steven Hillyard](…) (1980)` → `[Marta Kutas and Steven Hillyard](#kutas-1980) (1980)` | [C] Crossref, which **closes the linguistics note's open check 10** (*Science* 207(4427): 203–205). science.org bot wall |
| kutas-2011 | `Kutas and [Kara Federmeier](https://en.wikipedia.org/wiki/Kara_Federmeier) (2011)` → `[Kutas and Kara Federmeier](#kutas-2011) (2011)` | [C] Crossref; Annual Reviews bot wall |

Stays as it is: the Shannon pointer ("the self-information of [Shannon]'s theory"); "on Levelt's earlier account, is told under [What makes a language]" (a pointer).

---

## Unresolved items

1. **References on landings** (§8; also §1). The no-headings rule and the References rule conflict on the linguistics landing, which cites about 14 works. Options are in §8: (a) a heading as the one exception, (b) an unheaded list, (c) move the citations down. The language hub needs none if von Frisch stays an illustration. This is Jules's call, and once decided it belongs in `process/page-structure.md`.
2. **Langer quotation** (§6), must fix: "a tonal analogue", not "the". The same fix applies on `persons/l/langer.md`.
3. **Optional entries, a call:** Sebeok 1980 and Tomasello 2008 on *Animal communication* (entry or pointer); Schiffer and Hawthorne on *Signals and codes* (label or entry); Labov 1966 on the linguistics landing (entry or label); Crick 1968 (entry or pointer).
4. **Text additions the rule implies** (year or work where the text names none): Martinet "1960"; Kivy's two books; Levinson's two works; Langer's two books; Dahlhaus "(1978)"; Tkačik and Bialek "(2016)"; Kolchinsky and Wolpert "2018"; Hopper and Thompson "(1993)"; Chomsky "(1995)"; Eckert "(2025)"; Pinker and Jackendoff "(2009)".
5. **Wording checks:** "Weaver's introduction to the 1949 book" (the 1949 printing appears to put Weaver's essay second); Newmeyer's "nonequivalent autonomy of form theses" (the SEP's phrase); Bar-Hillel and Carnap's order (the report lists Carnap first).
6. **Floating attributions** on *Formalism and expression*: Cooke "widely judged to overreach" (no critic named) and Wagner (no work named). Both go to the queue, not to References.
7. **[U] details to settle or leave out:** the Martinet edition behind the archive.org link (§2); Stokoe's 1960 series details; Koelsch 2011b, 8(2): 125–128; WLH pages 95–195; Payzant and Hackett 1986 for Hanslick's translation; "frozen accident" verbatim in Crick 1968; which Kivy book the formalism sentence rests on.
8. **Bot walls, for a browser check before commit:** science.org, OUP (academic.oup.com), Royal Society, direct.mit.edu, Annual Reviews, journals.uchicago.edu, Taylor & Francis, SAGE; dspace.mit.edu (405, human verification); the Koelsch 2011b ScienceDirect page.
9. **Name traps added:** "Jeff Pelletier" (runner); "Manvir Singh" (a disambiguation page; he is Mehr's co-author but is not named in the text); Crossref's "Smith, John Maynard". The earlier traps still apply (`persons/g/gould` is Stephen Jay Gould).
