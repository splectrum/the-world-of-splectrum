# Why a cathedral 1: continuation, algorithm, concepts — capture

Capture, 2026-12-18, from a discussion the same day: the first of possibly several captures on why the view behind *The Cathedral Cavern* (post, draft, dated 2026-12-20) carries so much, and the basis for a follow-on post answering "why a cathedral?" around the anchors. Split in two: solid anchors, then the speculative part, held as "is like", not yet as "is". Starting point: the research on category theory and language models (`submissions/category-theory-llms-research.md`, `submissions/bradley-meaning-as-relations.md`, `submissions/new-ideas-need-new-languages.md`).

**Marks:**
- **[A]** Jules's position, verbatim or near-verbatim.
- **[S]** Claude's observation or suggestion, to be confirmed.
- **[C]** checked against a source that was actually opened, in the research notes named above.
- **[U]** unverified: memory or general knowledge of the field; a researcher round checks it before it backs anything.

---

**Research round, 2026-12-18.** Every [U] in this capture was checked in six notes, each with a cold check appended: `research-brewing-period.md` (A5, S5), `research-meaning-map.md` (Part III), `research-language-piece.md` (A1–A4 sources), `research-enriched.md` (S1a), `research-hott.md` (S8), `research-rorty-vocabulary.md` (the vocabulary division). The section "After the research round" at the end says what changed here; where the body and that section differ, that section wins.

## Summary

[A] Category theory applied to language takes up the dynamic part of the relational view: continuation. Continuation is a linearisation. What a subject builds from it is multidimensional: an algorithmic solution, a language game, with concepts as its participants, drawn out of it. The chain is **continuation → algorithm → concepts**. Entropy, already in the mathematics, measures how open the continuations are. The models the mathematics describes seem to reach some form of algorithmic solution from training on their input. Both the seed principles and category theory applied to language have Yoneda at the core (P0, P1); together with the rest this makes the approach a near-ideal candidate for exploring a rigorous mathematical treatment of the evolutionary principles, P2 to P5. The principle of the sequence is there, with evidence to support it as "is like", not yet as "is"; there is a lot of work left.

---

# Part I: Anchors

What stands on sources that were opened, or on what is established without dispute.

## A1. Meaning as continuation

[C] Bradley, Terilla and Vlassopoulos, "An Enriched Category Theory of Language: From Syntax to Semantics" (arXiv 2106.07890, 2021): language as a category whose objects are texts; the arrow from one text to another carries the probability that the second continues the first. A text's meaning is its representable copresheaf: the whole weighted profile of what can follow, "as in dynamic semantics [...], whose slogan is 'meaning is context change potential'" (§ 1). An unlikely continuation "involves a shift in expectation that demands attention" (§ 1.1). The category is thin (at most one arrow between two texts) and nothing in it sits above level one. One fixed distribution: no time, no history, no new words, no speakers.

[C] The Yoneda lemma, at the core of the framework: an object is determined by the totality of its relations to the others. The paper's semantic category is the Yoneda embedding of texts into their profiles.

## A2. Continuation is a line

[C] Language models are trained on one thing: given a text, the probability of the next token. The framework takes exactly that as its arrows. The input is a sequence, one step after another; the continuation category is close to a line, one thin level of what follows what.

## A3. From the line, a multidimensional structure

[C] Bradley, Gastaldi and Terilla, *Notices of the AMS* 71(2), 2024, pp. 174–185, read in full (`submissions/category-theory-llms-research.md` § 1.1):
- **Free, so empty until data comes in.** Replacing texts by all their possible profiles gives a free construction: every combination is in it, and it "can't immediately reveal much about the underlying object". Structure starts with a table: how much each expression goes with each context.
- **The round trip.** The table induces maps back and forth between groups of expressions and groups of contexts (the Isbell adjunction, Lawvere 1986). What the round trip leaves fixed is the nucleus, "analogous to the left and right singular vectors of a matrix"; "the nuclei are like abstract units".
- **Formal concepts are the simplest case.** With yes-or-no in place of probabilities the fixed points are Wille's formal concepts (1981): a class together with what its members share, each determining the other.
- **On real text.** From Wikipedia characters and the most frequent English words, with nothing but left-and-right context counts, the concept lattices separate vowels, consonants and digits, and classes such as {could, did, do}. Found, not named.
- **Embeddings.** Word embeddings are "low-dimensional approximations" of a word-by-context co-occurrence table (citing Levy and Goldberg 2014): their properties come from "the algebraic structure underlying linguistic data".

