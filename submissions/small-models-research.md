# Small language models for concept-set experiments — research note

Research round, 2026-12-13. State of the field as found on that day.

**Marks.**
- **[C]** checked against a source that was actually opened, source named by S-number (list at the end).
- **[U]** unverified: memory, a search-engine summary, or a source that could not be opened.
- Sentences marked **Proposal** are this note's suggestions, not findings.

**Reach of this round.** Only raw files on GitHub could be opened from the research session. arXiv, Hugging Face, OpenReview, the ACL Anthology and vendor sites were unreachable. So every [C] rests on a project's own repository (README, model card, documentation, notebook), and every paper finding is [U] until the paper is read. The papers and pages to fetch are listed under "Blocked sources".

**Purpose.** The author wants to run his own experiments with small language models, to watch how "concept sets" form and get replaced. This note surveys what is available for that in late 2026: models, data, codebases, tooling, compute, and the existing results on how features and circuits form during training.

**The working idea** (the author's, restated so the note stands alone). Concepts do not appear on their own. What appears is an algorithm (a practice, a "language game"): an easier way to solve a problem, for example to explain. Concepts are that algorithm's participants; a concept set is the quasi-static unit. Information becomes knowledge (information that already carries meaning), and understanding is the algorithm. The cycle: understanding generates explanatory text; that text trains the one who generates it and becomes training data for others. Grokking (memorisation, then a sudden general algorithm, then clean-up) is the model case.

**Five experiment types.** (1) From scratch at toy scale: grokking on modular arithmetic and similar tasks. (2) From scratch on small natural language. (3) Fine-tuning a fluent small model to add a new concept set, for example a new notation for a domain it knows, measuring whether its explanations get shorter and generalise ("a Heaviside experiment in miniature"). (4) Looking inside models with saved training checkpoints. (5) Code-only or formal-language models.

**Summary.**
- The best new resource is Ai2's Olmicro (released November 2026): five fully open base models, 275M to 2.7B parameters, with 1,707 intermediate checkpoints, Apache 2.0 [C, S4]. Pythia stays the best-studied suite and the one the tooling fits most easily [C, S1].
- A headline correction to the working idea: in the mechanistic analysis of grokking, the general algorithm is reported to form gradually while memorisation dominates; what is sudden is the test accuracy [U, Nanda and others 2023]. In natural-language training the reported picture is several staggered transitions, not one [U].
- The figures for "data for fluency" hold in order of magnitude, with one correction: current small models are trained on roughly 2 to 36 trillion tokens, a wider range than 10 to 18 trillion.
- Dutch: the 2026 BabyLM challenge has a multilingual track focused on English, Dutch and Chinese [C, S17]. That gives a child-scale Dutch corpus with an evaluation pipeline.
- Word test: the field's own terms are "feature" (a direction in a model's activations, usually found with a sparse autoencoder) and "circuit" (an algorithm implemented by the weights). "Concept set" and "language game" are not the field's terms. Mapping circuit to algorithm and features to its participants is this note's reading, not the literature's.

---

## 1. Small open-weight models, late 2026

### Fully open, with intermediate checkpoints (the valuable group)

