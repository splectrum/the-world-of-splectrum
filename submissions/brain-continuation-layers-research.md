# Does the brain stack continuation on continuation? — research note

Research note, 2026-12-14. Question: is there evidence that the brain uses layers of language-model-like structures: continuation over base data (predicting the next word or sound), followed by continuation over those continuations (prediction over larger units: phrases, sentences, events, meanings)?

**Marks.**
- **[C, Sn]** checked against a source that was opened in this round; Sn is its number in the list at the end, with the section or passage. "abs" means the arXiv abstract page only (title, authors, dates, abstract); the body was not read.
- **[C, as described in Sn]** the primary source was not opened; the statement is checked against a named secondary source that was opened, and is only as good as that source's description.
- **[U]** unverified: memory, or a web-search summary of a page that could not be opened. Nothing marked [U] should back a page before the source is opened.
- **Corrected:** a claim as it came in was changed because a source said something else.
- A sentence starting "Reading:" is this note's own inference, not a source's statement.

**Access in this round.** Reachable: arxiv.org (abstract pages, PDFs, title and author search), en.wikipedia.org (rate-limited after five articles), and a web-search tool that returns summaries only. Refused: every journal and preprint host tried other than arXiv, including Nature, PNAS, Cell, eLife, bioRxiv, PubMed Central and the MIT Press journals (full list in section 12). The consequence is uneven: the critiques and the 2024–26 work are mostly on arXiv and were read; most of the founding papers (2008–2022) are in journals and are known here only through later arXiv papers that describe them, or through search summaries. Section 12 lists what Jules would need to fetch.

**Methods in one paragraph.** *EEG* reads voltage at the scalp: timing to the millisecond, location poor. *MEG* reads the magnetic fields of the same currents: same timing, better location. *ECoG* reads electrodes laid on the brain's surface in epilepsy patients awaiting surgery: millisecond timing and precise location, but few people and patchy coverage. *fMRI* reads blood oxygen: location to a few millimetres, but each sample blurs one to two seconds or more, so about eight spoken words fall into one sample. An *encoding model* is a linear regression from a language model's internal activations to the brain signal; its *brain score* is the correlation between predicted and measured signal on held-out data. *Surprisal* is the negative logarithm of a word's probability given what came before. *Cloze probability* is the share of people who supply a given word when asked to complete a sentence.

---

## Introduction

**The working view being tested.** A language model gives a probability for each continuation of a text; on this view the meaning of a text is the weighted profile of its continuations. Concepts are participants in a practice, and a concept set is a unit formed by use. The hypothesis: once units form at one level (chunks, events, concept sets), the next level continues over those units and not over raw tokens, giving a layered hierarchy of continuation. The baseline it departs from is the Bradley–Terilla framework, a "thin" one-level category of texts (at most one probability-weighted arrow from a text to each of its extensions), which has no such second level.

**Summary of findings.**
- That the brain is sensitive to how predictable the next word is: solid, and old (sections 1–3). That it *forecasts* the next word before hearing it: reported in 2022, and since 2024 seriously contested (section 8).
- That the cortex is layered by timescale (words, sentences, paragraphs, events, each held in different regions for different lengths of time): the best-established result in this note, though mostly known here second-hand (section 5).
- That each of those layers *predicts forward over its own units*: one direct test exists (Caucheteux, Gramfort and King), it found what the hypothesis expects, and a 2024–25 study with faster recordings did not reproduce it (sections 4 and 8).
- The two ideas the hypothesis joins (units form; prediction runs) are joined in one established theory, event segmentation theory, which says units are cut where prediction fails (section 5). That is a theory of how units form, not of continuation over them.
- "Predictive coding" in the classic sense is a different thing from layered continuation: it predicts downward (what the level below is doing now), not forward (what unit comes next). Later extensions by Rao's group do have higher levels stepping through their own slower sequence while lower levels play out; these are models, not findings (section 6).
- The strongest caution is not about hierarchy but about prediction: several 2024–26 papers argue that language models fit brain data because both build rich representations of meaning, and that the fit says little about whether the brain predicts (section 8).

---

## 1. Word-level prediction: the N400 and surprisal

- The N400, a negative swing in the EEG peaking about 400 ms after a word, "was first discovered by Marta Kutas and Steven A. Hillyard in 1980". They used sentences with anomalous endings ("I take coffee with cream and dog"), expecting a different, already known response to surprise, and found a large negativity instead [C, as described in S20 "N400 (neuroscience)", History].
- **Corrected:** the finding is not "a response to unexpected words" in general. In the same paper a word that was expected in meaning but unexpected in form (printed in capitals) did *not* give the negativity; "the N400 is related to semantic processing, and is not just a response to unexpected words" [C, as described in S20, same section].
- N400 size falls as cloze probability rises (smaller at 90% than at 70% than at 30%) [C, as described in S20 "Prediction in language comprehension", N400].
- An unpredicted word that is related in meaning to the predicted one gives a smaller N400 than an unrelated one [C, as described in S20, same section]. Reading: this is the closest thing in the classic literature to "the expectation is a profile, not a single guess".
- Surprisal theory (Hale 2001; Levy 2008) says the time needed to take in a word depends on its surprisal; it is supported by many reading-time studies [C, S12 §1].
- Smith and Levy (2013): their contribution is the *shape* of the relation. They are cited, with others, for the finding that reading time is linear in surprisal, that is, logarithmic in probability [C, as described in S12 §1]. The exact title and journal (*Cognition* 128) are from memory [U].
- The shape is disputed: later studies have found it sublinear, linear and superlinear; a 2023 study of eleven languages finds it linear [C, S12 abstract and §1].
- Better language models are not better models of readers: across GPT-Neo and OPT variants, lower perplexity goes with a *worse* fit to human reading times, and the larger models' "propensity ... to 'memorize' sequences" makes their surprisal "diverge from humanlike expectations" [C, S16 arXiv 2212.12131 abs].

## 2. Goldstein et al. 2022: prediction before the word

