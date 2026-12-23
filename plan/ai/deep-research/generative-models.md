# Generative AI and how networks learn — scoping notes for the AI meta subject

Research round 2026-12-22. Scope: the territory of the planned generative-AI page and model material ("how neural networks learn") under the AI meta subject (`plan/ai/ai-meta-subject.md` §6 next step; `plan/why-a-cathedral/plan.md` §2 item 1). Map for discussion, not page backing. Sources are lawful open copies (arXiv abstract pages, the authors' own free book sites, Anthropic's transformer-circuits site, Wikipedia). Abstract pages only unless stated: anything beyond the abstract is marked as not checked. The brewing-period note (`plan/why-a-cathedral/research-brewing-period.md`) already checked the grokking and training-dynamics sources in depth; that material is reused by pointer, not redone.

## How do the field's own surveys map the territory?

### Takeaway
Four surveys, four cuts: the textbooks map by *mathematics then architecture then generative models* (Goodfellow et al.) or by *learning setting and model family* (Prince); the foundation-models report maps by *capabilities / applications / technology / society* and names two field-level ideas, **emergence** and **homogenization**; the LLM survey maps by *lifecycle* (pre-training, adaptation, utilization, evaluation) plus a four-stage history of language modelling. None of them orders the territory the way the doorway plan does (product → technology → data/training → use → people → study → discourse → industry), but the foundation-models report's four parts line up with the plan's branches closely enough to serve as the field's own witness for the separation.

