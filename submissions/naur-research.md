# Peter Naur (1928–2016): research note for a new person page

Research round, 2026-12-22. One of the new person pages of Thursday's programme (`plan/thursday-sweeps/plan.md`, section 7), after the Davidson pilot. Whether Naur gets a page stays a collaborative call (`plan/person-housekeeping/candidates.md` lists him as strong, under "Programming languages"; `submissions/programming-languages-practice-research.md` called his "the strongest case" of that round); this note is the material and a proposal, not a decision. A cold check is still to be appended; it wins over the body.

**Slug and name.** `naur`, in `persons/n/`; free, and no other Naur on the site [C, grep]. Wikipedia's `Peter_Naur` is the right person [C, W].

**Marks.**
- **[C]** checked against a source opened in this round, named by its key (list in § 7). "As quoted in X" means the primary was not opened and the wording is X's quotation.
- **[C-prior]** checked at source in an earlier round (note named), not re-opened.
- **[U]** unverified: memory, a search summary, Wikipedia alone where it matters, or a source that could not be opened.
- **Copies read.** The encyclopedia; the ACM A. M. Turing Award pages (through the Wayback Machine; the live pages refuse automated requests); **Naur's own site** (naur.com): its introduction, the bibliography with its survey of his work, the chapter summaries of his 1974 book, the ACM press release as reproduced there, his 2000 paper and the preface of the *Antiphilosophical Dictionary*; Dijkstra's notes in the E. W. Dijkstra Archive. **"Programming as Theory Building" was read only as search text** of archive.org's own lending scans of Cockburn's *Agile Software Development* (2002), which reprints it: a line around each phrase, **no page read, so no page number given**.
- **A lawful-copies correction to an earlier note.** `submissions/programming-languages-practice-research.md` (2026-12-14, before the rule) read the 1985 paper "in full" from an archive.org item "1985-naur" and pointed to a university course copy. Both are third-party copies of an in-copyright paper: not lawful reading under the rule of 2026-12-22, and not for linking. Its quotations are re-checked below against the lending-copy search text; those not reached are marked [U] here whatever the earlier note says.

---

## 1. What the site already holds

No page `docs/positioning/persons/n/naur.md` [C, grep of `docs/`, `_site` excluded, posts included; no post names him]. **One page names him, twice**:

| Page | What it says of Naur | Link now |
|---|---|---|
| `subjects/l/language/formal-languages/index.md` l.22 (**Programming languages**) | After Backus's two requirements for the international algebraic language (1959): "The report on ALGOL 60, edited by Peter Naur (1960), described its syntax in the same way, and the notation became known as Backus–Naur form; the grammars it writes are context-free. The description of meaning that Backus left for later was taken up by others, among them Robert Floyd (1967) and Tony Hoare (1969)." | name → entry `naur-1960` |
| same, l.45 (entry) | `naur-1960`: "**Naur, Peter** (ed.), John W. Backus, John McCarthy and colleagues (1960). Report on the algorithmic language ALGOL 60. *Communications of the ACM* 3(5): 299–314." | author link Wikipedia `Peter_Naur`; Backus and McCarthy to Wikipedia |

**His work on the site without his name** [C, grep]:
- *BNF*: `subjects/d/domain-specific-languages/language-workbenches.md` l.32 ("an EBNF-style grammar definition"), no name, no link needed.
- *ALGOL, FORTRAN*: `subjects/d/domain-specific-languages/history.md` l.16 ("FORTRAN (Backus, 1957)"); ALGOL only on *Formal languages*.
- *Programs and their proofs*: `formal-languages/index.md` l.22 names Floyd (1967) and Hoare (1969) for the description of meaning. Naur's 1966 paper is the one Dijkstra names first of the three (§ 2.4): a backing proposal, not a ripple edit.
- *Ryle, Kuhn, William James*: all three have pages; none names Naur. His 1985 paper takes "theory" from Ryle; his later work rests on James (§§ 2.5, 2.7).
- Nothing on "programming as theory building", the 1968 software-engineering conference, structured programming, *datalogi* [C, grep].
- **Pāṇini** has a page; "Pāṇini–Backus form" (Ingerman 1967) is not on it, and the earlier note discarded it as a priority claim [C, grep; `submissions/panini-research.md` l.28, 166]. This note keeps that line.

