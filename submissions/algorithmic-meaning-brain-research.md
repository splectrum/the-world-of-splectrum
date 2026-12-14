# Is meaning for the brain "algorithmic"? — research note

Research note, 2026-12-14. Question: does the evidence from brain research support the bet that meaning, for the brain, is a set of concepts and their relations run as a practice?

**Marks.**
- **[C, Sn …]** checked against a source that was opened in this round; Sn is its number in the list at the end, with the section or passage read. **[C, A:number abs]** means the arXiv abstract page only was opened (the authors' own title, date, abstract and comment field); the body was not read.
- **[C, as described in Sn]** the primary source was not opened; the statement is checked against a named secondary source that was opened, and is only as good as that source's description. **[C, cited in Sn]** means only the bibliographic entry was checked, not the content.
- **[U, search]** unverified: a web-search summary of a page that could not be opened. **[U, memory]** unverified: memory only. Nothing marked [U] should back a page before the source is opened.
- A sentence starting "Reading:" is this note's own inference, not a source's statement.

**Access in this round.** Reachable: arxiv.org (abstract pages, PDFs, title search), plato.stanford.edu, en.wikipedia.org (raw article text), anthropic.com, and a web-search tool that returns summaries only. Refused: every journal and preprint host tried other than arXiv, including Nature, Science, Cell, eLife, PNAS, bioRxiv and PubMed Central; openreview.net answered with a browser check. The result is uneven. The machine-learning papers and several theory papers from the neuroscience groups are on arXiv and were read. Almost every experimental brain paper (2007–2026) is in a journal and is known here only through an arXiv paper that describes it, the Stanford Encyclopedia, or a search summary. Section 10 lists what would need to be fetched.

**Methods in one paragraph.** *fMRI* reads blood oxygen: location to a few millimetres, timing blurred over seconds; it sees populations, never single cells. The *grid-like* fMRI signal is an indirect measure: activity in a region rises and falls with a six-fold rhythm as the direction of movement (through a room, or through a space of stimulus features) rotates, which is what a population of grid cells would produce. *MEG* reads the magnetic fields of neural currents: millisecond timing, so fast sequences of reactivated patterns ("replay") can be detected by training a classifier on each stimulus and then looking for those patterns during rest. *Single-neuron recording* in rodents, monkeys and epilepsy patients reads individual cells. *Representational geometry* asks how the activity patterns for different conditions are arranged relative to each other; a variable is coded in an *abstract* (or *disentangled*) format when a read-out trained on some conditions works on others it has not seen. *Lesion* and *patient* studies ask what is lost when a region is. On the machine side, an *attention head* is one of the units through which a language model moves information between positions in a text; *patching* means copying part of the model's internal state from one run into another to see what changes in the answer; *in-context learning* is learning from examples given in the prompt, with no change to the model's weights.

---

## Introduction

**The bet being tested.** Meaning for the brain is "algorithmic": a set of concepts and their relations, run as a practice. In the working view an algorithm, or practice, appears as a full unit: concepts plus relations. Concepts are participants (roles) within it. The concept set is the unit that stays roughly fixed. Training compiles an explained, step-by-step execution into an automatic algorithm. Meaning is relational: a profile of relations, not an inner content. If the bet holds, three things should be found. (1) *Reuse*: the same relational structure applied across different contents. (2) *Generation*: meaning yields inferences for cases never seen. (3) *Acquisition as units*: sudden switches when a structure is found.

**The word.** "Algorithmic" is the bet's word. The fields surveyed here say *cognitive map*, *schema*, *structure*, *task structure*, *state space*, *relational knowledge*; a smaller group says *mental program* or *procedure* (section 7). Where "algorithm" appears in neuroscience it usually names what a circuit computes, not what a meaning is [U, memory].

**Summary of findings.**
- That the brain holds relational structure separately from the things related, and reuses it across contents: the best-supported claim in this note, with a named research line built on it (section 1). It is established for a narrow family of structures (spaces, lattices, orders, sequences) and is known here mostly second-hand.
- That such structure produces correct answers for cases never experienced: reported repeatedly, in rodents, humans and models (sections 1, 2, 6).
- That concepts act as roles to which fillers are bound: an explicit hypothesis in the field, with one clear human finding and an author's caution that it is "an unproven idea" (sections 1, 3).
- That structure is acquired in sudden steps: behaviour and some neural recordings do switch abruptly, but the most relevant recent papers show abrupt switches coming out of gradual learning (section 4). This is where the bet is most under pressure.
- That meaning is relational and not inner content: the field's settled position is a hybrid. Sensory and motor systems carry part of conceptual knowledge; a hub that is not tied to any one sense, and language, carry another part (section 5).
- That language models show the same organisation: yes, increasingly, and by causal test (section 6). No study was found that compares these model mechanisms directly with brain recordings.

---

## 1. Cognitive maps of abstract relational structure

**The programme.**
- Tolman, "Cognitive maps in rats and men", *Psychological Review* 55, 189–208 (1948) [C, cited in S1 ref. 6; also S12 "Cognitive map"]. Cognitive maps "were originally proposed as internal neural representations affording flexible behaviour, such as planning routes or taking never-before-seen shortcuts" [C, S1 Introduction].
- Behrens and others, "What Is a Cognitive Map? Organizing Knowledge for Flexible Behavior", *Neuron* 100, 490–509 (2018) [C, cited in S1 ref. 9]. Authors Behrens, Muller, Whittington, Mark, Baram, Stachenfeld and Kurth-Nelson; the argument is that map-like codes seen in spatial tasks may be one case of a general mechanism for organising knowledge of all kinds, and the paper concedes that most neural evidence comes from spatial navigation [U, search].
- The same group's later statement: "the fundamental role of cognitive maps is to organise knowledge, facilitating generalisation of this knowledge to novel experiences"; psychologists "have thought similarly, both with schemas … and with 'learning to learn'"; and "most neural evidence for a cognitive map is grounded in studies of space" [C, S1 Introduction]. The aim is "learning so that you do not have to learn" [C, S1 "The cognitive mapping problem"].
- Bellmund, Gärdenfors, Moser and Doeller, "Navigating cognition: Spatial codes for human thinking", *Science* 362, eaat6766 (2018) [C, cited in S1 ref. 26]. It proposes that the spatial codes of the hippocampal formation map dimensions of experience in general, joining them to Gärdenfors's conceptual spaces [U, memory].

**The findings it rests on.**
- Constantinescu, O'Reilly and Behrens, "Organizing conceptual knowledge in humans with a gridlike code", *Science* 352, 1464–1468 (2016) [C, cited in S1 ref. 18]. In fMRI, human entorhinal and medial prefrontal cortex show a six-fold symmetric signal when stimuli vary along two abstract dimensions "such as neck and leg length of birds"; the same has been reported for odours, social hierarchies, and (in monkeys) reward probability and value [C, as described in S1 Introduction].
- Place cells also fire at one "place" along a sound-frequency axis when frequency matters to the task [C, as described in S1 Introduction].
- Garvert, Dolan and Behrens, "A map of abstract relational knowledge in the human hippocampal–entorhinal cortex", *eLife* 6 (2017) [C, cited in S1 ref. 50]. People shown objects in an order generated from a hidden graph came to represent the graph's distances in the entorhinal cortex without being aware of it [U, memory].
- Mark, Moran, Parr, Kennerley and Behrens, "Transferring structural knowledge across cognitive maps in humans and models", *Nature Communications* 11 (2020) [C, cited in S1 ref. 56]. People who had learned one graph learned a second with the same structure and new pictures faster [U, memory].
- Baram, Muller, Nili, Garvert and Behrens, *Neuron* 109 (2021): in fMRI, entorhinal patterns were preserved across reinforcement-learning problems only when the problems shared their structure, whatever the stimuli [U, search].
- Mark, Schwartenbeck, Hahamy, Samborska, Baram and Behrens, "Flexible neural representations of abstract structural knowledge in the human entorhinal cortex", *eLife* (version of record February 2026): entorhinal patterns generalise across non-spatial tasks that share a hexagonal lattice structure but differ in size and stimuli. For tasks with a clustered (community) structure there was "no clear evidence" of the same [U, search].
- Schuck, Cai, Wilson and Niv, "Human Orbitofrontal Cortex Represents a Cognitive Map of State Space", *Neuron* 91 (2016) [C, cited in S1 ref. 154]; content not opened [U].
- Samborska and others, *Nature Neuroscience* (2022): in mice, medial prefrontal neurons kept similar representations across problems with the same structure, while hippocampal ones followed the particulars of each problem [U, search].
- El-Gaby and others, "A cellular basis for mapping behavioural structure", *Nature* 636, 671–680 (2024): mice trained on many tasks with the same loop of goals in different places (the "ABCD" task) made correct inferences on the first trial of a new task; most medial frontal neurons tracked progress towards the next goal, and a subset fired at a fixed lag in the task from a given step, which the authors call task-structured memory buffers [U, search].

**The model: structure separated from content.**
- Whittington and others, "The Tolman-Eichenbaum Machine", *Cell* 183, 1249–1263 (2020) [C, cited in S1 ref. 27]. Medial entorhinal cells form a basis for structural knowledge; hippocampal cells bind that basis to sensory input; the model predicts that hippocampal remapping between environments is not random, and the authors report confirming this in recorded place and grid cells [U, search].
- The arXiv forerunner states the principle: to generalise, "the representations of the structure of the world, i.e. how entities in the world relate to each other, need to be separated from representations of the entities themselves" [C, A:1805.09042 abs].
- What generalises and what does not: "Hippocampal representations, however, do not generalise" (neighbouring place fields are not neighbours in another room: remapping); "Entorhinal representations, on the other hand, do generalise" [C, S1 "Generalisation"].
- The worked example is kinship: having learnt "Parent + Sibling + Niece = 0" in other families, one can predict a new family's relations from two facts; to say who the niece *is* requires binding the abstract position to this family's people, a binding that "one influential proposal" gives to the hippocampus [C, S1 "Generalisation"].
- Zero-shot test: accuracy "when taking links it has never taken before, but to a state it has visited before"; "only possible with learned and generalised spatial knowledge" [C, S2 Figure 4].
- Whittington, Warren and Behrens (ICLR 2022): a transformer given position codes that are computed step by step, in place of the usual fixed ones, reproduces place and grid cells, and is "closely related to current hippocampal models from neuroscience" [C, S2 abstract and page header]. Their extension to language is a conjecture: position codes "should reflect the abstract underlying properties of the task at hand. In language for example, this structure is grammar." They note that people with severe hippocampal damage still speak and understand, and suggest that models of this kind may therefore also describe language areas of the cortex [C, S2 Discussion].
- On language generally: "language, mathematics, and formal logic are sequence problems where generalisation is key … Each comprises of content (words/numbers) combined within different structures (grammatical rules/ mathematical operators)" [C, S1 "From sequences to other domains of cognition"]. On knowledge that is not a sequence (that a football and the Earth are both spheres): "it is not clear if organising principles similar to space play a role" [C, same section].

**Roles and fillers.**
- Kurth-Nelson, Behrens and others propose that replay "is able to implement a form of compositional computation where entities are assembled into relationally-bound structures to derive qualitatively new knowledge", building on findings "which indicate that the hippocampus flexibly binds objects to generalizable roles" [C, S3 abstract]. Their own caution: "Our perspective is that hippocampus has a general-purpose ability to bind entities to roles. This is an unproven idea" [C, S3 "Binding entities to generalizable roles in hippocampus"].
- The human finding: Liu, Dolan, Kurth-Nelson and Behrens, *Cell* 178 (2019). People learned a rule ordering objects, then met new objects in scrambled order. In MEG during rest, the new objects were replayed in the order the rule implied, not the order seen; each replayed object was preceded by a code for its position and its sequence, and decoders for position worked on objects left out of their training [C, as described in S3, passages on Liu et al. and Figure 4; journal details U, search]. The position codes also replayed before the objects had been met, which "supports the idea that role representations exist separately from role-fillers" [C, S3].
- The roles tested were only "which position" and "which sequence". The authors add that if roles included "operations such as if, then and else, then perhaps rudimentary program fragments could be executed in replay sequences" [C, S3].
- In rodents: cells that fire on a given lap of a four-lap task keep their lap when the maze's cues change (Sun, Yang, Martin and Tonegawa, *Nature Neuroscience* 2020) [C, as described in S3].
- "So far, experiments with nonspatial relations have mostly been limited to … Euclidean topologies such as 2D social relationships and 1D auditory pitch" [C, S3].

**Limits and critics.**
- Factorised codes are not the rule everywhere: grid cells "warp towards consistently rewarded locations"; the authors propose a trade-off, with reusable codes where tasks keep changing and "bespoke warped" ones where one task is repeated [C, S1 "When neural representations factorise"]. Reading: reuse is something a brain does when its tasks demand it, not a fixed property of how meaning is stored.
- A rival account derives the same hippocampal findings from sequence learning alone: "the mental representation of space is an emergent property of latent higher-order sequence learning" [C, A:2212.01508 abs]. S1 treats the two as compatible, with the hippocampus building a map where no cortical structure yet fits and acting as memory where one does [C, S1 Figure 7].
- Hippocampal damage does not clearly impair abstract reasoning: "Some lesion evidence suggests that hippocampal damage does not lead to impairments of abstract reasoning"; prefrontal damage does [C, S4 Box 3].
- What the grid-like fMRI signal measures is disputed: a 2023 modelling study in *eLife* argues it is better explained by head-direction tuning aligned to the grid than by grid cells' own arrangement [U, search]. No failed replication of the 2016 bird-space result was found [U, search].
- The older objection to the concept itself: Bennett argued that results taken as evidence of cognitive maps in animals can be explained by simpler means (the shortcut was not new; path integration; familiar landmarks seen from a new angle) [C, as described in S12 "Cognitive map", Criticism].

## 2. Schemas

- The term in psychology comes from Bartlett (*Remembering*, 1932), who took it from the neurologist Henry Head; Piaget's assimilation and accommodation are the developmental version [C, as described in S12 "Schema (psychology)"].
- Tse and others, "Schemas and memory consolidation", *Science* 316, 76–82 (2007) [C, cited in S3 ref. 145]. Rats learned six flavour–place pairs in a familiar arena over many sessions. After that, two new pairs were learned in one trial, and removing the hippocampus 48 hours later left them intact. The paper's claim is that consolidation "can occur extremely quickly" if a schema already exists [U, search; the lesion details rest on a commentary and a 2012 paper by the same group]. As later modellers put it: "Rats and mice tend to learn new environments faster if they can reuse past schemas (Tse et al., 2007; Zhou et al., 2021)" [C, S6 Introduction].
- Tse and others, *Science* (2011): learning new pairs against an established schema switched on activity-dependent genes in the rat's medial prefrontal cortex [U, search].
- van Kesteren, Ruiter, Fernández and Henson, "How schema and novelty augment memory formation", *Trends in Neurosciences* 35 (2012): information that fits a schema is taken up through the medial prefrontal cortex, information that does not through the medial temporal lobe; both can be remembered well, by different routes [U, search].
- Gilboa and Marlatte, "Neurobiology of Schemas and Schema-Mediated Memory", *Trends in Cognitive Sciences* 21, 618–631 (2017) [C, cited in S6]. Schemas as "superordinate knowledge structures" built from what many experiences have in common; the review asks for tighter definitions; the ventromedial prefrontal cortex is the centre of the schema side [U, search]. The four features usually attributed to their definition (associative network structure, basis in multiple episodes, lack of unit detail, adaptability) are from memory [U, memory].
- "Schema cells" in the macaque hippocampus (Baraduc, Duhamel and Wirth, *Science* 2019) [C, cited in S6; content U].
- A machine model that takes the word literally: a learned graph of hidden states is "a flexible template -- a schema -- … with slots that bind groups of latent nodes to the specific observations", and new environments are learned as "compositions of schemas and their newly learned bindings" [C, S6 abstract].

Reading: the schema literature gives prediction 1 its oldest behavioural support and gives prediction 3 a specific shape. What is fast is fitting new content into a structure that already exists. The structure itself was built slowly.

## 3. Semantic memory as a relational network; relational reasoning

**Networks.**
- Tulving's 1972 definition of semantic memory, as Wikipedia quotes it: a system of memory for "words and verbal symbols, their meanings and referents, the relations between them, and the rules, formulas, or algorithms for influencing them" [C, as quoted in S12 "Semantic memory"; the 1972 chapter was not opened].
- Collins and Quillian (1969): concepts as nodes, with properties stored at the highest level they apply to, linked to super- and subclasses. The version with weighted links, which lets the model account for typicality and for priming, is cited to Collins and Loftus, "A spreading-activation theory of semantic processing", *Psychological Review* 82, 407–428 (1975) [C, as described in S12 "Semantic memory", Network models; citation also in S12 "Spreading activation"]. In such a network "the links come in many different types, each one standing for a particular relationship" [C, S12 "Semantic memory", Semantic networks].
- Hub-and-spoke: Patterson, Nestor and Rogers, "Where do you know what you know?", *Nature Reviews Neuroscience* 8, 976–987 (2007) [U, search]; Lambon Ralph, Jefferies, Patterson and Rogers, "The neural and computational bases of semantic cognition", *Nature Reviews Neuroscience* 18, 42–55 (2017) [U, search]. The model "holds that concptual processing involves the dynamic interaction of modality-specific regions and an amodal hub located within the anterior temporal lobes"; its main evidence is the semantic variant of primary progressive aphasia, where the anterior temporal lobes waste and conceptual knowledge is lost "in a modality-insensitive fashion" [C, S11 §3.4, spelling as found].
- A "dual hub" variant puts taxonomic relations (apple, pear, fruit) in the anterior temporal lobes and thematic relations (apple, worm) in the left temporoparietal cortex [C, S11 §3.4]. Reading: this is the nearest the semantic-memory literature comes to saying that kinds of relation have their own places.
- Binder, Desai, Graves and Conant, "Where Is the Semantic System?", *Cerebral Cortex* 19, 2767–2796 (2009): a meta-analysis of 120 imaging studies [U, search]; cited in the Stanford Encyclopedia among meta-analyses finding more activity in core language areas for abstract than for concrete concepts [C, S11 §3.3].
- How such knowledge is learned, in a model: Saxe, McClelland and Ganguli derive from the gradual learning dynamics of deep linear networks "the hierarchical differentiation of concepts through rapid developmental transitions" [C, A:1810.10531 abs]. It bears on section 4.

**Relations as things represented.**
- Chiang, Peng, Lu, Holyoak and Monti, "Distributed Code for Semantic Relations Predicts Neural Similarity during Analogical Reasoning", *Journal of Cognitive Neuroscience* 33, 377–389 (2021): each word pair is given a vector of how strongly it instantiates each of 79 abstract relations; similarity between these vectors predicted similarity of fMRI patterns in left superior parietal cortex, better than a model with relations as separate links [U, search].
- The model behind it: semantic relation networks built from word embeddings and learned relation representations account for human analogical mapping; "human-like analogical mapping can emerge from comparison mechanisms applied to rich semantic representations of individual concepts and relations" [C, A:2103.16704 abs].
- Rostrolateral prefrontal cortex and relational integration (Christoff 2001; Bunge 2005): the region is more active when several relations must be held together, as in analogy; one later study found it sensitive to relational load without being specific to integration [U, search].
- Frankland and Greene, *PNAS* 112 (2015): in left mid-superior temporal cortex, neighbouring patches carry who did it (agent) and to whom it was done (patient) for a sentence, whatever the words; the authors liken them to registers holding the current values of variables [U, search].
- "A large body of findings from cognitive neuroscience suggests the presence of distinct neocortical systems for representing abstract structure (e.g., of space or events) vs. concrete entities (e.g., people or places), located in the parietal and temporal cortices respectively" [C, S4 Box 3]. How the two are bound is open: the hippocampus, the cerebellum and prefrontal attention or gating are all candidates, and it "is also possible that variable-binding is supported by a collection of distinct mechanisms" [C, S4 Box 3].

## 4. Sudden acquisition of structure

**Reports of sudden change.**
- Durstewitz, Vittoz, Floresco and Seamans, *Neuron* 66 (2010): as rats worked out a new rule, the joint activity of medial prefrontal neurons "often exhibited abrupt transitions", tightly timed to the change in behaviour [U, search].
- Rosenberg, Zhang, Perona and Meister, *eLife* (2021): mice in a maze of binary choices learned the way to water after about ten rewards, and "one can identify unique moments of 'insight' when the animal's behavior changes discontinuously". The published reviews call the analysis separating sudden from gradual learning flawed [U, search].
- Verbal insight problems: more right-hemisphere activity, in particular the right anterior superior temporal gyrus [C, as described in S12 "Eureka effect"]; a burst of gamma-band activity there about 0.3 seconds before an insight solution (Jung-Beeman and others 2004) [U, search]. Right hippocampal activity when the answer to an unsolved riddle is revealed (Luo and Niki 2003) [C, as described in S12 "Eureka effect"].
- Becker, Sommer and Cabeza, *Nature Communications* (2025): 31 people identified hard-to-recognise two-tone images in the scanner. Stronger insight went with a larger change in visual-cortex patterns, more activity in the anterior hippocampus and amygdala, and better memory five days later. The authors flag that these are object-recognition problems [U, search].
- Children's counting: small sets are mastered one size at a time; then, around five, "an inductive transition occurs, in which children rapidly learn to count sets of increasing size", proposed to be the acquisition of the cardinality principle, "though the exact nature and scope of this inductive transition has been the subject of debate" [C, S4 "Modeling the development of counting"]. Of three network types tested, only the one that separates roles from fillers showed the same transition, having "learned a procedure" that did not depend on the particular number [C, same].
- Courellis and others, "Abstract representations emerge in human hippocampal neurons during inference", *Nature* 632 (2024) [C, cited in S7 ref. list; page numbers differ between S7 and the search result]. In single-neuron recordings from epilepsy patients, a disentangled code for the hidden context of a task appeared in the hippocampus in sessions where the patient made inferences, and learning by trial and error or "through verbal instructions" gave codes of similar geometry [U, search].
- Nelli, Braun, Dumbalska, Saxe and Summerfield, *Neuron* (2023): people who had learned two separate orderings saw a little information linking them; fMRI patterns in frontoparietal cortex were "rapidly and dramatically rearranged", and an ordinary network trained by gradient descent could not do the same without an added certainty parameter [U, search].

**Sudden switches from gradual learning.**
- Löwe, Touzo, Muhle-Karbe, Saxe, Summerfield and Schuck: in a task with a hidden shortcut, 49 of 99 people switched strategy abruptly ("in some participants behaviour changed so suddenly as to suggest insights") [C, S8 Results]. Simple networks trained by gradual gradient descent with a constant learning rate did the same: 46 of 99, "closely matching the value we observed in the human sample" [C, S8 Results]. The cause was noise plus a gate that let the network "accumulate 'silent knowledge' that is initially suppressed"; "insight-like behaviour can arise naturally from gradual learning" [C, S8 abstract].
- Kumar, Bordelon, Pehlevan, Murthy and Gershman, "Do Mice Grok?": re-analysing recordings from mouse olfactory cortex, they find that representations go on separating long after behaviour has stopped improving, "so that examples that were incorrectly classified at the beginning of overtraining can abruptly be correctly classified later on, despite no changes in behavior during that time" [C, A:2411.03541 abs].
- Sun and others, *Nature* 640 (2025): as mice learned two similar tracks, hippocampal activity that started out alike became "progressively" decorrelated over days until it formed distinct states for each stage of the task; a sequence-learning model with hidden states reproduced both the end point and the path there [U, search].
- In Saxe, McClelland and Ganguli's model the "rapid developmental transitions" fall out of the mathematics of learning in a simple network (section 3) [C, A:1810.10531 abs]. Reading: no step-like mechanism is put in.
- In machine learning the same pattern has a name: "grokking", where generalisation arrives "well past the point of overfitting" [C, A:2201.02177 abs]; and the mechanism for learning from context appears in training at "a sudden sharp increase" [C, A:2209.11895 abs], which a later analysis traces to "the sequential learning of three nested logits" [C, A:2312.03002 abs].
- The insight literature has its own version of the dispute: whether insight is a separate process or ordinary problem solving with a stronger feeling attached [U, search].

Reading: an abrupt change in behaviour, or in a neural read-out, does not show that a structure was acquired in one piece. The better-supported picture is slow accumulation that is hidden from behaviour, followed by a sudden take-over.

## 5. Grounded cognition

- Barsalou, "Perceptual symbol systems" (1999): concepts are "perceptual symbols". Thinking of a lake re-activates the sensory areas active in past encounters with lakes [C, as described in S11 §3.2]. The view is set against one where concepts are handled by an amodal system "functionally distinct from action and perception systems", which faces the symbol grounding problem: how such symbols "come to be about specific objects, properties, or events" (Harnad 1990) [C, S11 §3.2].
- Barsalou, "Grounded cognition", *Annual Review of Psychology* 59, 617–645 (2008): modal simulation, bodily states and situated action underlie cognition [U, search].
- Critics: the sensory and motor activity may be "epiphenomenal to the actual conceptual processing" (Mahon and Caramazza 2008; Machery 2016); the encyclopedia answers that stimulation and single-cell studies "threaten the claim that sensorimotor activity is always epiphenomenal" [C, S11 §3.2].
- A flagship behavioural result has not held: "evidence has emerged that the ACE is not reproducible (Morey et al., 2022; Teskey et al., 2025)", the ACE being the finding that reading about a movement speeds a response in the same direction [C, S11 §3.2].
- Abstract concepts are the hard case (democracy, prime number, electron). Two answers: ground them in emotion and social experience, or let them "rely heavilty on language" [C, S11 §3.3, spelling as found].
- **The reconciliation.** "It is now common to distinguish strong and weak forms of embodiment." Strong: all concepts are re-activations within the senses (Barsalou 1999; Prinz 2002). Weak: convergence zones or hubs integrate across senses "in a way that enables some degree of abstraction"; the hub-and-spoke model is "an influential exemplar" [C, S11 §3.4]. "Within cognitive neuroscience, though, much of the current research focuses on the previously underappreciated middle ground" [C, S11 §3.4].
- Dual coding: concepts "are encoded by both sensory-derived and language-derived representations (Bi 2021)" [C, S11 §3.3]. The evidence behind it: in people blind from birth, a left anterior temporal region carries knowledge of object colour as it does in the sighted, while other colour regions respond only in the sighted (Wang, Men, Gao, Caramazza and Bi, *Neuron* 2020) [U, search]. Against over-reading: blind and sighted adults agreed well about animals' shape and texture and least about their colour (Kim, Elli and Bedny, *PNAS* 2019) [U, search].
- The same split shows in language models. Across 4,442 word concepts, GPT-3.5 and GPT-4 "strongly align with human representations in non-sensorimotor domains but lag in sensory and motor areas" [C, A:2305.19103 abs]; published as Xu and others, *Nature Human Behaviour* 9, 1871–1886 (2025), under the title "Large language models without grounding recover non-sensorimotor but not sensorimotor features of human concepts" [U, search].
- The philosophical counterpart on the model side: Piantadosi and Hill argue that language models approximate "a compelling account of human cognition in which meaning arises from conceptual role", conceptual role being "defined by the relationships between internal representational states" [C, S9 abstract]. Mollo and Millière argue that models can also be grounded in the referential sense, through causal-informational relations to the world and a history of selection, "even without multimodality or embodiment" [C, A:2304.01481 abs].

Reading: no one in this literature now defends pure relation or pure sensory content. The live question is the division of labour. A relational profile recovers much of meaning, and least of what the senses and the body supply.

## 6. Language models

**Reusable relational structure inside models.**
- For some relations (capital of, synonym of) the step from subject to answer "is well-approximated by a single linear transformation on the subject representation"; for many others the model answers correctly but "this knowledge is not linearly encoded" [C, A:2308.09124 abs].
- A task shown by examples in the prompt is carried as one vector: "a small number attention heads transport a compact representation of the demonstrated task, which we call a function vector"; inserted into unrelated text it makes the model perform the task, and such vectors "to some extent" add up to new tasks [C, A:2310.15213 abs]. Independently: in-context learning compresses the examples "into a single task vector" [C, A:2310.15916 abs].
- Some relational tasks are solved by "a simple additive update", as in Poland:Warsaw::China:Beijing, but only for facts recalled from training, not for what is in the prompt [C, A:2305.16130 abs].
- Three-stage mechanism for abstract rules: "symbol abstraction heads convert input tokens to abstract variables based on the relations between those tokens", "symbolic induction heads perform sequence induction over these abstract variables", and retrieval heads fetch the value bound to the predicted variable [C, A:2502.20332 abs].
- Alongside heads that copy tokens there are "concept-level induction heads, which copy entire lexical units" and carry "language-independent word representations" [C, A:2504.03022 abs]. Anthropic reports the same for one of its models: for "the opposite of small" asked in several languages, "the same core features for the concepts of smallness and oppositeness activate"; a two-step question is answered by "combining independent facts"; a rhyme is planned before the line is written [C, S10].
- Meaning re-assigned by use: when familiar words are made the nodes of an arbitrary graph and the prompt walks that graph, "there is a sudden re-organization from pretrained semantic representations to in-context representations aligned with the graph structure"; where the words already have strong structure of their own (days of the week) the new structure "is unable to dominate" [C, A:2501.00070 abs]. The authors frame the test with conceptual role semantics.

**The direct test of the cognitive-map idea in models.**
- Qin, Cohen and Reddy (October 2026, revised December 2026) tested 11 open models on 14 relational tasks (family trees, orderings, signed interactions, equivalences). Larger models "inferred unstated relationships and generalized to synthetic entity names" [C, S5 abstract and Results A].
- By recombining internal states from different prompts, they find "an abstract representation of relational structure separable from the representation of entity identity", the two "additively" combined; names are bound to abstract symbols by "a sparse, distributed set of key–value pairs", and altering those "implanted 'false memories'" with predictable effects [C, S5 abstract and Introduction].
- The inference is described as a three-step "procedure": fetch the symbol bound to the queried name, traverse the graph, fetch the name bound to the answer symbol. "Because corresponding inferences about different sets of entities depend on the same intermediate computation, this procedure naturally generalizes to novel sets of entities" [C, S5 Discussion].
- A difference from the brain models: "Relationships were primarily stored as pairwise links and composed retrospectively, rather than prospectively encoded in a global coordinate system" [C, S5 abstract]. The grid-cell account in section 1 is of the second kind.
- Their conclusion: the computation "admit[s] an approximate, high-level description in terms of the symbol-processing machine", and "this description should be understood as approximate" [C, S5 Discussion]. They propose three ingredients that "may be sufficient": data in which regularities hold across changes of entity, a mechanism for flexible binding, and learning driven by prediction error; and they suggest "similar ingredients may be at work" in the hippocampus [C, S5 Discussion].

**Brain comparisons.**
- Zeng and Wang (June 2026) gave language models a text version of the task used in the human hippocampal recordings. Models inferred less often than people; when they did, "their internal states exhibit abstract geometric structures that resemble those reported in the hippocampus", concentrated in higher layers [C, S7 abstract]. The comparison is with published descriptions of the hippocampal geometry, not with the recordings.
- The model units that copy from context are "behaviorally, functionally, and mechanistically similar" to a standard psychological model of human episodic recall (contextual maintenance and retrieval) [C, A:2405.14992 abs]; and the key–value form of memory in transformers has been proposed as a description of memory in the brain [C, A:2501.02950 abs].
- Concept representations that models derive in context "converge toward a shared, context-independent structure" that captures human behavioural judgements and aligns with activity patterns in the human brain [C, A:2501.12547 abs].
- No study was found that compares function vectors, symbol-abstraction heads or name-to-symbol binding with brain recordings (search of arXiv and the web, December 2026). The model–brain link for relational structure is so far one of analogy between two sets of findings.

**Cautions.**
- Robustness: on analogy problems altered to be unlike anything in training, people stayed accurate and GPT models' performance "declines sharply" (Lewis and Mitchell) [C, A:2402.08955 abs]; the original authors reply that models do generalise to such variants [C, A:2404.13070 abs]. The original claim was "an emergent ability to find zero-shot solutions to a broad range of analogy problems" (Webb, Holyoak and Lu) [C, A:2212.09196 abs].
- Structured representation does not by itself give generalisation: models with compositional representations are limited to a restricted family of functions and fail in specific ways that depend on the training data [C, A:2405.16391 abs]; models fine-tuned on an ordering generalise transitively but trade this against memorising exceptions [C, A:2605.22972 abs].
- The step-by-step account a model gives is not the procedure it runs. For 36+59 the model uses "multiple computational paths that work in parallel", one approximate and one for the last digit; asked how it did it, "it describes the standard algorithm involving carrying the 1" [C, S10].

## 7. Other strands found

**Who says "program" or "procedure".**
- A long tradition holds that abstraction "depends on processes akin to symbolic programs", and program induction formalises learning "as a search for the program that maximizes the likelihood of observed data" [C, S4 introduction].
- Dehaene, Al Roumi, Lakretz, Planton and Sablé-Meyer, "Symbols and mental programs: a hypothesis about human singularity", *Trends in Cognitive Sciences* 26, 751–766 (2022) [C, cited in S3 ref. 25]. Humans have several internal "languages of thought" that compress sequences and shapes into nested programs; the length of the shortest program, not the length of the sequence, predicts human memory and brain activity, and does not predict monkeys' [U, search].
- Tulving's definition of semantic memory already contained "rules, formulas, or algorithms" (section 3).
- In philosophy of language, procedural semantics (Woods, Johnson-Laird) and Moschovakis's reading of Frege's sense as an algorithm are the nearest named positions [U, memory]. Not researched in this round.

**From instruction to automatic performance.**
- Rapid instructed task learning: people perform a new task correctly at the first attempt from instructions alone; the review by Cole, Laurent and Stocco (2013) ties this to compositional rule representations in lateral prefrontal cortex, and a 2010 study by Cole and colleagues is titled "Prefrontal dynamics underlying rapid instructed task learning reverse with practice" [U, search].
- With practice, activity falls in lateral prefrontal cortex and the associative striatum and rises in the sensorimotor striatum; but a search summary of the reviews notes the pattern is task-dependent and that rodent work suggests competition between the two striatal systems, not a simple hand-over [U, search].
- Anderson's "knowledge compilation" (declarative instructions turned into procedures by practice) is the classic psychological statement [U, memory]. Against a single route: Cohen and Squire, "Preserved learning and retention of pattern-analyzing skill in amnesia: Dissociation of knowing how and knowing that", *Science* 210 (1980) [C, cited in S1 ref. 2]; amnesic patients acquire skills without being able to state what they learned [U, memory].
- Courellis and others (section 4) is the one finding here where instruction and experience were compared in the brain, and they gave similar codes [U, search].

## 8. Where it meets the bet

**Prediction 1, reuse: supported, and sharpened.**
- Supported by the entorhinal findings (codes preserved across environments and across tasks sharing a structure; Baram 2021, Mark 2026), by prefrontal neurons that keep their code across problems (Samborska, El-Gaby), by position codes that transfer to new objects (Liu 2019), by schema effects on learning speed (Tse), and by causal tests in language models (S5; function vectors). Sections 1, 2, 6.
- Sharpened in four ways. (a) Reuse sits in particular systems (entorhinal, prefrontal, parietal); the hippocampus, which binds structure to content, does not reuse. The field's picture is structure *and* content, bound, not structure alone. (b) The structures shown to be reused are spaces, lattices, orders and sequences; for clustered structure the 2026 human study found no clear evidence, and the authors of S1 say it is unclear whether the principles reach non-sequential knowledge. (c) Reuse is conditional: codes become task-specific when one task is repeated. (d) In language models, relations are held as pairwise links and composed when asked, not laid out in a shared coordinate system.
- Most of the brain evidence for this prediction is [U] or second-hand in this note.

**Prediction 2, generation: supported.**
- Shortcuts and novel routes (Tolman); the model's zero-shot test; kinship inference from two facts; first-trial inference in mice (El-Gaby); hippocampal abstraction appearing with inference in patients (Courellis); rapid assembly of two orderings into one (Nelli); models inferring unstated relations among invented names (S5). Sections 1, 4, 6.
- Sharpened: inference goes with a particular format of representation (abstract, disentangled) that is not always formed. People and models who learn the same task without it do not infer (Courellis as described; S7). Reading: on this evidence it is not the relations as such that generate, but relations held separately from their fillers.
- Cautions from the model side: disputed robustness on unfamiliar variants, and theory showing that structured representation is not sufficient.

**Prediction 3, acquisition as units: sharpened; the strongest challenge.**
- For: abrupt transitions in prefrontal ensembles at the moment a rule is found; abrupt strategy switches in about half of human participants; the counting transition; one-trial learning into an existing schema; sudden reorganisation of a language model's representations in context. Sections 2, 4, 6.
- Against the inference from sudden switch to unit acquisition: gradual learners produce the same switches (Löwe; Saxe); representations go on changing while behaviour is flat (Kumar); the hippocampal state code forms progressively over days (Sun); and the abrupt appearance of a mechanism in training has been traced to several pieces learned in sequence (Reddy).
- What survives: two distinct things the prediction ran together. *Building* a structure is slow and largely hidden. *Using* one, once built, is fast: new content is fitted in one trial, and a prompt or an instruction can switch a whole set of relations at once. If "acquisition as a unit" means the second, the evidence is good. If it means the first, the evidence points the other way.

**Concepts as participants (roles): supported as a live hypothesis.**
- The field states it in nearly these words (S3: entities "bound to a representation of its role in the compound"), has one clean human result (Liu 2019), a sentence-level counterpart (Frankland and Greene), and a matching mechanism in models (S4, S5, the symbol-abstraction heads). Its own authors call the general claim unproven, and the roles tested so far are positions in a sequence.

**Meaning as relational, not inner content: contradicted in its strong form.**
- The field's position is a hybrid (section 5). Relational and linguistic structure carries much, and can stand in for missing senses to a degree; sensory and motor content is the part a text-only system recovers worst. In every role-and-filler account above, the filler has content of its own, supplied by a separate system.

**Training compiles explained steps into an automatic algorithm: untouched, with one warning.**
- The phenomenon is studied under other names (instructed task learning, automaticity, proceduralisation) and none of the papers was opened. The warning is the language-model finding that the automatic procedure and the explained one can be different procedures, and the amnesia dissociation says the same of people.

**Concept sets as the quasi-static unit: untouched.**
- "Schema" is the nearest term. No study found treats a set of concepts with its relations as the unit that is stored, as distinct from the relations or the concepts.

## 9. Open questions

1. Does any study show reuse of a relational structure that is not spatial, ordinal or sequential (for instance a set of social or causal roles) at the level of neurons or fMRI patterns?
2. What exactly did Liu and others 2019 find about the timing and transfer of the position code, and has it been replicated or extended to roles other than position?
3. In Courellis and others 2024, how quickly did the abstract code appear after instruction: within a session, within trials? This is the closest available test of a structure arriving as a unit.
4. Is there an experiment that separates "structure built" from "structure taken into use" in the same subjects, by recording during the flat stretch before a switch?
5. What does the 2025–26 work on grid-like fMRI signals leave standing of the 2016 conceptual-space result?
6. Has anyone compared the model mechanisms of section 6 with brain data directly? None found.
7. What do the automaticity and instructed-learning literatures say, at source, about whether the practised procedure is the instructed one made fast or a different one?
8. Do Gilboa and Marlatte's schema features include anything like fixed roles with variable fillers?
9. Tulving's 1972 wording ("rules, formulas, or algorithms"): is it as quoted, and did he develop it?

## 10. Blocked sources (for Jules to fetch)

Hosts refused in this round: www.nature.com, www.science.org, www.cell.com, www.sciencedirect.com, www.pnas.org, elifesciences.org, www.biorxiv.org, pmc.ncbi.nlm.nih.gov, www.ncbi.nlm.nih.gov, pubmed.ncbi.nlm.nih.gov, europepmc.org, direct.mit.edu, link.springer.com, academic.oup.com, onlinelibrary.wiley.com, www.annualreviews.org, journals.plos.org, www.jneurosci.org, www.frontiersin.org, osf.io, doi.org, api.crossref.org, api.openalex.org, api.semanticscholar.org, www.semanticscholar.org, core.ac.uk, www.researchgate.net, hal.science, zenodo.org, philpapers.org, royalsocietypublishing.org, papers.nips.cc, proceedings.mlr.press, aclanthology.org, transformer-circuits.pub, ora.ox.ac.uk, discovery.ucl.ac.uk, api.openreview.net. openreview.net returned a browser check. University and lab sites named below were not tried unless listed here.

Addresses are as returned by web search unless marked "(built from DOI)" or "(from memory)".

Would change a headline in this note:
- Behrens and others 2018: https://www.biorxiv.org/content/10.1101/365593.full.pdf
- Whittington and others 2020 (Tolman-Eichenbaum Machine): https://pmc.ncbi.nlm.nih.gov/articles/PMC7707106
- Constantinescu, O'Reilly and Behrens 2016: https://www.science.org/doi/10.1126/science.aaf0941 (built from DOI)
- Liu, Dolan, Kurth-Nelson and Behrens 2019: https://pmc.ncbi.nlm.nih.gov/articles/PMC6657653
- Mark and others 2026: https://elifesciences.org/articles/101134
- Baram and others 2021: https://pmc.ncbi.nlm.nih.gov/articles/PMC7889496
- El-Gaby and others 2024: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11655361/
- Courellis and others 2024: https://pmc.ncbi.nlm.nih.gov/articles/PMC11338822 ; preprint https://www.biorxiv.org/content/10.1101/2023.11.10.566490.full.pdf
- Tse and others 2007: https://pubmed.ncbi.nlm.nih.gov/17412951/
- Durstewitz and others 2010: https://doi.org/10.1016/j.neuron.2010.03.029 (built from DOI)
- Sun and others 2025: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11964937/
- Rosenberg and others 2021, with its reviews: https://elifesciences.org/articles/66175 and https://elifesciences.org/articles/66175/peer-reviews
- Nelli and others 2023: https://discovery.ucl.ac.uk/10166617/1/1-s2.0-S0896627323001186-main.pdf
- Lambon Ralph and others 2017: https://eprints.whiterose.ac.uk/113151/
- Wang, Men, Gao, Caramazza and Bi 2020: https://pubmed.ncbi.nlm.nih.gov/32386524
- The grid-signal modelling study (eLife 2023): https://elifesciences.org/articles/85742.pdf

Would firm up what is marked [U] or "as described in":
- Garvert, Dolan and Behrens 2017: https://elifesciences.org/articles/17086 (built from DOI)
- Mark and others 2020: https://doi.org/10.1038/s41467-020-18254-6 (built from DOI)
- Bellmund and others 2018: https://doi.org/10.1126/science.aat6766 (built from DOI)
- Samborska and others 2022: https://pmc.ncbi.nlm.nih.gov/articles/PMC9534768
- Gilboa and Marlatte 2017: https://people.sissa.it/~ale/EvolNeurComp/2022/assessment/C_GilboaMarlatte-2017-NeurobiologyofSchemasandSchema-MediatedMemory.pdf
- van Kesteren and others 2012: https://www.mrc-cbu.cam.ac.uk/personal/rik.henson/personal/VanKesterenEtAl_12_TINS_schema_novelty_memory.pdf
- Tse and others 2011: https://www.research.ed.ac.uk/en/publications/schema-dependent-gene-activation-and-memory-encoding-in-neocortex/
- Collins and Loftus 1975: https://doi.org/10.1037/0033-295X.82.6.407 (DOI as given in Wikipedia)
- Binder and others 2009: https://scholarcommons.sc.edu/psyc_facpub/25/
- Chiang and others 2021: https://reasoninglab.psych.ucla.edu/wp-content/uploads/sites/273/2021/04/005.Chiang_etal.JOCN_.pdf ; preprint https://www.biorxiv.org/content/10.1101/596726v2.full.pdf
- Frankland and Greene 2015: https://pmc.ncbi.nlm.nih.gov/articles/PMC4577152
- Becker, Sommer and Cabeza 2025: https://pmc.ncbi.nlm.nih.gov/articles/PMC12064812
- Jung-Beeman and others 2004: https://pmc.ncbi.nlm.nih.gov/articles/PMC387268
- Barsalou 2008: https://pubmed.ncbi.nlm.nih.gov/17705682/ ; Barsalou 2016: https://pmc.ncbi.nlm.nih.gov/articles/PMC4974262
- Kim, Elli and Bedny 2019: https://www.pubmed.gov/31113884/
- Xu and others 2025: https://ira.lib.polyu.edu.hk/bitstream/10397/113415/1/s41562-025-02203-8.pdf
- Dehaene and others 2022: https://www.unicog.org/publications/Dehaene%20TICS%202022%20final%20proofs
- Cole, Laurent and Stocco 2013: https://link.springer.com/content/pdf/10.3758/s13415-012-0125-7.pdf
- Lake and Baroni 2023 (not used above; see discard list): https://pmc.ncbi.nlm.nih.gov/articles/PMC10620072
- Anthropic's two technical papers behind S10: https://transformer-circuits.pub/2025/attribution-graphs/biology.html (from memory)
- Tulving 1972, "Episodic and semantic memory", in *Organization of Memory* (Academic Press), pp. 382–403; Tolman 1948; Barsalou 1999; Patterson, Nestor and Rogers 2007; Kounios and Beeman 2014; Christoff and others 2001; Bunge and others 2005 (no addresses checked).

## 11. Placement proposal (options, not decisions)

What the site holds now. Person pages for Bartlett (remembering as reconstruction, with the schema as an active organisation of past experience), Tulving (episodic and semantic memory), Piaget, Fodor, Friston, and Melanie Mitchell, who is the co-author of the analogy critique in section 6. Person pages on the philosophical side of meaning-as-role: Sellars, Brandom, Harman, Wittgenstein, Quine. The behaviourism subject names Tolman's cognitive maps in two sentences. The nativism subject names Barsalou and Lakoff in passing. The cognition subject has a neuroscience branch whose one developed page is on process models of the brain. Nothing on hippocampal cognitive maps, grid or place cells, schemas after Bartlett and Piaget, hub-and-spoke, grounded cognition as a subject, analogy, or interpretability findings in language models. No pages for Tolman, O'Keefe, Eichenbaum, Behrens, Barsalou, Holyoak, Lambon Ralph, McClelland or Dehaene. Same-surname collisions to watch: "Anderson" on the site is the physicist Philip Anderson, not John R. Anderson of knowledge compilation; "Cohen" is Hermann Cohen, not Jonathan D. Cohen or Neal Cohen; "Clark" is James Clark, not Andy Clark.

- **Option A: no page; keep as working material.** The bet is the project's own. The note's use is in how the working view is worded: the sharpenings in section 8. This is the default.
- **Option B: a page or section under the cognition subject's neuroscience branch on cognitive maps**, in the field's voice: Tolman, O'Keefe and Nadel, grid cells, the extension beyond space (Behrens; Bellmund and Doeller), the structure-and-content model, and the critics (Bennett; the sequence-learning account; the dispute over the fMRI signal). The territory is established, has named camps, and is absent. It needs the primaries in section 10 opened first; almost all of it is [U] here.
- **Option C: a subject entry on schemas**, from Bartlett and Piaget through Tse and Morris to the prefrontal accounts. This would carry the afterlife that the Bartlett person page should not, and it gives the oldest neutral statement of structure reused across contents. Smaller than B and less dependent on fast-moving work.
- **Option D: a subject entry on grounded cognition and the grounding debate** (Barsalou; Harnad's problem; Mahon and Caramazza; the weak-embodiment settlement; dual coding). The Stanford Encyclopedia entry, revised November 2026 and opened here, is a checked backbone. It would sit as contrast territory beside the existing enactivism and ecological psychology subjects.
- **Option E: person pages.** A collaborative call; no page by default. If B is built, Tolman is its originator and is already named on the site, and Howard Eichenbaum is the principal of the relational-memory side; Behrens is the principal of the current line, mid-career, with standing so far carried by papers. If D is built, Barsalou is its principal. Holyoak only if analogy becomes territory.
- **Option F: in SPLectrum's own voice only**, if the working view is written up: reuse is of structure *bound to* content, not structure in place of content; what is sudden is taking a structure into use, not building it; the automatic procedure need not be the explained one.
- **Not yet:** any statement, as fact, that the brain acquires structures in sudden steps; that language models and brains share a relational code; or that grid-like fMRI signals show concepts are mapped like places.

## 12. Discard list

- Normative theories of why grid cells are hexagonal, and the dispute over whether trained networks produce them. Detail; it does not touch the headline.
- The successor-representation account of the hippocampus and its rivalry with the structure-and-content model. A dispute inside section 1's line that changes nothing here.
- "Brain score" comparisons of language models with fMRI, and the 2026 single-author preprint arguing none of them survives controls. A different question from relational structure.
- The claim that representations in different models are converging on one ("Platonic representation"). Not about brains, and not about relations.
- Lake and Baroni's meta-learning result on systematic generalisation. A model result with human behaviour only; no brain data.
- Hemispheric and resting-state findings on insight. Method and location, not the question of whether structure arrives as a unit.
- Clinical detail on semantic dementia beyond its role as evidence for the hub.
- Hippocampus-inspired memory modules for language-model products. Engineering by analogy.
- The position paper proposing an evolved instruction-following bias. Four pages of conjecture.

---

## Sources opened

arXiv items at https://arxiv.org/abs/NUMBER (abstract page) and https://arxiv.org/pdf/NUMBER (text extracted from the PDF).

- **S1.** Whittington, McCaffary, Bakermans and Behrens, "How to build a cognitive map: insights from models of the hippocampal formation", arXiv 2202.01682v1, 3 February 2022. Read: abstract; Introduction; "The cognitive mapping problem"; "Generalisation"; Figure 7 caption; "When neural representations factorise"; "Interacting levels of abstraction"; "From sequences to other domains of cognition"; reference list.
- **S2.** Whittington, Warren and Behrens, "Relating transformers to models and neural representations of the hippocampal formation", arXiv 2112.04035v2, 15 March 2022; page header "Published as a conference paper at ICLR 2022". Read: abstract; introduction; Figure 1, 2 and 4 captions; Discussion.
- **S3.** Kurth-Nelson, Behrens, Wayne, Miller, Luettgau, Dolan, Liu and Schwartenbeck, "Replay and compositional computation", arXiv 2209.07453v2, 20 December 2022. Read: abstract; "A new conjecture"; "Binding entities to generalizable roles in hippocampus"; "Replay as compositional computation"; passages on Liu et al. and Figures 1, 2 and 4; "Experimental predictions"; reference list.
- **S4.** Webb, Frankland, Altabaa, Segert, Krishnamurthy, Campbell, Russin, Giallanza, Dulberg, O'Reilly, Lafferty and Cohen, "The Relational Bottleneck as an Inductive Bias for Efficient Abstraction", arXiv 2309.06629v5, 1 May 2024. Read: abstract; highlights; introduction; "Modeling the development of counting"; Box 3.
- **S5.** Qin, Cohen and Reddy, "Cognitive Maps in Large Language Models", arXiv 2610.25596v3, 6 December 2026. Read: abstract; Introduction; Results A and B; Discussion; reference list.
- **S6.** Guntupalli, Raju, Kushagra, Wendelken, Sawyer, Deshpande, Zhou, Lázaro-Gredilla and George, "Graph schemas as abstractions for transfer learning, inference, and planning", arXiv 2302.07350v2, 13 December 2023. Read: abstract; Introduction; opening of the Discussion; reference list.
- **S7.** Zeng and Wang, "Abstract representational geometry supports inference in large language models", arXiv 2606.23345, 22 June 2026. Read: abstract; introduction; behavioural results; reference list.
- **S8.** Löwe, Touzo, Muhle-Karbe, Saxe, Summerfield and Schuck, "Abrupt and spontaneous strategy switches emerge in simple regularised neural networks", arXiv 2302.11351v4, 1 March 2024. Read: abstract; introduction; Results passages on the human and network samples.
- **S9.** Piantadosi and Hill, "Meaning without reference in large language models", arXiv 2208.02957v2, 12 August 2022. Read: abstract; "Conceptual role theory"; "Conceptual role in LLMs".
- **S10.** Anthropic, "Tracing the thoughts of a large language model", 27 March 2025, https://www.anthropic.com/research/tracing-thoughts-language-model. Read: whole post. A company's summary of its own two technical papers, which were not reachable.
- **S11.** Shapiro, Spaulding and Dove, "Embodied Cognition", *Stanford Encyclopedia of Philosophy*, first published 25 June 2021, substantive revision 21 November 2026, https://plato.stanford.edu/entries/embodied-cognition/. Read: §3.2, §3.3, §3.4.
- **S12.** Wikipedia, article text as served on 14 December 2026: "Semantic memory", "Spreading activation", "Schema (psychology)", "Eureka effect", "Cognitive map". Secondary; used for dates, attributions and one quotation marked as such.

**arXiv abstract pages only** (cited above as A:number): 1805.09042 Whittington and others, "Generalisation of structural knowledge in the hippocampal-entorhinal system"; 2212.01508 Raju and others, "Space is a latent sequence"; 1810.10531 Saxe, McClelland and Ganguli; 2103.16704 Lu, Ichien and Holyoak; 2411.03541 Kumar and others, "Do Mice Grok?"; 2201.02177 Power and others, "Grokking"; 2209.11895 Olsson and others, "In-context Learning and Induction Heads"; 2312.03002 Reddy; 2305.19103 Xu and others; 2304.01481 Mollo and Millière, "The Vector Grounding Problem"; 2308.09124 Hernandez and others, "Linearity of Relation Decoding"; 2310.15213 Todd and others, "Function Vectors"; 2310.15916 Hendel, Geva and Globerson; 2305.16130 Merullo, Eickhoff and Pavlick; 2502.20332 Yang and others, "Emergent Symbolic Mechanisms"; 2504.03022 Feucht and others, "The Dual-Route Model of Induction"; 2501.00070 Park and others, "In-Context Learning of Representations"; 2405.14992 Ji-An and others; 2501.02950 Gershman, Fiete and Irie, "Key-value memory in the brain"; 2501.12547 Xu, Zhang and others; 2402.08955 Lewis and Mitchell; 2404.13070 Webb, Holyoak and Lu (reply); 2212.09196 Webb, Holyoak and Lu; 2405.16391 Lippl and Stachenfeld; 2605.22972 Cheng and Lippl.
