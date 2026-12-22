# AI's relation to mind, society and philosophy — scoping notes for the AI meta subject

*Research note, 2026-12-22. Capture for discussion, never page backing. Scope: the "study" and "people" sides of the plan's draft categorisation (`plan/ai/ai-meta-subject.md` §4.7, branches 5 *People and AI*, 6 *Study of AI*, 7 *Discourse*). Lawful open copies only (SEP, arXiv, publisher abstracts, university pages, Wikipedia for orientation). Items cited from memory and not checked are marked **[unverified]**.*

## 1. How the fields' own surveys map the territory

### Takeaway
The surveys split the territory three ways, and keep the splits apart: **philosophy of AI** (can machines think / understand — strong vs weak AI, Turing test, Chinese room, Gödelian and Dreyfusian critiques), **ethics of AI** (ordered by ethical problems of AI *as tools used by humans*, plus a smaller block on AI *as subjects* — moral status, machine ethics, superintelligence), and **societal-impact studies** (AI100: progress, public sentiment, governance, socio-economic effects, care, prediction in public life). Alignment and safety appear as a technical field with its own survey structure, overlapping the ethics block only at "existential risk" and "values".

### Cited Findings

**SEP "Artificial Intelligence" (Bringsjord & Govindarajulu; first published 12 July 2018)**
- Table of contents: 1 History; 2 What exactly is AI?; 3 Approaches (intelligent-agent continuum, logic-based, non-logicist, beyond the clash of paradigms); 4 Explosive growth (machine learning, neurocomputational resurgence, probabilistic resurgence); 5 AI in the wild; 6 Moral AI; 7 Philosophical AI; 8 Philosophy of AI (8.1 strong vs weak; 8.2 Chinese room; 8.3 Gödelian argument; 8.4 additional topics); 9 The future — [SEP, Artificial Intelligence](https://plato.stanford.edu/entries/artificial-intelligence/)
- Definitions are organised by Russell and Norvig's four goals (thinking humanly / thinking rationally / acting humanly / acting rationally); Turing's test sits under "acting humanly", recast as "Can a machine be linguistically indistinguishable from a human?" — [SEP, AI §2](https://plato.stanford.edu/entries/artificial-intelligence/)
- "Strong" AI "seeks to create artificial persons"; weak AI seeks machines that appear to have the full human mental repertoire (Searle 1997); Harnad's Total Turing Test tied to the weak-AI side — [SEP, AI §8.1](https://plato.stanford.edu/entries/artificial-intelligence/)
- The entry distinguishes *philosophical AI* from *philosophy of AI*: "Philosophical AI is AI, not philosophy; but it's AI rooted in and flowing from, philosophy" (Pollock's OSCAR as the example); it rejects Dennett's (1979) claim that AI *is* philosophy — [SEP, AI §7](https://plato.stanford.edu/entries/artificial-intelligence/)
- Critiques named: Searle 1980 (Chinese room); Lucas 1964 and Penrose 1989/1994 (Gödelian); Dreyfus 1972/1992 (human expertise is not symbolic) — [SEP, AI §8.2–8.4](https://plato.stanford.edu/entries/artificial-intelligence/)
- The future section runs through Simon's 1956 prediction, Moravec, the Singularity via I. J. Good (1965), Chalmers (2010), Kurzweil (2006), Bostrom (2014), and Bill Joy (2000); Searle (2014) that without consciousness a machine cannot be genuinely malicious — [SEP, AI §9](https://plato.stanford.edu/entries/artificial-intelligence/)
- "Moral AI" (§6) distinguishes computer ethics (Moor 1985, how humans act with computers) from robot ethics (Wallach and Allen 2010, machines making morally weighty decisions) — [SEP, AI §6](https://plato.stanford.edu/entries/artificial-intelligence/)

**SEP "Ethics of Artificial Intelligence and Robotics" (first published 30 April 2020; substantive revision 27 March 2026; author Vincent C. Müller [unverified — byline not in fetched text])**
- Main debates: 2.1 privacy and data protection; 2.2 human autonomy and manipulation; 2.3 opacity and explainability; 2.4 fairness and bias; 2.5 human–robot interaction (care robots, sex robots); 2.6 autonomous systems (vehicles, weapons); 2.7 moral status, agency, machine ethics, responsibility; 2.8 superintelligence and existential risk; 2.9 society, politics, economics (incl. philosophy of technology, natural environment); 2.10 AI policy — [SEP, Ethics of AI and Robotics](https://plato.stanford.edu/entries/ethics-ai/)
- The entry is "ordered by *ethical* problems"; ethics of X "tends to deal with ethical *problems* of *x*, rather than with the *merits* of *x*"; machine ethics concerns machines "as *subjects*, rather than for the human use of machines as *objects*"; "With distributed agency comes distributed responsibility" — [SEP, Ethics of AI](https://plato.stanford.edu/entries/ethics-ai/)

**SEP "The Chinese Room Argument" (first published 19 March 2004; substantive revision 23 October 2024; author David Cole [unverified])**
- Structure: historical background (Leibniz's mill, Turing's paper machine, the Chinese nation); the argument; replies (systems incl. virtual mind; robot; brain simulator; other minds; intuition; advances in AI); larger issues (syntax and semantics; intentionality; mind and body; simulation, duplication and evolution) — [SEP, Chinese Room](https://plato.stanford.edu/entries/chinese-room/)
- Named respondents: systems reply — Block, Dennett, Fodor, Kurzweil, Rey; virtual mind — Minsky, Sloman and Croucher, Maudlin, Chalmers, Cole; robot reply — Boden, Crane, Moravec, Harnad; brain simulator — the Churchlands (Pylyshyn and Chalmers on gradual replacement); other minds — Moravec, Dennett's intentional stance; intuition — Block, Boden, Pinker; Dennett calls it an "intuition pump" — [SEP, Chinese Room §4](https://plato.stanford.edu/entries/chinese-room/)
- Searle: "Syntax is not by itself sufficient for, nor constitutive of, semantics" — [SEP, Chinese Room §5.1](https://plato.stanford.edu/entries/chinese-room/)
- The 2024 revision adds §4.6 "Advances in AI" discussing LLMs/chatbots — [SEP, Chinese Room](https://plato.stanford.edu/entries/chinese-room/)
- The argument counts "especially against that form of functionalism known as the Computational Theory of Mind" — [SEP, Chinese Room (search snippet)](https://plato.stanford.edu/ENTRIES/chinese-room/)

**SEP "The Computational Theory of Mind" (first published 16 Oct 2015; revised 18 Dec 2024; author Michael Rescorla [unverified])** — the cognition-side map
- Sections: Turing machines; AI; classical CTM (machine functionalism, representational theory of mind); neural networks (relation to classical computation, arguments for connectionism, systematicity and productivity, computational neuroscience); computation and representation; alternative conceptions (incl. structuralism, mechanistic, pluralism); arguments against (triviality, Gödel, limits of modelling, temporal, embodied cognition) — [SEP, Computational Theory of Mind](https://plato.stanford.edu/entries/computational-mind/)
- Putnam introduced machine functionalism; Fodor added the language of thought ("the only game in town"); Fodor and Pylyshyn (1988) systematicity challenge to connectionism; the revision discusses AlexNet, AlphaGo, GPT-3, ChatGPT — [SEP, CTM](https://plato.stanford.edu/entries/computational-mind/)

**Oxford Handbook of Ethics of AI (eds. Markus D. Dubber, Frank Pasquale, Sunit Das; OUP 2020)**
- Five parts: I Introduction and Overview; II Frameworks and Modes; III Concepts and Issues; IV Perspectives and Approaches; V Cases and Applications — [Explore AI Ethics listing](https://www.exploreaiethics.com/books/the-oxford-handbook-of-ethics-of-ai/); [U of T news](https://www.artsci.utoronto.ca/node/4237)
- 44 topics incl. fairness and bias, race and gender, consent; chapters include Joanna Bryson's introductory overview "for law and regulation", Chinmayi Arun on the Global South, Andrea Renda on European policy, Bryant Walker Smith on transport, Scholz and Galliott on military — [U of T](https://www.artsci.utoronto.ca/node/4237); [Skillsoft listing](https://skillsoft.com/book/the-oxford-handbook-of-ethics-of-ai-41ee7062-dcea-4795-805b-b43970145424)

**AI100 (Stanford One Hundred Year Study), 2021 report "Gathering Strength, Gathering Storms"**
- Longitudinal: "reports by such Study Panels planned once every five years"; the 2016 report "focused explicitly on the impact of AI in North American cities"; panel chair Michael Littman, standing committee chair Peter Stone — [AI100 2021](https://ai100.stanford.edu/2021-report/gathering-strength-gathering-storms-one-hundred-year-study-artificial-intelligence)
- Twelve standing questions: progress images; key advances; grand challenges; progress on the mysteries of human intelligence (SQ4); prospects for more general AI (SQ5); public sentiment (SQ6); government action (SQ7); academia vs industry (SQ8); opportunities (SQ9); dangers (SQ10); socio-economic relationships (SQ11); whether "building in how we think" works as an engineering strategy (SQ12). Workshop questions: prediction in high-stakes public contexts (WQ1), AI in physical and emotional care (WQ2) — [AI100 2021](https://ai100.stanford.edu/2021-report/gathering-strength-gathering-storms-one-hundred-year-study-artificial-intelligence)

**Alignment and safety — the field's own survey**
- Ji et al., "AI Alignment: A Comprehensive Survey" (arXiv 2310.19852, 2023, rev. 2025): four objectives RICE — Robustness, Interpretability, Controllability, Ethicality; *forward alignment* (learning from feedback, under distribution shift) and *backward alignment* (assurance, governance) — [arXiv](https://arxiv.org/abs/2310.19852)
- Gabriel (2020), "Artificial Intelligence, Values, and Alignment", *Minds and Machines*: distinguishes alignment with instructions, intentions, revealed preferences, ideal preferences, interests and values; treats the choice of values as normative, seeking fair processes (overlapping consensus, veil of ignorance, social choice) rather than one true moral theory — [arXiv 2001.09768](https://arxiv.org/abs/2001.09768v1); [DeepMind blog](https://deepmind.google/discover/blog/artificial-intelligence-values-and-alignment/)

### Inferences
- The surveys already carry the plan's separation: SEP keeps philosophy of AI, "philosophical AI" (AI built from philosophy), moral AI and ethics of AI in separate sections or entries. This is the field's own unpicking and can be reported as such.
- The SEP Ethics entry's tool/subject split (AI used by humans vs AI as moral agent/patient) maps directly onto the plan's *Use* / *People and AI* vs *Study of AI* (mind questions) division — a ready-made, field-owned answer to the plan's open question "how the yardstick material and the mind questions divide".
- AI100's standing questions are a societal-impact map that mixes all branches (technology progress, discourse, governance, socio-economics); it fits as an annotated leaf under *Discourse/policy*, a useful test case for annotation by aspect.
- Alignment's own RICE / forward–backward map sits mostly on the technology and governance side; only "ethicality" and Gabriel's values question touch the philosophy block. Superintelligence/x-risk appears in SEP Ethics §2.8 and SEP AI §9 — i.e. the philosophy surveys file it under *futures*, matching the plan's "futures and fears under discourse".

### Gaps
- SEP author bylines for Ethics of AI, Chinese Room, CTM not confirmed from fetched text (believed Müller, Cole, Rescorla).
- Full Oxford Handbook chapter list (Parts III–IV) not found in an open source.
- Did not fetch the 2016 AI100 report ("Artificial Intelligence and Life in 2030" [unverified title]) or the 2025/2026 AI100 cycle if any.
- Did not reach the SEP Chinese Room §4.6 text on LLMs beyond the summary.

## 2. Central ideas and figures, by cluster

### Takeaway
Six clusters, each with a few canonical texts: (a) the machine-thinking question (Turing 1950 → Searle 1980 → replies); (b) understanding and grounding (Harnad 1990 → Bender & Koller 2020 → stochastic parrots 2021 → LLM understanding debate); (c) AI and cognition (CTM, connectionism, Fodor–Pylyshyn, embodiment/Dreyfus); (d) ethics (problem-ordered: bias, opacity, privacy, autonomy, responsibility, moral status); (e) alignment and safety (values, control, x-risk); (f) society/work and critical/non-Western perspectives (task-based automation economics; decolonial AI; Ubuntu and Confucian relational ethics).

### Cited Findings
- **(a) Can machines think.** Turing's test, Searle's room, Block's Blockhead; Lucas/Penrose Gödelian argument; Dreyfus — [SEP AI §8](https://plato.stanford.edu/entries/artificial-intelligence/); [SEP Chinese Room](https://plato.stanford.edu/entries/chinese-room/)
- **(b) Understanding and grounding.** "Stochastic parrots": Bender, Gebru, McMillan-Major, Mitchell, "On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?", ACM FAccT 2021; LLMs "stitching together sequences of linguistic forms" with "no reference to meaning"; Google's dispute with Gebru over the paper (Dec 2020) — [Wikipedia, Stochastic parrot](https://en.wikipedia.org/wiki/Stochastic_parrot) (ACM DL blocked, 403)
- The debate that followed: Mitchell and Krakauer (2023) on the LLM-understanding debate; counter-evidence cited for internal world models (Othello-GPT, Li et al.; Jin and Rinard), Anthropic interpretability (Lindsey et al. 2025), Wei et al. 2022 emergent abilities — [Wikipedia, Stochastic parrot](https://en.wikipedia.org/wiki/Stochastic_parrot)
- **(c) AI and cognition.** Classical CTM (Putnam, Fodor), connectionism, systematicity challenge, computational neuroscience, embodied cognition as an argument against computationalism — [SEP CTM](https://plato.stanford.edu/entries/computational-mind/)
- **(d) Ethics.** Problem-ordered list and tool/subject split — [SEP Ethics of AI](https://plato.stanford.edu/entries/ethics-ai/)
- **(e) Alignment.** RICE; forward/backward — [Ji et al.](https://arxiv.org/abs/2310.19852); values and fair process — [Gabriel](https://arxiv.org/abs/2001.09768v1)
- **(f) Work.** Acemoglu and Restrepo's task framework: automation's *displacement effect* against new tasks' *reinstatement effect*; slower US employment growth over three decades attributed to accelerated displacement and weaker reinstatement — [NBER w25684](https://www.nber.org/papers/w25684); [JEP 2019](https://www.aeaweb.org/doi/10.1257/jep.33.2.3)
- **(f) Critical / non-Western.** Mohamed, Png and Isaac, "Decolonial AI: Decolonial Theory as Sociotechnical Foresight in Artificial Intelligence", *Philosophy & Technology* 33 (2020): AI viewed "as both object and subject", as artefact and as networks and institutions — [arXiv 2007.04068](https://arxiv.org/abs/2007.04068v1)
- Sabelo Mhlambi (2020, Harvard Carr Center): Ubuntu's relational personhood as a frame for harms of automated decision-making — [Berkman Klein](https://cyber.harvard.edu/story/2020-07/rationality-relationality-ubuntu-ethical-and-human-rights-framework-artificial); critical counterpoint: Yilma (2025) finds Ubuntu's normative structure not yet clear enough for a coherent "African AI ethics" — [Ethics & IT](https://link.springer.com/doi/10.1007/s10676-025-09834-5)
- Confucian role-based, relational framework for morally capable robots — [PMC8964634](https://pmc.ncbi.nlm.nih.gov/articles/PMC8964634)

### Inferences
- Cluster (b) is where the plan's "mirror" observation lives in the field's own terms: the field itself frames it as form vs meaning, grounding, and world models — no SPLectrum word needed.
- The non-Western strand in the surveys is overwhelmingly *ethics* (relational personhood, decolonial critique), not philosophy of mind. A non-Western mind-side (e.g. Buddhist or Japanese takes on machine minds) exists but did not surface in open surveys here.
- Critical AI studies (Crawford, Weizenbaum's *Computer Power and Human Reason*, Guest/van Rooij) is a separate scholarly lineage from "AI ethics" proper; the Oxford Handbook folds some of it in (race, gender, Global South).

### Gaps
- Not checked in sources this round (cited from memory, **[unverified]**): Weizenbaum 1976; Dreyfus *What Computers Can't Do* 1972 and his Heideggerian argument; Haugeland's "GOFAI" (1985); Boden's histories; Floridi's philosophy/ethics of information; Coeckelbergh; Crawford *Atlas of AI* (2021); Russell *Human Compatible* (2019); Bostrom *Superintelligence* (2014, cited via SEP only); Bender & Koller's "octopus" thought experiment; Frey and Osborne 2013/2017 (47% estimate — search returned nothing); Yuk Hui's cosmotechnics (search returned nothing).
- Japanese robot-ethics / animism literature, Chinese AI governance thought: not searched.
- LLM-era philosophy of mind (Chalmers on LLM consciousness 2023; Butlin et al. 2023 consciousness indicators; Shanahan "Talking about LLMs"): not checked this round.

## 3. What the site holds and misses; boundaries with cognition and language

### Takeaway
The site holds the *classical* mind-side leaves (Turing, Searle, Dennett, Fodor, Chalmers, Wiener, Shannon, von Neumann, Melanie Mitchell) and one sharp *grounding* passage (Harnad / Bender & Koller vs the structuralist hypothesis on category-theory-of-language). It holds nothing on AI ethics, alignment, AI and work, critical or non-Western AI perspectives, and no Dreyfus. Cognition has no computational/AI branch; language holds the meaning-and-grounding thread.

### Cited Findings (site files, read 2026-12-22)
- `docs/positioning/persons/s/searle.md` — Chinese Room as a main theme; `persons/t/turing.md` — Turing test / imitation game with a "Where Turing stops" section naming Searle, Block's Blockhead (external link), Penrose.
- `docs/positioning/subjects/c/ct/category-theory-of-language.md` (lines ~40–48) — Gastaldi's "structuralist hypothesis" for embeddings, set against Bender & Koller (2020, meaning as "the relation between a linguistic form and communicative intent") and Harnad's symbol grounding problem (1990, quoted); SEP files distributional/LLM meaning under meaning holism.
- `subjects/l/language/philosophy-of-language/how-words-mean.md` — LLMs among the SEP's arguments for holism. `subjects/n/nativism.md` — LLMs as a case. `subjects/t/translation-theory/machine-translation.md` — LLMs in MT. `subjects/e/emergence/the-types.md` — emergent abilities (Wei 2022 vs Schaeffer 2023). `subjects/e/evolution/evolutionary-computation.md`.
- `subjects/c/cognition/index.md` — branches: Biology (basal cognition), Neuroscience (process models), Philosophy (core; as property of life). No computational/AI branch (confirms plan §6).
- Persons present relevant to the scope: Turing, Searle, Dennett, Fodor, Chalmers, Hofstadter*, Mitchell (Melanie), Wiener, Shannon, von Neumann, Ashby, von Foerster, Putnam, Nagel, Baars, Friston, Clark*, Russell*, Polanyi, Heidegger, Merleau-Ponty, Varela, Maturana, Wittgenstein, Davidson, Pinker, Penrose, Latour, Mumford, Arendt, Habermas, Sen, Nussbaum, Rawls.
- Absent: Dreyfus, Harnad, Bender, Block, Boden, Haugeland, Weizenbaum, Minsky, McCarthy, Simon/Newell, Floridi, Bostrom, Stuart Russell, Gebru, Crawford, Coeckelbergh, Guest, van Rooij, Pylyshyn, Churchland.

### Inferences — boundaries
- **Language holds**: meaning-from-form, grounding, distributional semantics, LLMs as cases in theories of meaning, machine translation. The AI doorway should *point to* these (annotated "data / technology / meaning"), not re-host them. Stochastic parrots belongs to the doorway's *Study* (critical) and *Discourse* branches, with a cross-link to category-theory-of-language for its meaning claim.
- **Cognition holds** (or should): the computational theory of mind and connectionism as theories *of cognition*. This is the plan's open choice. Option A: a computational branch in cognition (CTM, connectionism, predictive processing) with the AI doorway's *Study → cognitive science's uses of AI* linking down. Option B: keep it in the AI doorway. The SEP files CTM as philosophy of mind, not philosophy of AI — field-side support for A, consistent with plan §4.1 (AI not filed under cognition, but cognition's own computational theories can be).
- **The AI doorway alone holds**: philosophy of AI as a field (strong/weak, Turing test, Chinese room as a *debate map* with its replies), ethics of AI, alignment/safety, AI and work, AI policy, critical and non-Western perspectives, futures/x-risk.

### Gaps
- Did not read Searle/Turing/Dennett pages in full to check what they say on LLMs.

## 4. How the site might arrange it ("map where the thinking is")

### Inferences (proposal for discussion)
- Use the surveys' own splits as the second level of plan branch 6 *Study of AI*:
  1. **Philosophy of AI** — the mind questions, as SEP AI §8 arranges them: strong vs weak; the Turing test; the Chinese room *with its replies table* (each reply annotated by aspect — systems reply → technology/architecture; robot reply → embodiment/data; other-minds → people/attribution); Gödelian; Dreyfus/embodiment; LLM-era understanding (stochastic parrots ↔ world-model evidence). This is the plan's "neutral review by annotation" with a field-provided structure.
  2. **AI and cognition** — CTM, connectionism, Fodor–Pylyshyn; cognitive science's uses of AI; "philosophical AI" (SEP §7). Link down to cognition if a computational branch is built there.
  3. **Ethics of AI** — SEP's problem order, with its tool/subject split made visible: tool-side problems (privacy, manipulation, opacity, bias, HRI, autonomy, society, policy) and subject-side (moral status, machine ethics, responsibility). Tool-side entries annotate to *Use* and *People*; subject-side to the mind questions.
  4. **Alignment and safety** — the field's RICE / forward–backward map; Gabriel's values question as its philosophical hinge. Superintelligence/x-risk under *Discourse → futures* with a cross-annotation, as SEP files it.
  5. **Critical and non-Western perspectives** — critical AI studies (Weizenbaum onwards; Guest/van Rooij; Crawford), decolonial AI, relational ethics (Ubuntu, Confucian), with the field's own internal critique (Yilma) kept beside them.
- *People and AI* (branch 5) keeps the yardstick, anthropomorphism, trust, work (Acemoglu–Restrepo task framework as the economics field's own displacement/reinstatement map; AI100 SQ11), care (AI100 WQ2).
- AI100 and the Oxford Handbook serve as external overview leaves (survey-of-surveys), not homes.
- History threaded per branch (plan §4.5): philosophy of AI has its own timeline (1950, 1972, 1980, 1990, 2021) that does not line up with technology or funding winters.

## 5. Person candidates and name traps

### Inferences (for collaborative decision — importance, not affinity)
- **Strongest candidates** (principal of a subject the doorway would hold): **Hubert Dreyfus** (the phenomenological critique; ties to the site's Heidegger/Merleau-Ponty), **Stevan Harnad** (symbol grounding; already quoted on the site), **Emily M. Bender** (grounding and stochastic parrots; already on the site), **Margaret Boden** (philosopher-historian of AI and creativity; robot and intuition replies), **Joseph Weizenbaum** (ELIZA and the first insider critique — also leaf for anthropomorphism), **Nick Bostrom** (superintelligence; the x-risk strand), **Stuart Russell** (AIMA's four-goal definition the SEP uses; *Human Compatible* on alignment).
- **Second tier / external leaves first**: Ned Block (Blockhead; already external link on Turing page), John Haugeland (GOFAI), Luciano Floridi (philosophy and ethics of information), Timnit Gebru, Kate Crawford, Iason Gabriel, Daron Acemoglu, Shakir Mohamed, Sabelo Mhlambi, Olivia Guest, Iris van Rooij, Mark Coeckelbergh, Marvin Minsky, John McCarthy, Herbert Simon/Allen Newell (physical symbol system), Zenon Pylyshyn, Paul and Patricia Churchland, J. R. Lucas, Vincent Müller.
- **Name traps (slugs already taken)**:
  - `hofstadter` = **Richard** Hofstadter (historian) — Douglas Hofstadter (GEB, Copycat with Melanie Mitchell) would need a distinct slug. The plan's list of existing leaves names "Hofstadter" as if he were the AI person — this needs correcting.
  - `clark` = **James** Clark (XML) — Andy Clark (extended mind, predictive processing) needs a distinct slug (plan already notes this).
  - `russell` = **Bertrand** Russell — Stuart Russell needs a distinct slug.
  - `mitchell` = **Melanie** Mitchell (correct for AI) — but Margaret Mitchell (stochastic parrots co-author) would collide.
  - `williams` = George C. Williams; `williams-b` = Bernard Williams — no AI person, but watch.
  - `bender` not taken; Emily Bender vs others fine. `block`, `boden`, `dreyfus`, `harnad`, `bostrom`, `weizenbaum` all free.
  - `chalmers` = David Chalmers (correct; also writes on LLM consciousness and on the singularity, per SEP AI §9).

### Gaps
- Dreyfus's and Boden's standing not checked against sources this round (all candidate rationales beyond SEP mentions are from memory).