| Suite | Sizes | Checkpoints | Data | Licence | Notes |
|---|---|---|---|---|---|
| **Pythia** (EleutherAI, 2023) | 14M, 31M, 70M, 160M, 410M, 1B, 1.4B, 2.8B, 6.9B, 12B | 154 per model: steps 0, 1, 2, 4, …, 512, 1000, then every 1,000 | The Pile, about 300B tokens seen; same data in the same order for every size | Apache 2.0 | Nine extra seeds for 14M to 410M. All [C, S1]. English only [U] |
| **Olmicro** (Ai2, Nov 2026) | 275M, 450M, 810M, 1.4B, 2.7B | 1,707 in all; every 1,000 steps in pretraining and midtraining | Public, ODC-BY; pretraining at 2,000 tokens per non-embedding parameter | Apache 2.0 | Base models only. "Hybrid" architecture; all [C, S4]. Reported as 80% Gated DeltaNet layers, 20% attention [U] |
| **OLMo 2** (Ai2) | 1B, 7B, 13B, 32B | "at minimum every 1000 training steps" | 4T tokens (1B, 7B), 5T (13B), plus a second stage of 50B to 300B | Apache 2.0 [U] | [C, S2]. The 1B has three second-stage runs with different seeds [C, S2] |
| **OLMo 3** (Ai2, late 2025) | 7B, 32B | released ("all code, checkpoints, logs (coming soon)") | Dolma 3; 5.93T tokens (7B) | [U] | Stage 1 of the 7B used 512 H100 GPUs [C, S3] |
| **SmolLM3** (Hugging Face, 2025) | 3B | intermediate checkpoints published [C, S5]; reported every 40,000 steps, 118 in pretraining [U] | Public mixture, 11.2T tokens | Apache 2.0 [U] | English, French, Spanish, German, Italian, Portuguese [C, S5, S6] |
| **Pico** (pico-lm) | 1M to 1B | "rich checkpointing" including activations and gradients | Pre-tokenised Dolma | [U] | Built for learning-dynamics research [C, S38] |
| **Apertus** (Swiss AI, 2025) | 8B, 70B | released, with data scripts and training code | 15T tokens, over 1,800 languages, about 40% non-English | "permissive" | [C, S13]. At the top of the size range |
| **MultiBERTs** (Google, 2021) | 110M (BERT-Base) | 25 seeds; 28 checkpoints for the first five | as BERT | [U] | Masked models, not generative [C, S37] |

Also fully open with all checkpoints: Amber (LLM360), 7B, English [C, S41]. A LAION research-baseline family of 0.13B to 1.7B models with checkpoints ("open-sci-ref") was reported [U].

### Open weights, the mainstream families

| Family | Small sizes | Languages | Tokens trained on | Licence |
|---|---|---|---|---|
| **Qwen3** (Alibaba, 2025) | 0.6B, 1.7B, 4B, 8B | "100+ languages and dialects" | 36T [U] | Apache 2.0 [C, S9] |
| **Qwen3.5** (March 2026) | 0.8B, 2B, 4B, 9B | 201 languages and dialects | not found | "license file released with the model weights" [C, S10]; reported Apache 2.0 [U] |
| **Gemma 3** (Google, 2025) | 270M, 1B, 4B [C, S14] | 140+ [U] | 6T (270M), 2T (1B), 4T (4B) [U] | Gemma terms [U] |
| **Gemma 4** (April 2026) | E2B, E4B [C, S11] | 140+ [U] | not found | Apache 2.0 [U] |
| **Llama 3.2** (Meta, 2024) | 1B, 3B | eight "officially supported"; Dutch is not among them | "up to 9T tokens" | Llama 3.2 Community License. All [C, S8] |
| **Phi-4-mini** (Microsoft, 2025) | 3.8B [C, S14] | [U] | about 5T [U] | MIT [U] |
| **Granite 4.0** (IBM) | 350M, about 3B, 8B and others | [U] | not found | Apache 2.0 [C, S12, S42] |
| **Ministral 3** (Mistral) | 3B, 8B [C, S14] | [U] | not found | [U] |
| **LFM 2.5** (Liquid AI) | 1.2B, 1.6B [C, S14] | [U] | not found | [U] |
| **SmolLM / SmolLM2** | 135M, 360M, 1.7B | English | SmolLM: 600B (135M, 360M), 1T (1.7B) [C, S7] | Apache 2.0 [U] |

Newest, not yet small: Qwen3.8 (August 2026, 27B and up) [C, S10]; Qwen4, first open model a 35B mixture-of-experts on 4 December 2026, with smaller models promised [U].

### Dutch

- **BabyLM 2026**, multilingual track: training data "drawn from BabyBabelLM, with challenge focus on English, Dutch, and Chinese", total budget 100M tokens [C, S17]. BabyBabelLM is reported to cover 45 languages [U].
- **Fietje** (Bram Vanroy): Microsoft's phi-2, 2.7B parameters, "continue-pretrained on 28B tokens of Dutch text", then instruction-tuned on about 200,000 Dutch conversations and preference-tuned on about 18,000 pairs [C, S15].
- **GEITje** (Mistral 7B plus 10 billion Dutch tokens) is withdrawn: "Op dringend verzoek van Stichting BREIN is GEITje vanaf heden niet meer beschikbaar" [C, S16]. Dutch training data is copyright-sensitive.
- **EuroLLM** (1.7B, 9B, 22B): all 24 official EU languages, so Dutch; Apache 2.0; about 4T tokens for the 9B [U]. **GPT-NL** (TNO, SURF, NFI): in pilot use, weights under a controlled licence, not open [U].
- Among the fully open suites with checkpoints, none found is Dutch or strongly multilingual below 8B. Qwen3 and Gemma are the multilingual small families [C, S9; U]. No Dutch TinyStories was found [U].

