# Missing subjects: technology, computing and engineering

Scope: software and systems engineering, distributed systems, data and knowledge representation, human–computer interaction, design, philosophy of technology. AI only where `plan/improvement-reports/ai-scoping.md` does not already hold it.

**What the site holds now (checked in the repo, 2026-12-22):**
- The engineering-side subjects are the five Mycelium standards (Kafka, Git, Avro, URI, XPath) and Domain-specific languages.
- Persons: Kleppmann (local-first and CRDTs are on his person page, with no subject), Berners-Lee (Semantic Web on his person page), Latour (actor-network theory on his person page and in process philosophy), Luhmann, Ashby and Wiener.
- Cybernetics is held inside Complex adaptive systems → adjacent traditions.
- No hits anywhere in `docs/` for: Christopher Alexander or pattern language, Winograd, Engelbart, Suchman, Ihde or postphenomenology, Feenberg, Yuk Hui, Conway's law, Parnas, the actor model, Hewitt, Alan Kay, participatory design.
- Simondon appears only in passing (the Stengers and Di Paolo pages). "Philosophy of technology" appears once (Phenomenology).

**The measure of value used** comes from `docs/engineering/`:
- AI as the principal user.
- Self-contained packages "in the image of a cell".
- Protocols whose "generic names of its actions" get their meaning from the protocol, so `get` in one protocol is not `get` in another.
- "A request is the unit of change".
- Data change records as immutable streams; owner-owned data state.
- Private data on paired devices; peers and swarms; processing with "no coordinator".
- "Continuous improvement through dialogue … human or AI … equal standing".
- The language layer for DSLs.

It also comes from `docs/seed/engineering/`, where P2 maps the subject to the data owner and P3 maps sharing to the visibility of shared data state, and from the core values (belonging, privacy, creativity).

## Q1. Which missing technology subjects are of high value to SPLectrum?

### Takeaway
Four candidates stand out:
- **Philosophy of technology**, carrying Simondon and Hui's cosmotechnics.
- **The language/action perspective** in HCI and information systems.
- **Local-first software and the distributed-systems ideas under it**: CRDTs and Lamport's logical time.
- **Pattern language**, from Alexander to software patterns and the wiki.

Each names a field's own stream. None is a subject on the site or proposed in the improvement reports. Each touches a seed principle or the engineering design directly, not by analogy.

### Cited Findings

**1. Philosophy of technology** | philosophy / technology

