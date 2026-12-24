---
layout: default
lastmod: 2026-12-24
title: "Martin Kleppmann"
description: "Martin Kleppmann, computer scientist: Designing Data-Intensive Applications, schema evolution, local-first software, CRDTs."
summary: 'Martin Kleppmann is the Cambridge computer scientist who wrote *Designing Data-Intensive Applications*, on how large data systems are built and what each design costs. He explained how data can change their form over time without breaking the programs that read them. With others he named *local-first software*, in which the copy on one''s own device comes first. He works on *CRDTs*, data types whose copies can be changed separately and then merged.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Kleppmann

# Martin Kleppmann

{% include person-summary.html %}

[Kleppmann](https://martin.kleppmann.com/) studied computer science at Cambridge, co-founded two companies and worked at LinkedIn on processing streams of data ([2015](#kleppmann-2015)). He returned to research, at Cambridge and Munich, and has been an associate professor at Cambridge since 2024.

---

## Data

**Designing Data-Intensive Applications** (2017; second edition with Chris Riccomini, 2026) explains the ideas behind databases and *distributed systems*, which run on many machines, and what each design gains and gives up ([2017a](#kleppmann-2017)).

**Schema evolution** is changing the form of data, its *schema*, while old and new programs can still read them; it is needed because data written earlier are still in store when the program changes. Protocol Buffers and Thrift give every field a number, which must never be given to another field. [Avro](/positioning/subjects/a/avro/) stores no numbers: the reading program has the *writer's schema* beside its own, the *reader's schema*, and matches the fields by name ([2012](#kleppmann-2012)). The book treats it too (first edition, ch. 4).

**Turning the database inside out.** A database keeps an internal list of all changes. He proposed to make that list the public centre and to derive tables, indexes and caches from it, each of which can be rebuilt at any time. The ideas, he says, are not new ([2015](#kleppmann-2015)). On the list itself, the *log*, see [Jay Kreps](/positioning/persons/k/kreps/).

---

## Local-first software

**Local-first software** is the name he and three others gave in 2019 to software in which the copy on one's own device is the main one, and copies on servers are secondary. They set it seven aims: fast, on several devices, usable offline, good for working together, lasting, private and under the user's control ([2019](#kleppmann-2019)).

**CRDTs**, *conflict-free replicated data types*, are forms of data whose copies can be changed separately and then merged automatically ([Marc Shapiro and others](#shapiro-2011), who defined them). He and his co-authors see in them a foundation for local-first software. If two people change the same thing, both values are kept, and the program or the user must choose ([2019](#kleppmann-2019)).

**Automerge** is an open-source library of CRDTs, which grew from his work with Alastair Beresford ([2017b](#kleppmann-2017b); [2019](#kleppmann-2019)).

**Machine-checked proof.** With others he had a computer check proofs that three CRDTs bring all copies to the same state ([Victor Gomes and others](#gomes-2017)).

**Limits of local-first software.** It suits documents and personal data, the authors say, not banking or trade. With CRDTs the stored history of changes keeps growing, and they do not solve how changes travel between devices ([2019](#kleppmann-2019)).

---

## References

- <span id="gomes-2017"></span>**Gomes, Victor B. F.**, Martin Kleppmann, Dominic P. Mulligan and Alastair R. Beresford (2017). [Verifying strong eventual consistency in distributed systems](https://doi.org/10.1145/3133933). *Proceedings of the ACM on Programming Languages* 1(OOPSLA). Open copy: [author's site](https://martin.kleppmann.com/papers/crdt-isabelle-oopsla17.pdf).
- <span id="kleppmann-2012"></span>**Kleppmann, Martin** (2012). [Schema evolution in Avro, Protocol Buffers and Thrift](https://martin.kleppmann.com/2012/12/05/schema-evolution-in-avro-protocol-buffers-thrift.html). Blog post, 5 December 2012.
- <span id="kleppmann-2015"></span>**Kleppmann, Martin** (2015). [Turning the database inside-out with Apache Samza](https://martin.kleppmann.com/2015/03/04/turning-the-database-inside-out.html). Blog post, 4 March 2015; transcript of a talk at Strange Loop 2014.
- <span id="kleppmann-2017"></span>**Kleppmann, Martin** (2017a). *Designing Data-Intensive Applications*. Sebastopol, CA: O'Reilly Media. Second edition, with Chris Riccomini, 2026 ([publisher's page](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/)).
- <span id="kleppmann-2017b"></span>**Kleppmann, Martin** and Alastair R. Beresford (2017b). [A conflict-free replicated JSON datatype](https://doi.org/10.1109/TPDS.2017.2697382). *IEEE Transactions on Parallel and Distributed Systems* 28(10): 2733–2746.
- <span id="kleppmann-2019"></span>**Kleppmann, Martin**, Adam Wiggins, Peter van Hardenberg and Mark McGranaghan (2019). [Local-first software: you own your data, in spite of the cloud](https://doi.org/10.1145/3359591.3359737). In *Proceedings of the 2019 ACM SIGPLAN International Symposium on New Ideas, New Paradigms, and Reflections on Programming and Software (Onward! 2019)*, 154–178. Open copy: [Ink & Switch](https://www.inkandswitch.com/essay/local-first/).
- <span id="shapiro-2011"></span>**Shapiro, Marc**, Nuno Preguiça, Carlos Baquero and Marek Zawirski (2011). [Conflict-free replicated data types](https://doi.org/10.1007/978-3-642-24550-3_29). In *Stabilization, Safety, and Security of Distributed Systems*, 386–400. Berlin: Springer.

---

See also: [Apache Kafka](/positioning/subjects/k/kafka/)
