# Kleppmann — checked material for the rework

2026-12-24. **LIGHT**: three good paragraphs, with a few wrong or unsupported words. "Turning the database inside out", which the Kafka page uses, is missing. Checked at the source named unless marked. **K** = his site (home page, December 2026). **L** = `kleppmann-2019`. **T** = `kleppmann-2015`. **A** = `kleppmann-2012`.

## Life

Co-founded Go Test It (sold 2009) and Rapportive (sold to LinkedIn 2012); worked at LinkedIn on Samza, a system for processing streams of data (T); research fellow at Cambridge 2015–2022 and at Munich 2022–2023; associate professor at Cambridge since January 2024 (K and his post of 4 January 2024). Doctorate at Cambridge 2019, on consistency in distributed systems: seen only in a search extract of the department's news page, which did not open. No birth year found.

UNCHECKED, cut or soften: graduation in 2006; "committer" on Samza (T: "working on Samza").

## Main ideas

- **Designing Data-Intensive Applications** (2017; second edition with Chris Riccomini, 2026) — *field; used by avro, schema-resolution*. Held. It explains the ideas behind databases and systems of many machines, and what each design gains and gives up (book's site).
- **Schema evolution** (2012; the book, first edition, ch. 4) — *used by avro, schema-resolution*. Held in half a sentence; **the reader/writer model is not explained**. Data outlive the program that wrote them, so their form changes. Protocol Buffers and Thrift give every field a number that must never be used again. Avro stores no numbers: the reader has the schema with which the data were written beside its own, and matches the fields by name (A).
- **Turning the database inside out** (talk 2014, text 2015) — *used by kafka/streaming-and-ecosystem*. **Not held.** A database keeps an internal list of all changes. Make that list the public centre, and derive tables, indexes and caches from it; each can be rebuilt from the list at any time (T). He says himself that "these ideas are nothing new". Link to [Jay Kreps](/positioning/persons/k/kreps/) for the log.
- **Local-first software** (2019, with Wiggins, van Hardenberg and McGranaghan) — *field*. Held, but the main point is missing: the copy on the user's own device is the *primary* one, and those on servers are secondary. Seven ideals: fast, on several devices, offline, working together, lasting, private, under the user's control. The page lists six and leaves out **collaboration**, which the essay sets as its hardest task (L).
- **CRDTs** — *field*. Held. Copies on several devices can be changed separately and then merged automatically. **Not his invention**: the name and definition are from Marc Shapiro and others, 2011 (Wikipedia; L also dates them to 2011). "Without conflicts" is too strong: if two people change the same property of the same thing, the data type keeps both values, and the program or the user must choose (L).
- **Automerge** — *field*. Held. An open-source library for this, for data shaped like JSON. It grew from his work with Alastair Beresford on a JSON data type (2017; L: "our earlier research on JSON CRDTs"). "One of the people behind" it: his own words (K). The Rust rewrite can go.
- **Proof by machine** (2017) — *field*. Held. With Gomes, Mulligan and Beresford he had a computer check proofs that three CRDTs bring all copies to the same state; by their account the first such theorems (abstract). Distinguished paper award (K).

## Firm words

- "Named local-first software": the essay says "we call this type of software local-first software".
- "A founder of local-first software" (description): one of four authors. "Co-author of the essay that named".
- "The reference point for the movement", "what established his reputation", "one of the clearest available accounts": no source. Cut.

## Critics

None found by name, and little searched. The limits which the authors state themselves serve well (L):

- it is meant for documents and personal data, not for banking, trade or social networks;
- the stored history of changes grows and slows the program;
- how the changes travel between devices is not solved by CRDTs.

## Present page

- "University profile" links to his own site a second time. Drop it.

## References

All can stay. Add `kleppmann-2015`, copied from `subjects/k/kafka/streaming-and-ecosystem.md` (own name unlinked), and

- <span id="kleppmann-2017b"></span>**Kleppmann, Martin** and Alastair R. Beresford (2017). [A conflict-free replicated JSON datatype](https://doi.org/10.1109/TPDS.2017.2697382). *IEEE Transactions on Parallel and Distributed Systems* 28(10): 2733–2746.
- <span id="shapiro-2011"></span>**Shapiro, Marc**, Nuno Preguiça, Carlos Baquero and Marek Zawirski (2011). [Conflict-free replicated data types](https://doi.org/10.1007/978-3-642-24550-3_29). In *Stabilization, Safety, and Security of Distributed Systems*, 386–400. Berlin: Springer.

(Both: Crossref only, not read.)

## Linking pages

- **avro/index**, **avro/schema-resolution**: "Ch. 4" fits the first edition. In the second, which the same entry names, chapter 4 is another one ("Storage and Retrieval"; search extract, UNCHECKED). Write "first edition, ch. 4".
- **kafka/streaming-and-ecosystem**: right.
- No post, seed, ring or vocabulary page names him.
