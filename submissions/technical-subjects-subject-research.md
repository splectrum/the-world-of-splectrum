# Five technical pages — research for the rebuild

Research note, 2026-12-23, for five pages under `docs/positioning/subjects/`: **GIT** `g/git/the-distributed-model.md`, **KA** `k/kafka/the-log-and-the-record.md`, **UR** `u/uri/identity-and-significance.md`, **XP** `x/xpath/addressing-and-influence.md`, **DSL** `d/domain-specific-languages/the-pattern-beyond-software.md`. Test for all: a reader who does not program can follow, and every technical statement agrees with the current specification.

**Marks:** **[C]** checked at the source named with it. **[C-page]** from a page of this site checked in December 2026. **[U]** unverified. **[S]** my suggestion. The note runs over its 3,000 words, mainly by the references. In each section all statements are **[C]** unless marked otherwise.

---

## 1. GIT: the distributed model

**Sources** (documentation of Git 2.98.0): **G1** Chacon and Straub, *Pro Git*, §§ 1.1, 1.3, 2.5, 5.1. **G2** git-clone manual. **G3** "Partial clone", technical documentation. **G4** "BreakingChanges". **G5** Linux kernel documentation, "How the development process works", § 2.3. **G6** Linus Torvalds, talk at Google, May 2007, transcript (archive.kernel.org). **G7** Santiago Perez De Rosso and Daniel Jackson, "What's wrong with Git?", 2013, and "Purposes, concepts, misfits, and a redesign of Git", 2016 (authors' copies). **G8** git-lfs.com.

**Findings**
- **N20** open: "Git's most consequential choice"; *Why it matters*. Cut; examples instead. **N30** (no critic): resolved below.
- **Wrong:** the Linux kernel as a project with "no single point of coordination". Maintainers ask Linus to pull; what he accepts becomes the mainline (G5).
- **Too strong:** "Every clone is a complete repository". By default, yes. A shallow clone has shortened history (G2, `--depth`); a partial clone leaves objects out and fetches them on demand, which needs a connection (G3).

**Ideas and examples**
1. **Before.** People copied files into dated folders. Then came one server with all versions (CVS, Subversion, Perforce). Good: everyone knows what the others do. Bad: "the single point of failure" (G1 § 1.1).
2. **A copy of everything.** "Every clone is really a full backup of all the data" (G1 § 1.1).
3. **On the train.** You can go on committing without a network and upload later. In Subversion you can edit but not commit (G1 § 1.3).
4. **John and Jessica.** Both copy the project and change it. John sends his work first. Jessica's is refused, because the shared copy has moved on. She must fetch John's work, join it to hers, and send again (G1 § 5.1). Where both changed the same lines, a person decides (as *Refs and history* says; not checked here [U]).
5. **The centre is an agreement.** One shared copy; or one maintainer who takes in others' work; or a "dictator" with "lieutenants", as in the Linux kernel, which "isn't common" (G1 § 5.1).
6. **Whom do you trust?** Torvalds: with copies "Everybody has commit access… it's your copy"; he takes work from the few he trusts, who trust others in turn, a "chain of trust" (G5, G6). A listener objected that the politics had only moved: someone still has to merge. Torvalds: "Absolutely" (G6).
7. **How do you know that you received the right thing?** Everything stored is named by a number calculated from its content (G1 § 1.3). SHA-1 is still the default; Git 3.0, without a release date, will make it SHA-256 for *new* repositories (G4).

**Critics and limits**
- *Hard to learn.* G7: Git "puzzles even experienced developers". Concepts such as "staging area" have no counterpart in ordinary life. In a small test, users "did better" with their simpler version, Gitless.
- *Too big to copy.* A clone can take "hours (or days)" and more than 100 GiB (G3). Hence partial clones, and Git LFS, which leaves large files on a server (G8). Both bring back some dependence on a server [S].

**Reliance.** Only git/index.md:35 links here; no anchors. Mycelium's Git page needs: commits, branches, exchange between peers.

**Outline.** 1 Folders and servers. 2 A copy of everything. 3 On the train. 4 John and Jessica (*clone, fetch, push, pull, remote*). 5 Who decides? 6 Did I receive the right thing? 7 What it costs.
**Keep:** the definitions of *clone, fetch, push, pull*; "it is just a clone every participant agrees to treat as the meeting point".

---

## 2. KA: the log and the record

**Sources** (Kafka 4.4 documentation, kafka.apache.org/44/): **K1** Introduction. **K2** Design. **K3** Upgrade notes. **K4** Topic configuration. **K5** Basic operations. **K6** Jay Kreps, "The log" (2013, archived copy). **K7** Arjun Narayan and George Fraser, "Kafka is not a database" (Materialize blog; archived copy of 19 December 2021). **K8** Martin Fowler, "Event sourcing".

**Findings**
- **N20** open: "self-contained unit of data in motion"; "Identity, payload…". Cut (§6).
- **N5** open: "the departure from a traditional queue". Since 4.2 Kafka also offers queue-like reading, *share groups*, for production use (K3): several readers work on one partition and confirm each record by itself (K2). Transactions are missing.
- **N27** open: starts on a heading. **N30** (no critic): resolved (K7).
- **Imprecise:** "same key → same partition". After partitions are added, the same key may go elsewhere (K5).
- **Imprecise:** the offset as the reader's bookmark. The offset is the record's fixed place; the reader's position is the offset of the *next* record to read (K2). Offsets rise but may have gaps, for example after compaction (K2).

**Ideas and examples**
1. **What is a record?** "Something happened". K1's example: key "Alice", value "Made a payment of $200 to Bob", and a time. *Event*, *record* and *message* mean the same. The time is by default when it was made, or else when it was added (K4).
2. **What is a log?** One only adds at the end: an "append-only, totally-ordered sequence of records ordered by time" (K6).
3. **The bank.** The log is the list of credits and debits; the table is the present balances (K6). Fowler's ships: "King Roy" leaves San Francisco and arrives in Hong Kong. The state says where it is; the log also where it has been (K8).
4. **Topic and partition.** A topic is "similar to a folder" (K1), for example *payments*. It is divided so that several machines can share the work. Order holds within a partition only; the events of one customer share a key and so stay in order.
5. **Reading does not remove.** Readers fetch records at their own speed and can catch up. They can also go back, for instance after an error in their program was repaired. K2: this "violates the common contract of a queue, but turns out to be an essential feature".
6. **How long is it kept?** Seven days by default, and no limit on size (K4). Or *compaction*: at least the last value for each key. K2's example: a user changes e-mail address three times; the last one stays.
7. **Once, or twice?** After a failure a record may be read again: "at least once" is the default. "Exactly once" is possible within Kafka, with transactions; with other systems they have to cooperate (K2).
8. **Kreps's argument.** Two identical machines that start alike and receive the same input in the same order end alike. So one log can keep many systems in step (K6).

**Critic.** K7: Kafka as the main store "provides no isolation". A shop has one item left. Two people order at nearly the same moment; both orders are accepted, because the stock list lagged behind. They would put a database in front. Both authors lead data-software firms; say so.

**Reliance.** kafka/index.md:27 only; no anchors. Mycelium's Kafka page needs: topic, key, value, headers, offset, timestamp; one partition; each reader's own position; replay. Keep all.

**Outline.** Opening: Alice's payment. 1 A list that only grows. 2 What is in a record? 3 One topic, many partitions. 4 Reading at your own speed. 5 How long is it kept? 6 Once, twice, or in turns? 7 Kreps: one log for many systems. 8 Is it a database?
**Keep:** the list of the record's parts, less "gives identity" and "the consumer's bookmark".

---

## 3. UR: identity and significance

**Sources:** **U1** RFC 3986, §§ 1.1–1.2, 6. **U2** WHATWG, *URL Standard*, last updated 8 December 2026, "Goals". **U3** W3C, *Architecture of the World Wide Web*, 2004. **U4** Berners-Lee, "What do HTTP URIs identify?", 2002. **U5** Fielding, "[httpRange-14] Resolved", www-tag list, 18 June 2005. **U6** W3C Interest Group Note *Cool URIs for the Semantic Web*, 3 December 2008. **U7** Hayes and Halpin, "In defense of ambiguity", 2008 (author's copy). **U8** Berners-Lee, "Cool URIs don't change", 1998. **U9** doi.org. **U10** Klein et al., 2014. **U11** Pew Research Center, "When online content disappears", 2024. **U12** RFC 8141.

**Findings**
- **N8, wrong:** "a URL identifies a particular retrievable representation". A URI identifies a **resource**; what arrives is a **representation**, a record of its state at that moment (U1 § 1.2.2).
- **N8, outdated:** "between locating and naming". U1 § 1.1.3: a URI can be "a locator, a name, or both"; persistence depends on the care of whoever assigns it, not on the scheme.
- **N8, missing:** WHATWG, the identity dispute, persistence schemes: below.
- **N10:** "URIs identify message topics, package coordinates, configuration keys" — Mycelium's use as general truth. Cut. Use U1's examples: `mailto:`, `tel:`, `urn:`.
- **Qualify:** "with no central registry of what may be linked". The names themselves rest on "the central DNS registry" (U3).
- `urn:isbn:` "without committing to any copy": an ISBN names one edition [U].

**Ideas and examples**
1. **What is identified?** "Today's weather report for Los Angeles". Also people, companies, bound books, even numbers (U1 § 1.1). Many URIs are never meant to be opened.
2. **The thing and what you receive.** Nadia looks up the weather in Oaxaca (U3). The address stays; the page changes daily.
3. **Two rulebooks.** U1 advises saying "URI". U2: "Standardize on the term URL. URI and IRI are just confusing"; it aims to replace the RFC.
4. **Can an address name a car?** Berners-Lee: "The difference between a car and what some web page says about it is crucial - not only when you are buying a car." *Moby Dick* "weighs over three thousand tons" or "was finished over a century ago": whale or book? (U4)
   - The W3C's architecture group, 2005: if the server answers normally, the address names a document; if it answers "see other" (303), it may name anything (U5). U6: Bob may dislike Alice's homepage "but fancy the person Alice", so two addresses are needed.
   - Hayes and Halpin: to *reach* something and to *refer* to it are different relations. "Reference is by nature ambiguous in any language", so the rule must fail (U7).
5. **Are two addresses the same?** A program can only compare the letters: `HTTP://www.EXAMPLE.com/` equals `http://www.example.com/`. Two different addresses may still lead to the same thing (U1 § 6). Perhaps better on the syntax page [S].
6. **Why do links break?** Berners-Lee: "URIs don't change: people change them." The culprits: the author's name, "draft", ".html" in the address (U8). 38% of the web pages of 2013 were gone ten years later (U11). One in five scholarly articles is affected, by dead links or by pages whose *content* has changed (U10).
7. **Names meant to last.** URNs, "persistent, location-independent" (U12). DOI: a number for "any object — physical, digital, or abstract" (U9). Berners-Lee did not expect URNs to solve it: the trouble is organisation, not technique (U8).

**Reliance.** uri/index.md:35 only; no anchors. **Conflict with the hub:** "two faces", "umbrella" on uri/index.md must change with this page. The Fielding page supplies REST.

**Outline.** 1 What does an address name? 2 The thing and what you receive. 3 URI, URL, URN: what to call it. 4 Can it name a car? 5 Are these two the same? 6 Why links break. 7 Names meant to last. 8 One way of linking (REST, linked data; two sentences).
**Keep:** "any resource could link to any other through one addressing scheme".

---

## 4. XP: addressing and influence

**Sources:** **X1** XPath 1.0. **X2** XPath 3.1, 2017. **X3** XPath 4.0, Editor's Draft, 15 December 2026 (qt4cg.org). **X4** XPointer Framework, 2003. **X5** XPointer xpointer() scheme, Working Draft, 19 December 2002. **X6** RFC 9535, JSONPath, February 2024. **X7** Gössner, "JSONPath – XPath for JSON", 2007. **X8** CSS level 1, 17 December 1996. **X9** DOM Standard, § 8. **X10** WICG, Text Fragments.

**Findings**
- **N9, wrong source and too strong:** "XPointer… uses an XPath expression in a URI fragment", with the Framework cited. The Framework (a Recommendation) defines bare names and a mechanism for schemes (X4). The part built on XPath, `xpointer()`, stayed a Working Draft (X5).
- **N9, wrong direction:** CSS selectors came first. `H1 B` is in the Recommendation of 1996 (X8), XPath in 1999. A parallel, not an influence.
- **N9:** JMESPath's site does not mention XPath: drop it.
- **N10** open: two general claims without source; cut (§6).

**Ideas and examples**
1. **Which document, and where in it?** The name comes from "a path notation as in URLs" (X1 § 1). `/child::doc/child::chapter[position()=5]/child::section[position()=2]`: the second section of the fifth chapter (X1 § 2). Written short: `/doc/chapter[5]/section[2]`.
2. **More than going down.** From a chapter to the next one: `following-sibling::chapter[position()=1]`. Also up to the parent, or back. Backwards, the nearest is number 1 (X1 § 2.4). Mycelium needs forward and reverse axes.
3. **Choosing by a condition.** `chapter[title="Introduction"]`. Order matters: the fifth paragraph if it is a warning, or the fifth of the warnings? `para[5][@type="warning"]`, `para[@type="warning"][5]` (X1).
4. **An address inside an address.** XPointer: X4's example `#xpointer(id('boy-blue')/horn[1])`, the first horn in the element *boy-blue*. X5 went further: a piece of text from the middle of one paragraph to the middle of another. Today: `#name`, and `#:~:text=foo`, a passage by its words (X10, a draft; browser support **[U]**).
5. **From path to language.** 1.0 knows four kinds of value. From 2.0: ordered sequences and types. 3.1 also reads JSON, and is a part of XQuery 3.1 (X2). 4.0 is a draft of a Community Group, not a Recommendation (X3).
6. **In the browser.** The browsers' interface is for 1.0; it is widely implemented but has "not been maintained" (X9).
7. **What JSONPath took.** Gössner put the two side by side: `/store/book[1]/title` and `$.store.book[0].title` (X6, X7). XPath counts from 1, JSONPath from 0. The books under 10: `$.store.book[?@.price < 10].title`. X6 (Appendix B): it "picks up the overall feeling of XPath", but only "the most essential parts"; there is no way up to a parent (X7).

**Critic.** None found; the nearest is JSONPath's reduction. [U]

**Reliance.** xpath/index.md:26 only; no anchors. xpath/index.md:21, "still the most widely deployed": X1's status note (2016) says "remains widely used"; use that.

**Outline.** 1 Which document, and where in it? 2 Down, up, sideways. 3 The fifth warning. 4 An address inside an address. 5 From path to language. 6 In the browser. 7 CSS and JSONPath: neighbour and heir.
**Keep:** "XPath answers 'where *within* a document'".

---

## 5. DSL: the pattern beyond software

**Sources:** **D1** Iverson, "Notation as a tool of thought" (jsoftware.com). **D2** Lavoisier, *Elements of Chemistry*, tr. Kerr, Preface (Gutenberg 30775). **D3** Cajori, *A History of Mathematical Notations*, vols 1 and 2 (archive.org text). **D4** Dijkstra, EWD498, 1975. **D5** T. R. G. Green, "Cognitive dimensions of notations", 1989 (cl.cam.ac.uk). **D6** University of California Museum of Paleontology, "Carl Linnaeus". **D7** Zoological Code, Art. 23.1. **D8** *Encyclopædia Britannica* 1911, "Musical notation". **D9** SEP, "Goodman's aesthetics". **D10** Daylight, SMILES. **D11** InChI Trust. **D12** Fowler, DSL guide, 2019.

**Findings**
- **N33/T5** open: the three triggers, "The underlying pattern", *The philosophical strand*. The site's own theory (§6).
- **N21, seriously wrong: Iverson.** The page makes him argue for special-purpose languages. He says that mathematical notation "lacks universality", that programming languages are universal and executable, and that the two can be joined "in a single coherent language" (D1). "sit in this lineage" and "the same care… as the design of algorithms" are not in the lecture.
- **Wrong:** Cajori as his example of symbolic algebra. Iverson takes only quotations from him. He names Lavoisier **and Linnaeus** (dsl/history has it right).
- **N51, wrong:** "Newton's notation (dots and primes)". The stroke is Lagrange's (D3 vol. 2).
- **Unfounded [U]:** Continental mathematics "developed more rapidly" because of the notation. D3 (§ 639) only quotes Moritz Cantor: a suitable notation was "essential before any marked progress could be made".
- **Wrong:** "rules for priority" as part of Linnaeus's system. They belong to later codes (D7), which start from his books (D6).
- SMILES has unique forms too, not only InChI (D10). "operator" for a dynamics mark: drop.
- **Fowler's** DSL is a computer language (D12). To call musical notation one is an extension; say so.

**Ideas and examples**
1. **"Butter of antimony".** The old names "suggested false ideas": in the mineral kingdom there is no such thing as butter, oil or flowers. *Sulphuric* and *sulphurous* show by their endings that they belong together. Lavoisier, after Condillac: one cannot improve a science without improving its language, nor the other way round (D2). The limit: *oxygen*, "acid-former", rests on a theory later given up **[U]**.
2. **One rose, many names.** *Rosa sylvestris inodora seu canina*, or *Rosa sylvestris alba cum rubore, folio glabro*? Linnaeus: *Rosa canina* (D6).
3. **Newton's dot and Leibniz's d.** For Newton notation was a minor matter; Leibniz tried signs for decades and asked other mathematicians about them. He wanted a sign that names its variable: dx for x, dy for y (D3 vol. 2, §§ 539, 567). Algebra had long been written in words: al-Khwārizmī used no symbols (D3 vol. 1).
4. **Lines for the voice.** First signs above the words, showing only that the tune goes up or down; in the tenth century a red line for F, then a yellow one for C, then the staff (D8).
5. **What a score fixes.** Goodman (1968): the notes determine which performances are of this work; one wrong note and, strictly, it is another. The tempo words are not of this kind (D9). This replaces the unsourced "timbre".
6. **CCO** is ethanol for a computer; `c1ccccc1` benzene (D10). InChI gives each structure one label (D11).
7. **Iverson.** "The importance of nomenclature, notation, and language as tools of thought has long been recognized." `+/⍳5` adds the numbers 1 to 5. Good notation is easy to use, suggests more, hides detail, is economical and allows proof (D1).

**Critics**
- Dijkstra: tools shape "our thinking abilities", yet "APL is a mistake, carried through to perfection" (D4; four years before the lecture).
- Green: a notation cannot be judged without the tools around it. *Viscosity*: insert one section by hand and all later numbers must change (D5).
- Frege's microscope: fitted perfectly to one purpose, and for that very reason useless for others. [C-page, *Natural and formal languages*]
- Wittgenstein: the symbols of chemistry and the calculus are "suburbs of our language" (*Philosophical Investigations*, § 18). [C-page]

**Reliance.** mathematics-as-language:18 needs Cajori here. language/types/dsl:12 leans on "chemical nomenclature, musical notation, philosophical vocabularies": the last loses its backing if the strand goes. Also dsl/index:27, dsl/history:12, 34 (Iverson is misread there too: "first major argument").

**Outline.** 1 Butter of antimony. 2 One rose, many names. 3 Newton's dot and Leibniz's d. 4 Lines for the voice. 5 CCO. 6 Does notation help us think? (Iverson, Dijkstra, Green). 7 What a special language cannot do (Frege, Wittgenstein).
**Keep:** the paragraph on Lavoisier's old and new names; the InChI and IUPAC sentences.

---

## 6. Set aside for Jules

- **GIT:** "Distribution is not a feature bolted onto a central tool; it is the shape of the data."
- **KA:** "Identity, payload, contextual headers, order, and time — that is what a datum needs to travel and be interpreted away from its source."
- **UR:** URIs as one way to name anything, in any system.
- **XP:** "locate the resource, then descend into it — is the form much navigation takes"; systems "reinvent something XPath-shaped".
- **DSL:** clarity, resistance, scale; "The impulse to build a language when ordinary language falls short is not a technical invention"; Heidegger, Wittgenstein and Merleau-Ponty as builders of vocabularies.

The first four fit the Mycelium pages; the last fits *Language: types: DSL*.

## 7. References

**Copy exactly:** `chacon-2014`; `kafka-docs`, `kreps-2013`, `kreps-2014`; `berners-lee-2005`; `grosso-2003`, `clark-1999`, `robie-2017`; `cajori-1928`, `guyton-de-morveau-1787`, `iverson-1980`; `goodman-1968` (symbolic-forms); `frege-1879` (natural-and-formal-languages); `wittgenstein-1953` (metaphilosophy/western/the-name).

**New** (all with `<span id="…"></span>`; DOI titles agree at Crossref where given):

- `perez-de-rosso-2013` **Perez De Rosso, Santiago** and Daniel Jackson (2013). [What's wrong with Git? A conceptual design analysis](https://doi.org/10.1145/2509578.2509584). In *Onward! 2013*, 37–52. [Open copy](https://spderosso.github.io/onward13.pdf).
- `git-partial-clone` **Git project** (n.d.). [Partial clone](https://git-scm.com/docs/partial-clone). Git documentation.
- `kernel-process` **Linux kernel project** (n.d.). [How the development process works](https://docs.kernel.org/process/2.Process.html). The Linux Kernel documentation.
- `torvalds-2007` **[Torvalds, Linus](/positioning/persons/t/torvalds/)** (2007). [Talk on Git at Google](https://archive.kernel.org/oldwiki/git.wiki.kernel.org/index.php/LinusTalk200705Transcript.html), May 2007. Transcript.
- `narayan-fraser` **Narayan, Arjun** and George Fraser (n.d.). [Kafka is not a database](https://web.archive.org/web/20211219124133/https://materialize.com/kafka-is-not-a-database/). Materialize blog (linked: archived copy, 19 December 2021).
- `fowler-event-sourcing` **Fowler, Martin** (2005). [Event sourcing](https://martinfowler.com/eaaDev/EventSourcing.html). 12 December 2005.
- `whatwg-url` **WHATWG** (n.d.). [URL Standard](https://url.spec.whatwg.org/). Living Standard.
- `jacobs-2004` **Jacobs, Ian** and Norman Walsh (eds) (2004). [Architecture of the World Wide Web, Volume One](https://www.w3.org/TR/webarch/). W3C Recommendation, 15 December 2004.
- `berners-lee-2002` **[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (2002). [What do HTTP URIs identify?](https://www.w3.org/DesignIssues/HTTP-URI.html) 27 July 2002.
- `berners-lee-1998b` **[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (1998). [Cool URIs don't change](https://www.w3.org/Provider/Style/URI). W3C. (`berners-lee-1998` is taken by RFC 2396.)
- `fielding-2005` **[Fielding, Roy T.](/positioning/persons/f/fielding/)** (2005). [[httpRange-14] Resolved](https://lists.w3.org/Archives/Public/www-tag/2005Jun/0039.html). www-tag mailing list, 18 June 2005.
- `sauermann-2008` **Sauermann, Leo** and Richard Cyganiak (eds) (2008). [Cool URIs for the Semantic Web](https://www.w3.org/TR/cooluris/). W3C Interest Group Note, 3 December 2008.
- `hayes-2008` **Hayes, Patrick J.** and Harry Halpin (2008). [In defense of ambiguity](https://doi.org/10.4018/jswis.2008040101). *International Journal on Semantic Web and Information Systems* 4(2): 1–18.
- `klein-2014` **Klein, Martin** and others (2014). [Scholarly context not found: one in five articles suffers from reference rot](https://doi.org/10.1371/journal.pone.0115253). *PLoS ONE* 9(12): e115253.
- `pew-2024` **Pew Research Center** (2024). [When online content disappears](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/). 17 May 2024.
- `derose-2002` **[DeRose, Steven](/positioning/persons/d/derose/)**, Eve Maler and Ron Daniel (eds) (2002). [XPointer xpointer() scheme](https://www.w3.org/TR/xptr-xpointer/). W3C Working Draft, 19 December 2002.
- `gossner-2024` **Gössner, Stefan**, Glyn Normington and Carsten Bormann (eds) (2024). [JSONPath: query expressions for JSON](https://www.rfc-editor.org/rfc/rfc9535). RFC 9535. Internet Engineering Task Force.
- `lie-1996` **Lie, Håkon Wium** and Bert Bos (1996). [Cascading Style Sheets, level 1](https://www.w3.org/TR/REC-CSS1/). W3C Recommendation, 17 December 1996.
- `dijkstra-1975` **Dijkstra, Edsger W.** (1975). [How do we tell truths that might hurt?](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD498.html) EWD498, 18 June 1975.
- `green-1989` **Green, T. R. G.** (1989). Cognitive dimensions of notations. In Alistair Sutcliffe and Linda Macaulay (eds), *People and Computers V*, 443–460. Cambridge: Cambridge University Press.
- `lavoisier-1790` **Lavoisier, Antoine** (1790). [*Elements of Chemistry*](https://www.gutenberg.org/ebooks/30775), tr. Robert Kerr. Edinburgh: William Creech.

## 8. Ripple and open checks

**Ripple:** git/refs-and-history ("one small file"; reftable is coming as default); kafka/distribution ("each partition read by one consumer in the group" holds for consumer groups only); uri/index (two faces); uri/syntax (nothing on comparison); xpath/the-model:28, xpath/index:21; derose.md (XPointer); dsl/index:26–29, dsl/history:32–34.

**[U]:** oxygen and the acids; what an ISBN names; text fragments in today's browsers; the date of the Narayan and Fraser post; a named critic of XPath.

**Blocked:** iupac.org, britannica.com, dl.acm.org (403); the Materialize original (redirects; archived copy used).

**Discard:** BitKeeper quarrel; who invented the log; Torvalds's insults; the Newton–Leibniz priority dispute.
