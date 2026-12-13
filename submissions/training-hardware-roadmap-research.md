# Training hardware from second-hand parts: a roadmap by mode of training — research note (2026-12-13)

Verification round 2026-12-13 (arXiv, Hugging Face, OpenReview opened): 1 item upgraded, 0 corrected.

What it takes to run small-model experiments at home, from toy from-scratch training to (possibly) pretraining a 1B-parameter model, using second-hand equipment bought in Europe; what each power level costs in late 2026; and when renting is the better answer.

**Marks.**
- **[C]** checked against a source opened on 2026-12-13, named by the key in the source list below. Pages were read through a fetch-and-extract tool, so quoted wording is as the tool returned it; a page that will be quoted in public should be re-read in a browser.
- **[U]** unverified: a search-result summary (the site and its date are named), memory, or my own arithmetic (marked "est."). Most price pages could not be opened from this session (see Blocked sources), so **every price below is [U]**. Several of the price trackers are commercial or auto-generated sites that disagree with each other; treat prices as bands, and check sold listings on the day.

**Conventions.** Prices are in the currency the source reports: EUR where a European figure was found, USD (US eBay) otherwise; each says which and carries its date. EUR/USD was about 1.085 in early December 2026 (ECB-based history at poundsterlinglive.com, to 7 Dec) [U], so $1 ≈ €0.92; European street prices for used parts are usually not a straight conversion. "3090-hour" means one hour of one RTX 3090 at full load.

**Sources opened (all 2026-12-13).**
- PT-2.15, PT-2.11 — PyTorch release notes: https://github.com/pytorch/pytorch/releases/tag/v2.15.0 , https://github.com/pytorch/pytorch/releases/tag/v2.11.0 (the release list, https://github.com/pytorch/pytorch/releases , gives 2.15.0 as 28 Oct; the year is not printed and is taken as 2026)
- FA — FlashAttention README: https://github.com/Dao-AILab/flash-attention
- BNB — bitsandbytes README: https://github.com/bitsandbytes-foundation/bitsandbytes
- TINYSTORIES — Eldan and Li, "TinyStories: How Small Can Language Models Be and Still Speak Coherent English?", arXiv 2305.07759, PDF at https://arxiv.org/pdf/2305.07759 (opened in the verification round)
- NANOGPT — https://github.com/karpathy/nanoGPT ; NANOCHAT — https://github.com/karpathy/nanochat ; LLAMA2C — https://github.com/karpathy/llama2.c ; LLMC — https://github.com/karpathy/llm.c/discussions/481 ; MODDED — https://github.com/KellerJordan/modded-nanogpt
- QLORA — https://github.com/artidoro/qlora ; UNSLOTH — https://github.com/unslothai/unsloth ; MLX-LORA — https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md ; SPARSIFY — https://github.com/EleutherAI/sparsify
- THEROCK — https://github.com/ROCm/TheRock/blob/main/SUPPORTED_GPUS.md ; ROCM — https://github.com/ROCm/ROCm ; IPEX — https://github.com/intel/intel-extension-for-pytorch
- MEMTEST — https://github.com/GpuZelenograd/memtest_vulkan ; GPUBURN — https://github.com/wilicc/gpu-burn
- Wikipedia (English): W-30, W-40, W-50 — GeForce RTX 30 / 40 / 50 series; W-TESLA — Nvidia Tesla; W-QUADRO — Quadro; W-CUDA — CUDA; W-DGX — Nvidia DGX; W-MAC — Mac Studio; W-MEM — "2024–present global memory supply shortage" (last edited 6 Dec 2026).

---

## Headline findings

1. **The second-hand market is at a peak.** A memory shortage that began in September 2025 has raised DRAM and NAND prices by "200–400%" [C: W-MEM], and graphics cards have followed. A used RTX 3090, the standard home training card, sold for a median of about €1,260 in Germany over the 90 days to November 2026 (pcprice.watch), against a low of €477 in March 2025 (bestvaluegpu.com, EU series) [U]. Memory makers forecast the shortage lasting to 2028–2030; Acer's chief executive said in September 2026 that prices would begin to fall in late 2027 [C: W-MEM]. Anything bought now is bought near the top.
2. **Modes 1 to 3 are home work; modes 4 and 5 are mostly rented work.** One 12 GB card covers toy training, TinyStories-scale models and QLoRA on small fluent models. One 24 GB card covers everything up to full fine-tuning of a 1B model. Above that the need is for 48–80 GB on a single card, which costs about $5,000 used (RTX A6000) and up [U], against well under $2 an hour rented.
3. **At late-2026 prices, owning a 3090 is justified by convenience, not by cost.** A 3090 rents for about $0.20 an hour on the marketplaces [U]; running one at home costs €0.13–0.16 an hour in electricity alone (est.) [U]. Ownership pays in money only against "secure" or European cloud rates, or if the card resells well.
4. **Do not buy below the software floor.** PyTorch 2.15 (28 October 2026) supports NVIDIA cards from Turing upward only: "Maxwell, Pascal and Volta GPUs and hosts with a CUDA 12.x driver should stay on 2.14" [C: PT-2.15]. The cheap server cards (Tesla P40, V100) are frozen on old software. Full current features (bf16, FlashAttention-2) start at Ampere: "bf16 requires Ampere, Ada, or Hopper GPUs" [C: FA].
5. **Pretraining a 1B model from scratch at home is possible but slow:** one to three weeks of a 3090 per run (est.) [U], against a few hours and roughly €80–200 on rented data-centre cards (est.) [U]. Realistic as a single patient run; not as a way of iterating.
6. **Buy the base machine with its memory already in it.** New DDR5 is the most inflated part of a build (cheapest 64 GB DDR5-6000 kit €1,080 on 7 Dec 2026, pcgameshardware.de) [U]; ex-corporate workstations sold with 64–128 GB of DDR4 ECC fitted avoid that bill.