[C] Gaubert and Vlassopoulos (arXiv 2405.12264): with minus the logarithm the probabilities become directed distances; the actual texts are corner points of a polyhedron that "has generally exponentially many additional extremal rays – that are not in the image of" the texts; the polyhedron "can be considered as a space parameterizing semantics".

[C] Liu and others (arXiv 2310.18348, ICLR 2024): meaning representations taken from "the distribution of all possible trajectories extending an input text" also "model asymmetric relations (e.g., direction of logical entailment, hypernym/hyponym relations)".

[C] The 2026 continuation, without Bradley: Gastaldi, Jarvis, Seiller and Terilla (arXiv 2606.03369): the nucleus elements are the types of linear logic, and a Lambek-type calculus follows from an abstract product and a measurement without being put in. Pure mathematics: no corpus, no model.

## A4. Entropy is in the mathematics

[C] Bradley and Vigneaux, the magnitude paper (arXiv 2501.06662; *Theory and Applications of Categories* 44, 2025): the category built from a language model's next-token probabilities has a magnitude (a general measure of the size of an enriched category) that is a sum over prompts of Tsallis entropies of the next-token distributions plus a count of outputs; its derivative recovers a sum of Shannon entropies. Entropy measures how spread out the continuations are at a point: near zero when one continuation takes almost everything, high when many are reasonable.

## A5. Models find a solution algorithm

[C] Grokking (Power and others, arXiv 2201.02177): a small model trained on a task such as addition modulo a prime first memorises the training cases, then, long after, generalises abruptly. Nanda and others (arXiv 2301.05217v3; one small transformer, one task): the network "uses discrete Fourier transforms and trigonometric identities to convert addition to rotation about a circle"; training runs in three phases, memorisation, circuit formation and clean-up, and "the sudden transition to perfect test accuracy in grokking occurs during cleanup, after the generalizing mechanism is learned". DeMoss and others (arXiv 2412.09810): complexity "rises during memorization, then falls as the network discovers a simpler underlying pattern that generalizes". Zhang and others, version 2 (arXiv 2603.29262): grokking "is abstraction learning, the extraction of a rule shared across instances". A competing account without compression: a "norm-driven representational phase transition" (arXiv 2603.13331). The suddenness is partly in what is measured; the internal progress is gradual.

## A6. The seed principles and Yoneda

[C] The original principles (`/seed/original/`): P0, "Being is what stands apart from its context — the other"; P1, "A language's reach is the relations it holds". The seed page *When category theory and the seed meet* (`/seed/category-theory/`) reads category theory's primitives as P0 and P1 in mathematical form, "a close likeness, not an identity", and the later principles as climbing the dimensions (arrows between arrows for P3, translations between translations for P4).

[S] **Independent arrival.** The relational principles came first, as an idea about language and being. Bradley, Terilla and Vlassopoulos were not looking for them: they set out to say mathematically what language models learn. Exact mathematics made for another purpose landing on the same core is P3 at work: two roads converging on one shape.

[S] **It works.** The working instance is the language models themselves: they run on the statistics of what follows what and handle meaning well enough to be used daily. Bender and Koller's objection (meaning needs communicative intent; form alone carries none) stands as the counter-claim [C, named as the opponents in the 2024 article], but it now argues against something that functions.

---

# Part II: The speculative part

Held as "is like", not yet as "is".