---

## 2. Data for fluency: the figures checked

| Claim from memory | Finding |
|---|---|
| Children hear tens of millions of words by early school age, 50 to 100M by the early teens | Order of magnitude holds. BabyLM: "Chinchilla sees 1.4 trillion words during training--well over 10000 words for every one word a 13 year old child has heard in their entire life" [C, S17], which implies under about 140M words by 13. The usual basis is 2 to 7 million words a year (Gilkerson and others 2017) [U]. Hart and Risley's "30 million word gap" by age four is a contested extrapolation [U] |
| BabyLM tracks of 10M and 100M words | Confirmed. "Strict Track: Submissions must be trained on 100M words or less"; "Strict-Small Track: … 10M words or less"; at most 10 epochs for competition entries [C, S17] |
| TinyStories: a few hundred million tokens; models of a few million parameters fluent | Probably right, not opened. About 2.1 million stories, 0.4 to 0.5 billion tokens depending on tokeniser; models "below 10 million total parameters" [U]. Opened: models of 260K, 15M, 42M and 110M parameters trained on TinyStories [C, S21]; a 44M, four-layer TinyStories model released for interpretability [C, S39] |
| GPT-2: about 10B tokens | Right order. WebText is "the text contents of 45 million links" [C, S22]; 40 GB and about 8 million documents after cleaning [U]. Its open reproduction, OpenWebText, is "~9B tokens (9,035,582,198)" from 8,013,769 documents [C, S18] |
| Current small models: 10 to 18T tokens | Too narrow. Opened: Llama 3.2 up to 9T [C, S8]; SmolLM3 11.2T [C, S6]; OLMo 2 1B 4T [C, S2]; Olmicro 2,000 tokens per parameter, so about 0.5T to 5T [C, S4, arithmetic mine]; Apertus 15T [C, S13]. Reported: Gemma 3 2T to 6T; Qwen2.5 18T; Qwen3 36T [U]. Range: roughly 2T to 36T |
| Fine-tuning adds a domain with thousands to tens of thousands of examples | Plausible, weakly sourced. Fietje's instruction stage used about 200,000 conversations [C, S15]. Practitioner guidance found only in search summaries: 300 to 1,000 curated examples for a narrow task [U] |

One more point that shapes the picture: the amount of data needed for a given quality is not fixed. A GPT-2-small-level loss that took 10B tokens in an earlier reproduction is now reached in "under 330M tokens" by the community speedrun [C, S20]; a GPT-2-grade model that cost about $43,000 to train in 2019 now trains in about two hours on eight H100 GPUs for about $48 [C, S19].

---

## 3. Fine-tuning methods and tooling

- **Methods.** LoRA (a small set of extra weights) is the default; QLoRA is LoRA on a quantised base model; DoRA is a LoRA variant. Apple's MLX-LM supports "`lora` (default), `dora`, and `full`", and uses QLoRA when the model is quantised [C, S46]. With LoRA on a 3B model "you're only training 0.1193% of the parameters" [C, S43].
- **Hugging Face PEFT and TRL.** PEFT holds the adapter methods [C, S43]. TRL is "a comprehensive library to post-train foundation models", with supervised fine-tuning, DPO and GRPO trainers, PEFT integration and a command line [C, S44].
- **Unsloth.** Now a desktop app and a library for Windows, Linux and macOS: "LoRA, QLoRA, full fine tuning, pretraining, RL, GRPO, DPO, and FP8", with free notebooks for Gemma 3 270M, Qwen3 0.6B, Qwen3.5 0.8B to 4B, Llama 3.2 1B and 3B, and continued pretraining [C, S42]. The speed and memory claims are the vendor's.
- **Axolotl.** One YAML configuration file for the whole pipeline; actively updated to December 2026 [C, S45]. **LLaMA-Factory** is the other maintained all-in-one tool; Qwen's own README recommends Unsloth, Swift and LLaMA-Factory [C, S10, S14].
- **torchtune** is finished: "Torchtune is no longer actively maintained: torchtune development wound down in 2025" [C, S47].
- **Memory.** LLaMA-Factory's estimates for a model of x billion parameters: 4-bit QLoRA about x/2 GB, 16-bit LoRA about 2x GB, full fine-tuning in bf16 about 8x GB (7B: 6 GB, 16 GB, 60 GB) [C, S14]. A 1B to 4B model therefore fits a 12 to 24 GB consumer GPU with LoRA, or a free notebook GPU (15 GB [C, S33]) with QLoRA. On Apple silicon, LoRA on a 7B model runs on an M1 Max with 32 GB at about 250 tokens per second [C, S46].
- **Two kinds of further training.** Continued pretraining on raw text adds language or domain (Fietje: 28B Dutch tokens [C, S15]); instruction tuning on question-and-answer pairs shapes behaviour.