---

## 1. The modes and what each needs

Rule of thumb used for run times: training cost scales with parameters × tokens seen. The anchor is a measured run: a 124M GPT-2 on 10 billion tokens takes "~90 minutes" on "one 8X A100 80GB SXM node", cost "about $20"; on one GPU "it would just take proportionally longer (e.g. ~4-24 hours depending on the GPU)"; a commenter puts 24 hours at "just over one RTX 3090" [C: LLMC]. So 12 A100-hours ≈ roughly 18–24 3090-hours (est.) [U]. Relative speeds assumed: RTX 4090 = 1.3–1.9 × a 3090 in mixed-precision training (Lambda benchmark, as summarised in search) [U]; A100 ≈ 1.5–2 × a 3090, H100 ≈ 3–4 × a 3090, RTX 3060 ≈ 0.3–0.4 × a 3090 (est., from memory) [U].

| Mode | Minimum | Comfortable | Rough run times | Buy or build |
|---|---|---|---|---|
| **1. Toy from-scratch** (grokking, tiny transformers; thousands to a few million parameters) | Any laptop CPU, 8–16 GB RAM [U] | Any CUDA card from Turing up with 6–12 GB, or Apple silicon [U] | Seconds to tens of minutes per run on a GPU; a grokking run of tens of thousands of full-batch steps takes minutes on a GPU, up to an hour or so on a CPU (est.) [U]. nanoGPT's character-level Shakespeare model (6 layers, 384 channels): "about 3 minutes" on one A100; a cut-down 4-layer version on a CPU "still runs in about ~3 minutes" [C: NANOGPT] | Nothing to buy. Existing computer, or a free notebook tier |
| **2. Small from-scratch language models** (a few million to ~150M parameters; 10M–1B tokens) | 12 GB card (RTX 3060 12GB), 32 GB RAM, 500 GB SSD [U] | 24 GB card (RTX 3090), 64 GB RAM, 2 TB NVMe, 6–8 CPU cores for data loading [U] | TinyStories models: the paper's models range "between roughly 1M and 35M parameters", and "All of the models can be trained on a single V100 GPU within at most 30 hours" [C: TINYSTORIES, §4 p. 6]; llama2.c's 15M and 42M models "trained in a few hours" and the 110M "took around 24 hours" on "4X A100 40GB" [C: LLAMA2C] (unoptimised long runs). On a 3090: under an hour to a few hours for ≤50M; BabyLM-size data (100M words, ~10 epochs) on a ~100M model about 2–3 hours; 124M on 10B tokens about a day; on a 3060 three times longer (est.) [U]. Recipe matters more than hardware: the modded-nanogpt speedrun reaches the same loss with "under 330M tokens" instead of 10B, in under 40 seconds on 8×H100 (record 0.665 minutes, 30 Aug 2026) [C: MODDED], which is roughly 20–40 minutes on one 3090 if the recipe is scaled down to fit (est.) [U] | Stage 1 card to start; stage 2 card for comfort |
| **3. Fine-tuning fluent small models with LoRA/QLoRA (0.5B–8B); inference and interpretability** | 12 GB card; QLoRA on a 7–8B model in 4-bit is reported at about 8 GB at batch size 1 (Modal 2024, Spheron 2026; a forum report of ~7.6 GB peak on an 8 GB card) [U]. The QLoRA authors: "Works with free GPUs for 7B and 13B models" [C: QLORA]. 32 GB RAM | 24 GB card: longer sequences, larger batches, and an 8B model held in bf16 (about 16 GB of weights, est.) for activation work [U]. 64 GB RAM, 2 TB NVMe | A few thousand to tens of thousands of examples: about half an hour to several hours on a 3090 (est.) [U]. Sparse autoencoders: the sparsify library "does not cache activations on disk, but rather computes them on-the-fly"; its default dataset is for SmolLM2-135M; all-layer training on Llama 3 8B "requires no more than 48GB of memory per GPU on an 8 GPU node" [C: SPARSIFY]. One-layer SAEs on models up to about 2B fit a 24 GB card (est.) [U]. Cached activations are the storage hog: one layer of a 2,304-wide model over 100M tokens is about 0.5 TB in fp16 (est.) [U] | Stage 1 card works; stage 2 card is the comfortable level. A used 64 GB Apple-silicon Mac is the quiet alternative (section 3) |
| **4. Full fine-tuning / continued pretraining of 1–3B models; larger SAEs; longer runs** | 24 GB card for a 1B model: plain AdamW needs roughly 16 bytes per parameter before activations, so ~16 GB (est.) [U]. A 3B model needs ~48 GB, or squeezing (8-bit optimiser, gradient checkpointing, bf16 weights) to get near 24 GB (est.) [U]. 64 GB RAM | A single 48–80 GB card (RTX A6000, A100 80GB, H100): rented. Two 24 GB cards double throughput but do not give one model 48 GB under ordinary data-parallel training [U] | Continued pretraining of a 1B model on 1B tokens: about 15–20 3090-hours (est.) [U]. For scale, full fine-tuning of a 7–8B model is put at ~88 GB at batch 1 (Spheron guide, 2026) [U] | 1B: stage 2 card. 3B and up: rent an A100 80GB or H100 by the hour |
| **5. Pretraining ~1B from scratch on billions of tokens** | One 24 GB card and patience; the model with optimiser state fills most of 24 GB, so small batches with gradient accumulation (est.) [U] | 8×H100 node, rented | 1B on 10B tokens ≈ 100 A100-hours ≈ 150–200 3090-hours, i.e. 6–8 days on one 3090; 30B tokens, about three weeks (est., scaled from LLMC) [U]. Measured relatives: a 350M model on 30B tokens took "14 hours" on 8×A100, "$14/hr => 14 X 14 ~= $200" [C: LLMC]; nanochat trains a GPT-2-grade chat model "for only $48 (~2 hours of 8XH100 GPU node)", best leaderboard time 1.65 hours (14 Mar 2026), and on one GPU "you'll have to wait 8 times longer" [C: NANOCHAT]; scaling the speedrun "to 1.5B parameters" gave GPT-2-XL-level HellaSwag for "$233 instead of $576" [C: MODDED] | Rent for anything iterative; at home only as a one-off run on a stage 2 or 3 machine |