## S1. Statics and dynamics in the principles

[A] P0 is the static Yoneda: being known by its relations, at one moment. The statics are drawn from P2 and P3: subject continuation evolution (P2) and subject exchange evolution (P3).

[S] The principles' own wording carries it. P0 and P1 say what something is (standing apart from its context; the relations it holds). P2's verbs are processes: language "puts the subject in interaction", reality is "what has been retained", cognition "works what is retained into knowledge and understanding". P3's are too: subjects "converge through indirect language interaction". *The Cathedral Cavern* already reads it so: when the relations move, "category theory sits inside the dynamic of experience" and touches P2.

[S] Bradley's line then covers P0 and P1 in full (the static profile) and P2 in part: the local dynamic, the next step from here. It has no retaining over time, no subject, no learning, and no exchange between subjects.

[S] **Open, for later.** The seed page *When category theory and the seed meet* places Yoneda at P2 ("Yoneda at the 1-categorical level"). This reading places it at P0, with P2 dynamic. The newer reading would rework the seed page; to discuss with Jules before any change.

## S1a. Enrichment: where "could be" comes in

[S] (2026-12-18.) Bradley's category is an *enriched* category: the arrows carry a value, here a probability in [0, 1], where ordinary arrows are only there or not. Ordinary Yoneda: a thing is its relations, which is "is". Enriched Yoneda: a thing is its relations weighted by how likely they are, which is "is like", with entropy as the measure of how open it stays (S4). Enrichment is the step from the one to the other, and the reason the mathematics keeps the "could be" [U for the enriched Yoneda lemma and Lawvere 1973 until the researcher round; the 2021 paper's semantic category is the [0, 1]-enriched case, C].

[S] **Three directions.** The seed page *When category theory and the seed meet* climbs one way only, up. With S6 there are three:
- **up:** arrows between arrows, for the comparison between subjects (P3) and translations between translations (P4);
- **along:** time, for continuation evolving and exchange evolving (P2, P3) and growth (P5);
- **weight:** enrichment, from yes or no to graded values, the "could be".

Bradley's line takes one step in weight, none up or along.

## S2. The chain: continuation → algorithm → concepts

[A] Continuation is a linearisation; concept extraction is multidimensional. The chain: continuation → algorithm (multidimensional, a language game) → concepts. Concepts don't appear on their own: an algorithm appears, an easier way to solve a problem, and concepts are its participants (`submissions/new-ideas-need-new-languages.md` § 4).

[S] **Continuation is a line, from two sides.** Time (P2): experience and speech unfold one step after another; Saussure's linearity of the signifier [U]. Exchange (P3): only a line can be sent between subjects; whatever one holds, it lays out in a line for another to take in.

[S] **The line gives rise to structure.** A3 is the anchor: from linear statistics alone a many-dimensional structure comes out. A5 is the anchor for the algorithm: the circle of numbers and the rotation procedure form together, in one phase, and the "concept" of numbers as points on a circle exists only as part of the procedure. Concepts are the static view of the structure, the algorithm its dynamic view; the nucleus extracts concepts from what the data holds, after the fact.

[S] **The loop closes.** P2, within a subject: line → structure, through retaining and training. P3, between subjects: structure → line (explaining, generating) → another subject's structure. Each pass can change the structure on both sides: continuation evolving and exchange evolving, the evolutionary part.

[S] **Where the mathematics is open.** Bradley's arrows carry numbers, not procedures: meanings exist in the framework, ways of doing things do not. The nearest bridge is the 2026 types paper (A3): types and the ways they combine are close to data plus operations, the start of a procedure. Abstract, with no data behind it yet.

## S3. Concepts as static extraction

[S] Three layers: (1) the free completion, every combination of profiles, live or not; (2) the nucleus, what the data holds steady under the round trip; (3) the named, the few that got a word. An unnamed concept is a nucleus element no single text represents; naming as a formal step is nowhere in the line (the 2021 paper states the wish and stops, § 6.1). A concept is not a unit given first and related afterwards but a fixed point of relations, a class and its contexts determining each other: Jules's "static extraction" made exact, and P0 at the level of concepts. Word test: "formal concept" is Wille's term of art, not a claim about concepts in the mind.

