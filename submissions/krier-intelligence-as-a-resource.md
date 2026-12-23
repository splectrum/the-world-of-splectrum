# Krier, *Intelligence as a Resource* — capture

Capture, 2026-12-08, from a discussion on 2026-12-05/07. Source: Sébastien Krier (Google DeepMind), "Intelligence as a Resource: How exactly should we think about artificial intelligence?", dated 2026-12-04, 33 pp., https://github.com/sebkrier/intelligence-as-a-resource/blob/main/Krier_2026_Intelligence_as_a_Resource.pdf. A working paper in his own name, not peer-reviewed. Page numbers are the PDF's printed ones.

**Marks:**
- **[A]** the author's position, verbatim or near-verbatim.
- **[S]** Claude's observation or suggestion, to be confirmed.
- **[C]** checked against the source, with its page.
- **[U]** unverified.

---

## 1. What the paper argues

[C] The abstract: modern AI systems "are better understood as ecosystems of modular, task-bounded services", and the paper develops "an alternative ontology that treats intelligence as a resource to be harnessed rather than a separate species to co-habit or compete with" (p. 1). It builds on Drexler's *Reframing Superintelligence* (2019, "Comprehensive AI Services") and on Miller and Drexler's agoric open systems papers (1988).

[C] Its targets are the founding frames of the alignment literature: the singleton, instrumental convergence, preference stability, evolutionary competition, recursive self-improvement, and "solving" alignment (p. 1). Its tools come from institutional economics and engineering: Simon's near-decomposability (p. 9), Hayek, Madisonian checks (p. 9), Miller's principle of least authority (p. 18), Leveson's systems safety (p. 22).

[C] The resource frame, in Drexler's words as Krier quotes them: "understanding AI as a pool of capabilities that can be shaped, composed, and directed—intelligence as a resource rather than an entity" (p. 4).

[S] It is a position paper in an internal debate: it argues against the alignment literature and names its opponents (Yudkowsky, Bostrom, Hendrycks, Bengio, Christiano). On a SPLectrum page it would be one attributed voice, not a settled reading. The 2026 incidents it leans on (the "HuggingFace incident", pp. 23–24) are not checked here [U].

## 2. Where it meets our material

### 2.1 The blinding-light post idea (`submissions/blinding-light-and-the-cognition-corridor.md`, Part 2)

[C] "persistence, authority, and division of labour are largely properties of the surrounding agentic harness (or the environment under which they operate) rather than intrinsic drives inside the weights" (p. 4).

[C] On continuity: "Even here the continuous 'self' remains largely an illusion. … context compaction effectively spins up a separate summarization pass and hands over the compressed state to a completely new model invocation. What you essentially have is a multi-instance orchestration that presents itself to the user as a single-instance continuity" (p. 7, n. 2).

[S] This is close to the capture's "the tenacity belongs to the setup". What the paper does not have is the other half of the post idea: that the thinness is why the brilliance is point-in-time, and that tenacity has to be built in as housekeeping. The post would stand beside the paper, not repeat it.

### 2.2 The corridor of cognition (same capture, Part 1, "whose criterion")

[C] Maturana and Varela's distinction, as Krier gives it: "autopoietic systems (living organisms that continuously self-produce and maintain their own physical boundaries to survive) and allopoietic systems (engineered machines/services whose boundaries and functions are defined extrinsically to produce outputs distinct from themselves)"; for an allopoietic system "persistence and self-preservation remain extrinsic design features we have control over rather than intrinsic defaults baked into the substrate" (p. 8).

[C] Deacon (*Incomplete Nature*, 2011), as Krier quotes him: "The function that guides a tool's construction as well as its use is located extrinsically, and so a tool derives its end-directed features parasitically, from the teleology of the designer or user. It is not intrinsic" (p. 18).

[C] His own limit: "Progress in continual learning will likely blur this line, and it is hard to say ex ante how much that weakens the separation" (p. 8).

[S] These fit the corridor's step 1 ("the rule is designed") and its open question of where the criterion comes from. The difference: Krier concludes that a criterion set from outside makes the system a resource, not a subject; the corridor lets a system be far along in acquiring understanding while its criterion still comes from outside. His concession on continual learning is the corridor's step 3. A counterpart to place the corridor against, not a backing for it. Maturana and Varela already have pages on the site; Deacon has none.

### 2.3 Resonance, not order, and pluralism (`submissions/resonance-not-order.md`)

[C] On monoculture: "a monoculture … of base models will share correlated blind spots and biases that adversaries can easily leverage; there are inherent benefits in both diversity and competition" (p. 12).