Software notes that set the spec:
- Current PyTorch: default wheel CUDA 13.2, "cu126 and cu130 are no longer built", minimum Turing (sm_75), NVIDIA driver 580 or newer, Python 3.11 minimum [C: PT-2.15].
- FlashAttention-2 needs "Ampere, Ada, or Hopper GPUs (e.g., A100, RTX 3090, RTX 4090, H100)" and Linux ("Might work for Windows"); FlashAttention-3 needs H100/H800 [C: FA]. PyTorch's own FlashAttention path in `scaled_dot_product_attention` covers Ampere and newer [C: PT-2.15].
- bitsandbytes (4-bit QLoRA, 8-bit optimisers): NVIDIA "SM60+ minimum, SM75+ recommended"; AMD RDNA 3/4 and Intel Arc A/B-series listed as supported; on Apple Metal 4-bit is supported and 8-bit optimisers are "planned" [C: BNB].
- Unsloth lists "LoRA, QLoRA, full fine tuning, pretraining" and "Multi GPU setups, NVIDIA, AMD, Intel GPUs, CPUs" [C: UNSLOTH].
- Linux (an Ubuntu LTS) is the path of least resistance for all of the above [U].

---

## 2. Hardware options

### Graphics cards

Specifications are [C] from the Wikipedia tables named; prices are [U] search summaries with site and date. "Not found" means no late-2026 figure turned up.