### Cited Findings
- **Goodfellow, Bengio & Courville, *Deep Learning* (MIT Press, 2016).** Three parts: I *Applied Math and Machine Learning Basics* (linear algebra; probability and information theory; numerical computation; ML basics); II *Modern Practical Deep Networks* (feedforward networks; regularization; optimization; convolutional networks; sequence modelling with recurrent and recursive nets; practical methodology; applications); III *Deep Learning Research* (linear factor models; autoencoders; representation learning; structured probabilistic models; Monte Carlo; the partition function; approximate inference; deep generative models). The site states the online version "will remain available online for free" (HTML, no PDF). — [deeplearningbook.org](https://www.deeplearningbook.org/)
- Note: the book predates transformers (2017) and diffusion's breakthrough (2020); its "deep generative models" chapter is the pre-2017 generative landscape (Boltzmann machines, VAEs, GANs — chapter contents not opened this round). — [deeplearningbook.org](https://www.deeplearningbook.org/) (TOC only)
- **Prince, *Understanding Deep Learning* (MIT Press, 2023).** Author-hosted free copy at udlbook.com under CC BY-NC-ND 4.0; Python notebooks free. — [udlbook GitHub repo](https://github.com/udlbook/udlbook); [search summary](https://hackaday.com/2024/02/12/understanding-deep-learning-free-mit-press-ebook-for-instructors-and-students). The chapter list could not be read this round (see Gaps).
- **Bommasani et al., "On the Opportunities and Risks of Foundation Models" (Stanford CRFM, 2021; 114 authors, last author Percy Liang).** Defines foundation models as models "trained on broad data at scale and are adaptable to a wide range of downstream tasks", named "to underscore their critically central yet incomplete character". Organised by capabilities (language, vision, robotics, reasoning, human interaction), technical principles (architectures, training procedures, data, systems, security, evaluation, theory), applications (law, healthcare, education) and societal impact (inequity, misuse, economic and environmental impact, legal and ethical). Two field-level ideas: scale "results in new emergent capabilities", and effectiveness across tasks "incentivizes homogenization" — "the defects of the foundation model are inherited by all the adapted models downstream". Also: "we currently lack a clear understanding of how they work, when they fail". — [arXiv 2108.07258](https://arxiv.org/abs/2108.07258)
- **Zhao et al., "A Survey of Large Language Models" (first version 31 March 2023; v19, 18 March 2026).** History in stages: statistical language models → neural language models → pre-trained language models (Transformers pre-trained on large corpora) → "large language models" for PLMs of significant size. Scaling improves performance, and past "a certain level" of parameters models show abilities absent from small models. Four aspects: pre-training, adaptation tuning, utilization, capacity evaluation; plus resources and open issues. — [arXiv 2303.18223](https://arxiv.org/abs/2303.18223)

### Inferences
- The textbooks give the "how networks learn" page its natural spine (representation, optimisation, regularisation/generalisation, architectures, generative models); the two LLM-era surveys give the generative-AI page its spine (pre-training, adaptation, use, evaluation). The split between the two planned pages mirrors the split between the two kinds of survey.
- Bommasani's **homogenization** ("defects … inherited by all the adapted models downstream") is the field's own word for what the doorway plan calls *inheritance* under Data and training (§4.7, branch 3). It is a field-voice anchor for "the corpus is us" without SPLectrum speaking.
- Bommasani's admission that how they work is not understood is the field's own opening for the interpretability and training-dynamics material — the study side enters on the field's word, not the site's.
- Zhao's four-stage history is a ready-made "history threaded per branch" for the technology branch (plan §4.5), separate from the word history and from the hype history.

### Gaps
- Prince's chapter titles: udlbook.github.io returned only the title, the GitHub README held no chapter list, and the Wikipedia page does not exist. To fetch by hand from udlbook.com. [U, from memory: chapters run supervised learning, shallow/deep nets, loss, training, gradients and initialisation, performance, regularisation, CNNs, residual nets, transformers, graph nets, unsupervised learning, GANs, normalizing flows, VAEs, diffusion models, reinforcement learning, "Why does deep learning work?", ethics — check before use.]
- Bommasani's section numbering and the Zhao survey's full contents were not opened (abstracts only).

## What are the central ideas, in the field's own words?

### Takeaway
Eight clusters, each with an anchor paper that is itself a standard citation: deep learning as representation learning (the 2018 Turing Award trio); the transformer (attention only, 2017); scaling laws (Kaplan 2020, revised by Chinchilla 2022); emergent abilities (Wei 2022) and the mirage reply (Schaeffer 2023); mechanistic interpretability (Olah's reverse-engineering programme; Bereska & Gavves review); grokking and training dynamics (Power, Nanda, Saxe — already checked in the brewing-period note); diffusion and multimodal generation (Ho et al. 2020, from nonequilibrium thermodynamics); small models and distillation (Hinton, Vinyals & Dean 2015).

### Cited Findings
- **Deep learning (foundations).** 2018 ACM Turing Award to Bengio, Hinton and LeCun "for conceptual and engineering breakthroughs that have made deep neural networks a critical component of computing". — [Wikipedia, Turing Award](https://en.wikipedia.org/wiki/Turing_Award) (ACM's own page returned 403)
- 2024 Nobel Prize in Physics to John Hopfield and Geoffrey Hinton. — [Wikipedia, Nobel Prize in Physics](https://en.wikipedia.org/wiki/Nobel_Prize_in_Physics) (motivation not on the page read; nobelprize.org returned 403)
- 2024 Turing Award to Andrew Barto and Richard Sutton "For developing the conceptual and algorithmic foundations of reinforcement learning". — [Wikipedia, Turing Award](https://en.wikipedia.org/wiki/Turing_Award)
- **Transformer.** Vaswani et al. 2017: an architecture based "solely on attention mechanisms, dispensing with recurrence and convolutions entirely"; eight authors (Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin). — [arXiv 1706.03762](https://arxiv.org/abs/1706.03762) (the arXiv page names no venue; NeurIPS 2017 is [U])
- **Scaling laws.** Kaplan et al. 2020: "The loss scales as a power-law with model size, dataset size, and the amount of compute used for training", some trends spanning "more than seven orders of magnitude"; width and depth have "minimal effects within a wide range". — [arXiv 2001.08361](https://arxiv.org/abs/2001.08361)
- Hoffmann et al. 2022 ("Chinchilla"): for compute-optimal training "the model size and the number of training tokens should be scaled equally"; current LLMs are "significantly undertrained". — [arXiv 2203.15556](https://arxiv.org/abs/2203.15556)
- **Emergent abilities.** Wei et al. 2022 (TMLR): "We consider an ability to be emergent if it is not present in smaller models but is present in larger models"; such abilities "cannot be predicted simply by extrapolating the performance of smaller models". Co-authors include Bommasani and Liang (the foundation-models report's lead and senior authors). — [arXiv 2206.07682](https://arxiv.org/abs/2206.07682)
- Schaeffer, Miranda & Koyejo 2023: apparent emergence with scale comes from "the researcher's choice of metric", while the paper does not claim LLMs "cannot display emergent abilities". — checked in `plan/why-a-cathedral/research-brewing-period.md` (P10); already on the site's emergence types page.
- **Mechanistic interpretability.** Olah (27 June 2022): it "seeks to reverse engineer neural networks", parameters being "in some sense a binary computer program"; expect it "to be at least as difficult" as reverse-engineering a large program. — [transformer-circuits.pub essay](https://transformer-circuits.pub/2022/mech-interp-essay/index.html)
- Bereska & Gavves 2024 (TMLR) review: mechanistic interpretability is "reverse engineering the computational mechanisms and representations learned by neural networks" into human-understandable algorithms and concepts; surveys features, how they are represented and computed, causal dissection methods, safety relevance, dual-use risks, and scalability challenges. — [arXiv 2404.14082](https://arxiv.org/abs/2404.14082)
- **Grokking and training dynamics.** Power et al. 2022 (grokking), Nanda et al. 2023 (memorization → circuit formation → cleanup), Barak et al. 2022 (hidden progress), Olsson et al. 2022 (induction heads), Saxe et al. 2013/2019 (stage-like transitions in deep linear nets), Hoogland et al. (singular learning theory), Nakkiran et al. 2019 (deep double descent). — all checked with quotations in `plan/why-a-cathedral/research-brewing-period.md` §1. The field's own words there: *plateau, hidden progress, delayed generalization, circuit formation, phase change, stagewise development*.
- **Diffusion.** Ho, Jain & Abbeel 2020: diffusion probabilistic models are "a class of latent variable models inspired by considerations from nonequilibrium thermodynamics". — [arXiv 2006.11239](https://arxiv.org/abs/2006.11239) (the arXiv page names no venue; NeurIPS 2020 is [U]; the Sohl-Dickstein et al. 2015 origin is [U])
- **Distillation.** Hinton, Vinyals & Dean 2015: transferring what an ensemble (or large model) has learned into a single smaller model that is easier to deploy, building on Caruana and collaborators' model compression. — [arXiv 1503.02531](https://arxiv.org/abs/1503.02531)
- The site's own small-models note (`submissions/small-models-research.md`, 2026-12-13) covers open small models, fine-tuning tooling and interpretability tooling for experiments — practical, not a map of the idea.

### Inferences
- **Three ideas carry the territory's "is like" weight for SPLectrum and sit naturally in the field's own voice:** scaling (smooth, predictable — a power law), emergence (abrupt, unpredicted — contested by the mirage reply), and training dynamics (plateau then restructuring — grokking). Placed side by side on one page they show the field's own live question — *smooth or sudden?* — without a site verdict. The emergence types page already holds Wei vs Schaeffer; the AI page should link down to it, not restate it.
- **Diffusion's thermodynamic origin** is a doorway to the site's existing physics material (phase transitions, entropy, Prigogine, Boltzmann) — a cross-link the field itself licenses.
- **Distillation and small models** fit the "how networks learn" page as the field's own evidence that capability is not simply size: a teacher's knowledge compressed into a student. It also connects to the compression/description-length subject flagged in the cathedral plan §2 item 2.
- **Interpretability's self-description as reverse engineering** fits the doorway plan's "component, not organism" note (§3.1) only as SPLectrum's reading; on the doorway page it stays the field's own definition. Olah's "binary computer program" image is the component-level view; the plan's worry that interpretability is blind to the system side should stay off the doorway (plan §3.1 is reality-side material).
- **Suggested arrangement (proposal, ideas first, study side light):**
  - *Generative AI* page (technology branch, meets the reader): what "generative" means (models of a data distribution that can sample new instances); the families in the field's order — autoregressive language models (transformer), diffusion models (images, audio, video), earlier GANs/VAEs as history; multimodal models; foundation models as Bommasani names them (broad data, adaptation, homogenization); the lifecycle as Zhao lays it out (pre-training → adaptation → use → evaluation), each stage pointing to the doorway's Data and training branch.
  - *How networks learn* page (the model material): representation learning and gradient descent (the textbook spine); scale (Kaplan, Chinchilla); emergence with scale (link to emergence types page); training over time (grokking, hidden progress, induction heads — from the brewing-period note); looking inside (mechanistic interpretability: features, circuits, superposition [the latter two not checked this round]); compression (distillation, small models).
  - The study side appears only as the source of ideas: each idea is given its paper, not its debate.

### Gaps
- "Superposition" and "circuits" as named concepts (Elhage et al. 2022 *Toy Models of Superposition*; Olah et al. 2020 *Zoom In*) were not opened this round; they are standard but [U] here. Anthropic's alignment and interpretability sites (named in the AI plan §6 as a source to consult) were not reviewed beyond the one essay.
- Multimodal models (CLIP, vision–language models) and RLHF / preference tuning (Ouyang et al. 2022; Christiano et al. 2017) not opened — both central to "generative AI" as products present it. [U]
- Sutton's "The Bitter Lesson" (2019), often cited as the field's own scaling philosophy, not opened. [U]
- A dedicated grokking/training-dynamics survey or an interpretability survey beyond Bereska & Gavves was not searched.

## What does the site already hold, and what does it miss?

### Takeaway
The site holds scattered leaves, mostly on the language and emergence side — Wei/Schaeffer on the emergence types page, the Bradley–Terilla category theory of language with language-model probabilities, LLMs as the "current front" of nativism, machine translation's neural/LLM stage, backpropagation-as-functor on the category theory hub, Melanie Mitchell's AI book on her page — but nothing on the technology itself: no page on neural networks, deep learning, transformers, scaling, interpretability, diffusion, or training dynamics, and no person page for any principal of deep learning.

### Cited Findings (site, checked by grep this round)
- `docs/positioning/subjects/e/emergence/the-types.md` line 53: "Emergent abilities (LLMs)" row citing Wei et al. 2022, contested by Schaeffer et al. 2023.
- `docs/positioning/subjects/c/ct/category-theory-of-language.md`: Pestun, Terilla and Vlassopoulos's statistical line; Bradley–Terilla–Vlassopoulos 2021; Bradley and Vigneaux 2025 magnitude of categories of texts "enriched by language models"; SEP's filing of distributional meaning (associated with LLMs) under meaning holism.
- `docs/positioning/subjects/c/ct/index.md` line 48: backpropagation as a functor (Fong, Spivak, Tuyéras 2019), lenses and parametrised maps.
- `docs/positioning/subjects/n/nativism.md` line 58: "Large language models. The current front." (Piantadosi vs the data-quantity reply).
- `docs/positioning/subjects/t/translation-theory/machine-translation.md`: Weaver 1949 through rule-based, statistical and neural systems to LLMs.
- Further mentions (not read in detail): emergence index and paradigm cases, complex-adaptive-systems adjacent traditions, music-and-meaning expectation/prediction, how-words-mean; person pages Vlassopoulos, Bradley (T.-D.), Holland, Kolchinsky, Anderson, Varela, Mitchell, Wolpert.
- `docs/positioning/persons/m/mitchell.md`: Melanie Mitchell, incl. *Artificial Intelligence: A Guide for Thinking Humans* (2019).
- `docs/positioning/persons/w/wolpert.md`: David Wolpert, incl. "The Lack of A Priori Distinctions Between Learning Algorithms" (1996) — the no-free-lunch result, a theory leaf for "how networks learn".
- The cognition subject has no computational/AI branch (AI plan §6).

### Inferences
- The site is strong on **meaning and emergence as they touch models**, absent on **the technology as engineers describe it**. The two planned pages fill exactly that gap; most existing leaves attach as cross-links (emergence types, category theory of language, nativism, machine translation, phase transitions, entropy).
- Wolpert's no-free-lunch theorem and Anderson's "More is different" are existing pages that can serve as theory leaves on the "how networks learn" page without new persons.
- Missing subject candidates that would hold territory the AI pages cannot: *mechanistic interpretability* (has its own programme, vocabulary and principals), possibly *learning dynamics* (the cathedral plan already proposes it as a satellite of category theory). Transformers, scaling and diffusion probably sit as sections, not subjects (the "subject page only if it holds territory" test).

### Gaps
- Not checked whether the site's Phase transitions or Entropy pages mention diffusion models or learning; not checked whether Hopfield networks appear anywhere.

## Strong person candidates, and name traps

### Takeaway
The field's own honours point to a short core: Hinton (with Hopfield), LeCun, Bengio as the deep-learning principals; Vaswani et al. as a collective (no single person page); Olah for mechanistic interpretability; Kaplan and Hoffmann are paper names, not page candidates. Several existing slugs collide with AI names — most importantly `hofstadter` is the historian Richard Hofstadter, not Douglas Hofstadter, though the AI plan lists "Hofstadter" among existing leaves.

### Cited Findings
- Existing person slugs (checked): no pages for Hinton, LeCun, Bengio, Hopfield, Rumelhart, Sutton, Olah, Nanda, Saxe, Bender, Guest. — `docs/positioning/persons/`
- 2018 Turing (Bengio, Hinton, LeCun); 2024 Nobel Physics (Hopfield, Hinton); 2024 Turing (Barto, Sutton). — [Wikipedia, Turing Award](https://en.wikipedia.org/wiki/Turing_Award); [Wikipedia, Nobel Prize in Physics](https://en.wikipedia.org/wiki/Nobel_Prize_in_Physics)
- **Name traps (checked by title):**
  - `persons/h/hofstadter.md` = "Richard Hofstadter (1916–1970)", the historian. Douglas Hofstadter is mentioned only on the Mitchell and Chalmers pages. The AI plan §4.3 lists "Hofstadter" among existing pages — that is a trap; Douglas would need a new slug (e.g. `hofstadter-d`).
  - `clark` = James Clark (already noted in the AI plan for Andy Clark).
  - `williams` = George C. Williams — trap for Ronald J. Williams (backpropagation 1986 co-author with Rumelhart and Hinton) [co-authorship U].
  - `bennett` = Charles Bennett; `price` = George Price; `taylor` = Charles Taylor; `anderson` = Philip Anderson; `wilson` = E. O. Wilson; `levin` = Michael Levin — none of these is an AI namesake, but `taylor`/`anderson` invite confusion with later names.
  - `mitchell` = Melanie Mitchell (the right one for AI); a Tom Mitchell (*Machine Learning*, 1997) would need a separate slug [U].
  - `wolpert` = David Wolpert (no-free-lunch), not Lewis Wolpert.
  - `bradley-td` already disambiguated from `bradley` (F. H. Bradley).

### Inferences
- **Strongest candidates (for collaborative discussion — person pages earn on importance, not on appearance):**
  1. **Geoffrey Hinton** — backpropagation, Boltzmann machines, distillation (2015, checked), Turing 2018 and Nobel 2024; the one figure who spans foundations, generative models and the public risk discourse (the latter reported, not claimed here).
  2. **Yann LeCun** — convolutional networks; also the "outlier" world-model/JEPA position already recorded in the AI plan §7.
  3. **Yoshua Bengio** — co-author of *Deep Learning*; neural language models (2003) [U].
  4. **John Hopfield** — physics bridge (energy-based networks), resonant with the site's physics material.
  5. **Chris Olah** — the mechanistic interpretability programme's author (cathedral plan already lists him, with Nanda and Saxe).
  6. **David Rumelhart** (AI plan list) — connectionism and the past-tense model (brewing-period note H3).
- Weaker or collective: Vaswani et al. (eight authors — better as a section than a page); Kaplan, Hoffmann, Wei, Ho (paper names, external links); Sutton (RL is outside the generative scope, but "The Bitter Lesson" may matter to the scaling section); Bommasani/Liang (report authors, external).
- Counter-position names already queued (Bender, Harnad, Guest, van Rooij) belong to the Study/People branches, not to these two pages.

### Gaps
- Nobel 2024 Physics motivation wording not obtained (nobelprize.org 403; Wikipedia page read did not show it).
- No check of birth dates, affiliations or the backpropagation 1986 authorship this round.