**Earlier research** [C, grep of `submissions/`, `plan/`]:
- `submissions/formal-languages-research.md` l.107, 215, 220, 304, 320: the ALGOL 60 report read in the Computer History Museum's reprint: "The syntax will be described with the aid of metalinguistic formulae", footnoted to Backus 1959; "::=" and "|" called "metalinguistic connectives"; thirteen names with Naur as editor; Crossref "omits Naur … and gives 299–311"; "Naur changed Backus's symbols to '::=' and '|'" from Wikipedia; "Backus Normal Form" against "Backus–Naur Form" ("Knuth 1964 argued for the latter"; "Knuth's letter not opened"); a ready entry `knuth-1964`. Used below as [C-prior] for the report's wording.
- `submissions/programming-languages-practice-research.md` l.49–55, 105, 127, 151–155, 171, 181, 210, 247–253: the 1985 paper, its Ryle and Kuhn passages, the word test ("theory" is Naur's word, in Ryle's sense; the SEP's gloss differs), the compiler case; proposals for small additions on the Ryle and Kuhn pages. See the correction under *Marks*.
- `submissions/programming-languages-meaning-research.md` l.26, 211: "Fully covered in the earlier note"; "still the strongest case".
- `plan/language/concepts-and-language-games-consolidation.md` l.137: the joined claim "recognised in pieces (Naur, Abelson and Sussman, DreamCoder …)". An open strand leans on the 1985 paper.

---

## 2. Findings

**No SEP or IEP entry on Naur.** The SEP holds the 1985 paper in *The Philosophy of Computer Science* (Angius, Primiero and Turner) [S1]. **Named substitutes for the life:** the ACM A. M. Turing Award page, written by Edgar G. Daylight from two interviews with Naur [A], and the biography in the bibliography on his own site, which quotes the document of his 1986 IEEE Computer Pioneer Award [NB]. Opening link: see § 3.

### 2.1 Life [the life paragraph]

- Born 25 October 1928, Frederiksberg; died 3 January 2016, Herlev [C, A; birth also NB].
- Astronomy first: as a schoolboy he worked "with the guidance of the staff of the Copenhagen University Observatory" on "the orbits of comets and minor planets"; mag. scient. in astronomy, Copenhagen, 1949 [C, NB; A].
- King's College, Cambridge, 1950–51, where "he designed a program for the EDSAC for calculating the perturbed motions of minor planets" [C, NB]; the United States 1952–53, meeting Aiken and von Neumann [C, A]; scientific assistant at Copenhagen Observatory 1953–59; doctorate in astronomy 1957 ("dr. phil." on his own site, "PhD" on the ACM page) [C, N-home, A].
- Regnecentralen, the Danish computing centre, 1959–69, "and lecturer at Danmarks Tekniske Højskole and Niels Bohr Institute" [C, N-home; the ACM page has "lecturer at Copenhagen University"]. Professor of *datalogi* at Copenhagen from 1969, the first holder of the chair, "by invitation" [C, NB, N-home]. **Conflict on retirement:** "1969-98" on his own site and "retiring in 1998" in the ACM press release [C, N-home, PR]; the ACM Turing page has 1969–1999 and "He retired in 1999 at the age of 70" [C, A]. His own site's year is used; conflict recorded.
- Honours: G. A. Hagemann Medal 1963; Jens Rosenkjær Prize 1966; Computer Pioneer Award of the IEEE Computer Society 1986; ACM A. M. Turing Award 2005 [C, A, NB]. The citation: "For fundamental contributions to programming language design and the definition of Algol 60, to compiler design, and to the art and practice of computer programming" [C, A, N-home].
- He was co-editor of the Nordic journal *BIT* from its start in 1960 [C, NB] and was president of Dansk Selskab for Datalogi from 1966 to 1982 [C, NB].
- Family, and his marriage to the computer scientist Christiane Floyd [A for the first; U, W only, for the second]: not for the page.

### 2.2 ALGOL 60 and the report (1959–60) [detail: *Formal languages* leans on it]

- How he came to it: at Regnecentralen he and Jørn Jensen studied the 1958 Zurich report on the International Algebraic Language "in great detail", "found many ideas expressed in the report to be unclear", and organised a conference in Copenhagen in February 1959; "Peter realized that oral discussions did not work, and concocted the idea of having all parties put down their views in writing. He initiated a discussion journal, called the ALGOL Bulletin", and so "became, rather unintentionally, the leading European behind the ALGOL effort" [C, A, Daylight's words]. The first issue appeared in March 1959 with Naur as editor [C, SP, quoting Perlis].
- "He would later also become the sole editor of the very influential ALGOL 60 report" [C, A]; "one of the thirteen international scientists who produced the final design of Algol 60 in 1960. He was appointed editor of the group's report" [C, NB].
- Backus's tribute (1978), as the bibliography on Naur's site quotes it: "Peter Naur's conduct of the Algol Bulletin and his incredible preparation for that Paris meeting in which Algol was all written down already in his notebook - he changed it a little bit in accordance with the wishes of the committee, but it was that stuff that really made Algol the language that it is, and it wouldn't have even come about, I don't think, had he not done that" [C, as quoted in NB from the 1978 History of Programming Languages conference]. **Conflict:** the ACM press release gives a shorter wording ("was the stuff that really made Algol 60 the language that it is, and it wouldn't have even come about, had he not done that") and "the January 1960 meeting" [C, PR]. The conference record was not opened; quote NB's version as NB's.
- What he brought, in Daylight's words: "Peter's main contribution to ALGOL lay in selecting the right forms of description to define the language. Contrary to most of his colleagues who were heavily defending (and quarreling about) specific language features, Peter put his efforts into meta considerations" [C, A]. Two examples there: numbers in ALGOL "to be understood as approximations", and the notation for syntax.
- The Revised Report (1963), again with Naur as editor [C, CR].
- The compilers: the Gier Algol compiler, "called a masterpiece by E. W. Dijkstra", with "automatic storage allocation during program execution (later known as paging), multipass translation, and pseudoevaluation of expressions" [C, NB, Sveinsdottir and Frøkjær's words]. One clause.
- The press release's sentence for a reader: "Before publication of the Algol 60 Report, computer languages were informally defined by their prose manuals and the compiler code itself" [C, PR]. ACM's own account of its laureate: attributed, if used.

### 2.3 The notation and its name [detail: the brief asks for the naming dispute; *Formal languages* carries the name]

- Backus's 1959 paper gave the notation (on the site, `backus-1959`). Daylight: it "was one of many attempts to solve this vexing problem of the 1950s, and initially did not receive a lot of attention. It was Peter who, several months later, was able to apply it to ALGOL and demonstrate its practical usefulness. Peter modified Backus's notation in slight but important ways … and used it to write a new report" [C, A].
- In the report the description is by "metalinguistic formulae", credited in a footnote to Backus 1959; "::=" and "|" are "metalinguistic connectives" [C-prior, `submissions/formal-languages-research.md`, from the Computer History Museum reprint]. That the changed symbols are Naur's [C-prior there, from Wikipedia only: U as to source].
- **The name.** Donald Knuth's letter "Backus normal form vs. Backus Naur form", *Communications of the ACM* 7(12), December 1964, 735–736 [C, CR for title, venue and pages]. **The letter itself could not be opened** (the ACM Digital Library refuses automated requests; Caltech's repository holds the record only). What it argues is therefore [U]; the common account (the notation is not a "normal form" in the technical sense, and Naur's part deserves the credit) is given by a *Scientific American* blog [C, SA, Lamb's words: "Backus Normal Form is not technically a normal form, which is a pretty good reason to change the name"] and by Wikipedia.
- **Naur and his name on it.** Two unsourced or secondary statements: Wikipedia, "He did not like being associated with the Backus–Naur form (attributed to him by Donald Knuth) and said that he would prefer it to be called the Backus normal form" (no reference given there) [C that Wikipedia says so; U as fact]; Lamb, "but Naur did not like his name on the term" [C, SA, no source given]. **What is checked is his own usage:** in the summary of his 1974 book he writes "The notation introduced by Backus, BNF, is described in detail" [C, N-book]; his colleagues' survey on his own site says the notation is "now known as the Backus-Naur form (BNF), introduced by J.W. Backus and given a final form in the *Report on the Algorithmic Language ALGOL 60*" [C, NB]; the ACM press release, "what later became known as Backus-Naur Form (BNF)" [C, PR].
- **So, for the page:** the name is Knuth's proposal of 1964 (title and date checked); Naur credited the notation to Backus (checked in his own summary); that he *objected* to the name is reported by secondary sources only and stays out, or is attributed to them, until his own statement is found (open check 1: the 1978 conference paper and its discussion, or Daylight's 2011 book of conversations). The *Formal languages* sentence "the notation became known as Backus–Naur form" is correct as it stands.
- Ingerman's "Pāṇini–Backus form" (1967): reception only; out (§ 1).

### 2.4 Programs, proofs and method (1963–82) [summary, with one detail the site can use]

- **General snapshots (1966).** "Proof of Algorithms by General Snapshots", *BIT* 6 (1966): 310–316 [C, CR, A]. ACM's note: "This presents a constructive approach to proving program correctness by introducing the technique of invariants. This paper is widely considered to be one of the first on proving programs correct" [C, A bibliography]. In his own later summary: "A general snapshot is a set of assertions that holds true whenever the flow of control passes through a particular point in the program" [C, N-book]. **Dijkstra names it with Floyd and Hoare**, the two the site already cites: "the papers by Naur [1], Floyd [2], and Hoare [3], which dealt with the possibility of proving program correctness by means of a formal discipline … Naur and Floyd gave a proof technique, Hoare was the one who stressed most clearly that these proof rules could be regarded as axioms" [C, EWD566]; and in a 1974 letter: "three articles appeared that gave a first start towards such a formalism: Peter Naur's article about General Snapshots, Robert Floyd's article about Assigning meanings to programs, and, a year later Tony's article … I think that at that time, Peter's article appealed the most to me" [C, EWD454]. "According to D. Gries actually the first article on proving programs correct" is his colleagues' report [C, NB]: a priority claim, reported as such or left out.
- **And yet against proof as method.** His own 1974 summary: "Programs may be proved formally to be correct, on the basis of general snapshots and the formal rules of semantics of the programming language being used. Such proofs are usually impractical, however" [C, N-book]. This is the turn the page should show: the author of an early proof technique became the critic of formalisation.
- **Go to (1963), action clusters (1969).** "In 1963, before anybody else, he wrote about a number of unfavourable effects of the unrestricted use of go to statements"; Knuth tells the story in "Structured Programming with go to Statements" [C, NB, Sveinsdottir and Frøkjær's words; Knuth's paper not opened]. "Before anybody else" is theirs: out, or attributed. Action clusters [C, A bibliography]: discard.
- **Software engineering (1968).** He "was co-editor of the proceedings of the famous 1968 NATO Software Engineering conference that raised the spectre of a 'software crisis'" [C, A]; "a term coined at the conference in Garmisch Partenkirchen held in October 1968" [C, NB]. His co-editor (Brian Randell) [U, from memory; the report was not opened].
- ***Datalogi* (1966).** "In 1966, he defined the courses he was teaching as *datalogi*; that is, as a science of data and the term has been adopted into both Danish and Swedish to mean 'computer science'" [C, A]; "Naur's notion of computer science, understood as the science of the nature and use of data, more properly denoted datalogy" [C, NB]; his letter "The science of datalogy", *Communications of the ACM* 9(7), 1966, 485 [C, CR; not opened]. His 1974 book has a section "A Basic Principle of Data Science" [C, N-book, the section title]. Report the title; make no claim about who first said "data science".
- **Against structured programming and formalisation.** "In 1970, Peter became a strong opponent of Edgar Dijkstra and Niklaus Wirth's Structured Programming agenda. While Dijkstra and Wirth focused on how programming should ideally be done, Peter conducted empirical investigations in order to find out how programming actually is conducted"; "For Peter, the programmer had to be able to choose the form of description most suitable to his needs. Being forced into the straightjacket of one a priori fixed formal notation is counter-productive and even harmful for program development" [C, A, Daylight's words]. "Formalization in program development" (*BIT* 22, 1982): "Only formal specification styles that enhance the programmer's intuitive understanding are recommendable in practice" [C, A bibliography, the ACM's summary; CR for the citation]. His colleagues: "only formal specifications which contribute by supporting the intuitive understanding of the matter at hand can be recommended" [C, NB].
- **The other side, in its own words.** Dijkstra, 1976: with the methodology of the late 1960s "The proper roles of intuition and of formal discipline were reassessed, thereby reshaping the nature of the programmer's task"; programming had been "an intuitive craft", and a formal discipline was to be adopted once "it should have been established with sufficient evidence that such a formal discipline is needed" [C, EWD566]. This is Dijkstra's programme, not a reply to Naur; no direct exchange between them was found (open check 4).

### 2.5 "Programming as Theory Building" (1985) [detail: an open strand and two earlier notes lean on it]

- The paper: *Microprocessing and Microprogramming* 15(5), 1985, 253–261 [C, CR]; reprinted in his *Computing: A Human Activity* (1992) [C, A bibliography] and in Appendix B ("Naur, Ehn, Musashi") of Cockburn's *Agile Software Development* (2002), whose credit line reads "'Programming as Theory Building' by Peter Naur, from Computing: A Human Activity, ACM …" [C, A; CK search text, the contents and credit lines].
- The abstract, as the bibliography on his site quotes it: the key issue in programming "is to have the programmers build a theory of the way the matters at hand may be supported by the execution of a program. Such a view leads to a notion of program life that depends on the continued support of the program by programmers having its theory. Further, on this view the notion of a programming method, understood as a set of rules of procedure to be followed by the programmer, is based on invalid assumptions and so has to be rejected. As further consequences of the view, programmers have to be accorded the status of responsible, permanent developers and managers of the activity of which the computer is a part, and their education has to emphasize the exercise of theory building, side by side with the acquisition of knowledge of data processing and notations" [C, as quoted in NB].
- The thesis in the text: "programming properly should be regarded as an activity by which the programmers form or achieve a certain kind of insight, a theory, of the matters at hand. This suggestion is in contrast to what appears to be a more common notion, that programming …" [C, CK search text, joined from overlapping hits; the sentence's end not reached].
- Ryle: the programmer's knowledge is to "be regarded as a theory, in the sense of Ryle [1949]. Very briefly, a person who has or possesses a theory in this sense knows how to do certain things …" [C, CK search text; the rest of the sentence ("and in addition can support the actual doing with explanations, justifications, and answers to queries") is the earlier note's reading, U here]. The reference is to *The Concept of Mind* [C, CK search text].
- Not in the text of the program: "the theory built by the programmers has primacy over such other products as program texts, user documentation, and additional documentation such as specifications" [C, CK search text, joined from two overlapping hits]; "… primary item, the theory, is not, and cannot be, expressed, and so no question of the …"; "… merely from the documentation, is strictly impossible"; "… theory of it, is something that could not conceivably be expressed, but is inextricably bound to human beings" [C, CK search text, fragments, the last joined from two hits; the sentences' beginnings not reached]. The abstract's "programming method, understood as a set of rules of procedure to be followed by the programmer" is in the reprint as well [C, CK search text].
- The life and death of a program: "During the program life a programmer team possessing its theory remains in active control …"; "… program happens when the programmer team possessing its theory is dissolved. A dead program …" [C, CK search text, fragments: the second is the sentence on the death of a program, its first words not reached].
- Not re-checked, so [U] until read in a lawful copy: the Kuhn passage; "has no inherent division into parts"; the compiler case ("effectively destroyed its power and simplicity", "spot these cases instantly").
- **Word test.** "Theory" is Naur's word, in Ryle's sense; "Theory Building View" is his label [C, CK search text]. The SEP: "programming is a theory building process not in the sense that programs are theories, but because the successful program's development and life-cycle require that programmers and developers have theories of programs available. A theory is here understood, following Ryle (2009), as a corpus of knowledge shared by a scientific community about some set of empirical phenomena, and not necessarily expressed axiomatically or formally"; such theories he "deems … more fundamental, in software development, than documentations and specifications" [C, S1 § 4.1]. **The SEP's gloss and the paper differ:** the paper's theory is a person's knowing how to do things (the fragment above); "a corpus of knowledge shared by a scientific community" is the SEP's. Quote the paper for what a theory is, the SEP for where the field files it.
- **Reception.**
  - *Filed by the field:* the SEP sets it under the question whether programs are theories, as "A yet different approach" after Newell and Simon's thesis and its critics (Moor 1978; Thagard 1984) [C, S1 § 4.1]. Those critics answer the older thesis, not Naur.
  - *Taken up:* Daylight: "In hindsight, this paper was a starting point for the now-popular Agile Software Development movement (see e.g. Appendix B in Cockburn's book)" [C, A]. A lineage claimed in hindsight by the ACM's biographer: attributed.
  - *Re-appraised:* Barn and Clark (2011) hold that software engineering "is focussed primarily on methods, notations, lifecycles and the description of artifacts such as models", and that "a theory building view is more appropriate" [C, BC abstract]. In favour, a generation on. (**Tony** Clark: neither James nor Andy.)
  - *Opposed:* no published reply to the 1985 paper by a named critic was found in lawful reach. The position it rejects, a programming method as "a set of rules of procedure", is the one § 2.4 gives in Dijkstra's words. Wyssusek's "philosophical re-appraisal" (2007) is known from a search summary and from Barn and Clark's reference list (15th European Conference on Information Systems, 1505–1514) only [U as to what it argues]. **The page should not invent a critic:** it can say what the paper rejects and who held it, and that the encyclopedia treats the paper as one position among several.
  - Recent discussion of the paper and coding assistants is in essays, not studies [C-prior, `submissions/programming-languages-practice-research.md` l.171, there U]: out.

### 2.6 Programming languages, natural languages and mathematics (1975) [summary; matters to the language meta subject]

- "Programming Languages, Natural Languages, and Mathematics", *Communications of the ACM* 18(12), 1975, 676–683 [C, CR]. ACM's note: it "examines the similarities and differences between programming languages, natural languages, and mathematics. Can the rich past of the latter two help us anticipate future developments in programming?" [C, A bibliography]. His colleagues: he "gives a suggestive illumination of some social aspects of programming, drawing on similar historical experiences within natural languages and mathematics, the two closest relatives to programming among the intellectual disciplines" and expects "a widening split between the more academic, pure computer science oriented study of programming languages and the world of practical programming" to "persist indefinitely" [C, NB; which numbered item this describes is their reference 277, taken here to be the 1975 paper: U].
- The paper itself was not opened (ACM Digital Library). Two sentences on the page at most, through these summaries; a quotation only after it is read. It bears directly on *Natural and formal languages*: a backing proposal for later.

### 2.7 Against the mind as rule-follower (1986–2008) [summary, 2–3 sentences]

- His colleagues, 1988: he criticised "The notion often found within artificial intelligence research or cognitive science that the human mind works in a rule governed manner like an information processor" [C, NB].
- Daylight: "Though Peter does not want to be considered a philosopher, he acknowledges having been influenced by Popper, Quine, Russell, Ryle, and others"; "After studying the 1890 research of William James, Peter gradually developed his own theory of how mental processing works at the neural level of the nervous system. His 2006 Turing Award lecture gives a glimpse of his work in this area" [C, A]. The lecture: "Computing versus human thinking", *Communications of the ACM* 50(1), 2007, 85–94 [C, CR; not opened].
- In his own words (2000): "word meanings are personal images and feelings", and "linguistic contexts are personal and … continue to be formed and developed by every person engaged in linguistic activity"; of the information-processing model of a writer at work: "Claiming that the text I want to see is hidden somewhere in a memory within me is nonsense" [C, N-chi].
- The books: *Knowing and the Mystique of Logic and Rules* (1995) [C, CR, A]; *Antiphilosophical Dictionary* (Danish 1999, English 2001), whose preface opens "Judging from what is called philosophy, nonsense must be among the sturdiest plants there are" and names Russell's "On the Notion of Cause" as its model of analysis [C, N-anti]; *The Neural Embodiment of Mental Life by the Synapse-State Theory* (2008) [C, A bibliography, N-home]. ACM on the last: he "protests against the commonly held (yet barely questioned) belief that the mind works like a computer" [C, A bibliography].
- **Reception:** none found. No source opened assesses the synapse-state theory or the dictionary; the ACM page reports them without judgement. The page reports what the books claim, in a sentence or two, and says nothing about their standing. (A register trap: his own description of philosophy as "twaddle" is quotable as his, never paraphrased in page voice.)

### 2.8 Word test

- **"Backus–Naur form"**: Knuth's proposed name (1964) [C for the letter's title; content U]. **"Backus normal form"**: the earlier name [C, the letter's title]. In the 1960 report: "metalinguistic formulae" [C-prior]. Naur's own later phrase: "The notation introduced by Backus, BNF" [C, N-book].
- **"General snapshot"**: Naur's term; the field's word is "invariant" or "assertion" [C, NB; A; N-book].
- ***Datalogi***, "datalogy": his [C, A, NB]. Wikipedia redirects "Datalogy" to "Computer science": no link.
- **"Theory"**, **"Theory Building View"**: his, the first in Ryle's sense [C, CK search text]. He does not say "practice", "tacit knowledge" or "language game" [C-prior, the earlier note's word test].
- **"Software engineering"**: the 1968 conference's term, not his [C, NB]. **"Software crisis"**: the conference's [C, A]. **"Structured programming"**: Dijkstra and Wirth's programme, which he opposed [C, A].
- **"Agile"**: a later movement's word; the link to the 1985 paper is Daylight's "in hindsight" [C, A].
- **"Synapse-state theory"**, **"antiphilosophical"**: his [C, N-home, N-anti].

---

## 3. Page proposal (person template, `process/page-structure.md`)

Front matter: `title: "Peter Naur (1928–2016)"`, `lastmod: <build date>`. Description (proposal, 152 characters): "Peter Naur, Danish computer scientist: editor of the ALGOL 60 report, Backus–Naur form, general snapshots, datalogi, and programming as theory building."

Breadcrumb `… > Persons > Naur`; heading `# Peter Naur (1928–2016)`.

**Opening link.** No encyclopedia entry on him. Proposal: the ACM A. M. Turing Award page, https://amturing.acm.org/award_winners/naur_1024454.cfm (Daylight's signed biography; the form of Lambek's page), which is also a References entry. Alternative: his own site, http://www.naur.com/ .

**Life (no heading).** First sentence (proposal): "[Peter Naur](https://amturing.acm.org/award_winners/naur_1024454.cfm), the Danish computer scientist who edited the [report on ALGOL 60](#naur-1960) (1960) and wrote ["Programming as Theory Building"](#naur-1985) (1985), was born in Frederiksberg in 1928." Then § 2.1: astronomy at Copenhagen; Cambridge and the EDSAC; the Observatory; the doctorate of 1957; Regnecentralen from 1959; professor of *datalogi* at Copenhagen from 1969; the Turing Award of 2005 with its citation; died in Herlev in 2016. [von Neumann](/positioning/persons/v/von-neumann/) only if the American year is told.

**Sections** (the Lambek and Hilbert form: a few `##` groups, bold-term paragraphs; critics inside each paragraph; no Legacy section; no closer proposed):

1. `## ALGOL 60`
   - **The Bulletin and the report** (§ 2.2: how he became its editor; Backus's tribute as his site quotes it; "meta considerations" in Daylight's words; pointer to [Formal languages](/positioning/subjects/l/language/formal-languages/) for Backus's two requirements, not retold).
   - **The notation and its name** (§ 2.3: Backus's notation, Naur's use and changes; Knuth's 1964 proposal; Naur's own "the notation introduced by Backus"; nothing on his objecting unless sourced).
2. `## Programs and proofs`
   - **General snapshots** (§ 2.4: the 1966 paper; Dijkstra's naming it with Floyd and Hoare; his own "usually impractical").
   - **Datalogi and software engineering** (§ 2.4: the word; the 1968 conference in a clause).
   - **Against method** (§ 2.4: his opposition to structured programming and to formalisation, in Daylight's and the ACM's words; Dijkstra's programme in Dijkstra's words as the other side).
3. `## Programming as theory building`
   - **The theory** (§ 2.5: the abstract as his site quotes it; [Ryle](/positioning/persons/r/ryle/)'s sense of the word; not in the program text, in fragments or, after the lending copy is read, in sentences).
   - **How it was received** (§ 2.5: the SEP's placing and its different gloss; Daylight's agile lineage, attributed; Barn and Clark; the rejected position's holders; no invented critic).
4. `## Language and mind`
   - **Programming languages and natural languages** (§ 2.6: two sentences through the summaries).
   - **Against the information-processing mind** (§ 2.7: his colleagues' sentence; [James](/positioning/persons/j/james/); the 2000 paper's words; the books named; no verdict).

Length target: 900–1,400 words body; groups 1 and 3 about a third each. Cut order if over: datalogi's detail, the compilers, the later books.

**See also:** only what the body does not link. Candidates: [Domain-specific languages](/positioning/subjects/d/domain-specific-languages/) no (nothing on the page says it); [Kuhn](/positioning/persons/k/kuhn/) only if the Kuhn passage of the 1985 paper is read and used in the body, in which case it is a body link. Likely none.

**Index entry** (`docs/positioning/persons/index.md`; in the N list after `Narkhede, Neha` l.334 and before `Nelson, Richard R.` l.335; in the N roster line l.329 after "Neha&nbsp;Narkhede"): `[Naur, Peter (1928–2016)](/positioning/persons/n/naur/) · computer scientist` with summary (proposal): "A Danish computer scientist, first an astronomer, professor of *datalogi* at Copenhagen. Known as editor of the report on ALGOL 60 (1960), whose syntax notation became known as Backus–Naur form, for general snapshots, an early technique for proving programs correct, and for "Programming as Theory Building" (1985), which holds that a program lives in the understanding of its programmers, not in its text." Roster: `[Peter&nbsp;Naur](/positioning/persons/n/naur/)`. Check clause by clause against the built page; the last clause needs the 1985 sentences read (open check 2).

---

## 4. References-ready entries

DOIs resolved through Crossref this round [C, CR] unless marked. On his own page Naur's name is bold and unlinked. **Existing entry texts copied exactly** from *Formal languages* and the person pages named; only the author link changes.

Naur's works:
- `naur-1960` **Naur, Peter** (ed.), [John W. Backus](https://en.wikipedia.org/wiki/John_Backus), [John McCarthy](https://en.wikipedia.org/wiki/John_McCarthy_(computer_scientist)) and colleagues (1960). [Report on the algorithmic language ALGOL 60](https://doi.org/10.1145/367236.367262). *Communications of the ACM* 3(5): 299–314. [text as on `formal-languages/index.md` l.45, with his own name unlinked; McCarthy's link follows the McCarthy page if built. **Page conflict, recorded, not changed:** Crossref gives 299–311 and now lists Naur as editor; the site and Wikipedia give 299–314]
- `naur-1963` **Naur, Peter** (ed.), [John W. Backus](https://en.wikipedia.org/wiki/John_Backus) and colleagues (1963). [Revised report on the algorithmic language ALGOL 60](https://doi.org/10.1145/366193.366201). *Communications of the ACM* 6(1): 1–17. [only if the page names it]
- `naur-1966` **Naur, Peter** (1966). [Proof of algorithms by general snapshots](https://doi.org/10.1007/BF01966091). *BIT* 6(4): 310–316.
- `naur-1966b` **Naur, Peter** (1966). [The science of datalogy](https://doi.org/10.1145/365719.366510). *Communications of the ACM* 9(7): 485. [not opened; only if the page cites it]
- `naur-1974` **Naur, Peter** (1974). [*Concise Survey of Computer Methods*](http://www.naur.com/Conc.Surv.html). Lund: Studentlitteratur. [the link is his own page of contents and chapter summaries, which is what was read]
- `naur-1975` **Naur, Peter** (1975). [Programming languages, natural languages, and mathematics](https://doi.org/10.1145/361227.361229). *Communications of the ACM* 18(12): 676–683. [not opened]
- `naur-1982` **Naur, Peter** (1982). [Formalization in program development](https://doi.org/10.1007/BF01934408). *BIT* 22(4): 437–453. [not opened]
- `naur-1985` **Naur, Peter** (1985). [Programming as theory building](https://doi.org/10.1016/0165-6074(85)90032-8). *Microprocessing and Microprogramming* 15(5): 253–261. Reprinted in Alistair Cockburn, [*Agile Software Development*](https://archive.org/details/agilesoftwaredev0000cock), 2002, from whose search text it is quoted. [the last clause in whatever form the page settles for lending-copy search text ("Quoted from the reprint's search text; no pages."); the earlier notes' pointers to the "1985-naur" item and the course copy are not to be used]
- `naur-1992` **Naur, Peter** (1992). *Computing: A Human Activity*. New York: ACM Press/Addison-Wesley. [C, A bibliography; only if named]
- `naur-1995` **Naur, Peter** (1995). [*Knowing and the Mystique of Logic and Rules*](https://doi.org/10.1007/978-94-015-8549-1). Dordrecht: Kluwer Academic Publishers. [place U]
- `naur-2000` **Naur, Peter** (2000). [CHI and human thinking](http://www.naur.com/CHI2.html). *Proceedings of NordiCHI 2000*, Stockholm, 23–25 October 2000. Quoted from the author's copy.
- `naur-2001` **Naur, Peter** (2001). [*Antiphilosophical Dictionary: Thinking – Speech – Science/Scholarship*](http://www.naur.com/Antiphil.html). naur.com publishing. First in Danish, 1999. [the link is his page with the preface, which is what was read]
- `naur-2007` **Naur, Peter** (2007). [Computing versus human thinking](https://doi.org/10.1145/1188913.1188922). *Communications of the ACM* 50(1): 85–94. Turing Award lecture. [not opened; that the lecture was given in 2006: A]
- `naur-2008` **Naur, Peter** (2008). [*The Neural Embodiment of Mental Life by the Synapse-State Theory*](http://www.naur.com/Naur-Embody-Book.pdf). naur.com publishing. [the address is the one his site links; the PDF was not opened: check that it resolves]

Others:
- `backus-1959` **[Backus, John W.](https://en.wikipedia.org/wiki/John_Backus)** (1959). [The syntax and semantics of the proposed international algebraic language of the Zurich ACM-GAMM Conference](https://softwarepreservation.computerhistory.org/ALGOL/paper/Backus-Syntax_and_Semantics_of_Proposed_IAL.pdf). *Proceedings of the International Conference on Information Processing*, Paris, June 1959. Paris: UNESCO. [text as on `formal-languages/index.md` l.33]
- `barn-2011` **Barn, Balbir S.** and Tony Clark (2011). [Re-thinking software engineering approaches: a critical reflection on theory building](https://doi.org/10.5220/0003610700590064). In *Proceedings of the 6th International Conference on Software and Database Technologies (ICSOFT 2011)*, 59–64. SciTePress. [venue, pages and DOI C, the paper's own citation line and Crossref; the abstract and introduction were read in the publisher's PDF, https://www.scitepress.org/Papers/2011/36107/36107.pdf . **No Wikipedia link:** "Tony Clark" is a baseball player [C, W]]
- `cockburn-2002` **[Cockburn, Alistair](https://en.wikipedia.org/wiki/Alistair_Cockburn)** (2002). [*Agile Software Development*](https://archive.org/details/agilesoftwaredev0000cock). Boston: Addison-Wesley. [publisher and place U; only if cited apart from `naur-1985`]
- `daylight-acm` **Daylight, Edgar G.** [Peter Naur](https://amturing.acm.org/award_winners/naur_1024454.cfm). A. M. Turing Award laureates, Association for Computing Machinery. [no date on the page; read through the Wayback Machine, snapshot of 20 May 2026; no Wikipedia article for Daylight [C, W]]
- `dijkstra-1974` **[Dijkstra, Edsger W.](https://en.wikipedia.org/wiki/Edsger_W._Dijkstra)** (1974). [Letter to H. Bekić, 8 October 1974](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD454.html). EWD 454, E. W. Dijkstra Archive, University of Texas at Austin.
- `dijkstra-1976` **[Dijkstra, Edsger W.](https://en.wikipedia.org/wiki/Edsger_W._Dijkstra)** (1976). [Programming: from craft to scientific discipline](https://www.cs.utexas.edu/~EWD/transcriptions/EWD05xx/EWD566.html). EWD 566, E. W. Dijkstra Archive, University of Texas at Austin. [year: the text speaks of 1976 as the current year and cites a June 1976 report; a date line was not seen: check before use]
- `floyd-1967` **[Floyd, Robert W.](https://en.wikipedia.org/wiki/Robert_W._Floyd)** (1967). [Assigning meanings to programs](https://doi.org/10.1090/psapm/019/0235771). In *Mathematical Aspects of Computer Science*, Proceedings of Symposia in Applied Mathematics 19, 19–32. Providence: American Mathematical Society. [text as on `formal-languages/index.md` l.40]
- `hoare-1969` **[Hoare, C. A. R.](https://en.wikipedia.org/wiki/Tony_Hoare)** (1969). [An axiomatic basis for computer programming](https://doi.org/10.1145/363235.363259). *Communications of the ACM* 12(10): 576–580. [text as on `formal-languages/index.md` l.43]
- `knuth-1964` **[Knuth, Donald E.](https://en.wikipedia.org/wiki/Donald_Knuth)** (1964). [Backus normal form vs. Backus Naur form](https://doi.org/10.1145/355588.365140). *Communications of the ACM* 7(12): 735–736. [text as in `submissions/formal-languages-research.md` l.215; not on any page yet; not opened]
- `ryle-1949` **[Ryle, Gilbert](/positioning/persons/r/ryle/)** (1949). *The Concept of Mind*. London: Hutchinson. [text as on `descartes.md`]
- `james-1890` **[James, William](/positioning/persons/j/james/)** (1890). [*The Principles of Psychology*](https://www.gutenberg.org/ebooks/57628), 2 vols ([vol. 2](https://www.gutenberg.org/ebooks/57634)). New York: Henry Holt. [text as on `renouvier.md`; only if the page cites the book rather than pointing to James]
- `sveinsdottir-1988` **[Sveinsdottir, Edda](https://en.wikipedia.org/wiki/Edda_Sveinsdottir)** and Erik Frøkjær (eds) (1988). [Bibliography of Peter Naur](http://www.naur.com/bibliography.html). DIKU-rapport 88/22, Datalogisk Institut, University of Copenhagen; with supplement, version of 6 May 2002. [as on his site; no Wikipedia article for Frøkjær [C, W]]
- `angius-2025` **Angius, Nicola**, Giuseppe Primiero and Raymond Turner (2025). [The philosophy of computer science](https://plato.stanford.edu/entries/computer-science/). *Stanford Encyclopedia of Philosophy* (first published 20 August 2013; substantive revision 3 February 2025). [not yet an entry on the site [C, grep]]
- The ACM press release of 1 March 2006, "Software Pioneer Peter Naur Wins ACM's Turing Award", as reproduced at http://www.naur.com/ACM.html : an entry only if the page quotes it.

Wikipedia identity [C, W batch API]: `Peter_Naur`, `John_Backus`, `Donald_Knuth`, `Edsger_W._Dijkstra`, `Alistair_Cockburn`, `Brian_Randell`, `Niklaus_Wirth`, `Edda_Sveinsdottir`, `Christiane_Floyd`, `Regnecentralen`, `Backus–Naur_form`, `ALGOL_60` exist and are the right subjects. No article: Edgar G. Daylight, Erik Frøkjær, Balbir Barn. Traps: "Datalogy" redirects to "Computer science"; "Tony Clark" is a baseball player.

---

## 5. Ripple list (if the page is built)

Link target `/positioning/persons/n/naur/`.

1. `subjects/l/language/formal-languages/index.md` l.45: entry `naur-1960`, author link Wikipedia → person page. (The same line carries McCarthy's name: if both pages are built, this line is edited once, for both, never side by side.)
2. same, l.22: in-text "Peter Naur" stays routed to `#naur-1960`.
3. `persons/index.md`: the new entry and roster name (§ 3).

No other page names him.

Backing that flows the other way (proposals, Jules's call; none is a ripple edit):
- `formal-languages/index.md` l.22: "taken up by others, among them Robert Floyd (1967) and Tony Hoare (1969)". Dijkstra names Naur's 1966 paper with these two (§ 2.4); "among them" could become "Peter Naur (1966), Robert Floyd (1967) and Tony Hoare (1969)" with entry `naur-1966`, once the Naur page backs it. Note what the 1966 paper is: a proof technique, where Backus's "meaning" asked for a description of semantics; the page's sentence would need its verb checked.
- `persons/r/ryle.md`: Naur's use of Ryle's notion of theory (the earlier note's proposal), now with a lawful fragment behind it; a sentence there only after the 1985 passage is read whole.
- `persons/k/kuhn.md`: the Kuhn passage is [U] here: no proposal until read.
- *Natural and formal languages*: the 1975 paper (§ 2.6), after it is opened.
- `candidates.md`: Naur moves off the list when built. Backus, Knuth and Dijkstra are the names this page leans on that have no page: Backus twice on the site already (FORTRAN, the 1959 paper).
- The two earlier notes that quote the 1985 paper from the third-party copies: their quotations stand as [U] until re-read (§ *Marks*); `plan/person-housekeeping/queue.md` is the place to flag it.

---

## 6. Discard list

- Childhood and family, the divorce, the marriage to Christiane Floyd [A, W]: out.
- The orbit calculations, minor planet 51 Nemausa, the EDSAC programme's details [A, W]: a clause in the life paragraph at most.
- The parameter-passing dispute with the ALCOR group (static against dynamic procedures) [A]: detail of ALGOL's design.
- The GIER and DASK machines, paging, multipass translation [A, NB]: one clause.
- Action clusters (1969); the go-to priority ("before anybody else") [NB]: out, the second as a priority claim.
- IFIP Working Group 2.1, editorial boards [W].
- Ingerman's "Pāṇini–Backus form" [SA]: reception, already discarded for the Pāṇini page.
- "The Copenhagen tradition" of computer-science teaching (Sveinsdottir and Frøkjær 1988) beyond the word *datalogi*.
- Wikipedia's "can possibly be identified with the empiricist school": an unsourced label.
- The synapse-state theory's detail (the "jumping-octopus" and "site-of-buildings" metaphors) [N-chi]: the page names the theory, no more.
- His music writings (Haydn symphonies) and the papers on stuttering and Alzheimer's listed on his site.
- ACM's and Intel's praise in the press release ("elegant simplicity", "watershed") [PR]: verdicts.

---

## 7. Sources opened

- **S1** Nicola Angius, Giuseppe Primiero and Raymond Turner, "The Philosophy of Computer Science", *SEP* (first published 20 August 2013; substantive revision 3 February 2025), § 4.1 and bibliography. https://plato.stanford.edu/entries/computer-science/
- **A** Edgar G. Daylight, "Peter Naur", ACM A. M. Turing Award page, and its "Short Annotated Bibliography", through the Wayback Machine (snapshots of 20 May and 3 May 2026), in full. https://amturing.acm.org/award_winners/naur_1024454.cfm
- **N-home** Naur's site, introduction. http://www.naur.com/
- **NB** E. Sveinsdottir and E. Frøkjær (eds), *Bibliography of Peter Naur*, DIKU-rapport 88/22, with supplement of 2002: preface, biography (quoting the 1986 IEEE Computer Pioneer Award document), "On the Contributions of Peter Naur to the Computer Field". http://www.naur.com/bibliography.html
- **N-book** *Concise Survey of Computer Methods* (1974): contents and chapter summaries on his site. http://www.naur.com/Conc.Surv.html
- **PR** ACM press release of 1 March 2006, as reproduced on his site. http://www.naur.com/ACM.html
- **N-chi** Naur, "CHI and Human Thinking" (NordiCHI 2000), the author's copy, §§ 1–3. http://www.naur.com/CHI2.html
- **N-anti** *Antiphilosophical Dictionary*: preface and cover text on his site. http://www.naur.com/Antiphil.html
- **CK** Alistair Cockburn, *Agile Software Development* (2002), archive.org lending scans `agilesoftwaredev0000cock` and `agilesoftwaredev0000cock_e0i5`: search text only, for the reprint of Naur 1985 (phrases listed in § 2.5).
- **EWD454**, **EWD566** E. W. Dijkstra Archive, University of Texas at Austin: the letter to Bekić of 8 October 1974; "Programming: from craft to scientific discipline". https://www.cs.utexas.edu/~EWD/
- **BC** Barn and Clark, "Re-thinking Software Engineering Approaches" (2011), the publisher's PDF, first page. https://www.scitepress.org/Papers/2011/36107/36107.pdf
- **SP** Computer History Museum, Software Preservation Group, ALGOL page (the ALGOL Bulletin; the Peter Naur papers at datamuseum.dk). https://softwarepreservation.computerhistory.org/ALGOL/
- **SA** Evelyn Lamb, "A Feat of Mathematical Eponymy", *Scientific American* blog *Roots of Unity*. https://www.scientificamerican.com/blog/roots-of-unity/a-feat-of-mathematical-eponymy/
- **CR** Crossref API records for the DOIs in § 4.
- **W** English Wikipedia through the API: "Peter Naur" (summary and wikitext); title checks in § 4.
- Site and notes: grep of `docs/`, `submissions/`, `plan/` (§ 1).

## 8. Open checks

1. **Knuth's letter** (1964) read, for what it argues and its wording; and **Naur's own statement on the name** (his 1978 paper "The European side of the last phase of the development of ALGOL 60" with its discussion, https://doi.org/10.1145/800025.1198353 ; Daylight and Naur, *Pluralism in Software Engineering: Turing Award Winner Peter Naur Explains*, 2011). Until then the page does not say that he objected.
2. **The 1985 paper read as sentences** in a lawful copy: the lending copy of Cockburn 2002 (or of *Computing: A Human Activity*, 1992) opened in a browser, with page numbers; the passages listed [U] in § 2.5 (Kuhn; "no inherent division into parts"; the compiler case) and the beginnings of the sentences now held as fragments.
3. Backus's 1978 tribute at source (the conference record), to settle the two wordings and "Paris" against "January 1960".
4. Any direct exchange between Naur and Dijkstra or Wirth on structured programming or formalisation; any named critic of the 1985 paper. Wyssusek (2007), "A philosophical re-appraisal of Peter Naur's notion of 'programming as theory building'" (ECIS 2007), if an open copy is reached.
5. The 1975 paper and the 2007 Turing lecture opened (ACM Digital Library), before anything is quoted from them.
6. Retirement: 1998 (his site, the press release) or 1999 (the ACM Turing page).
7. That the "::=" and "|" symbols are Naur's change: a source beyond Wikipedia (the report and Backus 1959 compared, both in the Computer History Museum's copies).
8. The co-editor and exact title of the 1968 NATO report; the year of EWD 566.
9. The ALGOL 60 report's pages (299–314 on the site, 299–311 in Crossref): one entry text everywhere, whichever is right.
10. The live address of the ACM page, and http://www.naur.com/Naur-Embody-Book.pdf : a browser look.

## 9. Blocked sources

- ACM Digital Library (403 to automated requests): Knuth 1964, https://dl.acm.org/doi/10.1145/355588.365140 ; Naur 1975, https://doi.org/10.1145/361227.361229 ; Naur 2007, https://doi.org/10.1145/1188913.1188922 ; Naur's 1978 conference paper, https://doi.org/10.1145/800025.1198353 ; "The science of datalogy", https://doi.org/10.1145/365719.366510 . An archived copy of the Knuth PDF exists in the Wayback Machine; fetching it was refused by the session's permission rules and was not pursued.
- CaltechAUTHORS: the record for Knuth's letter is metadata only, https://resolver.caltech.edu/CaltechAUTHORS:20161116-173651060 .
- amturing.acm.org (403): both pages read through the Wayback Machine.
- cacm.acm.org (403): the obituary notice, https://cacm.acm.org/?p=76995 .
- Elsevier: the 1985 paper, https://doi.org/10.1016/0165-6074(85)90032-8 (paywalled; not tried beyond Crossref).
- core.ac.uk and aisel.aisnet.org (bot checks): Wyssusek 2007, https://core.ac.uk/download/301350883.pdf .
- lonelyscholar.com and http://www.naur.com/Conversations.pdf (404): Daylight's book of conversations.
- archive.org: the per-book search-inside endpoint answers 403 for lending copies; the site's full-text search worked, slowly, and is what CK rests on. Lending copies to open in a browser: https://archive.org/details/agilesoftwaredev0000cock , https://archive.org/details/agilesoftwaredev0000cock_e0i5 .

## Cold check (2026-12-22)

Independent check, by a reader who did not write the note. Re-opened this round: S1 in full text; A and its bibliography page through the Wayback Machine (snapshots of 20 May and 3 May 2026); N-home, NB, N-book, PR and N-chi on his own site; EWD 454 and EWD 566; BC (the publisher's PDF); SP; SA; the Crossref API for thirteen DOIs; the Wikipedia API (identity, and the wikitext of "Peter Naur" and "Backus–Naur form"); grep of `docs/`, `submissions/` and `plan/`. **New sources:** archive.org's own lending scan of Naur's *Computing: A Human Activity* (1992), `computinghumanac0000naur`, which reprints the 1985 paper as its section 1.4: search text only, a line around each phrase, no page read; the catalogue records of the two Cockburn scans and of the item "1985-naur"; the preface of the *Antiphilosophical Dictionary* at http://www.naur.com/new.html . **Not opened, by rule:** the item "1985-naur" (archive.org's catalogue files it in the community collection: a user upload) and the university course copy of the 1985 paper. Blocked: the ACM Digital Library (403); Britannica (403); the archived capture of ACM's own PDF of Knuth's letter exists (snapshot of 28 June 2025) and fetching it was refused by this session's permission system, as it was for the note.

### Confirmed

- **Site table and ripple (grep `docs/`):** Naur is named only on `formal-languages/index.md` l.22 and l.45, as given; no other page, no post. Slug `naur` free. The existing entry texts (`naur-1960`, `backus-1959`, `floyd-1967`, `hoare-1969`) are copied exactly. Nothing on the site says "theory building", *datalogi*, structured programming or the 1968 conference. Index position (after Narkhede l.334, before Nelson l.335; roster l.329) right. Description: 152 characters, as stated.
- **Life (A, NB, N-home, PR):** born 25 October 1928, Frederiksberg; died 3 January 2016, Herlev; the schoolboy work "with the guidance of the staff of the Copenhagen University Observatory"; mag. scient. 1949; King's College, Cambridge, 1950–51 and the EDSAC programme; the United States 1952–53, Aiken and von Neumann; the Observatory 1953–59; "dr. phil. 1957" against the ACM's "PhD"; "1959-69 at Regnecentralen and lecturer at Danmarks Tekniske Højskole and Niels Bohr Institute" against the ACM's "lecturer at Copenhagen University"; "a chair of datalogy was set up in 1969, with Naur as the first professor, by invitation"; the retirement conflict exactly as stated ("1969-98" and "retiring in 1998" against "He retired in 1999 at the age of 70"); the four honours; the citation; co-editor of *BIT* "since its start in 1960"; president of Dansk Selskab for Datalogi "until 1982 since its founding in 1966". A is signed "Author: Edgar G. Daylight" and says "This profile borrows much from two interviews with Peter Naur".
- **ALGOL (A, NB, PR, SP):** every Daylight sentence quoted in §§ 2.2–2.4 (the Bulletin; "sole editor of the very influential ALGOL 60 report"; "meta considerations"; "to be understood as approximations"; "one of many attempts to solve this vexing problem of the 1950s … Peter modified Backus's notation in slight but important ways … and used it to write a new report"); NB's "one of the thirteen international scientists"; Backus's tribute in NB's wording, introduced there as his "expression at a conference in 1978 on the history of programming languages", and the shorter wording with "the January 1960 meeting" in PR; the Gier Algol sentence; PR's "Before publication of the Algol 60 Report …" and "what later became known as Backus-Naur Form (BNF)"; Perlis on the first Bulletin issue "that March", Naur its first editor.
- **N-book:** "The notation introduced by Backus, BNF, is described in detail" (the summary of chapter 8); the general-snapshot definition; "Such proofs are usually impractical, however"; the section title "A Basic Principle of Data Science"; Studentlitteratur, Lund, 1974.
- **Proofs and method:** the ACM bibliography's notes on the 1966, 1975 and 1982 papers and on the 2008 book, word for word; NB's "according to D. Gries actually the first article on proving programs correct", the go-to sentence ("before anybody else"), "software engineering - a term coined at the conference in Garmisch Partenkirchen held in October 1968", the datalogy sentence and the sentence on formal specifications. **EWD 566:** "Naur and Floyd gave a proof technique, Hoare was the one who stressed most clearly …"; the three Dijkstra fragments of § 2.4. **EWD 454:** the letter to Bekić of 8 October 1974, both sentences.
- **Language and mind:** NB's "rule governed manner like an information processor"; Daylight on Popper, Quine, Russell and Ryle and on William James; the three N-chi quotations ("word meanings are personal images and feelings", "linguistic contexts are personal … by every person engaged in linguistic activity", "Claiming that the text I want to see is hidden somewhere in a memory within me is nonsense"), NordiCHI 2000, Stockholm, 23–25 October 2000; N-home's list: *Antifilosofisk Leksikon* 1999, *Antiphilosophical Dictionary* 2001, the synapse-state book 2008.
- **S1 § 4.1:** "A yet different approach to the problem of whether programs are theories comes from the computer scientist Peter Naur (1985)", after Moor (1978) and Thagard (1984); the gloss "following Ryle (2009), as a corpus of knowledge shared by a scientific community …"; "more fundamental, in software development, than documentations and specifications". Dates of the entry as given. **BC:** both abstract phrases; Wyssusek 2007 in its reference list with pages 1505–1514. **SA:** Lamb's two sentences as quoted, without a source for Naur's dislike.
- **DOIs (Crossref):** all thirteen resolve to the named works with the details given: the Revised Report 6(1) 1–17; *BIT* 6(4) 310–316; "The science of datalogy" 9(7) 485; the 1975 paper 18(12) 676–683; *BIT* 22(4) 437–453; the 1985 paper 15(5) 253–261; the 1995 book (Crossref's publisher is Springer Netherlands, series Studies in Cognitive Systems); the 2007 lecture 50(1) 85–94; Barn and Clark 59–64; Knuth's letter, "backus normal form vs. Backus Naur form", 7(12) 735–736; Floyd 19–32; Hoare 576–580; Naur's 1978 paper 92–139. The ALGOL 60 report: Crossref has 299–311 and Naur as editor, as the note says.
- **Wikipedia:** identities as listed; "Datalogy" redirects to "Computer science"; "Tony Clark" is the baseball player; no article for Daylight, Frøkjær or Barn. The sentence on his dislike of the name stands in "Peter Naur" with no reference.

### Corrected

1. **The 1985 paper has a better lawful copy than the one the note used.** archive.org holds its own lending scan of *Computing: A Human Activity* (1992), Naur's own collection, where the paper is section 1.4 ("1.4.8 Programmers' Status and the Theory Building View", "1.4.9 Conclusions"). Its search text confirms, as fragments and without pages:
   - "activity by which the programmers form or achieve a certain kind of insight, a theory, of the matters at hand";
   - "or possesses a theory in this sense knows how to do certain things and in addition can support the actual" … "doing with explanations, justifications, and answers to queries, about the activity of concern": the second half of the Ryle sentence, which § 2.5 held as [U], is now [C, search text];
   - "the theory could not, in principle, be expressed in terms of rules. In fact, the similarities in question are not, and cannot be, expressed in terms of criteria, no more than the similarities …": the passage the earlier note tied to Kuhn; Kuhn's name is not in the fragments reached;
   - "that a theory held by a person has no inherent division into parts and no inherent ordering. Rather, the …";
   - "theory built by the programmers has primacy over such other products as program texts, user documentation …";
   - "the primary item, the theory, is not, and cannot be, expressed, and so no question of the form of its expression …";
   - "… mentation, is strictly impossible. Lest this consequence may seem unreasonable …";
   - "conceivably be expressed, but is inextricably bound to human beings. It follows that in describing the …";
   - "in the form of patches that effectively destroyed its power and simplicity. The members of group A were able to spot these cases instantly and could propose simple and effective …";
   - "desired modification may usually be realized in many different ways, all correct"; "same execution behaviour, but which exist only as possibilities in the programmer's understanding";
   - "During the program life a programmer team possessing its theory remains in active control of the program"; "program happens when the programmer team possessing its theory is dissolved. A dead program may continue …";
   - "denoted the Theory Building View".
   So the three items § 2.5 lists as "[U] until read in a lawful copy" (the passage on rules, "no inherent division into parts", the compiler case) are confirmed as fragments. **Not reached:** "a more common notion, that programming should be regarded as a production of a program and certain other texts" (no hit, then time-outs), and Kuhn's name. The `naur-1985` entry should name this book, not Cockburn's: "Reprinted in his *Computing: A Human Activity* (1992)", with https://archive.org/details/computinghumanac0000naur as the lending copy. The catalogue also confirms Cockburn 2002 as "Boston : Addison-Wesley" (`cockburn-2002`: no longer [U]).
2. **The "abstract" in § 2.5 is not the abstract.** NB does not call it one: it introduces the passage with "Instead the key issue in programming '.. is to have the programmers build a theory …'". The 1992 text shows two different sentences: one that runs "demands, it is concluded that the proper, primary aim of programming is, not to produce programs, but to have …", and one that runs "of programming, it is argued that the primary aim of programming is to have the programmers build a theory of the way the matters at hand may be supported by the execution …". NB's passage continues the second, which by its wording and the section list is the paper's Conclusions; the first reads like the abstract. Write "in the paper's words, as the bibliography on his site quotes them", not "the abstract". Which section each sentence stands in needs the page read.
3. **The dictionary's preface is not at the address given.** `http://www.naur.com/Antiphil.html` carries the English edition's description, back-cover text and reviews ("102 pages, naur•com publishing"); it has neither "Judging from what is called philosophy, nonsense must be among the sturdiest plants there are" nor Russell's "On the Notion of Cause". Both are in the Preface at http://www.naur.com/new.html , the page for the Danish edition ("published on 1999 March 4 … naur.com publishing, ISBN 87-987221-0-7, 110 pages"), which prints the preface in English. There he writes "I came across Bertrand Russell's essay On the Notion of Cause", that Russell "shows that what is said in the handbook is unclear and self-contradictory", and "I have never found other analyses like Russell's"; "model of analysis" is the note's summary, not his phrase. "Twaddle" is there as "a common line in all the philosophical twaddle". N-anti in § 7 and the link in `naur-2001` need the second address for what is quoted.
4. **Who organised the Copenhagen conference.** A: "Peter, Jensen, and Bech quickly organized a conference in Copenhagen in February 1959". The note has Naur and Jensen; the study of the Zurich report was theirs, the conference had three organisers.
5. **Open checks closed by sources already in the note:**
   - No. 8, the 1968 report: EWD 566 cites "[6] Naur, P. and Randell, B., 'Software Engineering', Report on a Conference Sponsored by the NATO Science Committee, January 1969". Randell is [C, EWD 566]; NB has Naur as "co-editor of the report on the first conference on Software Engineering in 1968".
   - No. 8, the year of EWD 566: the text has "Another year later, in 1976, a draft proposal …" and cites a report of June 1976; it carries no date line (the transcription was "revised Mon, 25 Aug 2008"). 1976 is the earliest possible year, not a stated one: give the entry as "(c. 1976)" or cite it by number only.
   - § 2.6, "their reference 277, taken here to be the 1975 paper": NB's list has "277. Programming Languages, Natural Languages, and Mathematics. Comm. ACM 18, 12 (December 1975), pp. 676-683." The [U] goes.
   - EWD 566 has one more sentence the page can use: "Floyd's paper [2] was given greater publicity than Naur's earlier one [1]; we must conclude that Naur's paper was published ahead of its time."
6. **Wikipedia on the name "Backus normal form".** The article "Backus–Naur form" says Naur "named it *Backus normal form* in the committee's 1963 report" and quotes Knuth for the notation being "not a normal form in the conventional sense". Neither was checked at source; the first, if true, bears directly on § 2.3 and is worth one look at the Revised Report.

### Knuth's letter and Naur's objection

- **Knuth 1964.** Citation confirmed (Crossref). The lawful copy is the publisher's own, https://dl.acm.org/doi/pdf/10.1145/355588.365140 : Wikipedia's citation marks the DOI free to read, machines get 403, and whether it opens in a browser was not seen. An archived capture of that same publisher PDF exists; fetching it was refused here, and was not attempted another way. Until Jules opens it, what the letter argues rests on quoting sources only: Lamb ("Backus Normal Form is not technically a normal form"; her own words, not Knuth's) and Wikipedia's fragment "not a normal form in the conventional sense" (marked as quoted there). The page can state the letter's title, author, venue and date, and that it proposed the name; nothing of its argument in Knuth's words.
- **Naur's objection to the name: drop it.** No source opened carries a statement of his. Wikipedia's sentence has no reference; Lamb gives none. His 1992 book could not be searched for it (the search service refused the phrase); his 1978 paper and Daylight's 2011 book stayed out of reach. What is checked is his usage ("The notation introduced by Backus, BNF", 1974) and his colleagues' ("now known as the Backus-Naur form (BNF), introduced by J.W. Backus and given a final form in the Report"). The note's own conclusion stands.

### The earlier notes and the unlawful copies (for the queue)

The 1985 paper is quoted in two working notes, and both rest on the user upload "1985-naur"; one also points to a course copy:

- `submissions/programming-languages-practice-research.md`: l.23 (one quotation); l.49–55 (the whole paragraph: "Read in full as reprinted [C, S4]" and six sub-points of quotations); l.119 (a paraphrase marked [C, S4]); l.127 (two quotations); l.151 (one quotation); l.155 (a claim marked [C, S4]); **l.181**, the source line S4, "Internet Archive item '1985-naur'. https://archive.org/details/1985-naur"; **l.182**, S5, Ehn's excerpt, "Same item as S4"; **l.210**, "a copy is at https://pages.cs.wisc.edu/~remzi/Naur.pdf".
- `submissions/programming-languages-meaning-research.md`: l.26, one quotation ("is not, and cannot be, expressed") carried over as "[C there]".
- `plan/language/concepts-and-language-games-consolidation.md` l.137 names Naur without quoting him.
- **No page under `docs/` quotes or cites the 1985 paper** (grep for the title, the paper's phrases and both addresses: nothing). No published sentence rests on the unlawful copies.

Every Naur quotation in those lines is now confirmed as a fragment in the lending copy (correction 1), except "more common notion … production of a program and certain other texts" (l.50) and the attribution of the rules passage to Kuhn (l.51). What remains for the queue is the two addresses (l.181, l.210), which must not be used or linked, the marks "[C, S4]" (now: search text of the 1992 lending copy, no pages), and S5: the Ehn excerpt was read in the same upload and has not been re-checked anywhere.

One neighbouring case, found on the way and closed: `formal-languages/index.md` l.22 quotes Floyd's Turing lecture ("programming languages typically encourage use of some paradigms and discourage others"), which the earlier notes checked in a course-page copy of the *Resonance* reprint (`submissions/formal-languages-research.md` l.110, 258, 306; `submissions/programming-languages-meaning-research.md` l.57, 161). The reprint's own publisher has it open (Indian Academy of Sciences, https://www.ias.ac.in/article/fulltext/reso/010/05/0086-0098); the sentence is there word for word. The site quotation stands; only the notes' source lines name the course copy. The same earlier note lists other archive.org items whose standing was not looked at here (l.183–189).

### Rulings needed

- **Opening link.** The ACM Turing page by the Lambek precedent (a signed biography, also the entry `daylight-acm`); it refuses machines, so a browser look first. His own site answers and is the fallback.
- **Quoting the 1985 paper from fragments.** The page's third section leans on this paper. Search text is lawful and confirms the wording, but every quotation is a line or two with its sentence cut at one end. Either the page quotes only what is whole in the fragments, or the sentences are read in the lending copy first (and get page numbers then).
- **The retirement year:** his own site and ACM's press release (1998) against ACM's Turing page (1999). The note's choice of his own site is reasonable; "retired in 1998" then needs N-home as its entry.

### Field view or the note's selection

- **"This is the turn the page should show: the author of an early proof technique became the critic of formalisation" (§ 2.4).** The two halves are sourced (the 1966 paper; "usually impractical"; Daylight on 1970), the "turn" is the note's reading; no source opened puts it that way.
- **"A starting point for the now-popular Agile Software Development movement":** Daylight's sentence, as the note says; the ACM bibliography repeats it in the present tense. Attributed, never page voice.
- **"The SEP's gloss and the paper differ" (§ 2.5):** now better founded, since the Ryle sentence is confirmed whole in two fragments; it is still the note's comparison and wants both wordings side by side, not a verdict.
- **"No published reply … was found":** a statement about this search, not about the literature. Dijkstra's sentences are his programme, not a reply; the note says so.
- **Index summary, "a program lives in the understanding of its programmers, not in its text":** a paraphrase. The paper's own terms are "program life" and the theory that "is not, and cannot be, expressed"; check the clause against the built page.
- **"First holder of the chair":** NB's "the first professor", a colleagues' statement on his own site.

### Could not check

- Knuth's letter; Naur's 1978 paper and its discussion; Daylight and Naur 2011; the 1975 paper and the 2007 lecture; "The science of datalogy" (all ACM, 403).
- Backus's tribute at source: two wordings, "Paris" against "January 1960", unresolved.
- That the "::=" and "|" symbols are Naur's change: Wikipedia and Daylight's "modified … in slight but important ways" only.
- Wyssusek 2007: the citation only.
- The pages of the ALGOL 60 report (299–314 on the site, 299–311 in Crossref).
- `http://www.naur.com/Naur-Embody-Book.pdf` answered 200 to a header request; the file was not opened.
- The live ACM page (403).