[A] The quasi-static exists only through the dynamic around it; life is a process, and static existence isn't registered (`submissions/new-ideas-need-new-languages.md` § 5).

## S4. What entropy says

[S] Low entropy is the trodden path, convergence; high entropy is "could be". A new language lowers entropy along an explanation: an improbable continuation becomes a likely one.

[S] **"Is" as the limit.** An "is" would be a continuation of entropy zero: certain, without alternative. Every real meaning keeps some entropy, so "is" is the limit an "is like" approaches and never reaches. The site's register rule, measured. A rigorous treatment keeps that open; a rigid one would close it.

[S] **P3 in numbers.** Convergence is the lowering of entropy in shared continuations; "a view from the perimeter that tends towards objectivity" is a direction of travel toward a limit never reached.

[S] **Learning as two entropies.** The entropy of the data given the units, pushed alone, ends in memorisation; the size of the set of units, pushed alone, ends in one unit that says nothing. Learning is the balance (minimum description length; Tishby's information bottleneck [U]), stopping short of zero. Grokking shows the balance shifting.

[A] Can an entropy be calculated for the round trip, the concept side, so that learning is entropy minimisation of round trips with floating concepts? [S] Not found in the research: magnitude measures the openness of continuation; an entropy of the nucleus would measure the compactness of the concept set. Possibly open ground.

## S5. The brewing period: a general pattern

[A] Over the training life cycle there is a general behaviour: after initial learning a brewing period of internal restructuring, until the model "sees the light".

[S] More evidence than grokking, all [U] until a researcher round:
- **Hidden progress under a flat curve:** Barak and others (2022), learning parity: the loss stays flat while the internal structure progresses, then drops sharply. Nanda's progress measures show the same in grokking.
- **Plateaus and drops in language models:** Olsson and others (Anthropic, 2022), induction heads forming in a short phase change, visible as a bump in the loss; Chen, Saphra and others (2023), a syntactic structure appearing abruptly in BERT-style models, the loss dropping right after.
- **Stage by stage:** Saxe, McClelland and Ganguli (2013, 2019), plateau and drop, one pattern at a time, strongest first; the patterns are the singular vectors of the data, the linear-algebra counterpart of the nucleus (A3).
- **Developmental stages:** Hoogland and others (2024), discrete stages in transformers measured by the local learning coefficient (the measure Zhang's version 2 uses, A5).
- **Worse before better:** epoch-wise double descent (Nakkiran and others, 2019).
- **In people:** Wallas (1926): preparation, incubation, illumination, verification, the brewing period being incubation; Wagner and others (2004), sleep raising the chance of finding a hidden shortcut; U-shaped learning of past tenses (went, "goed", went).

[S] The evidence splits the event in two: the brewing is gradual internal restructuring; the light is a threshold, the new structure taking over and the old being cleared. Not universal: much is learned smoothly, and some suddenness is in the measure (Schaeffer and others, 2023, on emergent abilities with model size).

[A] **As checked (2026-12-18, `research-brewing-period.md` with its cold check):** the pattern is from poor performance to a solution, not a first solution replaced by a better one (Jules: that wording overclaims). Is like: a stretch where the loss stays flat while progress shows inside the network, then a sharp drop, well supported in small models on algorithmic and synthetic tasks; in large language models the checked evidence is abrupt internal transitions without a flat stretch before them. The corrections to the items above are in the note.

## S6. A candidate for the evolutionary principles

[A] Both the seed principles and category theory applied to language have Yoneda at the core (P0, P1); with the rest, a near-ideal candidate to explore a rigorous mathematical treatment of the evolutionary principles, P2 to P5.

[S] Near-ideal because it is the only candidate found that combines exact mathematics, real data and working instances, on the same Yoneda core. "Near" because it is thin: one weighted arrow between texts, statistics only.

[S] **Two moves.** *Along*: time, for P2's retaining and continuation evolving, P3's exchange evolving and P5's growth. Leads: Ehresmann and Vanbremeersch's Memory Evolutive Systems (categories changing over time, a new unit formed when a pattern gets its own) [U]; the 2026 research-agent papers treating a change of framework as an arrow between whole schemas, the new content being what the old cannot carry over [C, abstracts and part of one body]. *Up*: arrows between arrows, for P3's comparison between subjects and P4's translations between translations. The research found that structure formally elsewhere, never for meaning between subjects; Bradley's 2021 paper has one undeveloped hint, translation as "a change of coordinates on the space of meanings" [C, § 1.1].

[S] **Caution.** Part of the fit at P0 and P1 comes free with the tool: the Yoneda lemma holds in any category, so a relational reading is available for anything set up as one. What is not free is that real language, measured as probabilities of continuation, gives a category where this works: structure comes out of it (A3), the probabilities bring in "could be" (A4), and the models trained on it find algorithms (A5).

## S7. Beyond category theory?

[A] Category theory is central because of Yoneda; the move is expected from 1-categories to n-categories. Is a move out of category theory expected at some stage?

[S] Not out, but not alone. *Up* stays inside: n-categories, ∞-categories, and homotopy type theory, which rebuilds foundations on equivalent things counting as the same [U]. *Along* and *weight* already reach outside: Bradley's line lives on probability, linear algebra and information theory; grokking is described in the mathematics of learning dynamics. Category theory's usual role in mathematics is the grammar that connects fields; here too, the Yoneda core with other mathematics carrying the dynamics. Where any fixed formalism may run out is real novelty: a category is given in advance, and P0's creation, a new language appearing, is what no fixed formal system fully anticipates; "new ideas need new languages" applied to the mathematics itself. The principles predict it: P4, no language privileged in principle, mathematics included; P5, category theory one node in a growing web. The signal for a move is the capture's own: when saying something in category theory becomes long and strained.

[A] Settled: the central position of the category theory subject, with satellite subjects branching off.

## S8. Homotopy type theory, and the order of the climb

All [U] until the researcher round (2026-12-18, from discussion).

[S] **What it is.** Set-theoretic foundations make equality strict (the same elements), while mathematicians work "up to isomorphism". In Martin-Löf type theory (1970s) "a equals b" is itself a type, whose members are the ways of identifying a with b. Voevodsky, and independently Awodey and Warren (about 2006–2009), read this geometrically: a type is a space, an identification is a path, an identification of identifications is a path between paths, and so on up. Sameness has structure: two things can be the same in several ways, and the ways can be compared. Voevodsky's **univalence** axiom: equivalence is equivalent to identity; whatever holds of one structure holds of any equivalent one, and nothing can be said that tells equivalent structures apart: structuralism in the foundation. Standard text: *Homotopy Type Theory: Univalent Foundations of Mathematics* (Institute for Advanced Study, 2013).

[S] **Why it fits.** Yoneda completed: known by its relations becomes the same as whatever has the same relations. Up made exact: paths between paths are comparisons between comparisons, the seed page's P3 and P4 as a working foundation. Sameness shown, not given: every identity is a route that has to be constructed, close to "is like". Proofs are procedures (Curry–Howard): to prove is to construct, which touches the algorithm anchor. Limits: a minority foundation; univalence has computational content only in cubical type theory (Cohen, Coquand, Huber, Mörtberg, about 2015–2018); it goes up only, with no weight, probability or time.

[S] **If Lean had univalence.** Not an addition but a rebuild: Lean's equality is proof-irrelevant, one way to be equal, and univalence contradicts that (true/false is equivalent to itself in two ways, by identity and by swapping, which univalence makes two identities). Lean 2 had an experimental homotopy type theory mode, dropped in Lean 3. Gained: transport for free, isomorphic structures equal, the mathematician's informal "equal" for "canonically isomorphic" made correct (Buzzard has written on Grothendieck's use of equality); spaces with higher sameness, homotopy theory done directly. Lost: global choice (an operator picking an element from any non-empty type contradicts univalence), on which mathlib's classical style rests; speed and computation; familiarity. Reading: Lean chose the strict "is", univalence makes sameness relational, and what it must give up is picking one representative among equals, which is like P4's none privileged in principle.

[A] For us category theory is hands-on; homotopy type theory is an abstract layer that only makes sense once there is clarity with the hands-on.

[S] Agreed, with two refinements. Formally it is a foundation, below as much as above; abstract for us because the material it would organise (comparisons between comparisons) does not exist yet, not because it is abstract in itself. And a hands-on step comes between: comparing two concrete categories built from data (two models, two corpora), the first arrow between arrows (the Indra paper compares relational profiles across separately trained models, `submissions/category-theory-llms-research.md` § 1.8). The order of the climb:
1. **Enriched, one level, hands-on:** the Bradley–Terilla line, with data.
2. **Comparing two concrete categories:** the first step up, still with data; subjects comparing (P3) in practice.
3. **Higher levels and homotopy type theory:** when there are comparisons of comparisons to organise.

Meanwhile one idea serves as orientation, not as a tool: sameness is a route, not a given.

---

# Part III: Context, to check

Where the view stands among the theories of meaning. General knowledge [U] unless marked; a researcher round before it backs anything.

- **Its own family, meaning from relations inside language.** Distributional semantics (Harris 1954; Firth 1957, "you shall know a word by the company it keeps"), the direct ancestor; structuralism (Saussure, value by difference; [C] the 2024 article claims "a return to a structuralist approach to language"); use theory ([C] Horwich's, named by the 2021 paper as a kinship; the paper does not name Wittgenstein).
- **Close neighbours.** Dynamic semantics (Heim, Kamp, Groenendijk and Stokhof; [C] its slogan quoted by the paper): there a sentence updates shared information, here it shifts the odds of what comes next. Inferential role (Sellars, Brandom): the same shape, "what follows", but normative where Bradley's is statistical.
- **The other side.** Reference and truth (Frege, Tarski, Davidson, Montague): no world in the framework, only more text. Speaker intention (Grice; Bender and Koller). Grounding and embodiment (Harnad; Lakoff and Johnson; enactivism): no senses.
- **Overall.** [S] Meaning drawn from relations inside text, with no world, no norm and no speaker in the framework; the text-only stance is not new (Sahlgren 2008, `research-meaning-map.md`). No ranking: "the most radical relational view" was Claude's ranking, unbacked, an is-claim, withdrawn 2026-12-18 (Jules); with it goes the line that leaned on it. How the view relates to the principles: Jules's wording, to come. [S] What the other side counts as a gap (no world outside the text) P2 does not need: there is no access to a world apart from the interaction, and Jules's action as continuation is that interaction in the framework's terms.

---

# After the research round (2026-12-18)

What the six notes (with their cold checks) change in this capture, section by section. Details, quotations and pages are in the notes.

**Anchors.**
- **A1–A4, Bradley and Terilla's work: holds.** Confirmed at source: the 2021 paper (*La Matematica* 1, 2022, 551–580); the 2024 *Notices* article (Bradley, Gastaldi, Terilla, 71(2) 174–185), which calls the fixed objects "the nuclei of the profunctor" and credits the idea to Pavlovic, Willerton and others ("around in certain mathematical circles for about a decade"); the magnitude paper is Bradley and Vigneaux, "The magnitude of categories of texts enriched by language models", *TAC* 44 (2025) no. 37; the 2026 types paper is Gastaldi, Jarvis, Seiller and Terilla, "A calculus of types in Isbell nuclei" (arXiv 2606.03369), without Bradley, pure mathematics. The name "nucleus" is Pavlovic's (2012), after Grothendieck's nuclear operators; Willerton (2013): "The concept lattice is the nucleus N(I) of the relation I." The minus-log step between probabilities and distances is already in the 2021 paper and in Pavlovic 2012, not first in Gaubert and Vlassopoulos.
- **A5 and S5, the model behaviour: holds, narrower.** [A] The pattern is from poor performance to a solution (memorisation is not a solution; "a first solution replaced" overclaims). Is like: a stretch where the loss stays flat while progress shows inside the network ("hidden progress", the field's term), then a sharp drop; well supported in small models on algorithmic and synthetic tasks (Nanda, Barak, Saxe). In large language models the checked evidence is abrupt internal transitions without a flat stretch before them (Olsson; Chen and others: the loss drops together with the structure, not after). Hoogland's published wording: "approximate developmental stages", "We do not claim … universal phenomena". Disputes: suddenness partly in the measure (Schaeffer), conditions (enough data removes grokking), the solution can be lost again. Human parallels (Wallas, Wagner) stay off the AI page unless a field source draws the comparison.

**Speculative part.**
- **S1a, enrichment.** The enriched Yoneda lemma is exact, an isomorphism; any "could be" sits in the values on the arrows, not in the lemma. Lawvere 1973 regards "a metric space as a (strong) category" (p. 136); "enriched" is not yet his word there. Kelly 1982 is the main textbook.
- **S8, homotopy type theory.** Mostly holds. Buzzard reversed: he judges set-theoretic "=" too strong and HoTT's "=" "too weak" for Grothendieck's usage (his view, attributed; a univalent formalisation he cites reports univalence making one textbook strategy formal). Univalence rules out a global choice operator, not classical reasoning about propositions and sets. Cubical type theory gives univalence computational content, not "only" there. Add Hofmann and Streicher to the homotopy reading. The book's own caution: "equivalent types are identical" is "somewhat misleading".

**Part III, the map.** The 2021 paper names Horwich's use theory, Harris and dynamic semantics, not Wittgenstein; the 2024 article's lineage is Kant, Hegel and Frege, Saussure, Chomsky as "a dramatic slowdown" (with structure still central in his programme), then a return. Bradley's blog (2021) frames her construction as formalising Firth's "company it keeps": Firth's slogan stays with relations inside language; his wider theory is contextual (a 2022 reading). Add meaning holism (the SEP now lists distributional theories and language models) and internalist semantics (Chomsky, Pietroski, cited by the 2021 paper). Bender and Koller: "meaning is use" does not mean distribution in a corpus. "Most radical relational" withdrawn (above).

**Lambek.** "Categorial" means type; the 1958 paper is not category theory; Lambek's own 1968 paper reads it category-theoretically; pregroups 1999; DisCoCat 2010 adds the categorical semantics of distributional meaning. DisCoCirc (Coecke 2019): "Sentences are gates within a circuit which update the variable meanings of those words", close to continuation.

**Vocabulary (from the language discussion).** [A] Language games as activities like Wittgenstein's examples, vocabularies in Rorty's sense of a whole way of talking; Rorty runs the two words together, SPLectrum separates them. The test (applied 2026-12-18, `research-wittgenstein-games.md`): Within a language game a word's use is settled in practice, as sharp as that game needs; formalised, it becomes locked to one concept flavour. Across a vocabulary the same word carries a family of uses, one per game. Settled in practice, when formalised, becomes a locked concept flavour. [S] Is like, measurably: a word's continuations spread wide over a corpus and narrow within a context (entropy; the hands-on exercise on sharp and diffuse words).

**Site fixes made from the round (2026-12-18).** The tools page on category theory: Lambek "categorial", 1958 and 1968 and 1999 kept apart, no "first". The category theory subject: "closely tied to" homotopy type theory (was "central to"). The Rorty page: his working term "vocabulary" (p. 5, p. 7 n. 1).