| Card | Memory, power, standing | Late-2026 second-hand price | Value for training |
|---|---|---|---|
| **RTX 3060 12GB** | 12 GB GDDR6, 170 W, 360 GB/s [C: W-30]; Ampere, so bf16 and FlashAttention-2 [C: FA] | US eBay sold median $330 (range $310–350; 17–26 Nov 2026; tracker via search) [U]; eBay.de asking €213–280 (undated listings) [U]; back on sale new, from €333 in Germany (pcgameshardware.de, 2026) [U] | The entry card. Slow (about a third of a 3090, est. [U]) but current, cool and quiet |
| **RTX 4060 Ti 16GB** | 16 GB, 165 W [C: W-40] | US $377–497 used (two trackers, Aug 2026) [U] | The cheapest current 16 GB; 3060-class speed (runaihome.com, 2026) [U] |
| **RTX 3080 12GB / 3080 Ti** | 12 GB; Ampere [U] | US $482–610 / about $600 (Nov 2026 trackers) [U] | Faster than a 3060, same memory ceiling; no NVLink [C: W-30] |
| **RTX 3090 24GB** | 24 GB GDDR6X, 350 W, 936 GB/s; "Only the RTX 3090 and RTX 3090 Ti support 2-way NVLink" [C: W-30]; compute capability 8.6 [C: W-CUDA] | Germany: sold median €1,260 over 90 days (237 eBay sales; pcprice.watch, Nov 2026); EU series €1,429 (bestvaluegpu.com, Nov 2026); typical German asking €1,550 (gpuhound.com, Nov 2026). US: sold median $1,600–1,650 (three trackers, Nov 2026). Offers "from €539 delivered" ship from China [U] | The workhorse: the cheapest route to 24 GB with the full current software stack. Memory runs hot (see section 4) |
| **RTX 3090 Ti** | 450 W, 1,008 GB/s, NVLink [C: W-30] | Not found | As the 3090, hotter |
| **RTX 4090 24GB** | 24 GB, 450 W, "No NVLink support"; 12VHPWR connector melting reports [C: W-40] | US sold median about $3,295 (13 Nov 2026, 37 sales; soldcomps.io); Germany median €2,104 on Kleinanzeigen and eBay (tech-insider.org, Aug 2026) [U] | 1.3–1.9 × a 3090 [U] for 1.7–2 × the price and the same memory. Poor value now |
| **RTX 5090 32GB** | 32 GB GDDR7, 575 W; connector melting reports; supply disrupted in Oct–Nov 2026, reappearing "at about three times MSRP" [C: W-50] | New from about €7,220 (Geizhals, 6 Dec 2026, via search); used US $5,660–6,300 (Nov 2026) [U] | Ruled out at this price |
| **RTX 4080 / 4070 Ti Super 16GB** | 16 GB [U] | US about $1,124–1,300 / $1,250 (Nov 2026) [U] | Dearer per GB than a 3090 |
| **RTX A4000 16GB** | 16 GB, 140 W [C: W-QUADRO]; single-slot blower [U] | One refurbished listing at $800 (undated) [U] | Compact and cool; a 4060 Ti 16GB is cheaper |
| **RTX A5000 24GB** | 24 GB, 230 W, NVLink 3.0 [C: W-QUADRO]; blower [U] | Not found | A cooler 3090 substitute if priced at or below one |
| **RTX A6000 48GB** | 48 GB, 300 W, NVLink 3.0 [C: W-QUADRO] | US asking about $5,000 (middle half $4,800–5,225; gpudojo.com, Apr 2026) [U] | The only "home" 48 GB card with current software; about 6,000 hours of rented A100 for the same money (est.) [U] |
| **RTX 6000 Ada 48GB** | 300 W [C: W-QUADRO]; 48 GB [U] | Not found | Above the A6000 |
| **Tesla P40 24GB** | Pascal, 24 GB GDDR5, 250 W, 345.6 GB/s [C: W-TESLA]; passive, needs ducted airflow; no fast half precision [U] | US $150–250 (guides, 2026; one snapshot $175 in Feb 2026) [U] | Dead end for training: no PyTorch 2.15 [C: PT-2.15], driver branch 580 is its last (Tom's Hardware and others, 2025) [U] |
| **Tesla V100 16/32GB** | Volta, HBM2 at 900 GB/s, 250–300 W; PCIe and SXM forms [C: W-TESLA]; FlashAttention's "bf16 requires Ampere, Ada, or Hopper GPUs" [C: FA]; fp16 only, no native bf16 [U] | 32 GB PCIe US $650–910 (Sep 2026 guides); SXM2 module with a PCIe adapter board about $200 all in (Tom's Hardware, 2026) [U] | Cheap memory on frozen software: "Volta GPUs … should stay on 2.14" [C: PT-2.15]. Tolerable for modes 1–2 with a pinned environment; not a base for a roadmap. SXM modules need an adapter board and custom cooling [U] |
| **Tesla T4 16GB** | Turing, 70 W, 320 GB/s [C: W-TESLA] | Not found | Still supported (Turing is the floor) but slow and passive |
| **A100 40/80GB** | Ampere, HBM2 at 1,555 GB/s, 250 W (PCIe) [C: W-TESLA]; passive [U] | 80 GB PCIe US asking $12,250–19,000; SXM4 modules $7,000–10,250 (eBay listings via search, undated) [U] | Rent, do not buy |
| **A40 48GB** | Ampere, 48 GB, 300 W, 695.8 GB/s [C: W-TESLA]; passive [U] | Not found | An A6000 without fans; only with server airflow |
| **Radeon RX 7900 XTX 24GB** | 24 GB [U]; gfx110X "release ready" on Linux and Windows [C: THEROCK] | US $800–975 used (Jul–Oct 2026; resaleprices.com, eBay log); up 27% in six weeks (TweakTown, 2026) [U] | 24 GB at about 60% of a 3090's price; see ROCm below |
| **Radeon AI Pro R9700 32GB** | RDNA 4, gfx120X release-ready [C: THEROCK] | Launched at $1,299 (Oct 2025); current price not found [U] | New, with warranty; worth pricing against a used 3090 |
| **Instinct MI50 / MI60** | gfx906: "Build Passing" only [C: THEROCK]; PyTorch 2.15 dropped "the gfx900 and gfx906 kernels" [C: PT-2.15] | 32 GB MI50 about €220 shipped (pasqualepillitteri.it, 2026) [U] | Avoid for training |
| **Instinct MI100 32GB** | gfx908: release-ready on Linux [C: THEROCK]; supported by bitsandbytes [C: BNB]; passive [U] | Not found | The one old AMD server card still on the supported list; unpriced |
| **Intel Arc Pro B60 24GB / B70 32GB** | PyTorch ships XPU wheels [C: PT-2.15]; bitsandbytes supports Arc A/B-series [C: BNB]; Intel's extension for PyTorch "was archived by the owner on Mar 30, 2026" [C: IPEX] | B60 about $500–660 new (launch reports and one retailer listing); B70 launched at $949, later listed up to $2,399 (Notebookcheck, 2026) [U] | Cheapest new 24 GB; thin training ecosystem, no FlashAttention package [U]. Experimental |

**AMD ROCm, late 2026.** Much better than its reputation. PyTorch 2.15 ships "ROCm 7.14 and 10.0" wheels [C: PT-2.15]; RDNA 3 and RDNA 4 Radeons are release-ready on Linux and Windows [C: THEROCK]; FlashAttention has ROCm backends covering "MI200x, MI250x, MI300x, MI355x, and RDNA 3/4 GPUs" [C: FA]; bitsandbytes supports them [C: BNB]. The main ROCm repository says it "will be deprecated soon" in favour of TheRock [C: ROCM], so documentation is in motion. Reported residue: new attention variants and bf16 operator coverage lag, and Radeon is "usually one PyTorch release behind" (dev.to analyses, 2026) [U]. Reasonable as a budget 24 GB card for someone willing to debug; interpretability libraries assume CUDA first [U].