- Citation: Goldstein, Zada, Buchnik and others, "Shared computational principles for language processing in humans and deep language models", *Nature Neuroscience* 25(3), 369–380 (2022); nine patients, ECoG, a 30-minute podcast [U, search summary; the paper was not opened].
- The claims, as the same group restates them a year later: language models embody "(1) embedding-based contextual representation of words; (2) next-word prediction; and (3) error correction-based learning", and each has a neural counterpart: contextual embeddings predict neural responses; "spontaneous pre-word-onset next-word predictions were found in the human brain"; and there is "an increase in post-word-onset neural activity for unpredictable words" [C, as described in S3 §1].
- A later critical paper puts the headline as: "they found that the brain represents the upcoming word up to two seconds before the word onset" [C, as described in S2 Introduction]. The figure is that paper's wording; the original's own number was not checked.
- The claim as it came in (pre-onset prediction, post-onset surprise, alignment with contextual embeddings) matches these descriptions. What has changed is its standing: see section 8.

## 3. Schrimpf et al. 2021: does next-word prediction explain the fit?

- Citation: Schrimpf, Blank, Tuckute, Kauf, Hosseini, Kanwisher, Tenenbaum and Fedorenko, "The neural architecture of language: Integrative modeling converges on predictive processing", *PNAS* 118(45), 2021 [U, search summary].
- The paper compared 43 language models against brain recordings and reading times; transformer models did better than recurrent or word-embedding models; and models with random, untrained weights did "surprisingly similarly" to trained ones, "suggesting that network architecture contributes as much or more than experience dependent learning" [C, as described in S10, the passage on layer and model comparisons].
- The core claim: a model's brain fit goes with its accuracy at next-word prediction, and not with its accuracy on other language tasks; the best models reach "nearly 100%" of the explainable variance [U, search summary]. **Corrected:** the claim is a correlation across models between prediction skill and brain fit. It is not a finding that the brain predicts.
- Three later results cut into it.
  - A re-analysis of the same three datasets: with the train/test split used originally, "a trivial feature that encodes temporal autocorrelation not only outperforms LLMs but also accounts for the majority of neural variance that LLMs explain"; the untrained models' scores are explained by "sentence length and sentence position" [C, S7 abs].
  - From Schrimpf's own group in 2025, over 34 training checkpoints and 8 model sizes: "the correlation between next-word prediction, behavioral alignment and brain alignment fades once models surpass human language proficiency", and brain alignment tracks knowledge of linguistic rules more than world knowledge and reasoning [C, S16 arXiv 2503.01830 abs].
  - A 2026 three-language study: static word embeddings did about as well as contextual ones, and neither surprisal nor a compression measure reproduced the layer-by-layer profile of brain scores, "arguing against prediction and information compression as primary explanations" [C, S16 arXiv 2605.21049 abs].

## 4. Caucheteux, Gramfort and King: the one direct test of layered forecasting

This is the study closest to the hypothesis. The published version is "Evidence of a predictive coding hierarchy in the human brain listening to speech", *Nature Human Behaviour* 7(3), 430–441, 2023 [C for the reference, S2 reference list]. It was not opened. Everything below is from the preprint of November 2021, titled "Long-range and hierarchical language predictions in brains and algorithms" [C, S1].