[C] Hayek, as Krier reads him: "selection has no fixed direction outside its institutional rules", with power maximisation "often being favoured in autocratic and centralized command structures", while pluralistic orders pull toward "a system under which bad men can do least harm" (p. 18).

[S] Many centres against one: this rhymes with the capture's "stability comes from replication across the many, not from a centre", and Hayek's point comes close to "regimes as parasites on resonance".

### 2.4 The engineering side (the open problem of "a team of members with diverse roles")

[C] "The use of differentiated agents with specific oversight duties can robustly undermine undesirable collusive behaviours, especially if combined with isolated contexts (rather than homogeneous clones …)" (p. 4); narrowly attenuated permissions in place of "broad 'ambient authority'" (p. 18); "multi-agent systems are structurally inequivalent to single agents" (p. 20).

[S] Practically useful for the HAICC Platform's team of diverse roles. It also describes how the person-housekeeping rounds run: researcher, editor and cold reviewer with separate contexts, the reviewer catching what the other two missed.

### 2.5 Is-like, not is

[C] The map and the territory: the move from "we can model an AI system as something like a utility maximizer" (an analytical or descriptive choice) to "a sufficiently advanced AI system WILL literally be a utility maximizer" (a claim about the nature of the system) (p. 15).

[S] This is SPLectrum's own rule on likeness, well applied. He goes beyond it himself in places ("The Shoggoth Only Exists in Your Head", section 2 title, p. 6; "There is ultimately no persistent 'self'", p. 20): the resource frame is also a metaphor, one he prefers.

## 3. The contrast the alignment literature provides

[A] "In fact what alignment says is that we don't really know what we do when we do training. To a certain extent it is a black box whose outcome we 'discover'."

[S] Krier does not deny this: he quotes Olah's "we grow them, rather than create them directly" (p. 6) and accepts the black box. His move is that an unknown inside can be held by a known outside, as a firm is inspectable "without needing fMRI scans of every employee" (p. 8). The alignment reply: the unknown inside may be the very thing that finds its way through the outside, so outside structure is necessary but cannot be the whole answer. Its supporting points: harnesses hold only while the model is weaker than the harness; training selects for what works, which can be a proxy goal nobody chose; modularity is a choice the race erodes; many copies of one lineage share its blind spots; the stakes are asymmetric.

[S] For the corridor: the capture says that for a learning machine "the loss function is designed, though the rule that meets it is learned". Alignment's point is the second half: the learned rule is acquired by the system and only discovered by us, the corridor's step 3 seen from the engineering side.

[S] A draft reading of alignment in SPLectrum's terms, for discussion only: alignment is not installed in one participant but happens between located participants as they converge in a shared language (resonance, not order); it is never finished and its upkeep belongs to the setup; it is safer spread than concentrated (stability by spreading). The field asks how to give a system the right goal; SPLectrum asks in which shared language participants converge, who keeps it up, and whose criterion counts.

## 4. Context: the alignment literature in outline

[U, from memory, 2026-12-07; a researcher round before anything backs a page]
- **Founding concern (2000–2014):** Yudkowsky (Friendly AI, Seed AI, "no second tries"), Omohundro's "basic AI drives" (2008), Bostrom's *Superintelligence* (2014): orthogonality, instrumental convergence, the treacherous turn, the singleton.
- **Specifying goals (2014–2019):** Russell's *Human Compatible* and the off-switch game, "Concrete Problems in AI Safety" (2016), specification gaming and Goodhart, corrigibility, value learning.
- **Inner and outer alignment (2019):** Hubinger and others, mesa-optimisers, deceptive alignment, later scheming (Carlsmith 2023). Drexler's CAIS as the dissenting branch.
- **Language models (2020–2024):** RLHF, Constitutional AI, scalable oversight (debate, amplification, weak-to-strong), mechanistic interpretability, evaluations; demonstrations such as Sleeper Agents and alignment faking (2024).
- **Control and the multi-agent turn (2023 on):** AI control (Redwood), cooperative AI and multi-agent risk, gradual disempowerment (Kulveit and others 2025; Krier's closing heading, "Gradual Empowerment?", plays on it), "AI as Normal Technology" (Narayanan and Kapoor 2025), shard theory, Farrell and others on "cultural and social technologies".

## Open

- Whether any of this goes into the blinding-light post (Jules's), the corridor's working-out, or the AI doorway (`plan/ai/`).
- A researcher round on the alignment literature (section 4) before it backs anything.
- Drexler, Miller or Krier on the site beyond a citation: a later, collaborative call; not proposed now.
- One disclosure from the discussion: the paper cites Claude's Constitution ("a genuinely novel kind of entity in the world", p. 6) as an example of the creature framing; the reading here was written by Claude.