---

## 4. Looking inside: tooling

- **TransformerLens** is at version 4. It loads models through `TransformerBridge` ("15,000+ open source language models across 140+ architecture families"); "The legacy `HookedTransformer.from_pretrained` API was removed in TransformerLens 4.0" [C, S24]. Tutorials written before 2026 need adapting.
- **nnsight** reads and edits the internals of "any PyTorch model", locally or remotely on NDIF infrastructure [C, S29]. It is the route for architectures TransformerLens does not cover, which may include Olmicro's hybrid layers (Proposal: check before relying on it).
- **Sparse autoencoders (SAEs).** SAELens, now at version 6, trains and loads SAEs [C, S30]. `dictionary_learning` is the hackable alternative, built on nnsight, with ready dictionaries for Pythia-70M and a demonstration that "trains and evaluates 2 SAEs in ~30 minutes" [C, S31]. EleutherAI's `sparsify` trains TopK SAEs and transcoders [C, S32]. SAEBench scores SAEs on eight evaluations, one of them "Feature Absorption" [C, S61].
- **Transcoders and circuit tracing.** `circuit-tracer` builds attribution graphs from transcoder features. Transcoders exist for Gemma 2 2B, Llama 3.2 1B, Qwen3 0.6B to 14B, and Gemma 3 270M to 27B; "Working with Gemma-2 (2B) is possible with relatively limited GPU resources; Colab GPUs have 15GB of RAM" [C, S33]. Gemma Scope 2 (December 2025) is reported to give SAEs and transcoders for every layer of every Gemma 3 size [U].
- **Crosscoders** learn one dictionary across several models or checkpoints, which is the tool for comparing a model before and after fine-tuning, or across training. OpenMOSS's library supports them [C, S35].
- **Singular learning theory.** Timaeus's `devinterp` estimates the local learning coefficient, susceptibilities and Bayesian influence functions; its quickstart runs on Qwen2.5-0.5B, "GPU required" [C, S34].

---

## 5. What is already known about formation over training

Every finding in this section is [U] unless marked: the papers could not be opened. Where a repository quotes its paper, that is [C].

**Grokking.**
- Power and others (OpenAI, 2022), "Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets" [C for title and authors, S23].
- Nanda, Chan, Lieberum, Smith and Steinhardt (2023), "Progress Measures for Grokking via Mechanistic Interpretability" [C for title, S24]: the network adds modulo a prime with discrete Fourier transforms and trigonometric identities; training splits into memorisation, circuit formation and clean-up. Their abstract is reported to say grokking, "rather than being a sudden shift, arises from the gradual amplification of structured mechanisms encoded in the weights, followed by the later removal of memorizing components" [U, wording from a search summary]. **This changes the headline of the working idea:** the general algorithm does not arrive suddenly; it grows under the surface, and the sudden jump in test accuracy comes when the memorising parts are removed.
- Varma and others (2023): the generalising circuit wins because weight decay favours the circuit that needs less weight norm; they predict "ungrokking" and "semi-grokking" [U].
- Grokking is sensitive to settings. A reimplementation notes: "The results seem highly sensitive to optimizer hyperparameter selection" [C, S26b]. It occurs beyond algorithmic data, on "MNIST, IMDb movie reviews, QM9 molecules" (Liu, Michaud, Tegmark, "Omnigrok") [C, S26]. More than one algorithm can be learned for the same task (Zhong and others, "The Clock and the Pizza") [C for title, S28]. Amplifying slow gradient components speeds it up "more than ×50" (Grokfast) [C, S27]. Numerical-stability and weight-decay-regime accounts from 2025 and 2026 [U].
- In large-model pretraining: Li, Fan and Zhou (ICLR 2026) report grokking in the open OLMoE checkpoints that is "local and asynchronous", different data groups at different times [U].