- **Data.** fMRI of 304 people each listening to about 70 minutes of short stories (the public "Narratives" dataset), one sample every 1.5 seconds [C, S1 abstract, Methods B].
- **Method.** Take GPT-2's activations for the word being heard (layer 8 of 12). Add a "forecast window": the model's representations of seven words lying up to *d* words ahead in the story. Ask whether the brain signal is predicted better with the window than without. The gain is the "forecast score" [C, S1 Results, Fig. 1, Methods A]. Note what this measures: whether the present brain signal carries information about words that have not yet been spoken, beyond what GPT-2's present state carries. The window is built from the *true* future words; using words GPT-2 generated gave "lower but similar results" [C, S1 Results].
- **Long range.** The forecast score is highest at a distance of eight words, and adding the window improves brain scores by 23% (± 9% across people) [C, S1 Results].
- **Distance varies by region.** "the prefontal areas forecast, on average, further off in the future than temporal areas". The example given is a difference of 0.9 ± 0.2 words between the inferior frontal gyrus and the anterior superior temporal sulcus [C, S1 Results; the preprint's text writes "inferior temporal gyrus (IFG)", an apparent slip for "frontal"]. Reading: the hierarchy is statistically firm across 304 people and small in size: under one word.
- **Depth varies by region.** Which GPT-2 layer gives the best forecast differs: "associative cortices are best modeled with deeper forecasts (k* > 6) than low-level language areas (e.g. k* < 6 in Heschel's gyri/sulci, anterior STS)"; the difference, "while small on average, is highly significant across subjects" (angular gyrus against Heschl's gyrus: 2.5 ± 0.3 layers) [C, S1 Results].
- **What is forecast.** Splitting the representations into a syntactic and a semantic part: "semantic forecasts are long-range and involve a distributed network peaking in the frontal and parietal lobes", while "syntactic forecasts ... are relatively short-range and localized in the superior temporal and left frontal areas" (peaks at eight and five words) [C, S1 Results, Fig. 4].
- **The authors' summary.** "a hierarchy of predictions in the brain in which the superior temporal cortex forecast short-term, shallow and syntactic representations whereas the infero-frontal and parietal areas forecast long-term, abstract and semantic representations" [C, S1 Results]. **Corrected:** the low end is "shallow and syntactic", not "lexical".
- **The authors' interpretation**, which is the hypothesis in their own words: "while future observations rapidly become indeterminate in their original format, their latent and abstract representations may remain predictable over long time periods"; word sequences, "but arguably not their meaning", quickly become unpredictable; hence a call "for training algorithms to predict a hierarchical representation of future inputs" [C, S1 Discussion].
- Whether the published paper adds an experiment in which GPT-2 is retrained to forecast further ahead, and whether its numbers match the preprint's, is from memory only [U].
- **Standing.** A 2024–25 study applied the same analysis to MEG and ECoG and found no gain from future words at all (section 8).

## 5. Timescales and events: the Hasson line

**Temporal receptive windows.** A region's temporal receptive window is the length of preceding context it needs in order to respond reliably.

- Hasson, Yang, Vallines, Heeger and Rubin (2008), "A hierarchy of temporal receptive windows in human cortex", *Journal of Neuroscience* 28(10), 2539–2550 [C for the reference, S3 reference list]. Described by the same lab as showing "an accumulation of information over increasing time scales, moving up the hierarchy from auditory to syntactic and semantic areas" [C, as described in S3 §1].
- Lerner, Honey, Silbert and Hasson (2011): people in an fMRI scanner heard a story intact and with its words, its sentences or its paragraphs shuffled; regions were sorted by the smallest unit whose order they needed. The result is described as having "revealed the hierarchy of language areas"; a 2021 re-analysis of 305 people, using a language model in place of shuffled recordings, "recovers the hierarchy" and adds word- and sentence-level sensitivity in the precuneus and prefrontal regions [C, as described in S13 abstract, Introduction, Results].
- Hasson, Chen and Honey (2015), "Hierarchical process memory: memory as an integral component of information processing", *Trends in Cognitive Sciences* 19(6) [C for the reference, S11 reference list]. Summarised by Rao's group: memory is "distributed across a hierarchy of cortical timescales, with different areas integrating information over progressively longer windows" [C, as described in S11, the passage on episodic memory].
- General statement of the field: "These studies widely support the hypothesis that there is a hierarchy of temporal receptive windows in the cortex ... with sensory areas processing the immediate context preceding the input, while higher-order areas collect and assimilate context from longer timescales like sentences and paragraphs" [C, S18 Fig. 1 caption]. Rao's group cites "A hierarchy of intrinsic timescales across primate cortex" (Murray and others 2014) among the evidence that "cortical representations exhibit a hierarchy of timescales from lower-order to higher-order areas" [C, as described in S11].
- It keeps turning up with new models: with ECoG and GPT-2 XL, the sequence in which the model's 48 layers best match the brain unfolds over time within an area, and "over longer timescales as we proceed up the processing hierarchy" [C, S3 §6; correlation of layer with time of best fit 0.85 in the inferior frontal gyrus, 0.92 and 0.93 in two temporal areas, none in the area nearest auditory cortex, S3 results]. With video-and-audio models in 2026, preferred context grows from about 6 seconds in posterior temporal cortex to 18–24 seconds in angular gyrus, posterior cingulate and dorsomedial prefrontal cortex [C, S19 results].
- **A dissent on location.** Blank and Fedorenko (2020), "No evidence for differences among language regions in their temporal receptive windows": inside the language network proper, regions did not differ; the network acts "as a single stage of information integration within a broader cortical hierarchy" [U, search summary]. A 2024 paper from the same lab is remembered as finding neural populations with windows of about one, four and six words, intermixed and not laid out by region [U, memory]. If right, the hierarchy runs between the language network and the regions around it, not between stages of language.

**Events.**

- Baldassano, Chen, Zadbood, Pillow, Hasson and Norman, "Discovering event structure in continuous narrative perception and memory", *Neuron* 95(3), 2017 [C for the reference, S11 and S9 reference lists]. Findings: a method that finds, without labels, the moments where a region's activity pattern jumps from one stable state to another; "a nested hierarchy" from short events in sensory regions to long events in high-order regions (angular gyrus, posterior medial cortex); boundaries in the high-order regions coincide with a rise in hippocampal activity that predicts how well the event is later recalled; and, on hearing a familiar story, high-order regions shift into the coming event ahead of time [U, search summary of the abstract]. Jules's description of this paper matches the summary; the paper itself was not opened.
- Event segmentation theory (Zacks and others, 2007): "the segmentation of ongoing experience into discrete events is driven by prediction error ... When these predictions begin to fail, it is inferred that the current event has ended and that a new event has begun" [C, S9 Background]; also: "the perception of event boundaries is a side effect of prediction during ongoing perception" [C, S20 "Psychology of film", Segmentation].
- People agree substantially on where event boundaries fall in a story [C, S9 Background, citing Chen and others 2017]. GPT-3, asked to segment stories, places boundaries that correlate with human ones and sit closer to the human consensus than individual humans do [C, S9 abs]. Prediction-error measures from large models correlate with human boundary judgements [C, as described in S9 Background, citing Kumar and others 2022].
- Hippocampus: single neurons in rodents that fire for a given lap of a maze whatever the lap's duration, called "event cells" (Sun and others 2020) [C, as described in S9 Background]. During rest and sleep the hippocampus replays sequences of place-cell firing "at a much faster time scale", sometimes in reverse, and sometimes plays a sequence *before* the run it corresponds to ("preplay") [C, S20 "Hippocampal replay"].

Reading: this section gives the hypothesis its two halves separately. Units at several scales exist in the cortex and are held for unit-sized lengths of time; and a standard theory says units are cut where prediction breaks down. Neither is yet "continuation over the units".

## 6. Predictive coding: prediction downward is not continuation forward

- Rao and Ballard (1999), in Rao's own later words: "a hierarchical predictive coding model of the cortex, with feedback connections between cortical areas conveying predictions of expected neural activity from higher to lower levels and feedforward connections conveying the prediction errors" [C, as described in S11, by the first author]. And from a general account: each level "attempts to predict the responses at the next lower level via feedback connections" [C, as described in S20 "Predictive coding"]. It was a model of vision. Friston's free energy principle generalises it; the outline (predictions descend, errors ascend) is the same [C, S20 "Predictive coding"; S11].
- **The distinction.** In this scheme a higher level predicts what the level *below* is doing *now*. It explains the present input from above. A language model predicts what comes *next* at its *own* level. The hypothesis under test needs the second kind at every level. Classic predictive coding supplies a hierarchy and supplies prediction, but not prediction in that direction. Reading: the words "predictive coding hierarchy" in a paper title do not by themselves mean layered continuation. Caucheteux and colleagues use the phrase for forward forecasting at different ranges, which is their extension of it.
- **Extensions that do run forward, as models.**
  - "Dynamic predictive coding" (Jiang and Rao): "the cortical hierarchy can encode temporal sequences using representations that store information over increasingly longer time scales as one ascends the hierarchy" [C, as described in S11].
  - "Active predictive coding" (Rao 2024; Rao, Gklezakos and Sathish 2023): a state at level i+1 "generates or modulates" the transition function of level i; "A lower-level sequence executes for a period of time until a condition is met ... Then, control returns to the higher-level, which transitions to a new higher-level state" [C, S11, the section on compositional structure]. Reading: this is layered continuation stated as an architecture: the upper level steps through its own sequence, and each of its states sets the continuation rule below. The paper offers it as a proposal for AI, with evidence for hierarchy and timescales, not evidence that the cortex computes this way.
  - The same paper recommends that models "maintain distinct fast and slow contextual representations, detect event boundaries, and segment token streams into compositional units suitable for compressed processing" [C, S11, recommendations].
  - Friston and colleagues, "Deep temporal models and active inference" (2017): a hierarchical model in which evidence accumulates "over nested time scales", simulated on reading, with violations at the local and the global level reproducing two different known EEG responses [U, search summary]. Whether the paper says one step at the upper level spans a whole sequence at the lower is from memory [U].

## 7. The machine side: sentence-level models, and which layer fits the brain

**Large Concept Models.** "Large Concept Models: Language Modeling in a Sentence Representation Space", by "LCM team" and 20 named authors (correspondence at Meta), arXiv 2412.08821, December 2024 [C, S5 abs and title page].

- What it is: a model "trained to perform autoregressive sentence prediction in an embedding space". Text is cut into sentences; a fixed, pre-existing encoder (SONAR) turns each into one vector; the model predicts the next vector; a decoder turns vectors back into words [C, S5 abstract, §1].
- **Word test.** "Concept" is the authors' label, and they say so: "as proof of feasibility, we assume that a concept corresponds to a sentence". Elsewhere: "We define a concept as an abstract atomic idea. In practice, a concept would often correspond to a sentence" [C, S5 abstract, §1]. The unit is fixed in advance by punctuation and a frozen encoder; it is not formed by the model's use. Two levels only: "subword tokens and concepts", with a paragraph level "envision[ed]" [C, S5 §1].
- Its appeal to the brain is an assertion, not a result: "The human brain does not operate at the word level only"; no brain data are used [C, S5 §1; the PDF was searched for "brain"].
- Two limits the authors name bear on continuation. The plain version, trained to hit the next vector, produces the *average* of the plausible next sentences, "which may not correspond to any relevant point" in the space; the diffusion versions sample instead. And "attributing a proper probability to each of such sentences is much harder ... [than] to the discrete set of tokens" [C, S5 results and limitations]. Reading: a weighted profile over continuations is easy to hold over tokens and hard to hold over sentence-sized units; the paper meets exactly that difficulty.
- It places itself next to LeCun's joint-embedding predictive architecture, which "also aims to predict the representation of the next observation in an embedding space" [C, S5 §1].
- A related 2025 result: a second model placed above a token-predicting model "learns to compress long activation sequence chunks onto internal controllers", each with "a learned termination condition" [C, S16 arXiv 2512.20605 abs]. Here the units are learned and not stipulated; the setting is control tasks, not language.

**Intermediate layers.**

- Toneva and Wehbe (2019): "the middle layers of transformers are better at predicting brain activity than other layers" (fMRI of 8 people and MEG of 3, reading a chapter of a novel) [C, S6 contributions and data section].
- The pattern is widely repeated: "intermediate layers provide the best fit across many language Regions of Interest", citing Schrimpf 2021, Toneva and Wehbe 2019, Caucheteux and King 2022 and Kumar 2022 [C, as described in S3 §1; likewise S10]. One survey adds that it depends on architecture type and is not universal [C, S10].
- Why the middle? One group's answer, 2024 to 2026: language models work in two phases, a first that builds up meaning ("composition and abstraction") and a second "output" phase turned toward prediction; the layer that best fits fMRI and ECoG is the one where the richness of the representation peaks, and "As models become more potent at prediction, their most predictive and most descriptive layers drift apart" [C, S4 abstract and discussion; S16 arXiv 2409.05771 abs].
- Against any tidy layer-to-region mapping: across Mandarin, English and French, brain-score maps "remained remarkably stable across layers, providing little evidence that model depth systematically maps onto cortical processing hierarchies" [C, S16 arXiv 2605.21049 abs].
- For a layer-to-*time* mapping (MEG, 10 hours of audiobooks): early layers match early brain responses and deep layers late ones, across 22 models; the match grows with the amount of context the model is given, steeply up to about 50 words and slowly after [C, S17 abstract and "Impact of context size"].
- Training matters at the long end: models trained to summarise narratives fit brain activity better than the same models before that training [C, S16 arXiv 2212.10898 abs].

## 8. Critiques

**That model–brain fit shows prediction.**

- Antonello and Huth, "Predictive coding or just feature discovery? An alternative account of why language models fit brain data", *Neurobiology of Language* 5(1), 2024: "existing evidence does not favor predictive coding above alternative explanations" [U, search summary; the paper was not opened]. As its first author later puts the two sides: either models and brains are alike "because they share a predictive coding learning objective", or the fit is "merely a side-effect of the highly general representations that models and brains learn from exposure to similar naturalistic input statistics" [C, S4 related work].
- Cheng, Vaidya and Antonello (ICML 2026): "the correspondence between speech and language models and the brain derives from shared meaning abstraction and not their next-word prediction properties"; "it is unlikely that the autoregressive nature of language models directly drives brain-model similarity". They add that prediction is still what builds the abstraction: language modelling is "a task complex enough (but perhaps not the only) to require it" [C, S4 abstract, discussion].
- Feghhi and colleagues; AlKhamissi and colleagues; Yang and colleagues: section 3.

**That the brain forecasts words before they arrive.**

- Schönmann, Szewczyk, de Lange and Heilbron, "Stimulus dependencies—rather than next-word prediction—can explain pre-onset brain encoding during natural listening", eLife reviewed preprint, April 2025 [C for the reference, S4 reference list]. Similar pre-onset patterns appear when a model is asked to predict the *sound* of the speech and not brain activity, so they can arise from regularities in the stimulus [C, as described in S2 Introduction]. Further detail, and an accompanying eLife commentary by Antonello, are known from a search summary only [U]. One of its authors is the first author of the 2022 paper on a hierarchy of linguistic predictions (section 9).
- Azizpour, Westner, Szewczyk, Güçlü and Geerligs, "Reassessing prediction in the brain: Pre-onset neural encoding during natural listening does not reflect pre-activation" (arXiv, v2 November 2025; an eLife reviewed preprint) [C, S2, read: abstract, introduction, results, discussion]. MEG of about 10 hours of stories, and the same ECoG recordings Goldstein used.
  - They reproduce the signal before word onset, and it survives the controls. But the brain pattern before a word and the pattern after it do not match: "no stable overlap between pre- and post-onset representations, indicating that pre-onset activity does not reflect pre-activation of the next word".
  - On section 4's study: "Unlike the fMRI findings of Caucheteux et al. (2023), adding embeddings of upcoming words, even the immediate next word ..., did not improve encoding performance."
  - What did help was the *past*: "incorporating embeddings of preceding words improved model performance", which they read as "postdiction": the brain holds earlier words and goes on revising them.
  - Their explanation of the difference is the most useful sentence in this note for the hypothesis. fMRI blurs about eight words into each sample, so its signal "likely reflects integrative semantic processes operating across extended contexts", and "the predictive signals observed in fMRI may primarily reflect pre-activation of contextual or semantic representations, rather than the prediction of specific upcoming words, a possibility that requires further investigation". The methodological worry stated alongside it: averaging over 1.5 seconds "could ... introduce autocorrelations that inflate apparent prediction effects".

**That people predict words well at all.**

- The best-known demonstration of predicting a specific word form (DeLong and others 2005, using English "a"/"an") "never replicated. In the most recent multi-lab attempt (335 participants), no evidence for word form prediction was found" [C, as described in S20 "Prediction in language comprehension"].
- Huettig and Mani (2016), "Is prediction necessary to understand language? Probably not": languages can be learned and understood without prediction; prediction depends on context and on spare capacity [U, search summary]. Luke and Christianson (2016): in ordinary text very few words are highly predictable; results fit graded prediction, not prediction of the exact word [U, search summary].
- Earlier designs "have been contested as being 'prediction encouraging'"; with natural stories and a neural language model the surprise responses remain [C, S8 abs].
- Bigger language models predict text better and readers worse (section 1).

**That frequency-tagged responses show hierarchical structure-building.** Section 9, Ding.

## 9. Other strands

**Heilbron and colleagues.**
- 2019 (EEG, people listening to stories): predictability from a neural language model fits the EEG "much better" than simpler models and shows "strong surprise responses akin to the P200 and N400" [C, S8 abs].
- 2022, "A hierarchy of linguistic predictions during natural language comprehension", *PNAS* 119: brain responses to audiobooks are continuously modulated by predictions at several levels at once (meaning, grammar, words, speech sounds), and higher-level word predictions shape lower-level sound predictions [U, search summary]. If the summary is right this is multi-level prediction with the levels informing each other *downward*, which is section 6's direction, not forward continuation over larger units.

**Ding and colleagues 2016**, "Cortical tracking of hierarchical linguistic structures in connected speech", *Nature Neuroscience*.
- Syllables were played at an even rate (four a second), arranged so that words, phrases and sentences recurred at fixed slower rates, with no cue in the sound. MEG power spectra "displayed peaks at precisely the presentation rates of words, phrases, and sentences"; remove the sentence structure and the sentence-rate peak goes [C, as described in S14 Introduction].
- Critique: a model that knows only word-level statistics, and combines nothing into phrases, reproduces the same spectra; the result "can also be explained from the lexical properties of the stimuli, without recourse to hierarchical syntax" [C, S14 abstract]. The original authors are reported to dispute that word-to-word statistics suffice [U, search summary].
- Either way the finding concerns tracking units of several sizes, not predicting over them.

**Chunking.**
- Christiansen and Chater (2016), "The now-or-never bottleneck": because memory for incoming speech is fleeting, input must be compressed at once into larger units and passed up ("chunk-and-pass processing") [C for the title and the two terms, S16 arXiv 1509.01722 abs; the gloss is from memory, U].
- Dehaene and colleagues (2015), "The neural representation of sequences": five levels of increasing abstraction, from transitions and timing through chunking, order and algebraic patterns to nested trees [U, search summary].
- Wacongne and colleagues (2011), "Evidence for a hierarchy of predictions and prediction errors in human cortex": a tone design that separates predictions from local transition probabilities and predictions from a rule over whole groups of tones, with EEG and MEG signatures for each [U, search summary]. Reading: if it holds as summarised, this is the cleanest laboratory case of prediction over chunks as distinct from prediction over elements, and it is not language.
- A 2026 study: sentence boundaries modelled as arising from processing pressures; in a language model, representations change shape at sentence ends, and the boundary explains reading time and that geometry "but considerably less in next-token surprisal" [C, S16 arXiv 2611.08085 abs]. Reading: closing a unit is a different event from being surprised by a token.

**Producing language (King's group).**
- 35 skilled typists, MEG and EEG: before each word, representations rise in order, "first generating representations at the level of context and then sequentially generating the word-, syllable-, and finally letter-level representations"; after it, they fall in the reverse order, context lasting longest; representations at higher levels change more slowly; and several successive items are held at once at every level [C, S15 abstract, Results].
- Electrode arrays 3.2 mm square in two patients: "instead of a clear macroscopic organization between patches, we observe a multiplexing of phonetic, syllabic and lexical representations within each cortical patch" [C, S16 arXiv 2604.03021 abs]. Reading: the levels are real but are not housed in separate places, at least not here.

**Context summarised, 2025.** Tikochinski, Goldstein, Meiri, Hasson and Reichart, "Incremental accumulation of linguistic context in artificial and biological neural networks", *Nature Communications* 16, 2025: fMRI of 219 people; language models predict brain activity well only with short context windows (a few dozen words); a model that pairs the short window with a running summary of everything earlier does better in the high-order, long-timescale regions [U, search summary]. If it holds, it is the nearest result to "the upper level works on units made below": what the long-timescale regions hold looks like a digest, not a long token list. It is about what is held, not about forecasting.

**Next-sentence training.** Yu, Gu, Huang and Li, "Predicting the next sentence (not word) in large language models: What model-brain alignment tells us about discourse comprehension", *Science Advances* 10, 2024: adding a next-sentence task to training improved brain alignment, mostly in the right hemisphere and outside the core language network [U, search summary]. The task there is judging whether sentence B follows sentence A, not generating B's content [U, same summary]. The title promises more than the method delivers for this note's question.

## 10. Where it meets the hypothesis

**Supported.**
- *There are levels, and they are levels of unit size.* Regions differ in how much context they need, in steps that line up with words, sentences, paragraphs and events (section 5). In production the levels switch on from the top down and the upper ones move more slowly (section 9).
- *Units are formed in connection with prediction.* Event segmentation theory cuts the stream where prediction fails; language models place event boundaries where people do (section 5). Reading: a unit, on this account, is a stretch inside which continuation goes well. That fits "a unit formed by use" better than a unit given by grammar.
- *Something is forecast at long range in slow recordings, and it looks like meaning, not words.* Caucheteux's semantic forecast at about eight words in frontal and parietal cortex; Azizpour's concession that the fMRI signal may be "pre-activation of contextual or semantic representations"; Baldassano's anticipatory shift into the next event of a familiar story (sections 4, 5, 8; the last is [U]).
- *The architecture is taken seriously by people building models:* Rao's active predictive coding, Meta's sentence-level model, the learned controllers with termination conditions (sections 6, 7).

**Sharpened.**
- *Levels of holding are well evidenced; levels of continuing are not.* Almost all of section 5 is about how long a region integrates the past. Forward prediction over the larger units has one direct test in language, now disputed, and one clean laboratory design outside language (Wacongne, [U]).
- *The layers may be timescales of one system and not separate predictors stacked in space.* The layer sequence unfolds in time within one area; small patches carry several levels at once; the language network may be a single stage (sections 5, 7, 9).
- *What the brain shares with language models may be the unit-building, not the continuing.* The best-fitting layers are the ones that compose meaning, before the model turns to output; prediction is the pressure that makes those layers, not what they are caught doing (sections 7, 8). For the working view this suggests a wording: continuation is how the profile is learned and tested; what is held is the profile.
- *Classic predictive coding is not this.* It runs down the hierarchy at one moment. The hypothesis runs forward at each level (section 6).
- *The units in the evidence are given by the stimulus* (words, sentences, scenes), or stipulated (a sentence is a "concept"). Units formed by a practice appear only in event segmentation and in the learned-controller work.
- *A profile over large units is hard to hold.* The sentence-level model shows it: the plain version collapses the profile to its mean (section 7).

**Contradicted, or at least under pressure.**
- That the brain demonstrably forecasts the next word before it arrives (Schönmann; Azizpour).
- That the long-range forecast hierarchy is established: it did not appear in MEG or ECoG (Azizpour).
- That a good model–brain fit means shared computation (Feghhi; Yang; Cheng; Antonello and Huth).
- That comprehension is forward-only: the fast recordings show earlier words being held and revised.
- None of these touches the timescale hierarchy itself.

**Untouched.**
- Meaning as the weighted profile of continuations. Brain studies reduce prediction to one number per word (its surprisal), or use the model's whole internal state; none tests whether the brain carries the distribution. Caucheteux and colleagues note the first limitation themselves [C, S1 Introduction]. The graded N400 for related words is suggestive and no more.
- Concept sets as units; concepts as participants in a practice. No study found.
- What formal structure a second level has. Nothing here speaks to whether continuation over units is a second category built on the first, an enrichment of it, or one system at several speeds. The evidence constrains the answer only a little: it favours units that overlap in time and place over cleanly separated strata.
- Whether the upper level moves in discrete steps (unit to unit) or drifts continuously. Event boundaries say steps; slowly changing representations say drift; both are reported.

## 11. Open questions

1. Does the published Caucheteux paper differ from the preprint in numbers or analyses, and has the group answered Azizpour?
2. What exactly does Heilbron 2022 claim about the highest level: is anything predicted there over units larger than a word?
3. Does Baldassano's anticipatory result amount to continuation over events, and has it been shown for stories heard for the first time?
4. Wacongne 2011 and the "local–global" work after it: is prediction over chunks dissociable from prediction over elements in the brain, and how far does it carry to language?
5. Tikochinski 2025: what is the "summary", how is it formed, and is the unit of summarising fixed or learned?
6. Has anyone compared a sentence-level predictive model (not a token-level one) against brain data region by region? None was found. It is the obvious experiment for this hypothesis.
7. Has anyone tested for a *distribution* over continuations in brain data, as opposed to the single probability of the word that came?
8. Friston 2017: does the model's upper level take one step per lower-level sequence?

## 12. Blocked sources (for Jules to fetch)

Hosts refused in this round: www.nature.com, www.pnas.org, www.cell.com, www.science.org, www.sciencedirect.com, www.jneurosci.org, direct.mit.edu, elifesciences.org, journals.plos.org, www.frontiersin.org, www.biorxiv.org, osf.io, hal.science, pmc.ncbi.nlm.nih.gov, www.ncbi.nlm.nih.gov, pubmed.ncbi.nlm.nih.gov, europepmc.org, www.ebi.ac.uk, api.crossref.org, api.openalex.org, api.semanticscholar.org, proceedings.neurips.cc, papers.nips.cc, aclanthology.org, github.com. University and lab sites were not tried. The Wikipedia API stopped answering after five articles (rate limit), so articles on surprisal theory, event segmentation theory and the cloze test were not read.

Addresses are as returned by web search unless marked "(from memory)".

Would change a headline in this note:
- Caucheteux, Gramfort and King 2023, published version: https://pmc.ncbi.nlm.nih.gov/articles/PMC10038805 or https://link.springer.com/content/pdf/10.1038/s41562-022-01516-2.pdf
- Goldstein and others 2022: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8904253/
- Schönmann and others 2025: https://elifesciences.org/articles/106543 (DOI in S4's reference list: 10.7554/eLife.106543.1); the accompanying commentary: https://elifesciences.org/articles/111163
- Antonello and Huth 2024: https://pmc.ncbi.nlm.nih.gov/articles/PMC11025645
- Heilbron and others 2022: https://pmc.ncbi.nlm.nih.gov/articles/PMC9371745
- Baldassano and others 2017: https://pmc.ncbi.nlm.nih.gov/articles/PMC5558154
- Tikochinski and others 2025: https://www.nature.com/articles/s41467-025-56162-9 (address built from the DOI the search returned)
- Wacongne and others 2011: https://www.unicog.org/publications/PNAS-2011-Wacongne-20754-9.pdf

Would firm up what is already marked "as described in":
- Schrimpf and others 2021: https://pmc.ncbi.nlm.nih.gov/articles/8694052/
- Hasson and others 2008: https://doi.org/10.1523/jneurosci.5487-07.2008 (DOI as given in S3's reference list)
- Lerner and others 2011: https://www.jneurosci.org/content/31/8/2906 (from memory)
- Hasson, Chen and Honey 2015: https://doi.org/10.1016/j.tics.2015.04.006
- Ding and others 2016: https://pmc.ncbi.nlm.nih.gov/articles/PMC4809195
- Blank and Fedorenko 2020: https://pmc.ncbi.nlm.nih.gov/articles/PMC9392830
- Friston and others 2017: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5998386/
- Dehaene and others 2015: https://www.unicog.org/publications/PIIS089662731500776X.pdf
- Yu and others 2024: https://ira.lib.polyu.edu.hk/bitstream/10397/106645/1/sciadv.adn7744.pdf
- Huettig and Mani 2016: https://www.mpi.nl/publications/item2171154/prediction-necessary-understand-language-probably-not
- Luke and Christianson 2016: https://education.illinois.edu/docs/default-source/edpsy-documents/limits-on-lexical-prediction-during-reading.pdf?sfvrsn=0
- Rao and Ballard 1999: https://doi.org/10.1038/4580
- Kutas and Hillyard 1980, *Science* 207; Smith and Levy 2013, *Cognition* 128 (no addresses checked)

## 13. Placement proposal (options, not decisions)

What the site holds now. A person page for Karl Friston that already carries predictive coding as "the process theory", names Rao and Ballard's 1999 model as its independent root, and states the direction (predictions descend, errors ascend). A subject page and a matching post on process models of the brain (Edelman, Baars, Friston). Nothing on the N400, surprisal, temporal receptive windows, event segmentation, or any comparison of language models with brain data; no pages for Hasson, Kutas, Zacks, Fedorenko, Huth, King or Caucheteux. Two same-surname collisions: the persons section has "Rao" for Jun Rao, the Kafka engineer, not Rajesh Rao; and "Bradley" for F. H. Bradley, not Tai-Danae Bradley.

- **Option A: no page; keep as working material.** The hypothesis is the project's own and the evidence for its distinctive part (continuation over units) is one disputed study. The note informs how the working view is worded; nothing goes on the site yet. This is the default.
- **Option B: a paragraph on the process-models subject page**, in the field's voice: the cortex integrates over a hierarchy of timescales (Hasson's line); events are cut where prediction fails (Zacks). These are established, neutral, and absent. It would need the primary papers opened first (section 12), and the Friston page checked so that it backs whatever the subject page then says about hierarchy and time.
- **Option C: a subject entry on language models and the brain.** The territory exists and has a live headline dispute with named parties on each side (prediction as the shared principle: Schrimpf, Goldstein, Caucheteux and King; shared representation without shared mechanism: Antonello and Huth, the Donders and Nijmegen groups, Feghhi). The case against: it is moving fast, half of it is preprints, and the site would be reporting a dispute in mid-course.
- **Option D: person pages.** A collaborative call; no page by default. If the Hasson line is used (option B or C), Uri Hasson is its principal, and Jeffrey Zacks is the principal of event segmentation theory. Rajesh Rao would need a distinguishing address. None of the 2021–26 authors has standing yet beyond their papers.
- **Option E: in SPLectrum's own voice only**, if the working view is written up: the three sharpenings from section 10 (holding is evidenced, continuing is not; prediction as what builds the profile, not what the profile is; downward prediction is not forward continuation). The sentence-level model can be named as a machine built on the same intuition, with its "concept" quoted as its authors' stipulation.
- **Not yet:** any statement that the brain predicts the next word before hearing it, stated as fact; any statement that a predictive hierarchy over meanings has been found.

## 14. Discard list

- The sentence-level model as evidence about brains. It contains none.
- "Brain score" league tables and the scaling results (bigger model, better fit). Method, not headline.
- The exact shape of the surprisal–reading-time curve. A detail dispute that does not change anything here.
- Hippocampal replay and preplay as evidence for layered continuation. Suggestive by analogy only; it concerns spatial paths in rodents.
- Clinical uses of predictive coding (autism, psychosis). Off the question.
- The next-sentence-prediction training result, unless the paper on opening shows more than the summary suggests.
- Frequency-tagging (Ding) as support. It is about tracking, and its interpretation is contested.
- Brain-to-text decoding work from the same groups. A different question.

---

## Sources opened

All arXiv items at https://arxiv.org/abs/NUMBER (abstract page) and https://arxiv.org/pdf/NUMBER (text extracted from the PDF).

- **S1.** Caucheteux, Gramfort and King, "Long-range and hierarchical language predictions in brains and algorithms", arXiv 2111.14232v1, 28 November 2021. Read: abstract, introduction, Results, Discussion, Methods A–D, figure captions 1–4.
- **S2.** Azizpour, Westner, Szewczyk, Güçlü and Geerligs, "Reassessing prediction in the brain: Pre-onset neural encoding during natural listening does not reflect pre-activation", arXiv 2412.19622v2, 21 November 2025 (DOI field: 10.7554/eLife.110085.1). Read: abstract, introduction, the results section on future and past word embeddings, Discussion, reference list.
- **S3.** Goldstein, Ham, Schain and others, "The Temporal Structure of Language Processing in the Human Brain Corresponds to The Layered Hierarchy of Deep Language Models", arXiv 2310.07106v1, 11 October 2023. Read: abstract, §1, the lag–layer results, §6, reference list.
- **S4.** Cheng, Vaidya and Antonello, "Abstraction Induces the Brain Alignment of Language and Speech Models", arXiv 2602.04081v2 (ICML 2026). Read: abstract, introduction, related work, the surprisal method, §4.2, discussion.
- **S5.** LCM team, "Large Concept Models: Language Modeling in a Sentence Representation Space", arXiv 2412.08821v2, 15 December 2024. Read: abstract, §1, the architecture-comparison passage, the limitations section; whole text searched for "brain", "human", "hierarch".
- **S6.** Toneva and Wehbe, "Interpreting and improving natural-language processing (in machines) with natural language-processing (in the brain)", arXiv 1905.11833v4 (NeurIPS 2019). Read: abstract, contributions, data section.
- **S7.** Feghhi, Hadidi, Song, Blank and Kao, "What Are Large Language Models Mapping to in the Brain? A Case Against Over-Reliance on Brain Scores", arXiv 2406.01538v2. Abstract; the dataset passage.
- **S8.** Heilbron, Ehinger, Hagoort and de Lange, "Tracking Naturalistic Linguistic Predictions with Deep Neural Language Models", arXiv 1909.04400 (CCN 2019). Abstract.
- **S9.** Michelmann, Kumar, Norman and Toneva, "Large language models can segment narrative events similarly to humans", arXiv 2301.10297. Read: abstract, Background, reference list.
- **S10.** Oota and others, "Deep Neural Networks and Brain Alignment: Brain Encoding and Decoding (Survey)", arXiv 2307.10246v3 (TMLR, December 2024). Read: the passages on task-performance approaches, on layer alignment, and on Schrimpf 2021.
- **S11.** Rao, Sathish, Jiang, Bryan and Rangarajan, "Lessons from Neuroscience for AI: How integrating Actions, Compositional Structure and Episodic Memory could enable Safe, Interpretable and Human-Like AI", arXiv 2512.22568, 27 December 2025. Read: the predictive coding section, the compositional-structure section, the recommendations, the episodic-memory passage, reference list.
- **S12.** Wilcox, Pimentel, Meister, Cotterell and Levy, "Testing the Predictions of Surprisal Theory in 11 Languages", arXiv 2307.03667v4. Read: abstract, §1.
- **S13.** Caucheteux, Gramfort and King, "Model-based analysis of brain activity reveals the hierarchy of language in 305 subjects", arXiv 2110.06078 (Findings of EMNLP 2021). Read: abstract, introduction, results.
- **S14.** Frank and Yang, "Lexical representation explains cortical entrainment during speech comprehension", arXiv 1706.05656v6 (DOI field: 10.1371/journal.pone.0197304). Read: abstract, introduction.
- **S15.** Zhang, Lévy, d'Ascoli, Rapin, Alario, Bourdillon, Pinet and King, "From Thought to Action: How a Hierarchy of Neural Dynamics Supports Language Production", arXiv 2502.07429v2. Read: abstract, Results.
- **S16.** arXiv abstract pages only: 2409.05771 (Cheng and Antonello, two-phase abstraction); 2503.01830 (AlKhamissi and others, EMNLP 2025); 2605.21049v2 (Yang, He, Homan, Sommer, Staub and Hinzen); 2604.03021 (Gadonneix and others); 2512.20605 (Kobayashi and others); 2611.08085 (He, Homan and Hinzen); 2212.10898 (Aw and Toneva, ICLR 2023); 2212.12131 (Oh and Schuler); 1509.01722 (Ferrer-i-Cancho, commentary on Christiansen and Chater); also seen and not used: 2401.17671, 2305.11863, 2009.12727, 2311.04930, 2302.14389.
- **S17.** Raugel, d'Ascoli, Rapin, Wyart and King, "Scaling and context steer LLMs along the same computational path as the human brain", arXiv 2512.01591 (NeurIPS 2025). Read: abstract, "Impact of context size".
- **S18.** Sarkar and Howard, "Hierarchical temporal receptive windows and zero-shot timescale generalization in biologically constrained scale-invariant deep networks", arXiv 2601.02618. Read: abstract, Figure 1 caption.
- **S19.** Jindal and others, "How does longer temporal context enhance multimodal narrative video processing in the brain?", arXiv 2602.07570. Read: introduction, the window-preference results.
- **S20.** English Wikipedia, plain-text extracts, as last edited: "N400 (neuroscience)" (9 November 2026); "Predictive coding" (23 November 2026); "Prediction in language comprehension" (24 November 2026); "Psychology of film" (23 November 2026; the target to which "Event segmentation" redirects); "Hippocampal replay" (11 November 2026).
- **Not opened, used for [U] only.** Web-search summaries of the journal pages listed in section 12.