**Pitfalls.**
- *Ex-mining cards.* Reported consensus: present condition matters more than history; steady mining load is gentler than gaming heat cycles, and fans and thermal pads are the wear points (PCWorld, Tom's Hardware, buying guides) [U].
- *3090 memory heat.* GDDR6X memory junction should stay under about 100 °C at full load; above that the thermal pads are worn; a re-pad is about $30 and an hour (buying guides, 2026) [U]. Training loads memory harder than gaming.
- *Passive server cards* (P40, V100, A100, A40, T4, MI-series) have no fans: they need server airflow or a ducted blower, and are loud (Tom's Hardware: a V100 build "as loud as a lawnmower") [U].
- *SXM modules* are not PCIe cards: they need an adapter board and their own cooling [U].
- *Old architectures.* Pascal and Volta are frozen at PyTorch 2.14 [C: PT-2.15]; Turing is the floor today and so the next to go [U].
- *Connectors.* 4090 and 5090 power connectors have a melting record [C: W-40, W-50]; seat fully and do not bend near the plug [U].
- *NVLink* exists only on the 3090/3090 Ti [C: W-30] and A5000/A6000 [C: W-QUADRO] of the cards above; ordinary multi-GPU training in PyTorch does not need it [U].
- *Reworked cards from China* (blower "Turbo" 3090s, memory-upgraded cards) are cheap, unwarrantied and of mixed quality [U].

---

## 3. Platforms

**Sizing rules (from memory and arithmetic, all [U]).** System RAM at least equal to total VRAM, comfortably double (64 GB for one 24 GB card). Eight PCIe lanes per card (x8, Gen3 or better) is enough for training; x1 mining risers are not. Power supply: card TDPs plus about 150–250 W for the rest, plus 20–30% headroom: 650 W for a 3060 build, 850 W for one 3090, 1,300–1,600 W for two (or cap each 3090 at about 280 W for a small loss in speed). A European 230 V, 16 A circuit carries about 3.6 kW, so two cards are no wiring problem. Two open-air 3090s need an empty slot between them or one blower card; a tower under load is clearly audible in the same room.

**Memory and storage prices.** DDR5: cheapest 64 GB DDR5-6000 kit €1,080 (7 Dec 2026, pcgameshardware.de); about $949 in the US (23 Nov 2026). DDR4: a 64 GB 3200 kit $454 (Nov 2026). Used 32 GB DDR4 ECC registered modules: $86–215 asking on US eBay, up to $420 for fast ones (undated). NVMe: 2 TB about $200–310 (Nov–Dec 2026 trackers) [U]. Hence the rule: buy DDR4 platforms, with the memory included.

**Bases.**
- *An existing desktop* with a free x16 slot and a 650 W supply takes a 3060 or 4060 Ti directly [U].
- *Ex-corporate single-socket workstations* (HP Z4 G4, Dell Precision 5820, Lenovo P520; Xeon W, 48 lanes, quad-channel DDR4 ECC) [U]: HP Z4 G4 about $590–680 renewed (computingforgeeks.com, Oct 2026); one Z4 G4 with 128 GB at $661 asking (US eBay) [U]. The sweet spot for one or two cards. Check: supply wattage and the maker's own GPU power leads, card length and width, slot spacing [U].
- *Dual-socket towers* (Dell Precision 7920, HP Z8 G4, Lenovo P920): 7920 with two Gold 6136 about $1,290; with two Silver 4114 and 128 GB about $1,600 (same guide, Oct 2026) [U]. Much memory and many slots, but 195 W at idle was measured on a 7920 with two Platinum chips and one card, and a single-CPU unit loses the slots and memory channels of the empty socket (same guide) [U].
- *Threadripper Pro and EPYC* (Lenovo P620; EPYC 7002/7003 on a Supermicro H12SSL; 128 lanes, seven or so full slots) [U]: P620 from about $1,160 (3945WX) to $2,200–3,960 (3995WX, 128–256 GB) asking on US eBay (2026) [U]. The base for three or four cards; more than this roadmap needs.
- European prices for these bases were not found; expect roughly the dollar figure in euros or more (est.) [U].

**Apple silicon.** A used Mac Studio is a complete, silent, low-power machine with a large single memory pool: M1 Max 32–64 GB, M1 Ultra 64–128 GB (2022); M2 Max 32–96 GB, M2 Ultra 64–192 GB (2023) [C: W-MAC]. Prices (US): M1 Ultra 64 GB sold about $1,650–1,676 (2025); M2 Max 64 GB $1,799 (refurbished sale, May 2026); M2 Ultra 64 GB asking $2,000–2,850 (2026) [U]. With MLX: "Currently supported fine-tuning types are `lora` (default), `dora`, and `full`", QLoRA when the model is quantised, and a 32 GB example on Mistral-7B that "runs at about 250 tokens-per-second" on an M1 Max [C: MLX-LORA]. PyTorch's MPS backend "now requires macOS 15 (Sequoia) or newer" [C: PT-2.15]. Good for mode 1, LoRA fine-tuning and inference or interpretability on models that would not fit a 24 GB card; weak for from-scratch throughput, and CUDA-first tooling arrives late or not at all (comparison guides, 2026) [U]. A sound second route for mode 3; not an upgrade path.

**NVIDIA DGX Spark (GB10).** 128 GB of unified memory on an Arm system [C: W-DGX]; CUDA runs natively [U]. Price: $3,999 at launch, $4,699 from February 2026 "due to memory supply constraints" (NVIDIA forum notice via search), and reported at $6,950 for the 128 GB model with a new 64 GB model at $4,999 (ServeTheHome, hwbusters, Oct 2026) [U]. NVIDIA's own figure for full fine-tuning of Llama 3.2 3B is about 82,700 tokens per second (vendor blog via search) [U]. It holds models no 24 GB card can, at modest speed. Not a second-hand item yet, and at this price rented A100 hours go further.

**AMD Strix Halo mini PCs** (Ryzen AI Max+ 395, up to 128 GB shared). Framework Desktop 128 GB: $1,999 at launch, $2,459 from January 2026, $3,449 by September 2026 (Notebookcheck, Phoronix) [U]. The chip's gfx115X target is release-ready in ROCm [C: THEROCK], but reviews report runtime errors and slower fine-tuning than the Spark (The Register, Dec 2025; Framework forum) [U]. An inference machine; not recommended for training.

---

## 4. Buying second-hand in Europe

**Where** (from memory unless a source is named; all [U]).
- *Private sale, cheapest, no guarantee:* Kleinanzeigen (DE), Marktplaats (NL), 2dehands (BE), Leboncoin (FR), Wallapop (ES), Subito (IT), OLX and Allegro (PL), Willhaben (AT), Ricardo (CH); forum marketplaces with reputation systems: Tweakers Vraag & Aanbod (NL), Hardwareluxx and ComputerBase (DE).
- *eBay* (.de, .fr, .it, .es, .nl): buyer protection, and sold listings are visible, which makes it the best price reference.
- *Refurbishers with invoice and warranty* (found by search, stock not checked): servershop24.de (workstations, including Lenovo P620), GEKKO Computer (Berlin; leasing returns "sold with a new warranty"), Servermall (warehouse in Vilnius, ships EU-wide), server-parts.eu (GPU servers and enterprise cards), Epoka (Denmark), Bargain Hardware (UK; import VAT and duty apply into the EU). Also retailer returns ("B-Ware", outlet) and Amazon's resale section.

**Legal position** (search summaries of Directive (EU) 2019/771 and Luxembourg's official guidance; not opened) [U]. From a trader: a two-year legal guarantee, which for second-hand goods may be shortened by agreement where national law allows, but "shall not be less than one year"; a defect appearing within a year is presumed to have been there at delivery. From a private seller: no legal guarantee. Distance purchases from a trader carry a 14-day right of withdrawal (Directive 2011/83/EU; from memory) [U]. A trader's price premium on a €1,300 card buys real cover.

**What to check.**
- Before paying: photos of the actual card with serial number; proof of purchase; whether the cooler has been opened or re-padded; mining or round-the-clock history [U]. Price far under the market means a scam or a reworked card [U].
- On receipt, within the return window:
  - Video memory: memtest_vulkan, a "cross-platform tool that stress-tests video memory"; the page advises at least 6 minutes because errors can appear as the card heats, and "If some errors are reported by memtest_vulkan - the PC has hardware problems" [C: MEMTEST].
  - Sustained load: gpu-burn, a multi-GPU CUDA stress test run as `gpu_burn [OPTIONS] [TIME]`, for example `./gpu_burn -m 50% 3600`, with `-tc` to use tensor cores [C: GPUBURN]; an hour, watching temperatures [U].
  - Temperatures: core and, on a 3090, memory junction under about 100 °C (HWiNFO on Windows shows it) [U]; fans spin without rattle [U].
  - Then a real job: an hour of actual mixed-precision training; watch for NaNs, crashes and "Xid" errors in the kernel log [U].
- Pay by a method with buyer protection, or collect in person and test on the spot [U].

**Resale value.** The 3090's EU used price went from a low of €477 (8 Mar 2025) to a peak of €1,523 (12 Sep 2026) (bestvaluegpu.com via search) [U]; a card bought in 2025 has more than doubled. The reverse risk now applies: if the shortage eases on the Acer timetable (late 2027) rather than the memory makers' (2028–2030) [C: W-MEM], a card bought at €1,300 could lose half its value in two years (est.) [U]. Cards with current software support and 24 GB hold value best; frozen-software cards (P40, V100, MI50) are the likeliest to drop [U].

---

## 5. Running costs against renting

**Electricity.** EU household average €0.28 per kWh in the first half of 2026; Ireland €0.39, Germany and Belgium €0.36, Hungary lowest at €0.114 (Eurostat, as reported by Euronews, EU Reporter and others, Nov 2026) [U]. Draw at the wall, est. [U]: 3060 build about 0.25 kW; one 3090 about 0.45 kW; two 3090s about 0.85 kW.

| Run (est.) [U] | Machine | Hours | kWh | Cost at €0.28 | Cost at €0.36 |
|---|---|---|---|---|---|
| Mode 1: an evening of grokking runs | 3060 | 3 | 0.75 | €0.20 | €0.30 |
| Mode 2: TinyStories 30M model | 3060 | 5 | 1.3 | €0.35 | €0.45 |
| Mode 2: 124M on 10B tokens | 3090 | 24 | 11 | €3 | €4 |
| Mode 3: QLoRA on an 8B model | 3090 | 3 | 1.4 | €0.40 | €0.50 |
| Mode 4: 1B model, 1B tokens | 3090 | 18 | 8 | €2.30 | €2.90 |
| Mode 5: 1B model, 10B tokens | 3090 | 175 | 79 | €22 | €28 |
| A year at 4 hours a day | 3090 | 1,460 | 657 | €184 | €237 |

**Rental prices, per GPU-hour, USD** (all [U]: search summaries; provider pages could not be opened).

| GPU | Marketplace | Managed |
|---|---|---|
| RTX 3090 | Vast.ai floor $0.09, median $0.20 (16 Nov 2026, markaicode.com); RunPod community $0.22 (RunPod page via search; tracker dated Aug 2026) | RunPod secure $0.50 |
| RTX 4090 | Vast.ai floor $0.27, median $0.50 (16 Nov 2026); RunPod community $0.34 | RunPod secure $0.69 |
| A100 | Vast.ai A100 SXM4 from $0.40, median $0.84 (2026); RunPod community from $1.19–1.39 | RunPod secure $1.79–2.19 (pages disagree); Verda (formerly DataCrunch, Finland) A100 80GB $1.79 (Aug 2026); Lambda A100 40GB $1.99 |
| H100 | Vast.ai floor $1.73, median $1.93 (16 Nov 2026); RunPod community from $1.99–2.69 | RunPod secure $2.89–4.39; Lambda $3.99–4.89; Verda $3.25 (Aug 2026) rising to $4.75–4.84 (late Oct–early Nov 2026) |
| European dedicated | — | Hetzner GEX44 (RTX 4000 SFF Ada, 20 GB) €232.30 a month plus €114 setup; GEX131 (RTX PRO 6000 Blackwell, 96 GB) €2,297.30 a month plus €1,149 setup; prices for orders from 15 June 2026 (Hetzner price-adjustment page via search) |

Marketplace machines are other people's hardware: cheaper, interruptible, uneven; storage and idle time are billed too [U]. Free tiers: Kaggle about 30 GPU-hours a week on T4s with 12-hour sessions; Colab free tier unquantified (aggregator pages, 2026) [U]: enough for mode 1 and small mode 2 runs.

**Break-even for one 3090** (est.) [U]. Home marginal cost: 0.45 kW × €0.28–0.36 = €0.13–0.16 an hour. Rented: €0.18 (Vast.ai median) to €0.46 (RunPod secure) an hour.

| Compared with | Saving per hour at home | Hours to recover €1,300 outright | Hours to recover a €450 loss (card resold at about two thirds) |
|---|---|---|---|
| Marketplace 3090, €0.18–0.20 | €0.02–0.07 | 19,000 and up (over two years non-stop); at German electricity prices, effectively never | 6,500 and up |
| Secure-cloud 3090, €0.46 | €0.30–0.33 | about 4,000–4,300 (six months non-stop; three years at 4 hours a day) | about 1,400–1,500 (a year at 4 hours a day) |

The same sum for mode 5: a 1B-on-10B-tokens run costs about €22–28 of electricity at home against roughly €80–200 rented (100 A100-hours at $0.84–2.19) (est.) [U]; the card pays for itself after 8 to 25 such runs, each a week long.

**Reading.** On marginal cost a home 3090 barely beats a marketplace rental in late 2026, because the card costs double what it did and electricity is close to the rental price. What ownership buys is something else: a machine that is always there, no upload-and-setup tax per session, no interruptions, interactive interpretability work without a meter running, and data that stays at home [U]. That case is strongest for modes 1–3, where sessions are short, frequent and exploratory, and weakest for modes 4–5, where runs are long, planned and memory-bound. The cheap 12 GB stage is worth owning on any reading: €250–350 is the price of 1,500 marketplace hours, and it removes the friction from daily work (est.) [U].

---

## 6. Staged roadmap

Budgets are late-2026 European estimates built from the figures above [U]. Each stage keeps what came before.

| Stage | Budget | Get | Covers | Carries forward |
|---|---|---|---|---|
| **0. Measure first** | €0–50 | The computer already owned; a free notebook tier; €20–50 of rented 3090 time (100–250 hours) to run each intended experiment once and record memory and hours | Mode 1 in full; samples of modes 2–3 | The code, and real numbers in place of this note's estimates |
| **1. Entry** | €250–450 for the card; €850–1,750 if a base and a 2 TB drive are needed too | RTX 3060 12GB (used €210–350, or new from €333 with warranty) or a 4060 Ti 16GB if under about €450. Base, if needed: ex-corporate Xeon W workstation with 64 GB or more DDR4 fitted, two spaced x16 slots, 850–1,000 W supply (about €600–1,000), 2 TB NVMe (about €200–290) | Mode 1; mode 2 up to about 50M parameters in hours and 124M in days; mode 3 QLoRA up to 8B at short context, interpretability up to about 4B | Base, storage and supply serve every later stage; the card becomes the second card (display, evaluation, a small job alongside a long one) |
| **2. Workhorse** | + €1,250–1,550 | One used RTX 3090 24GB, from a trader with a guarantee if the premium is under about €150, tested as in section 4. An 850 W supply is enough | Modes 2 and 3 in comfort; mode 4 for 1B models; mode 5 as a single run of one to three weeks | Everything. A 3090 is the easiest card here to resell |
| **3. Double** (only if stage 2 is busy most days) | + €1,400–1,800 | A second 3090 (matching, one of them a blower or with a slot gap) and a 1,300–1,600 W supply | Twice the throughput or two experiments at once; SAEs on several layers in parallel; halves mode 5 run times. Does not give one model 48 GB | — |
| **4. Rent the top** (instead of, or alongside, stage 3) | €50–300 per project | A100 80GB or H100 by the hour for jobs that need 48–80 GB on one card; an 8×H100 node for a few hours for from-scratch runs | Mode 4 at 3B and above; mode 5 | No capital; develop at home on stages 1–2, send only the final run |

Cumulative: stage 1 about €250–1,750; through stage 2 about €1,500–3,300; through stage 3 about €2,900–5,100.

Side branch: where silence, low power and a single box matter more than from-scratch speed, a used 64 GB Mac Studio (about $1,650–2,850, US prices) [U] replaces stages 1–2 for modes 1 and 3, with mode 2 slower and modes 4–5 rented.

Timing: there is no sign of prices falling before late 2027 [C: W-MEM]. Stage 1 costs little to do now. Stage 2 is the one to delay until stage 0 and 1 have shown a real, regular need for 24 GB, since it carries the resale risk.

---

## Open questions

- What is already owned (a desktop with a free slot, a recent Mac)? It decides whether stage 1 costs €250 or €1,750.
- The household's electricity tariff, and whether noise and heat in a living space are acceptable (this decides between a tower, a machine in another room, and the Mac branch).
- European sold prices for the 3060 12GB, 4060 Ti 16GB, A5000, 7900 XTX, P40/V100 and workstation bases: only US figures or undated listings were found.
- Current December 2026 rental prices from the providers' own pages (all rental figures are second-hand).
- Measured single-3090 times for the modded-nanogpt and nanochat recipes at reduced batch size; the times here are scaled, not measured.
- Whether Turing support in PyTorch has an announced end date; none was found in the release notes read.
- Memory and time for SAE training on 1–4B models on one 24 GB card: the library documentation gives only the 8-GPU Llama 3 8B case.
- Whether the reported second DGX Spark price rise (to $6,950) is NVIDIA's list price or reseller pricing.
- Exact wording of the EU second-hand guarantee rules, and how the country of purchase implements the one-year option.

## Blocked sources

The session's network allowed github.com and wikipedia.org only; these hosts refused connection, and after five refusals no further hosts were tried. Everything resting on them is [U]. In the verification round of the same day arxiv.org, huggingface.co and openreview.net were opened; the one item of this list on those hosts (the TinyStories paper) has been read and removed. No price, benchmark or legal source is on those hosts, so the rest stands as it was. To open in a browser:

Prices, second-hand:
- https://resaleprices.com/gpu/nvidia-rtx-3090
- https://gpupoet.com/gpu/learn/price/december-2026/nvidia-geforce-rtx-3090
- https://www.pcprice.watch/search/RTX3090/DE/GPU
- https://bestvaluegpu.com/en-eu/history/new-and-used-rtx-3090-price-history-and-specs/
- https://www.gpuhound.com/de/gpus/geforce-rtx-3090
- https://www.soldcomps.io/blog/used-gpu-prices
- https://bestvaluegpu.com/history/new-and-used-rtx-4090-price-history-and-specs/
- https://tech-insider.org/de/rtx-4090-vs-rtx-5080-gebrauchtmarkt-2026/
- https://pasqualepillitteri.it/en/news/40112/rtx-5090-tops-7000-euros-europe-price
- https://pasqualepillitteri.it/en/news/10761/used-server-gpu-local-llm-prices-europe
- https://gpudojo.com/a6000
- https://computingforgeeks.com/best-used-workstation-homelab/
- https://www.pcgameshardware.de/RAM-Hardware-154108/Specials/DDR5-prices-December-2026-RAM-barometer-1562045/
- https://www.pcgameshardware.de/Geforce-RTX-3060-12GB-Grafikkarte-279277/News/Comeback-Deutschland-333-Euro-1546721/

Rental and electricity:
- https://www.runpod.io/pricing
- https://www.runpod.io/gpu-models/rtx-3090
- https://markaicode.com/pricing/vast-ai-pricing/
- https://verda.com/gpu-instances
- https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/
- https://dev.to/jovan_chan_9500711396d4e6/cloud-gpu-pricing-compared-runpod-vs-vastai-vs-lambda-labs-2026-35bn
- https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Electricity_price_statistics
- https://www.euronews.com/2026/11/12/eu-household-electricity-and-gas-prices-fell-in-the-first-half-of-2026-who-pays-the-most

Technical and legal:
- https://lambda.ai/blog/nvidia-rtx-4090-vs-rtx-3090-deep-learning-benchmark
- https://www.tomshardware.com/pc-components/gpu-drivers/nvidia-to-axe-maxwell-pascal-and-volta-gpus-with-end-of-driver-support-580-series-drivers-will-be-the-last-to-support-gtx-900-and-1000-cards
- https://forums.developer.nvidia.com/t/2-23-2026-price-change-announcement/361713
- https://www.servethehome.com/nvidia-dgx-spark-64gb-launched-and-big-128gb-gb10-price-increases/
- https://eur-lex.europa.eu/eli/dir/2019/771/eng
- https://pytorch.org/ (reached instead through the GitHub release notes)

## Placement proposal

Options, not decisions; no page by default.

1. **Working note only (suggested).** The material is practical groundwork for the author's own experiments. Its prices age in weeks, and nothing in it is a claim the site needs to make.
2. **A paragraph inside a later post about the experiments themselves**, if one is written: what was trained, on what, at what cost. Two findings would carry beyond the price tables: that the from-scratch end of language-model work fits on one second-hand card, and that recipe outweighs hardware (the same result from 30 times fewer tokens).
3. **No reference page on hardware.** It would be a buyer's guide, outside the site's subject, and wrong within a quarter.

Discard list (not worth carrying further): the RTX 4090 and 5090 at current prices; Tesla P40, V100 and MI50/MI60 as training cards; buying an A100 or A6000 rather than renting; DGX Spark and Strix Halo machines for training; Threadripper/EPYC many-slot builds; memory-modified cards; per-site price figures once stage 0 has produced real measurements.
