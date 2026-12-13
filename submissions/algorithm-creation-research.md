# How algorithms come into being — research note

Research round, 2026-12-13.

**Marks.**
- **[C]** checked against a source that was opened in full text in this round; the source is named by its number in the source list (S-numbers) with section or page. "As quoted in S…" means the wording was read in a named secondary source, not in the primary.
- **[C, W…, fetch summary]** a Wikipedia article opened through a fetch tool that returns a paraphrase, not the page text. Secondary and paraphrased: good for dates and attributions, not for wording. Nothing is quoted from these.
- **[U]** unverified: memory, or a search summary of a source that could not be opened. "[U, search]" means a search summary agreed with the claim; "[U, memory]" means not even that.

**Access in this round.** Only the Stanford Encyclopedia of Philosophy, Project Gutenberg, the Internet Archive's full-text pages, anthropic.com and Wikipedia (fetch summaries) could be opened. arXiv, the journals, conference sites and most university pages were blocked. So almost every machine-learning and cognitive-science paper below is [U], with its URL in the blocked list at the end. That is an access limit; in no case did a search summary conflict with what is stated here unless the text says so.

**The idea under test** (the author's, restated so the note stands alone). Concepts do not appear on their own. What appears is an algorithm: an easier way to solve a problem, here the problem of explaining, with explanation as the result. The algorithm comes first; concepts are participants within it; what falls out is a unit with relations, and a concept set is the (quasi-)static unit. Philosophy calls the same thing a language game, engineering a protocol. Information becomes knowledge (information that already carries meaning, not yet understanding) and then understanding (the algorithm). An algorithm is a practice that generates explanatory statements from concepts and their relations; an explanation is a derivation. There is a cycle: recognising is the result of training; generating is itself training; the explanatory text becomes information and training data, for the one who generates and for others, and that is how understanding spreads (convergence). New ideas strain old languages; a new language (Heaviside's vector notation for Maxwell, Leibniz's notation, matrices for Heisenberg, Feynman diagrams) makes them light by shortening the explanations. A new concept set arrives whole and suddenly, and the old concepts become derived (shedding).

**The question.** What is known about how algorithms, procedures and abstractions come into being, in machines, brains, science and culture, and how far does it support, sharpen or contradict the idea?

**Summary.**
- The best support is in philosophy, and it could be checked: Wittgenstein (meaning as use within an activity), Brandom (inference first, and many concepts or none), Gentzen (rules define the symbols), Bridgman ("analyze into doings or happenings rather than into objects or entities"), abstract data types (a type defined only by its operations), Kuhn (a field converges on a solved problem and the vocabulary comes with it) and above all Kitcher (science explains by "using the same pattern of derivation again and again").
- Machine learning supplies the event the idea describes: a network that has memorised switches to a compact general procedure, and the memorised part is then removed (grokking). But the same literature says the switch is gradual underneath, that the role of simplicity pressure is disputed, and that one task can be solved by several different procedures with different internal "concepts". All of that is [U] here.
- The strongest challenge is to "explanation is what the algorithm generates". Interpretability work on a language model found that the procedure it uses to add two numbers is not the procedure it describes when asked how it added them [C, S27]. Doing and explaining can be two practices. In the philosophy of explanation the matching point is old: a derivation can be valid and explain nothing [C, S5].
- The second challenge is to "the algorithm comes first". In mathematics learning the measured relation runs both ways, and the better-supported direction is concept to procedure [U]. Fodor argues concepts cannot be learned at all without being had already [C, S16]. In networks, structure in the representations and the procedure that uses it seem to arrive together [U].
- A word problem: in its technical sense an algorithm is exactly what can be carried out with "no insight, intuition, or ingenuity" [C, S17]. "Language game" and "algorithm" are not the same thing under two names; "practice", the idea's own word, is the one that carries across.

---

## 1. Machine learning: procedures forming inside networks

### Grokking

- **The finding.** Power and others (2022): small networks trained on small algorithmic datasets (such as modular arithmetic) first fit the training set, stay at chance on held-out cases, and long after begin to generalise; smaller datasets need more optimisation before this happens. They named it grokking [U, search]. The word is Heinlein's, from *Stranger in a Strange Land*; the paper is from January 2022, by Alethea Power and colleagues at OpenAI [C, W1, fetch summary].
- **What forms.** Nanda and others (ICLR 2023) reverse-engineered a small transformer trained on modular addition. The procedure it learns turns addition into rotation around a circle, using Fourier components and trigonometric identities. From that they defined progress measures and split training into three continuous phases: memorisation, circuit formation, clean-up. Their reading: grokking is the gradual strengthening of a structured mechanism, followed by removal of the memorising components. The visible jump is sudden; the measures improve continuously before it [U, search]. Barak and others (2022), "Hidden progress in deep learning", make the same point for another task [U, memory].
- **Why the general solution wins: the efficiency account.** Varma and others (2023): when several circuits fit the training data, weight decay (a steady pull towards small weights) favours the one that produces the same output with less weight, the more "efficient" one. Memorising gets less efficient as the dataset grows; generalising does not. Where the two cross there is a critical dataset size. They predicted and found two new behaviours: *ungrokking* (a network that has generalised goes back to memorising when trained further on a much smaller dataset) and *semi-grokking* (partial generalisation near the crossing point) [U, search]. Liu, Michaud and Tegmark ("Omnigrok", ICLR 2023) tie grokking to weight norm and show it beyond algorithmic data [U, memory; listed in W1]. Merrill and others (2023) describe it as competition between a dense memorising subnetwork and a sparse generalising one [U, memory].
- **A compression measure.** DeMoss and others (2024, revised 2025): using a measure built on Kolmogorov complexity and rate–distortion theory, the complexity of a regularised network rises while it memorises and falls when it finds the general solution; unregularised networks stay in the high-complexity state [U, search]. This is the nearest thing to a direct measurement of "a shorter description wins".
- **The dispute over simplicity pressure.** Kumar and others (ICLR 2024) explain grokking as a move from "lazy" training (fitting on top of the features the network started with) to "rich" training (learning new features). They show grokking with zero weight decay and rising weight norm, and state that weight decay is neither necessary nor sufficient, though it helps [U, search]. Prieto and others (ICLR 2025) argue that without regularisation the usual tasks run into a floating-point failure in the output function, and that when this is prevented grokking happens without any regularisation [U, search]. Preprints of 2026 argue both ways (one that weight decay drives the transition, one that it is not required) [U, search; arXiv numbers only]. The explanatory candidates listed in the encyclopaedia article are: a phase transition, weight decay favouring a simpler solution, the lazy-to-rich move, and a link to double descent [C, W1, fetch summary]. Headline: that a general procedure replaces memorisation is agreed; *why* is not.
- **More than one procedure.** Zhong and others (NeurIPS 2023): on the same modular-addition task, small changes of settings or starting weights lead networks to different procedures, the "Clock" of Nanda and others, a "Pizza" algorithm that works inside the circle of embeddings, and non-circular ones, sometimes several in parallel. A NeurIPS 2025 paper argues Clock and Pizza are instances of one mechanism [U, search].
- **Representation first?** Liu and others (NeurIPS 2022) give the other emphasis: generalisation originates in structured representations; they describe four phases (comprehension, grokking, memorisation, confusion) and find representation learning only in a band between memorisation and confusion [U, search; wording to be checked at source].
- **Scale.** Most evidence is from small models and algorithmic tasks. A 2026 preprint reports a grokking-like delay for grammatical generalisation in language-model pre-training, with thin evidence so far; an ACM survey of grokking exists [U, search].

### Other abrupt formations of procedure

- **Induction heads.** Olsson and others (2022): a specific two-part attention circuit that completes repeated patterns forms at the same moment as a sudden jump in the model's ability to learn from its context, visible as a bump in the loss, early in training, in models of every size with more than one layer; the evidence is causal for small models and correlational for large ones [U, search]. A 2024 follow-up finds three sub-circuits that have to come together [U, search].
- **Structure, then capability.** Chen and others (ICLR 2024): in masked language models, attention heads abruptly come to track syntactic relations at a consistent point in training, together with a steep drop in loss; grammatical abilities follow, and the structure is necessary for them [U, search].
- **Learning in context as an algorithm.** Transformers trained on regression problems behave like known learning algorithms run inside the forward pass: least squares (Garg and others 2022), gradient descent (von Oswald and others 2023), ridge regression (Akyürek and others 2022); which algorithm is still argued [U, search]. Raventós and others (NeurIPS 2023): below a threshold of task diversity the model behaves like a memory of its training tasks; above it, a general method that solves new tasks; more weight decay lowers the threshold [U, search].
- **Stages.** Hoogland and others (2024; journal version 2025), using singular learning theory, divide a transformer's training into stages by a measure of how degenerate the loss landscape is locally; most stage boundaries coincide with changes in what the model computes. They call the evidence suggestive [U, search]. Saxe, McClelland and Ganguli (PNAS 2019) derive stage-like transitions exactly for simple (deep linear) networks and offer them as a model of developmental stages [U, search for the paper; memory for the mechanism].
- **Skills in quanta.** Michaud and others (NeurIPS 2023) propose that models learn a countable set of discrete skills, each acquired in a small jump, the smooth learning curve being the average; they say it holds for toy data and is open for language [U, search].

### What is found inside large models

- **Concepts as features.** Dictionary learning applied to a production language model extracts "millions of concepts", called features: patterns of neuron activity that recur across contexts, from cities and people to "bugs in computer code"; changing a feature changes behaviour [C, S29]. Here the unit of analysis is the concept-like feature, and circuits are built from features. Later work finds the feature inventory depends on the size of the dictionary (features split, and one absorbs another) [U, search].
- **A procedure that is not the one described.** For 36 + 59 the model "employs multiple computational paths that work in parallel", one for a rough total, one for the last digit. Asked how it got 95, "it describes the standard algorithm involving carrying the 1". The authors' reading: the model "learns to explain math by simulating explanations written by people, but … has to learn to do math 'in its head' directly" [C, S27]. The longer technical paper is blocked.
- **Stated reasoning.** When models were given a hint and used it, their written reasoning mentioned it 25% of the time (Claude 3.7 Sonnet) and 39% (DeepSeek R1); training that rewards outcomes raised this, then levelled off at 28% and 20% on two evaluations [C, S28]. Other cases show a written calculation with "no evidence at all of that calculation having occurred" [C, S27]. Studies from 2026 report the same pattern across open models [U, search].
- **A shared conceptual space.** The same features for smallness and oppositeness are active whatever the language of the question, and the shared fraction grows with model size [C, S27]. Huh and others (ICML 2024, a position paper) argue representations are converging across models and modalities; later papers keep a weaker version [U, search].
- **Representation as by-product of a task.** A network trained only to predict legal moves in the game Othello comes to hold a representation of the board that drives its predictions (Li and others 2023; Nanda and others 2023 show it is linear, coded as "mine/theirs") [U, search].

## 2. Library learning and self-training

- **DreamCoder** (Ellis and others; preprint 2020, PLDI 2021). A system that learns by writing programs. In the waking phase it solves tasks with the language it has. Sleep has two parts: *abstraction*, which grows the language by turning sub-programs that recur across solutions into new named primitives, and *dreaming*, which trains its neural guide on replayed and imagined problems. It is reported to rediscover basic concepts of functional programming, vector algebra and physics [U, search]. The selection rule is a compression rule: an abstraction is kept if it shortens the solutions found so far, counting its own cost [U, memory]. This is the closest working model of "a new language arrives because it shortens what is being said".
- **Stitch** (Bowers and others, POPL 2023): a much faster search for such abstractions in a body of code [U, memory]. **LILO** (Grand and others, ICLR 2024): a language model writes programs, Stitch compresses them into a library, and a documentation step gives each abstraction a name and description; the authors report that the naming helps the synthesiser use the abstractions [U, search].
- **The check on the idea: reuse is rare.** Berlot-Attwell and others (2024) examined two language-model systems said to learn libraries for mathematics. Reuse of learned functions was extremely infrequent; ablations suggest the gains came from self-correction and self-consistency. A 2025 case study and an EACL 2026 paper by the same group find such systems do not consistently beat plain prompting at equal compute [U, search]. Surveys of "agent skill" libraries (2026) report that retrieval breaks down at around a hundred skills [U, search].
- **Training on one's own derivations.** STaR (Zelikman and others, NeurIPS 2022): a model writes step-by-step rationales, keeps those that reach the correct answer, and is retrained on them; for failures it is given the answer and asked to rationalise. This beats training on answers alone. It needs a starting model already above chance [U, search].
- **Reinforcement learning with checkable rewards.** DeepSeek-R1 (preprint January 2025; *Nature* 645, 2025): a variant trained with rewards for checkable answers alone, without human reasoning examples, came to write long chains of reasoning with self-checking; its raw output was hard to read and mixed languages, which the full system corrected with extra training [U, search]. One 2026 paper reports that this kind of training lowers the match between written and actual reasoning; not confirmed [U, search].
- **Without a check, the cycle degrades.** Shumailov and others (*Nature*, 2024): models trained on the output of earlier models, generation after generation, lose the rare cases of the original distribution. Gerstgrasser and others (2024): this happens when generated data *replace* the original; when data accumulate it is avoided [U, search].

## 3. Compression accounts

- **The formal core.** The algorithmic complexity of a string is "the length … of the smallest program … that produces" it on a universal machine. Solomonoff (1960, 1964) was first to sketch a universal prior built on shortest programs; Kolmogorov (1965) and Chaitin (1969) arrived independently. It is uncomputable. It gives "a modern reformulation of Ockham's razor in terms of Minimum Description Length" (Rissanen 1978) and "a theory of learning as data compression" [C, S11 §4.3]. Dissent is on record: Domingos (1998) "argued against the general validity of these principles" [C, S11 §4.3].
- **Compression as a general account of mind.** "Several authors have defended that data compression is a general principle that governs human cognition (Chater & Vitányi 2003; Wolff 2006)"; Hutter argues Solomonoff's theory "essentially solves the induction problem"; the theory "has been largely ignored by the philosophical community" [C, S11 §4.3]. Delétang and others (ICLR 2024) show any predictor can be turned into a compressor and the reverse; a language model compressed images and audio better than the special-purpose formats, until the size of the model itself is counted [U, search].
- **An older statement.** Mach held that science aims "to resolve the more complicated facts into as few and as simple ones as possible" and strives for "the completest possible presentment of facts with the least possible expenditure of thought"; laws have "economical value" [C, as quoted in S13 §3.2.3]. His examples include Kepler's three laws reduced to Newton's one.
- **Compression progress.** Schmidhuber (2008): what a learner finds interesting is data on which its ability to compress is currently improving; curiosity is the drive towards such data [U, search].
- **Understanding as compression.** Wilkenfeld, "Understanding as Compression" (*Philosophical Studies* 176, 2019) [C for the citation, S6 bibliography; the argument is U]. In the debate on whether language models understand, one proposal is that the ability to use language must "be grounded in higher order, compressed representations" [C, S6 §5.3].
- **In human memory.** Dehaene and others (2022): how well people remember a sequence is predicted by the length of the shortest program for it in a small "language of thought", not by the sequence's length; other primates are better fitted by simpler models [U, search].
- **The crossover as an account of suddenness.** In a two-part code the total cost is the cost of the vocabulary plus the cost of what is said with it. A new term pays for itself only once it is used often enough, and from then on the saving grows with use. That gives a threshold [U, memory; standard MDL reasoning, Grünwald 2007 is the reference to check]. Two machine-learning results have this shape: the critical dataset size of Varma and others, and the rise and fall of complexity in DeMoss and others [U, search]. Whether this is the cause of the suddenness in networks is exactly what the weight-decay dispute in section 1 leaves open.
- **The same trade-off, in a designer's words.** Iverson (Turing lecture 1979, published 1980) lists what makes a notation a tool of thought: ease of expressing constructs, suggestivity, the ability to subordinate detail, economy, amenability to formal proofs. On economy: a language's usefulness grows with the range it covers and falls with the vocabulary and rules that must be kept in mind [U, search; paraphrase].

## 4. Cognitive science

- **Insight as hidden work surfacing.** Poincaré, on his own discoveries: "Most striking at first is this appearance of sudden illumination, a manifest sign of long, unconscious prior work." Such inspirations "never happen except after some days of voluntary effort which has appeared absolutely fruitless" [C, S23, *Science and Method*, Book I ch. III]. Gestalt psychology (Köhler's chimpanzees) and Ohlsson's representational change theory treat insight as restructuring: an impasse is broken by relaxing a constraint or by taking a familiar chunk apart (Knoblich, Ohlsson, Haider and Rhenius 1999, matchstick arithmetic) [U, search for the 1999 paper; memory for Köhler and Ohlsson 1992].
- **Sudden switches in animals and in recordings.** Rosenberg and others (*eLife* 2021): mice in a maze often improve discontinuously, which the authors read as moments of insight; the peer reviewers questioned the analysis separating a step from a gradual rise [U, search]. Durstewitz and others (*Neuron* 2010): in rats learning a new rule, the activity of prefrontal ensembles moved abruptly to a new state at the moment behaviour changed [U, search]. So abrupt transitions in neural data during rule learning have been reported.
- **Hidden progress in the brain.** Kumar and others ("Do Mice Grok?", ICLR 2025), reanalysing published recordings: in mouse piriform cortex, the neural code keeps improving long after behaviour has reached ceiling. They model it as margin maximisation and offer it as an account of the old overtraining reversal effect. It shows a hidden phase, not a sudden jump [U, search]. A broad search found no later neuroscience study that tests grokking as such [U, search].
- **Insight from gradual learning plus regularisation.** Löwe and others (*PLOS Computational Biology* 2024): people on a task with a hidden regularity show sudden strategy switches, only some of them, after a delay. Simple networks trained gradually reproduce all three features when they have a regularised gate and noise; the networks build up knowledge that the gate keeps silent until the switch [U, search]. This is the nearest published bridge between human insight and grokking.
- **Sleep.** Wagner and others (*Nature* 2004): after training on a task with a hidden rule, 59% of those who slept found the rule, against 23% of those who stayed awake; sleep without prior training did nothing [U, search]. No direct replication with the same task was found [U, search].
- **Schemas.** Tse and others (*Science* 2007): rats that had built up a map of flavour–place pairs learned new pairs in one trial, and the new memories became independent of the hippocampus within about two days [U, search].
- **Explaining as training.** Chi and others (1989): students who learned most from worked physics examples generated many more explanations to themselves (about 15 per example against about 3; eight students). Bisra and others (2018), a meta-analysis of 64 studies: prompting self-explanation improves learning [U, search]. Learning by teaching ("protégé effect"): the effect is reported and named, with mixed results across studies; the effect sizes could not be checked [U, search].
- **Chunking and automatisation.** Whitehead: "Civilization advances by extending the number of important operations which we can perform without thinking about them" [C, S21 ch. V]. Chase and Simon's chess studies (1973) and Miller (1956) are the standard references for chunking [U, memory].
- **Which comes first, concept or procedure?** Three positions exist in the study of mathematics learning: concepts first, procedures first, and an iterative model. Rittle-Johnson, Siegler and Alibali (2001): each kind of knowledge predicts gains in the other. A later review by the first author: broad consensus that conceptual knowledge supports procedural knowledge; whether the reverse holds is still disputed [U, search]. In Anderson's theory of skill (1982) a skill begins as declarative knowledge that is interpreted step by step, and is then compiled into procedures; the compilation mechanism was later replaced [U, search].
- **Procedure first, on the other side.** Sfard (1991): a mathematical notion is generally first grasped operationally, as a process, and only later structurally, as an object; the last step, "reification", is hard and some learners never make it [U, search]. Karmiloff-Smith's "representational redescription": knowledge first embedded in a mastered procedure is later re-described in more explicit forms; critics find the levels ill-defined [U, search]. Piaget: the units of knowing are schemes, described in one encyclopaedia article as units of action; assimilation fits new information to existing ones, accommodation changes them, and the article lists the standard criticisms of his stages [C, W5, fetch summary]. Whether the article's scheme/schema distinction is Piaget's own wording was not checked.
- **Concepts as programs.** Lake, Salakhutdinov and Tenenbaum (*Science* 2015): concepts represented as simple probabilistic programs can be learned from one example. Rule, Tenenbaum and Piantadosi (2020), "The Child as Hacker": learning as writing and revising code [U, search].
- **Transmission shapes the language.** Kirby and colleagues: when an artificial language with arbitrary signal–meaning pairs is passed down a chain of learners, each seeing only part of it, "what is transmitted becomes more and more compositional"; a plausible reading is that the structure comes from "the repeated forced inference" from the part seen to the whole [C, S12 §5.2.2]. Kirby, Tamariz, Cornish and Smith (2015): structure needs two pressures at once, compressibility from learning and expressivity from communication [U, search].
- **The contrary thesis.** Fodor: concept learning as hypothesis testing is impossible, because "you can't represent anything as *such and such* unless you already have the concept *such and such*"; he concludes concepts are unlearned. The common reply is that concepts are learned by other means; Carey's "bootstrapping" is the best-known proposal, and Fodor and Rey call it circular [C, S16 §6.1].

## 5. Philosophy and history of science

### Use, inference, operation

- **Wittgenstein.** "the meaning of a word is its use in the language" (PI 43); "the word 'language-game' is used here to emphasize the fact that the speaking of language is part of an activity, or of a form of life" (PI 23) [C, as quoted in S1 §3.3, §3.6]. He "never explicitly defines" language-game; the notion "points at the rule-governed character of language" without "strict and definite systems of rules for each and every language-game" [C, S1 §3.3–3.4]. On method: "All *explanation* must disappear, and description alone must take its place" (PI 109) [C, as quoted in S1 §3.7]; this is about philosophy's own procedure, not about science.
- **Rule-following.** "no course of action could be determined by a rule, because every course of action can be made out to accord with the rule" (PI 201) [C, as quoted in S1 §3.5]. In Kripke's reading no fact fixes which rule a person follows; among the candidates his sceptic rejects are "my instantiating a machine whose operations embody the function of addition" and "the simplicity of the addition hypothesis" [C, S2 §2]. One line of reply: what lets a person follow a rule without interpreting it "is her having been trained into a practice or custom", and training, practice and custom are where explanation stops [C, S2 §5, reporting Miller 2015].
- **Ryle.** Intelligent performance cannot in general be explained by theoretical operations behind the scene, since those "can be intelligent or non-intelligent" in turn and a regress starts; the entry notes that the opposite idea, intelligence as inner computational operations, "is one of the founding blocks of the cognitive sciences" [C, S18 §7].
- **Brandom.** Inferentialism "starts with a practical distinction between good and bad inferences … and goes on to understand talk about truth as talk about what is preserved by the good moves" [C, Brandom 2000 as quoted in S14 §2.2.3]. Two consequences: what a word contributes is explained by "their role in certain kinds of inferences", not the other way round; and "one must grasp many such contents in order to grasp any" [C, S14 §2.2.3]. "Inferentialism" is Brandom's own term [C, S9 §1.2]. In *Between Saying and Doing* (2008) he speaks of practices or abilities sufficient to deploy a vocabulary, and of "algorithmic elaboration" of one set of abilities into another [U, search].
- **Peirce.** "Consider what effects, which might conceivably have practical bearings, we conceive the object of our conception to have. Then, our conception of those effects is the whole of our conception of the object" (1878) [C, as quoted in S3 §2.1].
- **Bridgman.** "we mean by any concept nothing more than a set of operations; the concept is synonymous with the corresponding set of operations" (1927). He later called this "obviously going too far when taken out of context". What he kept: "it is better, because it takes us further, to analyze into doings or happenings rather than into objects or entities" [C, as quoted in S7 §2.1, §3.1]. Chang's verdict on the strong form: operational definitions "do not exhaust meaning" [C, S7 §2.1].
- **Rules as definitions.** Gentzen: "The introductions represent, as it were, the 'definitions' of the symbols concerned" [C, as quoted in S9 §2.2.1]. Proof-theoretic semantics takes "inferences and the rules of inference" to "establish the meaning of expressions" [C, S9 §1.2].
- **Proofs as programs.** The Curry–Howard correspondence: "a proposition is the type of its proofs", and a constructive proof "becomes a program" [C, S10 §2.2, §2.5]. It holds for constructive logic.
- **Types defined by their operations.** Abstract data types "are defined only on the basis of the operations performed", and an abstract object "takes its meaning only from the system within which it is defined" [C, S8 §1.2].
- **Concepts as abilities.** One standing view: a concept is an ability, for instance "to discriminate cats from non-cats and to draw certain inferences about cats" (Dummett, Kenny, Bennett and Hacker) [C, S15 §1.2]. Moschovakis (1994) models the sense of a term as the algorithm that computes what it refers to [U, search].
- **What "algorithm" means.** An effective method is set out in exact instructions, finishes in finitely many steps, and "demands no insight, intuition, or ingenuity, on the part of the human being carrying out the method" [C, S17 §1].

### Explanation and understanding

- **Explanation as derivation.** Hempel: an explanation is "a sound deductive argument in which the explanandum follows as a conclusion", with a law among the premises [C, S5 §2.1]. The standard counterexamples: the height of a flagpole can be derived from the length of its shadow, and the dissolving of "hexed" salt from a law about hexed salt; "a derivation can satisfy the DN criteria and yet fail to identify the causes of an explanandum—when this happens the derivation will fail to be explanatory" [C, S5 §2.5].
- **Kitcher.** An argument pattern is a schematic argument with filling instructions. "Science advances our understanding of nature by showing us how to derive descriptions of many phenomena, using the same pattern of derivation again and again, and in demonstrating this, it teaches us how to reduce the number of facts we have to accept as ultimate" (Kitcher 1989) [C, as quoted in S5 §5.1]. He gives no general rule for trading the number of patterns against their reach [C, S5 §5.1]. This is the closest match found for "a practice that generates explanatory statements".
- **Understanding as ability.** Elgin, De Regt and Wilkenfeld: grasping is "being able to cognitively 'do' things", "applying understanding to new cases or drawing novel inferences" [C, S6 §2.3]. Against making this special: "ordinary propositional knowledge itself requires abilities" (Sullivan); abilities in understanding are "especially unspecial" (Khalifa) [C, S6 §2.3].

### Kuhn

- **The solved problem comes first.** A paradigm in the narrow sense is an exemplar, an exemplary solved problem. A "problem-solution will embody particular theories, procedures and instrumentation, scientific language, metaphysics"; consensus on it "will thus bring consensus on these other aspects" [C, S4 §3].
- **Vocabulary changes whole.** "the whole conceptual web whose strands are space, time, matter, force, and so on, had to be shifted and laid down again on nature whole" (*Structure*, p. 149) [C, as quoted in S4 §4.3].
- **But not by derivation.** For Kuhn the new terms do not translate the old: Newtonian and Einsteinian mass "must not be conceived to be the same", against the picture of Newton's theory as a special case. Later he put it as a change of taxonomy and "lexical network" whose terms "will not be inter-translatable" [C, S4 §4.3–4.4]. He likened the change to a Gestalt switch, and was himself not sure whether that was just an analogy or showed something general about how the mind works [C, S4 §4.2].

### The four historical cases

- **Maxwell and Heaviside.** Maxwell's own count in 1865: "we have assumed twenty variable quantities"; "Between these twenty quantities we have found twenty equations" [C, S24 §70; also §18]. The twenty are not all field laws: they include electric resistance (Ohm's law), "electric elasticity", continuity, and the potentials among the variables [C, S24 §70]. Heaviside recast them as four vector equations; an encyclopaedia article dates this 1884, names parallel work by Gibbs and Hertz, and notes his versions are not exactly Maxwell's [C, W2, fetch summary]. Heaviside's own date for his "duplex form" is 1885 [C, S25 preface]. Two things in his own words. He changed the content in view, not only the script: the forces and fluxes are put forward "instead of the potential functions which are such powerful aids to obscuring and complicating the subject". And he calls his vector analysis "a convenient and systematic abbreviation of Cartesian analysis", "not more difficult, but easier to work than Cartesians. Of course you must learn how to work it. Initially, unfamiliarity may make it difficult" [C, S25 preface, §99]. It was no instant success: he describes himself as having persisted for years as "a prophet howling in the wilderness", against the rival quaternion notation [C, S25 §99].
- **Leibniz and Newton.** Leibniz, answering Tschirnhaus's complaint that new symbols make a science harder: "In signs one observes an advantage in discovery which is greatest when they express the exact nature of a thing briefly and, as it were, picture it; then indeed the labor of thought is wonderfully diminished" [C, as quoted in S26 §540]. In Britain, Woodhouse compared the two notations in 1803 and judged that "In the simplest cases, perhaps, there is not much exercise of choice"; the Leibnizian notation was "finally secured through the efforts of J. F. W. Herschel, Peacock, and Babbage at Cambridge" [C, S26 §579, §583]. Babbage's joke title for their society's volume: "The Principles of pure D-ism in opposition to the Dot-age of the University" [C, S22 ch. IV]. The story that dot notation set British mathematics back for a century is contested: Guicciardini (1989) names it as the traditional view and argues against it, pointing to Maclaurin, Stirling, Bayes, Waring and others [U, search].
- **Heisenberg and Born.** In 1925 Heisenberg worked with "transition quantities". "Max Born, later that year, realized that the transition quantities obeyed the rules of matrix calculus, a branch of mathematics that was not so well-known then as it is now" [C, S19 §2.1]. Born had the matrix language from Jakob Rosanes at Breslau, and worked it out with Jordan [C, W4, fetch summary]; his Nobel lecture tells it as a sudden recollection after a week of effort [U, search]. The reception matters for the idea: when Schrödinger's wave mechanics appeared a year later, "For a while, in 1926, before it emerged that wave mechanics had serious problems of its own, Schrödinger's approach seemed to gather more support in the physics community than matrix mechanics"; many physicists were drawn to it because it offered a picture of continuous processes in space and time [C, S19 §2.1]. The matrix language was correct and compact, and still heavy for those not trained in it.
- **Feynman diagrams.** Introduced in 1948; Dyson's derivation from older perturbation theory made them acceptable; each diagram stands for a sum of very many terms of the older method [C, W3, fetch summary]. Kaiser (*Drawing Theories Apart*, 2005): the diagrams spread from teacher to student and among postdoctoral researchers, with Dyson's group at Princeton as the hub; Schwinger avoided them and remarked that they had brought computation to the masses [U, search]. That the spread needed personal contact and that the diagrams were used differently in different places is the book's thesis as usually reported [U, memory]; it could not be opened.
- **Whitehead on notation in general.** "By relieving the brain of all unnecessary work, a good notation sets it free to concentrate on more advanced problems, and in effect increases the mental power of the race" [C, S21 ch. V].

## 6. Work that addresses "algorithm first" directly

No source was found that states the idea in the author's form. The nearest statements, on each side:

- **For procedure first:** Brandom's reversal of the "order of explanation" [C, S14]; Bridgman's "doings or happenings rather than … objects or entities" [C, S7]; abstract data types [C, S8]; Gentzen [C, S9]; Kuhn's exemplars [C, S4]; Kitcher's patterns [C, S5]; Sfard's process before object, and Karmiloff-Smith's mastery before explicit knowledge [U]; the Othello result, where a representation is formed in the service of a prediction task [U].
- **For concept or representation first:** Fodor [C, S16]; classical semantics, which starts from word–world relations and explains inference from them [C, S14]; the concepts-first position in mathematics learning and its better evidence [U]; Anderson's declarative-then-procedural account [U]; the interpretability practice of taking features as units and building circuits from them [C, S29]; Liu and others on generalisation originating in structured representations [U].
- **For neither first:** the iterative model [U]; grokking as described by Nanda and others, where the circular representation of numbers and the rotation that uses it are one mechanism [U].

---

## Where it meets the idea

**1. "An algorithm appears, not a concept; the algorithm is first; concepts are its participants."**
- *Supported* as an order of explanation: Wittgenstein, Brandom, Gentzen, Bridgman's later view, abstract data types, Kuhn's exemplars, Kitcher [C]. In networks, the "concepts" found (numbers as points on a circle, the Othello board) exist as parts of a procedure for a task [U].
- *Sharpened*: "first" is safer as explanatory priority (Brandom's phrase) than as priority in time. In time, structure and procedure are reported to form together, or structure slightly ahead (Chen, Liu) [U].
- *Contradicted* by Fodor [C], and by the mathematics-learning evidence that concepts support procedures at least as much as the reverse [U].

**2. "What falls out is a unit with relations; the concept set is the quasi-static unit and arrives whole."**
- *Supported*: "one must grasp many such contents in order to grasp any" [C, S14]; Kuhn's web "laid down again on nature whole" [C, S4]; an abstract type "takes its meaning only from the system within which it is defined" [C, S8].
- *Sharpened*: holism has a known cost. If a concept is its role in a whole, two people with different wholes share no concepts; the theory-theory of concepts is criticised on exactly this [C, S15 §2.3]. Sellars's way out is that habits and dispositions are acquired piecemeal and count as cognitive once enough of them are present and interrelated [C, S20 §4].
- *Challenged*: the concept set for a task is not unique (Clock and Pizza) and the inventory of features depends on how it is extracted [U].

**3. "Language game, protocol, algorithm: one thing in three vocabularies."**
- *Sharpened, with a word test.* "Language-game" is Wittgenstein's own term, never defined, and without strict rules [C, S1]. "Algorithm" in its technical sense is defined by exact instructions and by needing no insight [C, S17]. The rule-following discussion argues that no rule or machine fixes a practice from outside; training into a custom does [C, S2]. Ryle argues a practice cannot in general be explained by an inner procedure [C, S18]. So the two words pull apart at the point the idea cares about. "Practice" is common to all three vocabularies. Brandom's "algorithmic elaboration" may be the bridge [U].
- *Untouched*: no source was found on "protocol" as the engineering name for a language game.

**4. "Information, knowledge, understanding; understanding is the algorithm."**
- *Supported*: understanding as an ability to apply to new cases and draw new inferences [C, S6]; grokking and the task-diversity threshold as the passage from stored cases to a general method [U].
- *Sharpened*: in a network the memorised and the general solution are both procedures; they coexist and compete, and the general one grows while the other still dominates [U]. The three levels are better read as kinds of procedure than as stages in sequence. Philosophers who deny that ability is special to understanding say knowledge needs abilities too [C, S6].
- *Contradicted* on the word: by definition an algorithm can be run without understanding [C, S17].

**5. "The algorithm is a practice that generates explanatory statements; explanation is a derivation."**
- *Supported*: Kitcher almost word for word [C, S5]; Hempel [C, S5]; proofs as programs [C, S10].
- *Contradicted*: derivation is not sufficient for explanation (flagpole, hexed salt) [C, S5]. And the explanation a system gives of its own performance can come from a different mechanism than the performance [C, S27, S28]. The idea needs two practices kept apart: doing, and explaining the doing.

**6. "Recognising is the result of training; generating is itself training."**
- *Supported*: Poincaré [C, S23]; Kuhn's exemplars [C, S4]; self-explanation, STaR, DreamCoder's sleep, schemas [U].
- *Sharpened*: in every working case the generated material passes a check before it is trained on: the correct answer (STaR), a verifiable reward (R1), a saving in description length (DreamCoder). Where there is no check, and generated data replace the original, the result is loss (model collapse) [U].

**7. "The explanatory text becomes training data for others; that is how understanding spreads (convergence)."**
- *Supported*: iterated learning, where passing a language through learners who see only part of it produces systematic structure [C, S12]; converging representations across models [U].
- *Sharpened*: the bottleneck does work. Structure appears because each learner must rebuild the whole from a part; and it needs the pressure to communicate as well as the pressure to compress [C, S12; U for the 2015 paper].
- *Contradicted in part*: text alone did not carry the new languages in the historical cases. "Of course you must learn how to work it" [C, S25]; Leibnizian notation in Britain needed a campaign [C, S26, S22]; Feynman diagrams travelled with people [U].

**8. "New ideas strain old languages; a new language makes them light by shortening the explanations."**
- *Supported*: Leibniz, Whitehead, Heaviside ("systematic abbreviation"), Mach [C]; Iverson, DreamCoder [U].
- *Sharpened*: (a) light for the trained. Matrix mechanics was the shorter language and most physicists preferred the wave equation in 1926 [C, S19]. (b) Twenty-to-four overstates the compression: Maxwell's twenty include material laws and potentials, and Heaviside also changed what the equations are about [C, S24, S25]. (c) In simple cases the old language is as good (Woodhouse) [C, S26]; the gain comes with use, which is the two-part-code point.

**9. "A new concept set arrives whole and suddenly."**
- *Supported*: abrupt transitions in networks, in rule-learning animals and in prefrontal recordings [U]; Kuhn [C].
- *Sharpened*: sudden in behaviour, gradual underneath. Every close look finds hidden progress before the switch: Nanda, Löwe, the mouse data [U]; Poincaré's "long, unconscious prior work" [C, S23]. In history adoption took years to decades [C, S25, S26].
- *Open*: the cause. A description-length crossover fits two results [U], but grokking without any simplicity pressure is reported [U].

**10. "Old concepts become derived (shedding)."**
- *Supported*: the clean-up phase and the fall in complexity [U]; Heaviside setting the potentials aside [C, S25].
- *Contradicted*: Kuhn denies that the old concepts are derivable from the new ones; they are a different taxonomy [C, S4]. In networks shedding depends on regularisation, and is reversible (ungrokking) [U].

## Open questions

1. Is there any measurement, in networks, of whether the representation or the procedure that uses it forms first? Nanda and others, Liu and others and Chen and others would have to be read side by side.
2. Does the description-length crossover cause the switch, or only accompany it? The papers of Varma, Kumar, Prieto, DeMoss and the 2026 preprints need to be opened.
3. Kaiser's actual claims about how Feynman diagrams spread, and Born's wording in the Nobel lecture.
4. Brandom's "algorithmic elaboration": does it license the equation of practice with algorithm, or limit it?
5. Whether Guicciardini's case against the "century of decline" has been answered.
6. The doing/explaining split in people: Nisbett and Wilson (1977) is the usual reference [U, memory] and was not researched.
7. Whether any neuroscience study since 2024 has tested for delayed generalisation directly.
8. Piaget's own wording on schemes and operations; Köhler's on insight.

## Sources opened

- S1. *Stanford Encyclopedia of Philosophy* (SEP), "Ludwig Wittgenstein" (Biletzki and Matar), rev. 17 Sep 2026. https://plato.stanford.edu/entries/wittgenstein/
- S2. SEP, "Rule-Following and Intentionality" (Miller and Sultanescu), rev. 23 Nov 2026. https://plato.stanford.edu/entries/rule-following/
- S3. SEP, "Pragmatism" (Legg and Hookway), rev. 30 Sep 2024. https://plato.stanford.edu/entries/pragmatism/
- S4. SEP, "Thomas Kuhn" (Bird), rev. 2 Sep 2025. https://plato.stanford.edu/entries/thomas-kuhn/
- S5. SEP, "20th Century Theories of Scientific Explanation" (Woodward and Ross), 12 Dec 2025. https://plato.stanford.edu/entries/scientific-explanation-20th/
- S6. SEP, "Understanding" (Grimm and Khalifa), rev. 9 Dec 2026. https://plato.stanford.edu/entries/understanding/
- S7. SEP, "Operationalism" (Chang), rev. 17 Sep 2019. https://plato.stanford.edu/entries/operationalism/
- S8. SEP, "The Philosophy of Computer Science" (Angius, Primiero and Turner), rev. 3 Feb 2025. https://plato.stanford.edu/entries/computer-science/
- S9. SEP, "Proof-Theoretic Semantics" (Schroeder-Heister), rev. 18 Aug 2023. https://plato.stanford.edu/entries/proof-theoretic-semantics/
- S10. SEP, "Intuitionistic Type Theory" (Dybjer and Palmgren), rev. 23 Sep 2024. https://plato.stanford.edu/entries/type-theory-intuitionistic/
- S11. SEP, "Information" (Adriaans), rev. 1 Nov 2023. https://plato.stanford.edu/entries/information/
- S12. SEP, "Philosophy of Linguistics" (Scholz, Pelletier, Pullum and others), rev. 30 Oct 2026. https://plato.stanford.edu/entries/linguistics/
- S13. SEP, "Ernst Mach" (Gori and Guzzardi), 15 Sep 2026. https://plato.stanford.edu/entries/ernst-mach/
- S14. SEP, "Theories of Meaning" (Speaks), rev. 31 Jul 2024. https://plato.stanford.edu/entries/meaning/
- S15. SEP, "Concepts" (Margolis and Laurence), rev. 17 Jun 2019. https://plato.stanford.edu/entries/concepts/
- S16. SEP, "The Language of Thought Hypothesis" (Rescorla), rev. 16 Oct 2023. https://plato.stanford.edu/entries/language-thought/
- S17. SEP, "The Church-Turing Thesis" (Copeland), rev. 18 Dec 2023. https://plato.stanford.edu/entries/church-turing/
- S18. SEP, "Gilbert Ryle" (Tanney), rev. 24 Mar 2026. https://plato.stanford.edu/entries/ryle/
- S19. SEP, "The Uncertainty Principle" (Hilgevoord and Uffink), rev. 12 Jul 2016. https://plato.stanford.edu/entries/qt-uncertainty/
- S20. SEP, "Wilfrid Sellars" (deVries and Sachs), rev. 1 Oct 2024, §4 "Epistemology". https://plato.stanford.edu/entries/sellars/
- S21. A. N. Whitehead, *An Introduction to Mathematics* (1911), ch. V "The Symbolism of Mathematics", pp. 59, 61. Project Gutenberg no. 41568. https://www.gutenberg.org/ebooks/41568
- S22. Charles Babbage, *Passages from the Life of a Philosopher* (1864), ch. IV, pp. 28–29. Project Gutenberg no. 57532. https://www.gutenberg.org/ebooks/57532
- S23. Henri Poincaré, *Science and Method*, Book I ch. III "Mathematical Creation", tr. G. B. Halsted, in *The Foundations of Science*. Project Gutenberg no. 39713. https://www.gutenberg.org/ebooks/39713
- S24. J. C. Maxwell, "A Dynamical Theory of the Electromagnetic Field" (1865), §18 and §70, in *The Scientific Papers of James Clerk Maxwell*, vol. 1 (1890), pp. 561–562. https://archive.org/details/scientificpapers01maxw
- S25. Oliver Heaviside, *Electromagnetic Theory*, vol. I (1893), preface pp. iii–iv and §99 pp. 134–135. https://archive.org/details/electromagnetict0001heav
- S26. Florian Cajori, *A History of Mathematical Notations*, vol. II (1929), §540–541 (p. 184), §579, §583. https://archive.org/details/historyofmathema027671mbp
- S27. Anthropic, "Tracing the thoughts of a large language model", 27 Mar 2025. https://www.anthropic.com/research/tracing-thoughts-language-model
- S28. Anthropic, "Reasoning models don't always say what they think", 3 Apr 2025. https://www.anthropic.com/research/reasoning-models-dont-say-think
- S29. Anthropic, "Mapping the Mind of a Large Language Model", 21 May 2024. https://www.anthropic.com/research/mapping-mind-language-model
- W1. Wikipedia, "Grokking (machine learning)". https://en.wikipedia.org/wiki/Grokking_(machine_learning)
- W2. Wikipedia, "History of Maxwell's equations". https://en.wikipedia.org/wiki/History_of_Maxwell%27s_equations
- W3. Wikipedia, "Feynman diagram" (first 100,000 characters). https://en.wikipedia.org/wiki/Feynman_diagram
- W4. Wikipedia, "Matrix mechanics" (first 100,000 characters). https://en.wikipedia.org/wiki/Matrix_mechanics
- W5. Wikipedia, "Piaget's theory of cognitive development" (first 100,000 characters). https://en.wikipedia.org/wiki/Piaget%27s_theory_of_cognitive_development

## Blocked sources (for Jules to fetch)

Blocked hosts: arxiv.org (and its mirrors), transformer-circuits.pub, distill.pub, openreview.net, nature.com, science.org, pnas.org, elifesciences.org, pmc and pubmed (ncbi.nlm.nih.gov), doi.org, dl.acm.org, wiley, springer, cambridge.org, nobelprize.org, jsoftware.com, americanscientist.org, web.mit.edu, mathshistory.st-andrews.ac.uk, iep.utm.edu, philpapers.org, lesswrong.com, the Internet Archive's download servers and the Wayback Machine. Wikipedia answered only through the fetch tool.

**Machine learning: grokking**
- Power and others 2022: https://arxiv.org/abs/2201.02177
- Nanda and others 2023: https://arxiv.org/abs/2301.05217
- Varma and others 2023: https://arxiv.org/abs/2309.02390
- Liu, Michaud, Tegmark, Omnigrok: https://arxiv.org/abs/2210.01117
- Liu and others 2022, effective theory: https://arxiv.org/abs/2205.10343
- Kumar and others, lazy to rich: https://arxiv.org/abs/2310.06110
- Prieto and others 2025: https://arxiv.org/abs/2501.04697
- DeMoss and others: https://arxiv.org/abs/2412.09810
- Zhong and others, Clock and Pizza: https://arxiv.org/abs/2306.17844
- Kumar and others, Do Mice Grok?: https://arxiv.org/abs/2411.03541
- A Survey on Grokking (ACM): https://dl.acm.org/doi/full/10.1145/3814603
- 2026 preprints, numbers as returned by search and not confirmed: arXiv 2609.26679 (weight decay induces feature learning), 2612.03180 (grokking as a delayed regime), 2606.00230 (pre-training analogue), 2603.13331 (delay law), 2601.19791 (ridge regression).

**Machine learning: other**
- Olsson and others 2022: https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html
- What needs to go right for an induction head?: https://arxiv.org/abs/2404.07129
- Chen and others, Sudden Drops in the Loss: https://arxiv.org/abs/2309.07311
- Garg and others: https://arxiv.org/abs/2208.01066; von Oswald and others: https://arxiv.org/abs/2212.07677; Akyürek and others: https://arxiv.org/abs/2211.15661
- Raventós and others: https://arxiv.org/abs/2306.15063
- Hoogland and others: https://arxiv.org/abs/2402.02364
- Saxe, McClelland, Ganguli 2019: https://doi.org/10.1073/pnas.1820226116
- Michaud and others: https://arxiv.org/abs/2303.13506
- Li and others, Othello: https://arxiv.org/abs/2210.13382; Nanda, Lee, Wattenberg: https://arxiv.org/abs/2309.00941
- Huh and others, Platonic Representation Hypothesis: https://arxiv.org/abs/2405.07987
- Lindsey and others 2025, On the Biology of a Large Language Model: https://transformer-circuits.pub/2025/attribution-graphs/biology.html
- Olah and others 2020, Zoom In: https://distill.pub/2020/circuits/zoom-in/
- Chanin and others, feature absorption: https://arxiv.org/abs/2409.14507
- Lie to Me (chain-of-thought faithfulness, 2026): https://arxiv.org/abs/2603.22582

**Library learning and self-training**
- DreamCoder: https://arxiv.org/abs/2006.08381
- Stitch: https://arxiv.org/abs/2211.16605
- LILO: https://arxiv.org/abs/2310.19791
- Library Learning Doesn't: https://arxiv.org/abs/2410.20274; LEGO-Prover case study: https://arxiv.org/abs/2504.03048; EACL 2026: https://aclanthology.org/2026.eacl-long.163/
- STaR: https://arxiv.org/abs/2203.14465
- DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Shumailov and others 2024: https://www.nature.com/articles/s41586-024-07566-y
- Gerstgrasser and others 2024: https://arxiv.org/abs/2404.01413

**Compression**
- Schmidhuber 2008: https://arxiv.org/abs/0812.4360
- Delétang and others: https://arxiv.org/abs/2309.10668
- Wilkenfeld 2019: https://doi.org/10.1007/s11098-018-1152-1
- Dehaene and others 2022: https://pmc.ncbi.nlm.nih.gov/articles/PMC7618345/
- Lake, Salakhutdinov, Tenenbaum 2015: https://doi.org/10.1126/science.aab3050
- Grünwald, MDL tutorial: https://arxiv.org/abs/math/0406077

**Cognitive science**
- Chi and others 1989: https://doi.org/10.1207/s15516709cog1302_1
- Bisra and others 2018: https://doi.org/10.1007/s10648-018-9434-x
- Rosenberg and others 2021: https://elifesciences.org/articles/66175 and the reviews: https://elifesciences.org/articles/66175/peer-reviews
- Durstewitz and others 2010: https://doi.org/10.1016/j.neuron.2010.03.029
- Löwe and others 2024: https://doi.org/10.1371/journal.pcbi.1012505
- Wagner and others 2004: https://www.nature.com/articles/nature02223
- Tse and others 2007: https://pubmed.ncbi.nlm.nih.gov/17412951/
- Kirby, Tamariz, Cornish, Smith 2015: https://doi.org/10.1016/j.cognition.2015.03.016
- Knoblich and others 1999: https://www.kognition.uni-koeln.de/literature/Knoblich_etal_1999.pdf
- Sfard 1991: https://link.springer.com/doi/10.1007/BF00302715
- Rittle-Johnson, Siegler, Alibali 2001: https://alibali.psych.wisc.edu/wp-content/uploads/sites/371/2018/02/Rittle-JohnsonSieglerAlibali2001.pdf
- Karmiloff-Smith, précis of *Beyond Modularity*: https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/precis-of-beyond-modularity-a-developmental-perspective-on-cognitive-science/D6B5A485C8B44CA6158CC558A494EF60
- Anderson 1982: https://doi.org/10.1037/0033-295X.89.4.369
- Köhler, *The Mentality of Apes* (lending copy): https://archive.org/details/mentalityofapes0000kohl_p5t8

**Philosophy and history**
- Born, Nobel lecture 1954: https://www.nobelprize.org/prizes/physics/1954/born/lecture/
- Iverson, Notation as a Tool of Thought: https://www.jsoftware.com/papers/tot.htm
- Kaiser, Physics and Feynman's Diagrams: https://web.mit.edu/dikaiser/www/FdsAmSci.pdf
- Hunt, Oliver Heaviside: a first-rate oddity: https://physicstoday.aip.org/features/oliver-heaviside-a-first-rate-oddity
- Guicciardini, introduction: https://www.cambridge.org/core/books/development-of-newtonian-calculus-in-britain-17001800/introduction/F3E628405210838896BCC1AB8623A2CE
- Moschovakis 1994: https://www.math.ucla.edu/~ynm/papers/frege.pdf
- Brandom, Extending the Project of Analysis (*Between Saying and Doing*, lecture 1): https://sites.pitt.edu/~rbrandom/Texts/Extending_the_Project_of_Analysis.pdf

## Placement proposal

Options, not decisions. No page by default.

**What the site already holds.** Person pages exist for Wittgenstein, Brandom, Sellars, Peirce, Ryle, Kuhn, Kitcher, Mach, Whitehead, Piaget, Fodor, Turing, Shannon, Maxwell, Gibbs, Heisenberg, Born, Leibniz and Newton. The Maxwell page already says some twenty equations were later condensed by Heaviside into four; the Heisenberg and Born pages already have Born recognising matrix algebra. The domain-specific-languages subject carries Iverson's lecture and mentions Feynman diagrams. There are subject pages for phase transitions (physics only), constructivism, developmental psychology and philosophy of science. Nothing on the site covers grokking, mechanistic interpretability, library learning, description length as a subject, iterated learning, insight research, operationalism, or the procedure-and-concept debate. No pages exist for Heaviside, Feynman, Iverson, Poincaré, Bridgman, Babbage, Schmidhuber, Kolmogorov, Solomonoff, Kirby or Sfard. One collision to watch: the site's Hofstadter is the historian Richard, not Douglas.

**Option A: a post first.** The idea is the author's own, and no source states it in his form. A post in the accessible register can carry it with the four historical cases and grokking as the illustration. The historical cases are now checked and quotable; grokking would rest on [U] until the papers are opened.

**Option B: neutral backing before anything coloured.** Three candidates, in order of how well the material is already checked:
1. Flow the checked history down into existing person pages: Maxwell (his own count of twenty, and what the twenty include), Leibniz (his sentence on signs, the Tschirnhaus exchange), Born and Heisenberg (the 1926 preference for wave mechanics), Kuhn (exemplars; the conceptual web; taxonomy), Kitcher (the derivation-pattern sentence), Whitehead (notation). Small additions, all [C].
2. A subject page on notation in science and mathematics, or an extension of the domain-specific-languages subject's section on the pattern beyond software, holding Leibniz, Heaviside, Whitehead, Cajori, Iverson and the Feynman diagrams, with the contested "century of decline" as its headline dispute.
3. A subject page on how procedures form in learning systems (working title only): grokking, abrupt transitions, library learning, the description-length account and its critics, with the insight and schema literature beside it. This is the one the idea leans on hardest and the one least checked; it should wait for the blocked papers.

**Option C: the resonance side.** The philosophical strand (use, inference, operation, exemplar, derivation pattern) is material for a piece in one of the affinity rings on language; every thinker in it except Bridgman and Gentzen already has a page.

**Person pages to discuss, not assumed.** Heaviside has the strongest case: a principal of one of the four cases, with quotable primary text, currently an external link on the Maxwell page. Feynman and Poincaré are important on their own account. Iverson is already carried by a subject. Bridgman would come with operationalism if that became a subject. The machine-learning authors are better kept external.

**Before any page states the following, the source must be opened:** anything about grokking beyond its definition; the DreamCoder mechanism; Kaiser on how the diagrams spread; Born's own account; Iverson's wording; all cognitive-science figures (59% and 23%, 15 and 3, 64 studies).

## Discard list

- The sleep-as-weight-decay analogy and the synaptic homeostasis hypothesis: no source found linking them to grokking.
- Efficient-communication studies of word systems (Kemp and Regier; Zaslavsky): selection among existing concepts, not formation; not researched.
- Procedural semantics in 1970s cognitive science (Woods, Johnson-Laird, Fodor's reply): the search returned nothing usable.
- The Aharonov–Bohm effect as a comeback of the potentials Heaviside set aside: true to the physics as remembered, but a detail that does not change the headline.
- Sparse-autoencoder method disputes beyond the one line above.
- Gell-Mann's "Stueckelberg diagrams" and other priority points about the diagrams: reception, not needed.
- The 2026 grokking preprints individually: unreviewed, and known here only by search summary.