- **What it is.** The SEP entry describes technology as "the totality of fabricated means used to achieve practical ends" together with the ways of conceiving and making them. It sorts the field into:
  - a *humanities* tradition (Mitcham's term), concerned with technology's meaning for society and culture;
  - an *analytic / engineering* tradition from the 1960s, which studies technology itself, including technology as design and the metaphysics of artifacts;
  - philosophy of engineering, emerging around 2000.

  Ernst Kapp first used the term "philosophy of technology", in 1877. — [SEP, Philosophy of Technology (first published 2009, revised 2026-07-10)](https://plato.stanford.edu/entries/technology/)
- **Principal figures named by the SEP.**
  - Humanities side: Heidegger, Anders, Gehlen, Marcuse, Jonas, Feenberg, Mumford, Ellul, Winner, Borgmann.
  - Postphenomenology: Ihde, Verbeek.
  - Analytic and engineering side: Bunge, Simondon, Herbert Simon, Vincenti, Pitt, Kroes and Meijers (the dual nature of artifacts).
  - Ethics and politics: Latour, Floridi, Haraway, Wajcman.

  — [SEP](https://plato.stanford.edu/entries/technology/)
- **Simondon.**
  - Works: *Du mode d'existence des objets techniques* (1958); *L'individu et sa genèse physico-biologique* (1964); *L'individuation psychique et collective* (1989).
  - "The individual subject is considered as an effect of individuation, rather than as a cause." Individuation draws on a pre-individual field it never exhausts, and proceeds by transduction in a metastable milieu.
  - He criticised Wiener's cybernetics for classifying technical objects by fixed criteria.
  - He influenced Deleuze, Latour, Stiegler and Yuk Hui.

  — [Wikipedia, Gilbert Simondon](https://en.wikipedia.org/wiki/Gilbert_Simondon). (The SEP has no Simondon entry: the URL returned 404.)
- **Yuk Hui.**
  - Cosmotechnics is "the unification of the cosmos and the moral through technical activities, whether craft-making or art-making", and these are defined differently across cultures.
  - "There is no one single technology, but rather multiple cosmotechnics."
  - The idea is developed against Heidegger's single trajectory of enframing (*Gestell*).

  — [Hui, "Cosmotechnics as Cosmopolitics", e-flux Journal #86, Nov 2017](https://www.e-flux.com/journal/86/161887/cosmotechnics-as-resistance/). Cosmotechnics is developed in *The Question Concerning Technology in China: An Essay in Cosmotechnics* (2016) — [search summary of secondary sources; Wikipedia, Yuk Hui](https://en.wikipedia.org/wiki/Yuk_Hui)

**2. Language/action perspective (LAP)** | HCI / information systems

- **What it is.**
  - LAP takes language as the core of cooperative human work, including work mediated by information systems.
  - It was founded by Fernando Flores and Terry Winograd, *Understanding Computers and Cognition* (1987).
  - Winograd (2006) summed up its principles as: all information is communication, and language is action; utterances create situations as well as describe them.
  - It rests on speech acts, which commit speakers to future actions.
  - It was taken up at Apple's ATG in the late 1980s and in business-process modelling in the 2000s, and it is "now peripheral to computer science" (Lyytinen 2004 notes its academic success but limited mainstream uptake).

  — [Wikipedia, Language/action perspective](https://en.wikipedia.org/wiki/Language/action_perspective)
- **Its critique of symbolic AI.** LAP's critique of symbolic AI's reliance on context-free facts, drawn from Heidegger, is linked to the second AI winter. — [same](https://en.wikipedia.org/wiki/Language/action_perspective)

**3. Local-first software and CRDTs, with logical time** | distributed systems

- **Local-first software** is "a set of principles for software that enables both collaboration and ownership for users". The copy on the user's own device is the primary copy and servers hold secondary copies. — [Kleppmann, Wiggins, van Hardenberg, McGranaghan, "Local-first software", Ink & Switch, April 2019](https://www.inkandswitch.com/essay/local-first/)
- **Its seven ideals**, quoted: "No spinners", "Your work is not trapped on one device", "The network is optional", "Seamless collaboration with your colleagues", "The Long Now", "Security and privacy by default", "You retain ultimate ownership and control". — [same](https://www.inkandswitch.com/essay/local-first/)
- **CRDTs** are offered as the likely foundational technology: data structures built for many users from the start, while staying local and private. — [same](https://www.inkandswitch.com/essay/local-first/)
- **Lamport's logical time.** Lamport, "Time, Clocks and the Ordering of Events in a Distributed System", *Communications of the ACM* 21(7), July 1978, 558–565. Lamport calls it "my most often cited paper". He credits his "visceral understanding of special relativity", and notes that many who cite it miss that it discusses state machines. — [Lamport, publications page](https://lamport.azurewebsites.net/pubs/pubs.html)
- **The happened-before partial order.** The paper's core idea is that the happened-before relation orders events only partially, and logical clocks give an ordering without a global physical clock. This is from the fetch tool's general knowledge; the PDF text was not readable. — [PDF](https://lamport.azurewebsites.net/pubs/time-clocks.pdf) (unverified in text)
- **Time scoping.** `time-scoping.md` step 12 already parks "Lamport's logical time … beside Kleppmann" as an engineering item for the Time meta subject. It is not proposed as a subject, so this candidate overlaps there only partly.

**4. Pattern language** | design / architecture → software

- **What it is.** A pattern language is a set of named patterns, each describing a problem and the core of a solution. The patterns cross-reference one another, and the comparison to natural language is explicit: a vocabulary of named solutions, a syntax of where each fits, and a grammar of how each produces a benefit. — [Wikipedia, Pattern language](https://en.wikipedia.org/wiki/Pattern_language)
- **Alexander's books.** *A Pattern Language* (1977, with colleagues at the Center for Environmental Structure) and *The Timeless Way of Building* (1979). Alexander urged people to extend the language with their own patterns, and argued for on-site improvisation by empowered users, since "the people who know the problems best" are those who need the design. — [same](https://en.wikipedia.org/wiki/Pattern_language)
- **Software adoption.** Software design patterns were adopted from the 1990s, among them the Gang of Four's *Design Patterns*. Ward Cunningham, inventor of the wiki, co-authored a paper arguing that wikis were developed to share and modify patterns. — [same](https://en.wikipedia.org/wiki/Pattern_language)

### Inferences

**Philosophy of technology — value high.** It lives under Metaphysics or Philosophy of science, or as a new subject beside them, with the Tools bottom row as the doorway.
- The site has an engineering section and a "Tools" row, but no subject that thinks about technology as such.
- Simondon is the strongest single fit. Individuation as a process prior to the individual, and relation prior to its terms, sit close to P0 (a boundary sustained from within) and P1 (language is relational). His "technical culture" against alienation reads alongside "AI as a component" and human–AI equal standing.
- Hui's "multiple cosmotechnics" is close to P4 (equal standing in potential, no principled meta-privilege), as applied to technology. Technodiversity mirrors the web of languages (P5) and the decentralisation seed page ("one language for all contexts … a web that has stopped growing").
- Ihde's postphenomenology (human–technology–world relations) connects to the existing Phenomenology subject, which already mentions philosophy of technology once.
- The analytic "technology as design" strand serves the engineering side.
- Principals: Heidegger, Simondon, Ihde, Feenberg, Stiegler, Hui; Kroes and Meijers for the analytic side.
- The person-page question for Simondon and Hui is a collaborative call, per the memory rule.

**Language/action perspective — value high.** It might live under the Language meta subject (beside Dialogism and speech-act material) with a link from Engineering, or as a subsection of an HCI subject.
- This is probably the single closest technology-side match to the seed. "Language is action", and design of computer systems as design of conversations, is P3 (sharing through language) and P0 (being implies language) made into an engineering stance.
- It echoes the engineering section's own choices:
  - protocols as bundled actions that give their names meaning;
  - "a request is the unit of change", each kept as a record, like a commitment in a conversation for action;
  - "continuous improvement through dialogue".
- Its Heideggerian critique of symbolic AI also feeds the AI doorway, but the stream itself is HCI and information systems, not AI.
- Principals: Winograd, Flores. Speech-act roots in Austin and Searle (check whether the site has them before linking).

**Local-first software and CRDTs, with logical time — value high.** It might live as a new subject beside Kafka and Git (the engineering-standards cluster), or as a "Distributed systems" subject holding logical time, consistency and CRDTs.
- Local-first is an almost one-to-one match:
  - the Vision page's "private data … replicated only between the owner's paired devices";
  - P2P underneath (Holepunch, single-writer append-only logs);
  - the core values privacy ("You retain ultimate ownership and control") and belonging ("Seamless collaboration").
- CRDTs merge without a central coordinator, which is the technical form of the decentralisation seed page ("communities form from shared reality upward, not from authority downward") and of `myctrans`'s "no coordinator".
- Lamport's partial order (no global clock, only causal order) fits "no view from nowhere" (P2) and feeds the Time meta subject's parked engineering step.
- Today the material sits only on Kleppmann's person page. By the "subject wholesale, not scatter-link" rule, a subject should hold the tradition and the person page should stay person-scoped.
- Principals: Lamport, Kleppmann, Shapiro and colleagues (CRDTs, 2011; not verified this round), Ink & Switch.

**Pattern language — value high to medium.** It might live under Language → language types or engineered languages, beside Domain-specific languages, and on the aesthetics side.
- It is explicitly a language of design, with vocabulary, syntax and grammar. Users extend it with their own patterns, and it is meant to be shared within a community.
- That touches P1 and P5 (patterns cross-reference into a growing web), the creativity value, and the Language meta subject's own question about which fields use the word "language". The language coverage report notes that engineered languages are underweighted.
- The pattern → wiki line connects it to shared knowledge (P3).
- It also suits the vision's "language layer" for DSLs. A pattern language is a design-level language that sits between natural language and a DSL.
- Principals: Christopher Alexander; Gamma, Helm, Johnson and Vlissides; Beck and Cunningham (the 1987 date is unverified this round).

### Gaps
- The SEP has no Simondon entry (404). Concretisation was not confirmed from the source read.
- Hui's book title and date (2016) come from a secondary search summary, not checked against the publisher.
- The Lamport abstract text was not readable from the PDF. The happened-before claim is the tool's general knowledge, so mark it to be verified.
- The CRDT origin (Shapiro, Preguiça, Baquero, Zawirski, 2011) was not fetched.
- Whether the site already has Austin and Searle (speech acts) was not checked. It matters for where LAP links.
- The Gang of Four date (1994) and the Beck–Cunningham 1987 paper were not confirmed in the source read.

## Q2. Which candidates are of medium value, and which were considered and set aside?

### Takeaway
Three are of medium value:
- **Ontology in information systems, with Linked Data.** It serves the Ontology pillar and URI, but partly overlaps the AI plan's knowledge representation.
- **The actor model and message-passing objects.** It closely mirrors the engineering design, but it is a narrow computing subject.
- **Participatory design.** It serves equal standing, but its value to SPLectrum runs mainly through LAP and the human–AI team.

Cybernetics, event sourcing, Conway's law and modularity are set aside or flagged.

### Cited Findings

**5. Ontology (information science), with Linked Data and the Semantic Web**

- Gruber's 1993 definition: "an [explicit] specification of a conceptualization" (*Knowledge Acquisition* 5(2): 199–220). Both the "explicit" and the shorter wordings circulate. A conceptualization is "the objects, concepts, and other entities that are presumed to exist in some area of interest and the relationships that hold among them." — [Gruber 1993 PDF (Utah mirror)](https://users.cs.utah.edu/~tch/CS4300F2016/resources/refs/Gruber1992.pdf), via search summary; [Wikipedia, Ontology (information science)](https://www.wikipedia.org/wiki/Ontologies)
- The SEP entry "Ontology and Information Systems" (Adam Pease, first published 2026-01-03) says information science cares less about whether categories exist than about "what a system must assume". It covers upper ontologies (SUMO, DOLCE, BFO), whose boundary with domain ontologies "is not objective", and OWL, RDF and knowledge graphs. Interoperability is its core motive, and it notes that practitioners pick different symbols and definitions. — [SEP](https://plato.stanford.edu/entries/ontology-is/)
- Berners-Lee's Linked Data rules (2006): "Use URIs as names for things"; "Use HTTP URIs so that people can look up those names"; "When someone looks up a URI, provide useful information, using the standards (RDF*, SPARQL)"; "Include links to other URIs. so that they can discover more things." — [W3C Design Issues, Linked Data](https://www.w3.org/DesignIssues/LinkedData.html)

**6. Actor model, and objects as messaging**

- The actor model is Hewitt, Bishop and Steiger (1973). An actor, on receiving a message, can send messages, create actors, and decide how to handle the next message. Actors hold private state and affect each other only through messages. "In the actor model, there is no global state" is flagged as disputed in the article. — [Wikipedia, Actor model](https://en.wikipedia.org/wiki/Actor_model)
- In his email of July 23, 2003, Alan Kay wrote that he "thought of objects being like biological cells and/or individual computers on a network, only able to communicate with messages". He also wrote: "OOP to me means only messaging, local retention and protection and hiding of state-process, and extreme late-binding". — [Kay to Stefan Ram, 2003 (FU Berlin)](http://userpage.fu-berlin.de/~ram/pub/pub_jf47ht81Ht/doc_kay_oop_en)

**7. Participatory design**

- Participatory design (also co-design) is "an approach to design that attempts to involve a variety of stakeholders". It has Scandinavian origins in the 1960s–70s with trade unions, the "collective resource approach" and the UTOPIA project (Ehn), and it is linked to user empowerment and democratisation. — [Wikipedia, Participatory design](https://en.wikipedia.org/wiki/Participatory_design)

### Inferences

**Ontology (information science) — value medium-high.** It might live under the Ontology pillar's positioning side, or beside URI.
- The Ontology pillar reads ontology as "the concepts of the language tools". Gruber's "specification of a conceptualization", and the SEP's "what a system must assume", are the engineering twin of that reading: ontology relative to a language and a purpose, not to what exists.
- The SEP's remark that upper-ontology boundaries are "not objective", together with interoperability across differing vocabularies, connects to P4 (equal standing) and to translation theory.
- Linked Data rule 4 ("include links … so that they can discover more things") is P5's web, built in practice, and rule 1 builds on the site's URI subject.
- Overlap: `ai-scoping.md` puts "knowledge representation" under a Symbolic AI page. This candidate should be framed as the information-systems and Web stream (Gruber, Berners-Lee, BFO, DOLCE), not as AI.
- Principals: Gruber, Berners-Lee, Guarino, Smith (BFO).

**Actor model — value medium.** It would sit near Mycelium's subjects, or be folded into the distributed-systems subject (Q1, item 3).
- It closely mirrors the engineering principles:
  - "self-contained … in the image of a cell" is Kay's biological cells;
  - "no state hidden in code" contrasts with Kay's "hiding of state-process";
  - "shares nothing with other packages at run time" is the actor model's no shared state;
  - protocols giving meaning to generic action names is Kay's late binding.
- It also maps to the seed's P3, where owners affect each other only through a shared medium.
- As a standalone subject it may be narrow. Folding it into the distributed-systems subject is probably better.

**Participatory design — value medium.**
- It serves "equal standing collaborator" (human and AI on one team) and the politics pillar.
- As a positioning subject it may carry less than LAP, which already covers the Scandinavian HCI line in Winograd's circle. It could be a section of an HCI subject together with LAP and Suchman's situated action.
- Suchman's situated action was not researched this round; it would also serve the cognition report's distributed-cognition gap.

**Considered and set aside, or flagged.**
- **Cybernetics** (Wiener, Ashby, Beer, von Foerster, second-order cybernetics). This is a real gap as a standalone subject. It sits inside Complex adaptive systems → adjacent traditions, and the persons exist. It belongs more to systems science than to technology, and another field's researcher may raise it. If no one does, it is high value: von Foerster's observer-inclusive second-order cybernetics serves P2, and Hui and Simondon both argue with cybernetics.
- **Event sourcing and the log as data.** This is already held on the Kafka subject (Kreps's "The Log" essay). Not a separate candidate.
- **Conway's law, Parnas's information hiding, modularity.** These are low: the engineering principles ("single concern") already state them, and they add little positioning value.
- **Malleable software / end-user programming (Ink & Switch).** Low to medium: it could be a section of the local-first subject.
- **Multi-agent systems.** Left to the AI doorway.

### Gaps
- The source text for Gruber's definition was reached via a search summary, not fetched directly.
- Suchman (*Plans and Situated Actions*, 1987) and Dourish (*Where the Action Is*, 2001) were not researched, so an HCI hub subject could not be scoped.
- Whether another researcher in this run covers cybernetics is unknown. The coordinator should check before adding it.
- Nygaard's role in participatory design was not confirmed in the source read.