**Natural-language models over training.**
- Belrose and others (2024), "Neural Networks Learn Statistics of Increasing Complexity", on the Pythia checkpoints [C for title and use of Pythia, S1, S60].
- Chen and others (2024), "Sudden Drops in the Loss": masked models acquire syntactic attention structure abruptly, in a brief window, with a steep drop in loss [U].
- Hoogland and others (Timaeus): "We show that in-context learning emerges in transformers in discrete developmental stages. These stages are associated with changes in the local geometry of the loss landscape" [C, quoted in the paper's repository, S34].
- Xu, Wang and Wang (2024–25), "Tracking the Feature Dynamics in LLM Training" [C for title and code, S36]: a chain of SAEs across Pythia checkpoints; three phases named initialisation and warm-up, emergent, convergent; features keep drifting after they form [U].
- Ge and others (ICLR 2026), "Evolution of Concepts in Language Model Pre-Training" [C for title and method, S35: "We leverage Crosscoder to track feature evolution across pre-training snapshots"]: on Pythia-160M and Pythia-6.9B most features begin to form around one point in training (about step 1,000), complex ones later [U].
- Tigges and others (2024), "Stability and Generalizability of Language Model Mechanisms Across Training and Scale", on Pythia [C for title, S1].

**Fine-tuning and new concepts** (for experiment type 3).
- Treutlein and others (2024), "Connecting the Dots": a model fine-tuned only on pairs (x, f(x)) can state the function f; reported "unreliable, particularly for smaller LLMs" [U].
- Hewitt and others (2025): "neologism learning" adds one new word to a frozen model and trains only its embedding; the model can then describe what the word means [U]. This is the nearest existing design to "add a concept and see whether it can be talked with".
- Crosscoder "model diffing" between a base and a fine-tuned model (Anthropic; Minder and others 2025) finds features specific to the fine-tuned model; the standard training loss can wrongly label shared features as new [U].

**Cautions that change the headline.**
- What an SAE reports as a feature depends on the tool: its size, its loss, its seed [U]; "feature absorption" is a known failure, with its own benchmark [C, S61].
- Formal and game settings are the cleanest. Othello-GPT, trained only to predict legal moves: "we uncover evidence of an emergent nonlinear internal representation of the board state", and interventions on it change the output [C, abstract quoted in S56]. Chess models trained on game records show the same under linear probes [C, S57]. In such settings the moves are the whole world.

---

## 6. Code and formal-language models

- **Code from scratch.** CodeParrot is "a GPT-2 model trained from scratch on Python code", 110M and 1.5B parameters, "25-30B tokens on a 16xA100 (40GB) machine which takes 1 day and 1 week" [C, S50]. DeepSeek-Coder: "trained from scratch on 2T tokens", 87% code, sizes from 1B [C, S49]. StarCoder2: 3B, 7B, 15B, 600+ programming languages, 3+ trillion tokens [C, S48]. phi-1: 1.3B, about 7B tokens of code and synthetic "textbook" data, four days on eight A100s [U]. SantaCoder 1.1B [U].
- **Current small code models** are fine-tunes of general families, not code-only: Qwen2.5-Coder (0.5B to 32B) [U], CodeGemma [C for its existence, S14], at 2B and 7B [U].
- **Proof models.** ReProver: a ByT5-small model, about 300M parameters, generating Lean 4 tactics [C, S51, S52]. `llmstep` uses "a Pythia 2.8b language model fine-tuned on LeanDojo Benchmark 4" [C, S52]: a model with a full checkpoint history, taught a formal language. DeepSeek-Prover-V1.5 and V2: 7B [C, S53]. Goedel-Prover-V2-8B: 84.6% on miniF2F at 32 attempts, Apache 2.0 [C, S54]. Kimina-Prover: distilled versions released [C, S55], reported at 0.6B and 1.7B [U]. Metamath: GPT-f (OpenAI, 2020) on a library of about 38,000 proofs [U]; no small-scale Metamath work from 2025–26 was found.
- **Synthetic formal languages.** The "Physics of Language Models" generators, including the context-free grammar set, are public [C, S58]. Tracr compiles a hand-written program into transformer weights, giving a model whose algorithm is known in advance [C, S59].

---

## 7. Recommendations: experiment type to model, data, codebase, compute

All rows are **Proposals**. Figures marked [C] are the source's own; the rest are estimates.

| # | Experiment | Model | Data | Codebase | Compute |
|---|---|---|---|---|---|
| 1 | Grokking | One-layer transformer, d_model 128, 4 heads | Addition modulo 113, 30% of pairs for training | The TransformerLens grokking notebook: 25,000 full-batch epochs, weight decay 1.0, checkpoint every 100 epochs [C, S24]; Nanda's paper code [C, S25]; Omnigrok for non-arithmetic cases [C, S26] | Any GPU, a free notebook, or a laptop; minutes per run (estimate) |
| 2a | Small natural language | 1M to 30M parameters | TinyStories | `llama2.c` (trains in PyTorch, runs the result in plain C on a laptop) [C, S21]; `delphi` for standardised training with checkpoints uploaded [C, S40]; nanochat's CPU script for a 30-minute run on an M3 Max [C, S19] | 15M to 42M: "a few hours" on four A100s [C, S21]; about a day on one 24 GB GPU (estimate) |
| 2b | Child-scale, English and Dutch | 10M to 100M parameters | BabyLM 10M and 100M words; the multilingual track for Dutch [C, S17] | BabyLM evaluation pipeline; any trainer | Hours to a day or two on one GPU (estimate) |
| 3 | Add a concept set by fine-tuning | Qwen3 1.7B or 4B (Apache 2.0, multilingual, transcoders exist) [C, S9, S33]; second choice Gemma 3 1B or 4B | A few hundred to a few thousand worked examples in an invented notation; held-out problems; a control set of the same size in the old notation | PEFT with TRL, or Unsloth; MLX-LM on a Mac [C, S42–S46] | 4 to 12 GB of GPU memory [C, S14, formula]; under an hour per run (estimate) |
| 4a | Watch formation in existing checkpoints | Pythia-70M and 160M, with the nine extra seeds [C, S1] | The Pile sample, or any text | `dictionary_learning` or SAELens for SAEs; a crosscoder across checkpoints; `devinterp` for the learning coefficient [C, S30–S35] | One GPU. Storage: 154 checkpoints of the 70M model are about 20 to 40 GB (arithmetic) |
| 4b | The same on a current, fully open model | Olmicro 275M (1,707 checkpoints across the suite) [C, S4] | Its public data | nnsight; check tool support for the hybrid layers first | One GPU for analysis; retraining needs several |
| 4c | Inside the fine-tune of row 3 | The model of row 3, before and after | — | `circuit-tracer` with existing transcoders; a crosscoder between base and fine-tuned model [C, S33, S35] | 15 GB of GPU memory for a 2B model [C, S33] |
| 5 | Code or formal language | 10M to 100M from scratch; or Pythia-2.8B fine-tuned on Lean, as `llmstep` did [C, S52] | A context-free grammar from the public generators [C, S58]; a small Python subset; Lean tactics (LeanDojo) | nanoGPT-style trainer; Tracr for a known-algorithm baseline [C, S59] | Grammar tasks: hours on one GPU (estimate). A 110M code model on real data: a day on sixteen A100s [C, S50], so scale down |

**Design points.**
- Save checkpoints on Pythia's schedule (dense early, then regular) [C, S1]; the reported formation point is early, around step 1,000 [U].
- Run several seeds. Pythia and MultiBERTs exist because single runs mislead [C, S1, S37].
- In row 3 the notation must be invented, so that it cannot be in the pretraining data; measure explanation length in tokens and accuracy on unseen cases against the control.
- Row 1 tests the working idea most directly. Measure the circuit's growth separately from test accuracy (the "progress measures"), since the two are reported to come apart.

---

## Open checks

1. Nanda and others 2023: read the abstract and section on the three phases; confirm the "rather than being a sudden shift" wording.
2. TinyStories paper: dataset size, model sizes, training cost. A 2025 paper titled "Readability ≠ Learnability" appears to question why simple text helps small models [U]; read it.
3. Children's word exposure: Gilkerson and others 2017 and the first BabyLM call for papers.
4. Whether TransformerLens 4, SAELens 6 and `circuit-tracer` support Olmicro's architecture.
5. Licences marked [U] in section 1 (OLMo, SmolLM, Gemma 3 and 4, Qwen3.5, Phi-4-mini, Ministral 3, LFM 2.5).
6. Whether the Pile, Pythia's training set, is still downloadable [U: its hosting has been disputed].
7. EuroLLM-1.7B: Dutch quality, and whether any checkpoints are published.
8. Sizes of the BabyLM Dutch data and its sources.
9. The 2025–26 feature-formation papers (Xu and others; Ge and others; Li, Fan and Zhou): methods and limits.
10. Hewitt and others on neologism learning: whether it was done on small open models.

## Blocked sources (for Jules)

Not paywalled; the hosts were outside the research session's network allowlist.

- TinyStories: https://arxiv.org/abs/2305.07759 and https://huggingface.co/datasets/roneneldan/TinyStories
- Readability ≠ Learnability: https://arxiv.org/abs/2510.13915
- BabyLM first call for papers: https://arxiv.org/abs/2301.11796 ; BabyBabelLM: https://arxiv.org/abs/2510.10159
- Gilkerson and others 2017: https://pubs.asha.org/doi/10.1044/2016_AJSLP-15-0169
- GPT-2 paper: https://d4mucfpksywv.cloudfront.net/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Power and others: https://arxiv.org/abs/2201.02177 ; Nanda and others: https://arxiv.org/abs/2301.05217 ; Varma and others: https://arxiv.org/abs/2309.02390 ; Prieto and others: https://arxiv.org/abs/2501.04697
- Li, Fan, Zhou: https://arxiv.org/abs/2506.21551
- Chen and others: https://arxiv.org/abs/2309.07311 ; Belrose and others: https://arxiv.org/abs/2402.04362
- Hoogland and others: https://arxiv.org/abs/2402.02364 ; Wang and others (refined learning coefficient): https://arxiv.org/abs/2410.02984
- Xu, Wang, Wang: https://arxiv.org/abs/2412.17626 ; Ge and others: https://arxiv.org/abs/2509.17196
- Treutlein and others: https://arxiv.org/abs/2406.14546 ; Hewitt and others: https://arxiv.org/abs/2502.07586 and https://arxiv.org/abs/2510.08506
- Minder and others: https://arxiv.org/abs/2504.02922 ; Anthropic on crosscoders (address from memory): https://transformer-circuits.pub/2024/crosscoders/index.html
- Olmicro technical report: https://allenai.org/papers/olmicro
- SmolLM3 checkpoints: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-checkpoints
- Qwen3 technical report: https://arxiv.org/abs/2505.09388 ; Qwen4 news: https://technode.com/2026/12/04/alibaba-opens-qwen4-35b-a3b-with-multimodal-input-and-million-token-context/
- Gemma model cards: https://ai.google.dev/gemma/docs/core/model_card_3 and https://ai.google.dev/gemma/docs/core/model_card_4
- Gemma Scope 2: https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior
- EuroLLM: https://huggingface.co/utter-project/EuroLLM-22B , https://arxiv.org/abs/2506.04079 , https://arxiv.org/abs/2602.05879
- GPT-NL: https://www.tno.nl/en/digital/artificial-intelligence/gpt-nl/
- phi-1: https://arxiv.org/abs/2306.11644 ; Kimina-Prover: https://arxiv.org/abs/2504.11354 ; GPT-f: https://arxiv.org/abs/2009.03393

## Placement proposal (options, not decisions)

No site page by default. This is working material for experiments not yet run.

1. **The capture on language models, small and many.** Its section on small models to train further and on data for fluency holds the from-memory figures this note checks. Option: replace them with section 2's table and section 1's model tables.
2. **The capture on new ideas needing new languages and on concept sets.** Its grokking passages say a general algorithm appears suddenly. Option: adjust to "forms gradually, shows suddenly", once open check 1 is done. The neologism-learning and "Connecting the Dots" results belong beside its "Heaviside experiment" idea.
3. **The planned site update on concepts, knowledge and understanding.** The word test here (feature, circuit; not concept) is the caution to carry over.
4. **A post, later.** Only once an experiment has been run: a report of what was seen, in the series on creativity or beside the post on generative AI.
5. **Site pages, later and optional.** The emergence subject could take one line on stagewise transitions in learning. A subject page on interpretability or on grokking would need the experiments to give the site its own angle first. No person page is proposed.

## Discard list

- Models above 8B (OLMo 3 32B, Apertus 70B, Qwen3.8, Qwen4-35B): outside the compute in view.
- torchtune: discontinued [C, S47]. GEITje: withdrawn [C, S16].
- Benchmark comparisons between small models: vendors' own numbers, no bearing on these experiments.
- GPT-NL: not open weights [U].
- The nanoGPT speedrun's current record configuration: it includes a 65B-parameter embedding table, so it is no longer a small model [C, S20].
- nanoGPT itself for new work: its author calls it "very old and deprecated" and points to nanochat [C, S18]. It remains the simplest code to read.

## Sources

All opened on 2026-12-13 as raw files under `https://raw.githubusercontent.com/`. Path given after the repository name where it is not the README.

- S1 EleutherAI/pythia
- S2 allenai/OLMo
- S3 allenai/OLMo-core, README and `src/scripts/official/OLMo3/README.md`
- S4 allenai/olmicro, README, `docs/checkpoints.md`, `docs/training.md`
- S5 huggingface/smollm, README and `text/README.md`
- S6 huggingface/blog, `smollm3.md`
- S7 huggingface/blog, `smollm.md`
- S8 meta-llama/llama-models, `models/llama3_2/MODEL_CARD.md`
- S9 QwenLM/Qwen3
- S10 QwenLM/Qwen3.5 (README now headed "Qwen3.8")
- S11 google-gemini/gemma-cookbook; google-deepmind/gemma
- S12 ibm-granite/granite-4.0-language-models
- S13 swiss-ai/apertus-tech-report
- S14 hiyouga/LLaMA-Factory (supported-models and hardware tables)
- S15 BramVanroy/fietje-2
- S16 Rijgersberg/GEITje
- S17 babylm/babylm.github.io, `index.html` and `guidelines.html`
- S18 karpathy/nanoGPT, README and `data/openwebtext/readme.md`
- S19 karpathy/nanochat, README and `runs/runcpu.sh`
- S20 KellerJordan/modded-nanogpt
- S21 karpathy/llama2.c
- S22 openai/gpt-2, `model_card.md`
- S23 openai/grok
- S24 TransformerLensOrg/TransformerLens, README and `demos/Grokking_Demo.ipynb`
- S25 mechanistic-interpretability-grokking/progress-measures-paper
- S26 KindXiaoming/Omnigrok; S26b teddykoker/grokking
- S27 ironjr/grokfast
- S28 fjzzq2002/pizza
- S29 ndif-team/nnsight
- S30 decoderesearch/SAELens
- S31 saprmarks/dictionary_learning
- S32 EleutherAI/sparsify
- S33 safety-research/circuit-tracer
- S34 timaeus-research/devinterp; timaeus-research/icl
- S35 OpenMOSS/Language-Model-SAEs
- S36 Superposition09m/SAE-Track
- S37 google-research/language, `language/multiberts/README.md`
- S38 pico-lm/pico-train; pico-lm/pico-analyze
- S39 noanabeshima/tinymodel
- S40 delphi-suite/delphi
- S41 LLM360/amber-train
- S42 unslothai/unsloth; unslothai/notebooks
- S43 huggingface/peft
- S44 huggingface/trl
- S45 axolotl-ai-cloud/axolotl
- S46 ml-explore/mlx-lm, README and `mlx_lm/LORA.md`
- S47 pytorch/torchtune
- S48 bigcode-project/starcoder2
- S49 deepseek-ai/DeepSeek-Coder
- S50 huggingface/transformers-research-projects, `codeparrot/README.md`
- S51 lean-dojo/ReProver
- S52 wellecks/llmstep
- S53 deepseek-ai/DeepSeek-Prover-V1.5; deepseek-ai/DeepSeek-Prover-V2
- S54 Goedel-LM/Goedel-Prover-V2
- S55 MoonshotAI/Kimina-Prover-Preview
- S56 likenneth/othello_world
- S57 adamkarvonen/chess_llm_interpretability
- S58 facebookresearch/PhysicsLM4
- S59 google-deepmind/tracr
- S60 EleutherAI/features-across-time
- S61 adamkarvonen/SAEBench
