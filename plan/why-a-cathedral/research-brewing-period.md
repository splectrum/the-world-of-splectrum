# The brewing period: research note

Purpose: to check the capture's S5 ("The brewing period: a general pattern") and A5 ("Models find a solution algorithm") in `why-a-cathedral-1.md` at source, and to answer one question: is there evidence, beyond grokking, for a recurring pattern over training in which, after initial learning, a model goes through a period of internal restructuring with little change in the loss before it switches to a general solution? A working note, not a site page. Nothing here is a decision.

Marking: **[C]** = checked against a source actually opened, named by its key in the Sources list, with section and page where given. **[U]** = unverified (memory, a search summary, or a source not opened). **[S]** = my reading of the checked material, to discuss. Quotations are as printed.

Reused, not redone: `submissions/person-candidates-research.md` had checked the Power and Nanda abstracts, Varma and others, and the Saxe 2013/2018 abstracts. Those are re-opened here only where the full text was needed.

**Word test, for the whole note.** "Brewing period" and "sees the light" are Jules's words, not the field's. The field says *plateau*, *hidden progress*, *delayed generalization*, *abrupt learning*, *circuit formation*, *breakthrough*, *stagewise development*, and borrows *phase transition* / *phase change* from physics, loosely: Olsson and others call their transition "the phase change … perhaps analogous to e.g. ice melting" [C, P4 Argument 1]; Chen and others "use the term breakthroughs interchangeably with phase transitions, breaks, and emergence" [C, P5 §2.3]. Only the singular-learning-theory line (Hoogland) ties the word to a formal phase transition (in Bayesian free energy) [C, P8 §§4–5]. The site's own [Phase transitions](/positioning/subjects/p/phase-transitions/) page holds the physics sense. "Grokking" is the field's own term, Power and others' coinage from Heinlein's "grok" [C, Wikipedia "Grokking (machine learning)"; Power's paper does not mention Heinlein, C, P1]. "Concept" is not the field's word; "feature" and "circuit" are.

---

## 1. Findings per source

### A5's sources

- **Power and others 2022 (grokking).** Training accuracy "becomes close to perfect at < 10^3 optimization steps, but it takes close to 10^6 steps for validation accuracy to reach that level, and we see very little evidence of any generalization until 10^5 steps" (modular division) [C, P1 Fig. 1 caption]. "long after severely overfitting, validation accuracy sometimes suddenly begins to increase from chance level toward perfect generalization. We call this phenomenon 'grokking'" [C, P1 §1]. Typical "for dataset sizes that were close to the minimal dataset size for which the network generalized" [C, P1 §3.1]. Weight decay helps most [C, P1 §3.3]. The embeddings for modular addition show "circular topology" [C, P1 §3.4]. The authors think grokking "might be distinct from" double descent [C, P1 appendix, p. 9]. The capture's A5 summary holds.
- **Nanda and others 2023 (progress measures; ICLR 2023).** The algorithm "uses discrete Fourier transforms and trigonometric identities to convert addition to rotation about a circle" [C, P2 abstract]. The three phases, with what the loss does, §5.2, p. 9 [C, P2]:
  - Memorization (epochs 0–1.4k): train loss falls, test loss stays high.
  - Circuit formation (1.4k–9.4k): "test and train loss stay flat"; "the model's behavior on the train set transitions smoothly from the memorizing solution to the Fourier multiplication algorithm … Notably, the circuit is formed well before grokking occurs."
  - Cleanup (9.4k–14k): "test loss suddenly drops"; weight decay makes "the network … shed the memorized solution".
  - "the sudden transition to perfect test accuracy in grokking occurs during cleanup, after the generalizing mechanism is learned" [C, P2 §1].
  Conditions: "our networks do not grok on the modular arithmetic task without weight decay or some other form of regularization"; with enough data "there is no longer a gap between the train and test losses (instead, both decline sharply …)" [C, P2 §5.3]. **This is the single cleanest instance of the brewing period as the capture states it: restructuring under a flat loss, then the old structure cleared.**
- **DeMoss and others 2024.** "complexity rises during memorization, then falls as the network discovers a simpler underlying pattern that generalizes"; "unregularized networks remain trapped in a high-complexity memorization phase" [C, P11 abstract]. Quotation in A5 correct.
- **Zhang and others, version 2 (5 December 2026).** Grokking "is abstraction learning, the extraction of a rule shared across instances"; the rule component "generalizes long before the full model while an instance-specific residual memorizes"; "the local learning coefficient falls by orders of magnitude" [C, P12 abstract, v2]. Quotation in A5 correct; the link to Hoogland's measure (S5) holds.
- **The norm-driven account (Truong and others, arXiv 2603.13331).** "grokking is a norm-driven representational phase transition in regularised training dynamics"; the delay is predictable from weight decay and learning rate; "SGD fails entirely at the same hyperparameters where AdamW reliably groks" [C, P13 abstract]. Quotation in A5 correct. First author's name: the abstract page lists "Truong Xuan Khanh" [C, P13]; the capture gives no name.
- **Other accounts of grokking, not in the capture** (abstracts only): circuit efficiency, the generalising circuit "slower to learn but more efficient", with "ungrokking" as a regression [C, P14]; grokking as a "transition from lazy training dynamics to a rich, feature learning regime", without regularisation [C, P17]; "Omnigrok": grokking induced on images, language and molecules, and eliminated on algorithmic data, by controlling weight norm [C, P18].

### S5's sources

- **Barak and others 2022 (hidden progress, sparse parity).** Training curves show "long durations of seemingly no progress, followed by periods of rapid decrease in the validation error" [C, P3 §3.1]; SGD "gradually amplifies the sparse solution via a Fourier gap in the population gradient, making continual progress that is invisible to loss and error metrics" [C, P3 abstract]; "despite abrupt phase transitions in the loss and accuracy curves, SGD works by gradually amplifying the sparse features 'under the hood'" [C, P3 §6, p. 10]. Counter-case inside the paper: "for architectures (v) and (vi), this plateau is absent" [C, P3 §3.1]. Note: this plateau comes **before any learning**, not after a first fit; the paper also gets grokking in its finite-sample setting [C, P3 §5]. Capture claim holds, with that difference.
- **Olsson and others 2022 (induction heads).** In-context learning "develops abruptly in a narrow window early in training (roughly 2.5 to 5 billion tokens)"; induction heads form in the same window; the loss shows a "bump", defined as "a period of visibly steeper improvement than the parts of the curve before and after" — "the only place in training where the loss is not convex" [C, P4 Argument 1]. The capture's "short phase change, visible as a bump in the loss" holds. **But no flat period before it is reported**: this is evidence for an abrupt internal change in a real language model, not for a brewing period. Its causal evidence is for small attention-only models; for larger models "correlational evidence" [C, P4 abstract].
- **Chen, Shwartz-Ziv, Cho, Leavitt and Saphra 2023 (syntactic attention structure, BERT).** Models "abruptly acquire SAS, concurrent with a steep drop in loss. This breakthrough precipitates the subsequent acquisition of linguistic capabilities" [C, P5 abstract]. Two transitions in sequence: the "structure onset" (internal), then the "capabilities onset" (behaviour) [C, P5 §4.1, pp. 4–5]. Complexity: "a steep decrease in complexity … immediately precedes the structure onset" [C, P5 §4.1, p. 5]. **Correction to S5:** the loss drops *with* the structure, not "right after" it. The internal structure precedes the external capability, which is the nearer match to the capture's point.
- **Saxe, McClelland and Ganguli 2013; 2019.** Deep linear networks show "long plateaus followed by rapid transitions to lower error solutions" [C, P6 abstract]. In the 2019 paper (PNAS 116, 11537–11546 [C, Crossref]) the learned "modes" are those of the singular value decomposition of the input–output correlations; "modes with stronger explanatory power, as quantified by the singular value, are learned more quickly"; each follows a sigmoidal curve and "deep networks can exhibit stage-like transitions", where "shallow" ones do not [C, P7 main text and SI]. The paper ties this to children: "long periods of relative stasis can be followed by abrupt conceptual reorganization" [C, P7 introduction]. The capture's "plateau and drop, one pattern at a time, strongest first; the patterns are the singular vectors of the data" holds. "The linear-algebra counterpart of the nucleus" is the capture's [S]; its bridge is the *Notices* article's own wording, the nucleus "analogous to the left and right singular vectors of a matrix" (capture A3, [C] there). An analogy at both ends, not an identity.
- **Hoogland and others (singular learning theory; TMLR 2025).** Version 1 (2024): in-context learning "emerges in transformers in discrete developmental stages" [C, P8 v1 abstract]. Version 3 (2025) is more cautious: training "can be divided into distinct periods of change in loss landscape degeneracy", which "coincide with significant changes in the internal computational structure", "suggestive evidence"; stage boundaries are "approximate" [C, P8 v3 abstract, §1]. The language model passes through bigrams, then n-grams, then the induction circuit [C, P8 Fig. 1]. The measure "can reveal developments invisible in the loss", like Barak's and Nanda's progress measures [C, P8 §8, p. 10]. And: "We do not claim that the structural and behavioral developments we observed in each setting are universal phenomena" [C, P8 §8]. **Correction to S5:** "discrete stages" is the version 1 wording; cite the published version's.
- **Nakkiran and others 2019 (deep double descent).** Epoch-wise: "The test error of a large model first decreases …, then increases …, then decreases once more …—that is, training longer can correct overfitting" [C, P9 §2]; seen "in the presence of label noise", and "the test error peak is accentuated with label noise" [C, P9 §6]. "Worse before better" holds, but the paper names no internal restructuring, and the effect is strongest with noisy labels. Davies and others propose that grokking and double descent are "instances of the same learning dynamics within a framework of pattern learning speeds" [C, P15 abstract; a NeurIPS 2022 workshop paper]; Huang and others extend a memorisation-against-generalisation "circuits competition" view to grokking, double descent and emergent abilities [C, P16 abstract].
- **Schaeffer, Miranda and Koyejo 2023 (the mirage).** Apparent emergence with **model scale** comes from "the researcher's choice of metric": "nonlinear or discontinuous metrics produce apparent emergent abilities, whereas linear or continuous metrics produce smooth, continuous predictable changes" [C, P10 abstract]; but "nothing in this paper should be interpreted as claiming that large language models cannot display emergent abilities" [C, P10 §7, p. 9]. It is about scale, not training time (as the capture says). The site already cites it, beside Wei and others, on the emergence types page [Site].

### Wider evidence found in this round (abstracts only)

- **Gopalani and Hu 2025 (NeurIPS 2025).** "an extended performance plateau followed by a sudden, sharp improvement" in transformers on algorithmic tasks; during the plateau "the model often develops an interpretable partial solution"; "Hidden progress in attention configuration during the plateau precedes the eventual rapid convergence"; the plateau signs also appear "in the early pre-training stage of large language models like Pythia and OLMo" [C, P20 abstract]. The nearest match found to "after initial learning, restructuring under a flat loss" outside grokking.
- **Singh, Chan, Moskovitz, Grant, Saxe and Hill 2023.** In-context learning "first emerges, then disappears and gives way to" in-weights learning, "all while the training loss decreases" [C, P19 abstract]. A counter-case to the direction: the general strategy can come and then go.

### Human analogues (headline level)

- **Wallas 1926.** Four stages named from Helmholtz's account: "Preparation", "Incubation" (the stage "during which he was not consciously thinking about the problem"), "Illumination" (the "happy idea"), and a fourth, "Verification"; Poincaré's *Science and Method* is his second witness [C, H1 ch. IV "Stages of Control", pp. 79–81]. Incubation covers both abstaining from conscious work and "a series of unconscious and involuntary … mental events" [C, H1 p. 86]. "Illumination" is Wallas's word, so the capture's "sees the light" has a source for the human side.
- **Wagner and others 2004 (*Nature* 427, 352–355).** "Insight denotes a mental restructuring that leads to a sudden gain of explicit knowledge"; "more than twice as many subjects gained insight into the hidden rule after sleep as after wakefulness"; "Sleep did not enhance insight in the absence of initial training"; conclusion: sleep, "by restructuring new memory representations, facilitates extraction of explicit knowledge" [C, H2 abstract]. The capture's "hidden shortcut" is the paper's "hidden abstract rule". The requirement of initial training fits "after initial learning".
- **U-shaped learning of past tenses.** Rumelhart and McClelland's 1986 network overregularised ("break" / "broked") during learning, "corrected with more training"; "children are known to exhibit the same tendency"; Pinker and Prince (1988) attacked the model [C, H3]. The SEP notes the net "was first trained on a set containing a large number of irregular verbs, and later on a set … containing mostly regulars" [C, H3]: the network's U was partly built into the training schedule, which was one of the criticisms. The child sequence went → goed → went, and how common overregularisation really is (Marcus and others 1992), [U]. The site's Pinker page names his early work on regular and irregular verbs [Site].

---

## 2. What holds as a general pattern, and what is disputed

[S] **What holds.** Across several settings, independent groups report a long stretch in which the loss or error barely moves, while measures inside the network show steady progress, followed by a sharp drop: grokking (Power; Nanda's progress measures), sparse parity (Barak), deep linear networks (Saxe), transformers on algorithmic tasks (Gopalani and Hu), and training phases that cross-model measures pick up when the loss does not (Hoogland). Sharp internal transitions that line up with a turn in the loss also show up in real language models (Olsson, induction heads; Chen and others, syntax in BERT), though those papers report a sudden turn, not a flat period before it. As a **recurring, documented pattern** it is well supported; "hidden progress" is the field's own name for the flat stretch.

[S] **Two kinds of plateau.** The capture's "after initial learning" fits one kind best: a first solution is in place (memorised, lazy or partial), and the general one forms beside it, then replaces it (grokking; Kumar's lazy-to-rich; Gopalani and Hu's partial solution; Zhang's rule component beside a memorising residual). The other kind is a plateau before anything is learned (Barak, Saxe), where the hidden progress is the growth of the one solution there is. Both fit "is like"; only the first is restructuring in the strong sense.

[S] **"Seeing the light" is the clearing, not the finding.** In Nanda's case the general circuit is built during the flat stretch; the visible jump is the cleanup, when the memorised solution is dropped. Varma (efficiency), Davies (learning speeds) and Huang (circuit competition) all describe the same structure: two solutions competing, the slower, better one taking over. S5's own [S] sentence ("the brewing is gradual internal restructuring; the light is a threshold, the new structure taking over and the old being cleared") matches the checked sources.

**What is disputed or limited** [C, as cited above]:
- *Universality.* No source claims the pattern is universal; Hoogland disclaims it in so many words. Barak finds architectures with no plateau; with enough data grokking disappears (Nanda §5.3); Omnigrok can switch it on and off.
- *Conditions.* In modular arithmetic grokking depends on weight decay or other regularisation (Nanda; DeMoss); Kumar gets it without regularisation; the norm-driven account makes the delay a predictable result of the optimiser. These are rival explanations of the same effect, not yet settled.
- *Suddenness.* Partly in the measure: progress measures show gradual internal change under the abrupt curve (Nanda, Barak), and Schaeffer shows how a metric can manufacture abruptness (for scale). Against that, Chen and others find their transitions "even when using continuous metrics … in contrast to Schaeffer et al." [C, P5 §4.1]. So the jump is real in some cases and an artefact in others; the dispute is about which.
- *Direction.* The general solution does not always win or stay: "ungrokking" (Varma), and in-context learning giving way to memorised in-weights learning (Singh and others).
- *Double descent* is a cousin, not the same thing: Power thinks it distinct, Davies and Huang try to unify them, and Nakkiran's effect is driven by label noise.

---

## 3. Corrections and confirmations for the capture

- A5: all quotations confirmed [C]. Its last sentence ("The suddenness is partly in what is measured; the internal progress is gradual") holds, with Chen and others as the counter-evidence to name.
- S5, hidden progress (Barak; Nanda): confirmed. Add that Barak's plateau comes before any learning.
- S5, Olsson: confirmed as an abrupt phase change; not evidence for a flat period.
- S5, Chen and others: "the loss dropping right after" → the loss drops *with* the structure onset; capabilities follow.
- S5, Saxe: confirmed; give the 2019 PNAS reference. The nucleus link is an analogy on both sides.
- S5, Hoogland: replace "discrete stages" (version 1) with the published wording ("distinct periods", "approximate developmental stages", "suggestive evidence"); the link to Zhang's measure is confirmed.
- S5, Nakkiran: confirmed, with label noise as the condition.
- S5, people: Wallas and Wagner confirmed; "hidden shortcut" → "hidden abstract rule". U-shaped learning: the network side confirmed, the child sequence [U].
- S5, "Not universal": confirmed, and stronger than the capture says (the counter-cases in § 2).

---

## 4. Open checks

1. The child U-shape at source: Marcus and others 1992 (*Monographs of the Society for Research in Child Development*), and Pinker and Prince 1988 (*Cognition*). Not opened.
2. Incubation as a measured effect: a meta-analysis (Sio and Ormerod 2009, from memory) [U]. Wanted before any page says incubation is an established effect rather than Wallas's description.
3. Gopalani and Hu, Davies, Huang, Kumar, Singh, Varma, Liu (Omnigrok), Zhang v2: abstracts only. Gopalani and Hu's body wanted if the AI piece leans on the plateau with a partial solution.
4. Venues stated from memory: Barak (NeurIPS 2022), Schaeffer (NeurIPS 2023), Chen (ICLR 2024), Nakkiran (ICLR 2020), Olsson (Transformer Circuits Thread) [U]. Confirmed: Nanda ICLR 2023, Hoogland TMLR 2025 (PDF headers), Saxe PNAS 2019 (Crossref), Gopalani and Hu NeurIPS 2025 and Davies NeurIPS 2022 workshop (arXiv comments).
5. A review or survey that names the plateau-then-drop pattern as general across training: not found in a short search. Worth one more search before the AI piece claims a "pattern" in its own voice.

---

## 5. Placement options (to discuss; no page by default)

- **Option A: the "how neural networks learn" piece of the AI subject** (plan § 2.2). One section, in the field's terms: plateaus and hidden progress (Barak, Saxe, Gopalani and Hu); grokking and its phases (Power, Nanda), with the rival explanations listed without adjudication (efficiency/competition, lazy-to-rich, norm and weight decay, complexity); phase changes in language models (Olsson, Chen and others); developmental stages (Hoogland); double descent as a cousin (Nakkiran, Davies); the disputes (measurement: Schaeffer against Chen; not universal; reversals: Singh, Varma). Neutral register; "phase transition" glossed as the field's borrowing, linking to the physics subject. This is where the backing has to live before anything above it uses it (`process/backing-flows-down.md`).
- **Option B: the capture's A5/S5**, corrected as in § 3 when Jules next works on it, so the reality and close-affinity pieces draw on the checked version.
- **Option C: human analogues** stay out of the AI subject page unless a field source draws the comparison itself (Saxe 2019 does, for children; Wagner frames insight as restructuring). Their natural home is an insight section under cognition (the person-candidates note's item 8: Wallas, Poincaré, Köhler, Ohlsson), and the likeness itself belongs to the close-affinity or reality piece, in the is-like register.
- **Option D: the Phase transitions subject**: one line noting the looser machine-learning use, linking across to the AI piece once it exists. Low priority.
- **Persons:** nothing new proposed for pages. Saxe, Nanda, Olah and Power stay as the plan lists them, to decide with Jules. Barak, Saphra, Murfet and Hoogland are names on the AI piece, external links only, unless the discussion finds one of them carries more weight within SPLectrum.

## 6. Discard list

- The norm-separation delay law's formula and fit statistics; LLC estimation mechanics; Barak's complexity bounds. Detail with no bearing on the headline.
- Olsson as evidence for a *brewing* period (it is evidence for an abrupt internal change only).
- Nakkiran beyond one line.
- Dream-incubation anecdotes (Dement, Barrett) and Domhoff's critique, from the Wikipedia incubation article: anecdotal.
- Wikipedia's "U-shaped development" article: unsourced on past tenses, not usable.
- Hoogland's nod to Waddington and Thom: an aside.

---

## Sources

- **P1** Power, Burda, Edwards, Babuschkin, Misra, "Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets", arXiv 2201.02177, PDF.
- **P2** Nanda, Chan, Lieberum, Smith, Steinhardt, "Progress measures for grokking via mechanistic interpretability", arXiv 2301.05217v3, PDF (ICLR 2023).
- **P3** Barak, Edelman, Goel, Kakade, Malach, Zhang, "Hidden Progress in Deep Learning: SGD Learns Parities Near the Computational Limit", arXiv 2207.08799v3, PDF.
- **P4** Olsson and others, "In-context Learning and Induction Heads", arXiv 2209.11895, PDF.
- **P5** Chen, Shwartz-Ziv, Cho, Leavitt, Saphra, "Sudden Drops in the Loss: Syntax Acquisition, Phase Transitions, and Simplicity Bias in MLMs", arXiv 2309.07311v6, PDF.
- **P6** Saxe, McClelland, Ganguli, "Exact solutions to the nonlinear dynamics of learning in deep linear neural networks", arXiv 1312.6120, abstract.
- **P7** Saxe, McClelland, Ganguli, "A mathematical theory of semantic development in deep neural networks", arXiv 1810.10531, PDF; PNAS 116 (2019) 11537–11546 per Crossref.
- **P8** Hoogland, Wang, Farrugia-Roberts, Carroll, Wei, Murfet, arXiv 2402.02364: v1 abstract ("The Developmental Landscape of In-Context Learning"); v3 PDF ("Loss Landscape Degeneracy and Stagewise Development in Transformers", TMLR 07/2025).
- **P9** Nakkiran, Kaplun, Bansal, Yang, Barak, Sutskever, "Deep Double Descent", arXiv 1912.02292, PDF.
- **P10** Schaeffer, Miranda, Koyejo, "Are Emergent Abilities of Large Language Models a Mirage?", arXiv 2304.15004v2, PDF.
- **P11** DeMoss, Sapora, Foerster, Hawes, Posner, "The Complexity Dynamics of Grokking", arXiv 2412.09810, abstract.
- **P12** Zhang, Shen, Xiong, Dong, "Grokking as Relational Abstraction Learning in Modular Arithmetic Transformers", arXiv 2603.29262 v2, abstract.
- **P13** Truong and others, "The Norm-Separation Delay Law of Grokking", arXiv 2603.13331, abstract.
- **P14** Varma, Shah, Kenton, Kramár, Kumar, "Explaining grokking through circuit efficiency", arXiv 2309.02390, abstract.
- **P15** Davies, Langosco, Krueger, "Unifying Grokking and Double Descent", arXiv 2303.06173, abstract.
- **P16** Huang, Hu, Han, Liu, Sun, "Unified View of Grokking, Double Descent and Emergent Abilities", arXiv 2402.15175, abstract.
- **P17** Kumar, Bordelon, Gershman, Pehlevan, "Grokking as the Transition from Lazy to Rich Training Dynamics", arXiv 2310.06110, abstract.
- **P18** Liu, Michaud, Tegmark, "Omnigrok: Grokking Beyond Algorithmic Data", arXiv 2210.01117, abstract.
- **P19** Singh, Chan, Moskovitz, Grant, Saxe, Hill, "The Transient Nature of Emergent In-Context Learning in Transformers", arXiv 2311.08360, abstract.
- **P20** Gopalani, Hu, "What Happens During the Loss Plateau? Understanding Abrupt Learning in Transformers", arXiv 2506.13688, abstract.
- **H1** Graham Wallas, *The Art of Thought* (London: Jonathan Cape, 1926), archive.org scan "theartofthought", text file.
- **H2** Wagner, Gais, Haider, Verleger, Born, "Sleep inspires insight", *Nature* 427 (2004) 352–355, abstract via NCBI E-utilities (the PubMed page itself refused).
- **H3** Stanford Encyclopedia of Philosophy, "Connectionism", section on Rumelhart and McClelland's past-tense model.
- **Wikipedia** "Grokking (machine learning)" (the word's origin), "Graham Wallas", "Incubation (psychology)", "Insight", "U-shaped development", wikitext.
- **Site** grep of `docs/` (2026-12-18): no page names grokking, Saxe, Barak, Olsson, Saphra, Hoogland, Nakkiran, Wallas, singular learning theory or mechanistic interpretability. Schaeffer and others and Wei and others are cited on `/positioning/subjects/e/emergence/the-types/`. A Phase transitions subject exists (`/positioning/subjects/p/phase-transitions/`). The Pinker page names his work on regular and irregular verbs. "Nanda" on the site is Meera Nanda (India pages), not Neel Nanda.

---

## Cold check (2026-12-18)

A second researcher re-opened the sources. Quotations hold word for word; these corrections apply over the note:

- **Scope of "well supported".** It holds for plateau, hidden progress and drop in small models on algorithmic or synthetic tasks (modular arithmetic, sparse parity, deep linear networks, shallow transformers). In large language models the checked evidence is abrupt internal transitions (Olsson; Chen and others), with no flat period before them. Gopalani and Hu find "repetition bias and representation collapse" in early Pythia/OLMo pretraining, not a plateau-then-drop with hidden progress.
- **The strong form beyond grokking is thin.** A first solution followed by restructuring under a flat loss: nearly all instances are grokking (Nanda, Kumar, Zhang, Varma, DeMoss). Outside grokking: Chen and others §4.2, an earlier "alternative strategy onset" (about 6K steps) that "competes" with the syntactic attention structure [C] (missed by the note; whether the loss is flat in between is open); Saxe's later stages.
- **A better axis than before/after:** **replacement** (grokking; Chen's alternative strategy giving way; Singh's reversal the other way) against **growth or addition** (Barak, Saxe, Gopalani and Hu). Only replacement is restructuring in the strong sense. Gopalani and Hu belong with growth (the partial solution develops during an early plateau); Saxe's later plateaus come after earlier modes are learned, but the new modes add rather than replace.
- **Hoogland.** Its stage boundaries are plateaus in the LLC curve, not in the loss (§8); it supports "developments invisible in the loss", not "flat loss, then a drop". The LLC is "setting-agnostic", measured along one run, not "cross-model". In v3 "phase transition" appears only in cited titles; its own words are "singular learning process" and "posterior transitions" (§4). "Phase transition" is used loosely by others too (DeMoss, Truong, Barak §3.1 heading), so drop "only".
- **Nanda.** Weight decay "encourages the network to shed" the memorised solution (not "makes").
- **Nakkiran.** Epoch-wise double descent is shown "in the presence of label noise", which accentuates it; Nakkiran explains it by effective model complexity, not noise. Say "shown with label noise, which accentuates it".
- **Omnigrok.** "By controlling weight norm" is not in the abstract (it is "guided by" the LU mechanism): mark [U] or reword.
- **SEP past tense.** The SEP does not say the U was built into the training schedule or that this was a criticism; mark [S]/[U] until Pinker and Prince 1988 is opened.
- **Davies.** "Two solutions competing" is the note's gloss [S]; the abstract says "pattern learning speeds".
- **Site line.** There is no Meera Nanda on the site ("nanda" hits are Vivekananda and others); drop the collision remark.
- **Open checks added.** Pinker and Prince 1988; Gopalani and Hu's body (loss plateau or only the two phenomena; partial solution before or during); the loss between Chen's alternative-strategy onset and the structure onset.

- **Jules, 2026-12-18:** "a first solution replaced by a better one" overclaims; the pattern is from poor performance to a solution (memorisation is not a solution). Read the replacement/growth axis above with that in mind.
