# AI meta subject scoping: the field's own map, history and concepts

*Research note, 2026-12-22. A scoping capture for discussion, not page backing. Lawful open copies only: the AIMA contents page (authors' site), the SEP entry, the AI100 reports (open), the Dartmouth proposal on McCarthy's own Stanford pages, McCarthy's review on his own pages, the Cambridge contents listing for Nilsson. Nilsson's full text was not used. The free Stanford web version is the author's, but it carries "Please do not reproduce or cite this version", so the print contents listing stands in for it. Repo checks were run against `docs/positioning/` on 2026-12-22.*

## 1. How the field's own surveys map it (AIMA, SEP, AI100, Nilsson)

### Takeaway
The standard textbook, AIMA, organises AI around the **agent**. Its spine runs search → knowledge, reasoning and planning → reasoning under uncertainty → learning → communicating, perceiving and acting, and it ends with philosophy, ethics and safety. The SEP entry, written by logicists, divides AI by **approach**: logicist, non-logicist (symbolic and connectionist), probabilistic, and then the "explosive growth" of machine learning. AI100 maps by **questions** (advances, challenges, dangers, public sentiment, governance) and by **application domains**. Nilsson maps by **era**. The four sources give four different cuts: by capacity, by approach, by social question, by period. That is close to the plan's own claim that "AI" is several things.

### Cited Findings
- **AIMA (Russell & Norvig, 4th ed.) contents:** Part I Artificial Intelligence (1 Introduction, 2 Intelligent Agents). Part II Problem-solving (3 Solving Problems by Searching, 4 Search in Complex Environments, 5 Adversarial Search and Games, 6 Constraint Satisfaction). Part III Knowledge, reasoning, and planning (7 Logical Agents, 8 First-Order Logic, 9 Inference in FOL, 10 Knowledge Representation, 11 Automated Planning). Part IV Uncertain knowledge and reasoning (12 Quantifying Uncertainty, 13 Probabilistic Reasoning, 14 … over Time, 15 Probabilistic Programming, 16 Making Simple Decisions, 17 Making Complex Decisions, 18 Multiagent Decision Making). Part V Machine Learning (19 Learning from Examples, 20 Learning Probabilistic Models, 21 Deep Learning, 22 Reinforcement Learning). Part VI Communicating, perceiving, and acting (23 NLP, 24 Deep Learning for NLP, 25 Computer Vision, 26 Robotics). Part VII Conclusions (27 Philosophy, Ethics, and Safety of AI, 28 The Future of AI). — [AIMA contents](https://aima.cs.berkeley.edu/contents.html)
- **SEP "Artificial Intelligence"** (Selmer Bringsjord and Naveen Sundar Govindarajulu, first published 12 July 2018). Sections: 1 The History of AI; 2 What Exactly *is* AI?; 3 Approaches to AI (3.1 The Intelligent Agent Continuum, 3.2 Logic-Based AI, 3.3 Non-Logicist AI, 3.4 AI Beyond the Clash of Paradigms); 4 The Explosive Growth of AI (4.1 Bloom in Machine Learning, 4.2 Resurgence of Neurocomputational Techniques, 4.3 Resurgence of Probabilistic Techniques); 5 AI in the Wild; 6 Moral AI; 7 Philosophical AI; 8 Philosophy of AI (8.1 "Strong" versus "Weak" AI, 8.2 The Chinese Room Argument, 8.3 The Gödelian Argument, 8.4 Additional Topics); 9 The Future. — [SEP, Artificial Intelligence](https://plato.stanford.edu/entries/artificial-intelligence/)
- SEP opens with AI as "the field devoted to building artificial animals" (and, for many, artificial persons). It sets out Russell and Norvig's four-way matrix of thinking or acting, humanly or rationally, and places Haugeland under "think like humans" and Turing's test under "act like humans". It notes Newell's psychometric definition. — [SEP](https://plato.stanford.edu/entries/artificial-intelligence/)
- SEP on practice: engineers draw on "a toolbox that includes logicist, probabilistic/Bayesian, and neurocomputational techniques" (§3.4). Machine learning is divided into supervised, unsupervised and reinforcement learning (§4.1). — [SEP](https://plato.stanford.edu/entries/artificial-intelligence/)
- SEP philosophy section: "Strong" AI "seeks to create artificial persons", while weak AI seeks machines that appear to have the full range of human mental abilities. The Chinese room is "the most famous argument in the philosophy of AI" (with Rapaport's reply that the right syntax can constitute semantics). The Gödelian argument runs from Lucas to Penrose. Dreyfus's critique holds that expertise is not explicit, disembodied symbol manipulation. The Future section covers the singularity (Good, Chalmers) and risk (Joy, Bostrom). — [SEP](https://plato.stanford.edu/entries/artificial-intelligence/)
- **AI100 2016 report** adopts Nilsson's definition: "Artificial intelligence is that activity devoted to making machines intelligent, and intelligence is that quality that enables an entity to function appropriately and with foresight in its environment." It names the "AI effect": once a technology becomes familiar it stops being called AI. — [AI100 2016, Defining AI](https://ai100.stanford.edu/2016-report/section-i-what-artificial-intelligence/defining-ai)
- AI100 2016 hot research areas: large-scale machine learning; deep learning; reinforcement learning; robotics; computer vision; natural language processing; collaborative systems; crowdsourcing and human computation; algorithmic game theory and computational social choice; Internet of Things; neuromorphic computing. — [AI100 2016, Research trends](https://ai100.stanford.edu/2016-report/section-i-what-artificial-intelligence/ai-research-trends)
- **AI100 2021 report** (*Gathering Strength, Gathering Storms*, September 2021; Littman first author). It is built on 12 standing questions, among them: most important advances; open grand challenges; progress in understanding human intelligence; prospects for more general AI; public sentiment; government action; roles of academia and industry; opportunities; dangers; socioeconomic impact; and whether "building in how we think" works as an engineering strategy. There are two workshop questions, one on prediction in high-stakes public contexts and one on AI in care. — [AI100 2021, Introduction](https://ai100.stanford.edu/2021-report/Introduction)
- **Nilsson, *The Quest for Artificial Intelligence* (Cambridge UP, 2010), parts:** I Beginnings (Dreams and Dreamers; Clues). II Early Explorations: 1950s and 1960s (Gatherings; Pattern Recognition; Early Heuristic Programs; Semantic Representations; NLP; 1960s' Infrastructure). III Efflorescence: Mid-1960s to Mid-1970s (Computer Vision; "Hand-Eye" Research; Knowledge Representation and Reasoning; Mobile Robots; NLP; Game Playing; The Dendral Project; Conferences, Books, and Funding). IV Applications and Specializations: 1970s to Early 1980s (Speech; Consulting Systems; Understanding Queries and Signals; Computer Vision; Boomtimes). V "New-Generation" Projects (The Japanese Create a Stir; DARPA's Strategic Computing Program). VI Entr'acte (Speed Bumps; Controversies and Alternative Paradigms). VII The Growing Armamentarium: From the 1980s Onward (Reasoning and Representation; Other Approaches…; Bayesian Networks; Machine Learning; Natural Languages and Natural Scenes; Intelligent System Architectures). VIII Modern AI: Today and Tomorrow (Extraordinary Achievements; Ubiquitous AI; Smart Tools; The Quest Continues). — [Cambridge contents p.1](https://www.cambridge.org/core/books/quest-for-artificial-intelligence/32C727961B24223BBB1B3511F44F343E), [p.2](https://www.cambridge.org/core/books/quest-for-artificial-intelligence/32C727961B24223BBB1B3511F44F343E?pageNum=2)
- The free web version of Nilsson (2010, Stanford) is marked "All rights reserved" and "Please do not reproduce or cite this version". — [FreeComputerBooks listing](https://freecomputerbooks.com/The-Quest-for-Artificial-Intelligence.html) (an aggregator, used only for the notice)

### Inferences
- The field's own map has a stable core that a landing page can name in ordinary words. The capacities are **search, reasoning and knowledge representation, planning, reasoning under uncertainty and decision, learning, perception (vision, speech), language, and robotics/action**. The approaches are **symbolic or logicist, connectionist or neural, probabilistic or statistical, evolutionary**, and now **hybrid**. This fills out the plan's "Technology" branch (§4.7, item 2) from the field's side: it splits by approach and by capacity, which are two different cuts.
- Even AIMA, the most technical source, ends with philosophy, ethics, safety and the future. The SEP entry and AI100 do the same. The field's surveys put the "Study" and "Discourse" material inside their own maps, so a doorway that hosts them is following the field and is not adding a frame of its own.
- Nilsson's period headings ("Efflorescence", "Boomtimes", "Speed Bumps", "Controversies and Alternative Paradigms") show that the field's own histories already mix the technical with the funding and institutional story. This bears on the plan's §4.5 ("thread history per branch").
- AI100's "AI effect" is the field's own name for the moving frontier of the word, and it is useful for *The word* page.
- SEP comes from a logicist stance (Bringsjord). Its approach split (logicist / non-logicist) is not neutral, which is worth noting if it is used as backing.

### Gaps
- The revision history of the SEP entry after 2018 was not visible in the fetched text. Whether it has been updated for large language models is unknown.
- I did not check whether AIMA's Chapter 1 still frames AI as the "standard model" of rational agents, with the 4th edition's shift to uncertain objectives (Russell's "beneficial machines"). The text is not openly available. This is from memory and unverified.
- I did not check the AI100 2021 report's own list of "most important advances" (SQ2) in detail.
- I have no open textbook map focused on generative AI or LLMs. The Stanford HAI AI Index might serve for the generative-AI step and was not checked.

## 2. The word "AI" and its history

### Takeaway
The word dates from the Dartmouth proposal of 31 August 1955 (McCarthy, Minsky, Rochester, Shannon) for a 1956 summer study. McCarthy said himself that the term was chosen partly "to escape association with 'cybernetics'", and with Wiener. The proposal's seven topics already include "Neuron Nets", next to language use, abstraction, self-improvement and creativity. In other words, the symbolic and connectionist strands were both in the founding document.

### Cited Findings
- The Dartmouth proposal is dated "August 31, 1955". Proposers: J. McCarthy (Dartmouth College), M. L. Minsky (Harvard University), N. Rochester (I.B.M. Corporation), C. E. Shannon (Bell Telephone Laboratories). The study rests on the conjecture that "every aspect of learning or any other feature of intelligence can in principle be so precisely described" that a machine can be made to simulate it. — [Dartmouth proposal, McCarthy's Stanford pages](http://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html)
- The proposal's seven aspects of "the artificial intelligence problem": 1 Automatic Computers; 2 How Can a Computer be Programmed to Use a Language; 3 Neuron Nets; 4 Theory of the Size of a Calculation; 5 Self-Improvement; 6 Abstractions; 7 Randomness and Creativity. — [Dartmouth proposal](http://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html)
- McCarthy: "one of the reasons for inventing the term 'artificial intelligence' was to escape association with 'cybernetics'". He gives as reasons cybernetics' focus on analog feedback and a wish to avoid either accepting Wiener "as a guru" or arguing with him. — [McCarthy, review of Bloomfield (ed.), *The Question of Artificial Intelligence*](http://www-formal.stanford.edu/jmc/reviews/bloomfield/bloomfield.html). (The venue, usually given as *Annals of the History of Computing*, 1988, is not stated on the page. Secondary sources agree on the 1988 date: [ETHW oral history](https://ethw.org/Oral-History%3AJohn_McCarthy), [kmjn.org snippet](https://kmjn.org/snippets/jordan18_aicybernetics.html).)
- SEP: the field "officially started in 1956" at Dartmouth, where the term was coined and Newell and Simon presented the Logic Theorist. It also traces roots earlier: Turing 1950, Descartes, Aristotle's syllogism, Frege, Pascal, Bayes. — [SEP](https://plato.stanford.edu/entries/artificial-intelligence/)
- One secondary essay raises an unconfirmed possibility that the term came from a Wiener lecture. — [Manion, Substack](https://seanmanion.substack.com/p/artificial-imitation-did-john-mccarthy) (unverified, a blog)

### Inferences
- This confirms the plan's pointer (§6, "Dartmouth proposal (1955) wording; McCarthy's reported reasons for the term"). The plan says "reportedly". The source is McCarthy's own review, so it can be stated with attribution.
- The plan's line "the word was born tangled" has some support: the founding conjecture ties the programme to "any other feature of intelligence", and "neuron nets" and language use sit in the same list. "The word" page can show this by quoting the seven topics, without commentary.
- The word's later senses for a word history (from §4.3 of the plan, still to be dated with sources): expert systems (1970s–80s), machine learning, deep learning (2010s), "generative AI", and AI as a product label. The "AI effect" (AI100) and the "AI winter" coinage (1984) are dated terms the field itself uses about the word.

### Gaps
- I did not find a primary dating for when "machine learning", "deep learning" and "generative AI" became the field's self-names (Samuel 1959 for "machine learning" is from memory and unverified).
- The question of a Wiener source for the term is unresolved.

## 3. Definitions of intelligence in AI

### Takeaway
The field holds several definitions at once, and the textbooks report them side by side instead of choosing. They include Russell and Norvig's four-way matrix (humanly or rationally, thinking or acting), Russell's rational or "boundedly optimal" agents, Nilsson's "appropriately and with foresight in its environment" (adopted by AI100), Newell's psychometric view, and the Turing test's behavioural standard.

### Cited Findings
- The four goals: systems that think like humans, think rationally, act like humans, act rationally. Russell's own view is that AI builds intelligent agents identified with rationality, and that practical systems are "calculatively rational" or "boundedly optimal". — [SEP §2](https://plato.stanford.edu/entries/artificial-intelligence/)
- Nilsson's definition, as adopted in AI100 2016. — [AI100 2016](https://ai100.stanford.edu/2016-report/section-i-what-artificial-intelligence/defining-ai)
- SEP notes that current systems remain narrow and that general intelligence has not been achieved (examples given: Watson on *Jeopardy!*, AlphaGo). — [SEP](https://plato.stanford.edu/entries/artificial-intelligence/)
- AI100 2021 SQ5: "What are the prospects for more general artificial intelligence?" SQ4 asks how far we have progressed in understanding "the key mysteries of human intelligence". — [AI100 2021](https://ai100.stanford.edu/2021-report/Introduction)

### Inferences
- The four-way matrix is the field's own tool for separating "like us" from "rational", which is the plan's *mirror* distinction. Reported as the field's own, it suits the "yardstick" page (§4.7, item 5) and does the unpicking without any SPLectrum word. It is the AI counterpart of evolution's *The criterion*.
- Chollet (2019) for the yardstick page is still to be verified (plan §6).

### Gaps
- Legg and Hutter's survey of definitions of intelligence (2007) and Chollet's *On the Measure of Intelligence* were not fetched in this round.

## 4. Approaches: symbolic AI, connectionism, machine learning, and the winters

### Takeaway
The field tells its history as a swing between symbolic or logicist programmes and neural or statistical ones, with two "winters". The winters were funding and institutional events: ALPAC 1966, the Mansfield Amendment 1969, Lighthill 1973, the Lisp-machine collapse in 1987, and the end of Japan's Fifth Generation project in 1992. The 2018 Turing Award and the 2024 Nobel Prizes mark the field's recognition of the neural line.

### Cited Findings
- First winter: ALPAC (1966) judged machine translation slower, costlier and less accurate than human translation, and funding ended. The Mansfield Amendment (1969) pushed DARPA toward mission-oriented research. Minsky and Papert's *Perceptrons* (1969) showed the limits of single-layer perceptrons. The Lighthill report (UK, 1973) criticised AI's "grandiose objectives". — [Wikipedia, AI winter](https://en.wikipedia.org/wiki/AI_winter) (secondary; verify each against primaries before page use)
- Second winter: the Lisp-machine market collapsed in 1987. Expert systems such as XCON proved brittle and costly to maintain. DARPA's Strategic Computing cuts came in 1987–88, and the Fifth Generation project ended in 1992. The term "AI winter" was coined at a 1984 AAAI panel (Schank and McDermott). — [Wikipedia, AI winter](https://en.wikipedia.org/wiki/AI_winter)
- SEP §4.2 and §4.3: the resurgence of neurocomputational techniques (the 1980s connectionist revival, then deep learning) and of probabilistic techniques (Bayesian, championed by Charniak). — [SEP](https://plato.stanford.edu/entries/artificial-intelligence/)
- Nilsson's parts V–VII: "New-Generation" projects (Japan; DARPA Strategic Computing), "Speed Bumps", "Controversies and Alternative Paradigms", then "The Growing Armamentarium" (Bayesian networks, machine learning). — [Cambridge contents](https://www.cambridge.org/core/books/quest-for-artificial-intelligence/32C727961B24223BBB1B3511F44F343E?pageNum=2)
- Turing Awards for AI: Minsky 1969; McCarthy 1971; Newell and Simon 1975; Feigenbaum and Reddy 1994 (large-scale AI systems); Valiant 2010 (PAC learning); Pearl 2011 (probabilistic and causal reasoning); Bengio, Hinton and LeCun 2018 (deep neural networks); Barto and Sutton 2024 (reinforcement learning). — [Wikipedia, Turing Award](https://en.wikipedia.org/wiki/Turing_Award) (the fetch summary attached "J. C. Shaw" to 1975; the award went to Newell and Simon only, so this needs a check against acm.org)
- 2024 Nobel Prize in Physics: Hopfield and Hinton, "for foundational discoveries and inventions that enable machine learning with artificial neural networks". 2024 Chemistry: half to Hassabis and Jumper (AlphaFold, protein structure prediction), half to Baker (computational protein design). — [nobelprize.org, Physics 2024](https://www.nobelprize.org/prizes/physics/2024/summary/) (the site refused automated fetch; the citation was confirmed via search snippet)

### Inferences
- The Turing Award list reads as an outline of the field's approaches in its own judgement: symbolic founders (1969–75), knowledge-based systems (1994), learning theory (2010), probabilistic reasoning (2011), deep learning (2018), reinforcement learning (2024). It is a neutral, field-authored way to pick principal figures.
- The winters support the plan's §4.5: they are dated funding and institutional events (reports, amendments, market collapses), and the technical lines continued through them. Backpropagation's popularisation in 1986 and convolutional networks in the late 1980s and 1990s are from memory and still to be sourced.

### Gaps
- Primary sources for the Lighthill report, ALPAC, Rosenblatt (1958), McCulloch and Pitts (1943), and Rumelhart, Hinton and Williams (1986) were not fetched.
- I found no open survey that dates "connectionism" as a label (the PDP volumes of 1986 are from memory).

## 5. Main subfields

### Takeaway
Across AIMA, AI100 and Nilsson, the recurring subfields are: search and game playing; knowledge representation and reasoning (logic, commonsense, nonmonotonic); planning; probabilistic reasoning and decision-making (including multi-agent); machine learning (supervised, unsupervised, reinforcement, deep); natural language processing; computer vision; speech; robotics. AI100 adds the more social or systems areas: collaborative systems, crowdsourcing, algorithmic game theory, IoT and neuromorphic computing.

### Cited Findings
- AIMA Parts II–VI as listed in §1. — [AIMA contents](https://aima.cs.berkeley.edu/contents.html)
- AI100 2016's eleven hot areas, as listed in §1. — [AI100 2016](https://ai100.stanford.edu/2016-report/section-i-what-artificial-intelligence/ai-research-trends)
- Nilsson's subfield chapters: pattern recognition, heuristic programs, semantic representations, NLP, vision, hand-eye, KR&R, mobile robots, game playing, expert systems (Dendral, consulting systems), speech, Bayesian networks, ML, intelligent system architectures. — [Cambridge contents](https://www.cambridge.org/core/books/quest-for-artificial-intelligence/32C727961B24223BBB1B3511F44F343E)

### Inferences
- For the doorway, the subfields belong under the plan's "Technology" branch as **capacities** (what the systems do: search, reason, plan, learn, perceive, speak, act). Approaches (symbolic, connectionist, probabilistic, evolutionary) come as a second axis. This gives the plan's "leaves on several branches" a natural form. For example, NLP sits under capacity "language" and also under approach (symbolic NLP versus neural NLP), and links across to the site's existing *machine translation* page.
- Generative AI, the plan's step 2, appears in none of these maps as a subfield. In AIMA it falls under deep learning and deep learning for NLP. It is a product and discourse label more than a field division, which supports treating "generative AI" as a dated sense of the word as well as a technology page.

### Gaps
- AIMA's internal section lists (e.g. whether chapter 24 covers transformers or LLMs) were not visible.

## 6. What the site already holds, and what is missing

### Takeaway
The site has the **foundations** and the **philosophy** ends of AI: Turing, von Neumann, Shannon, Wiener, Ashby, Searle (Chinese room), Fodor, Dennett, Penrose, Chalmers, Melanie Mitchell, John Holland, and evolutionary computation and machine translation as pages. It has **none of the field's core founders or principal figures**: no McCarthy, Minsky, Newell, Simon, Rosenblatt, McCulloch, Pitts, Feigenbaum, Pearl, Rumelhart, Hinton, LeCun, Bengio, Sutton. There is no subject for symbolic AI, connectionism, machine learning or neural networks. The cognition subject has no computational branch.

### Cited Findings (repo checks, 2026-12-22)
- Existing person pages relevant to AI: `t/turing` (has a section "Artificial intelligence and morphogenesis" on "Computing Machinery and Intelligence"), `v/von-neumann`, `s/shannon` (a Dartmouth proposer), `w/wiener` (the page says cybernetics "influenced artificial intelligence"), `a/ashby`, `s/searle` (the Chinese room appears 4 times), `f/fodor`, `d/dennett` (*Brainstorms* "…and artificial intelligence"), `p/penrose` (relevant to the Gödelian argument), `c/chalmers` (relevant to the singularity argument), `m/mitchell` (**Melanie Mitchell**: "a sober view of AI"; Copycat; Hofstadter's student), `h/holland` (genetic algorithms), `w/wolfram`, `f/friston`, `l/levin`, `b/baars`, `b/bradley-td`, `v/vlassopoulos`, `t/terilla`, `g/gastaldi` (the category-theory-of-language line), `z/zenil`, `w/wolpert`.
- Existing subjects touching AI: `e/evolution/evolutionary-computation`; `t/translation-theory/machine-translation`; `e/emergence/the-types` (emergent-abilities claims); `c/ct/category-theory-of-language`; `l/language/formal-languages` (McCarthy's 1960 Lisp paper is cited there, with an external Wikipedia link); `l/language/language-and-thought`; `n/nativism`; `c/complex-adaptive-systems`.
- Mentions with external links only: Minsky's frames (on `b/bartlett`), Herbert Simon (on `b/barabasi`, cumulative advantage), Rumelhart (on `t/tomasello`), Pearl (on `w/wright`), Douglas Hofstadter (on `m/mitchell`, external link). No mentions at all: Newell, Rosenblatt, Hinton, LeCun.
- The cognition subject (`c/cognition/`) has `neuroscience/` and `philosophy/` branches only (consistent with plan §6).

### Inferences
- What is missing, in the field's own terms: (a) the word and its founding (Dartmouth); (b) approaches as subjects (symbolic AI, connectionism / neural networks, machine learning; probabilistic AI perhaps folded in); (c) the capacities or subfields, which could be headed sections on one hub, not separate pages; (d) the winters, as dated events; (e) philosophy of AI as a hosting page (Turing test, Chinese room, Gödelian argument, Dreyfus, singularity and risk), which the field itself puts in its surveys; (f) the 2010s–2020s material (deep learning, the transformer, LLMs, generative AI), which is the plan's steps 2 and 3.
- **Important correction to the plan:** `plan/ai/ai-meta-subject.md` §4.3 lists "Hofstadter" among existing leaves. The site's `h/hofstadter` is **Richard Hofstadter (1916–1970)**, the American historian, and **not Douglas Hofstadter**. Douglas is currently only an external link on the Mitchell page.

### Gaps
- I did not read the existing pages in full to see how much AI history they already carry (e.g. whether `turing` covers the 1948 "Intelligent Machinery" report and the child machine at length).

## 7. Person candidates and slug traps

### Takeaway
Ranked by the field's own recognition (Turing Award or Nobel, Dartmouth, the founding papers), the strong candidates are McCarthy, Minsky, Newell and Simon (founders); Rosenblatt and McCulloch & Pitts (the neural start); Hinton, with LeCun and Bengio (deep learning); Pearl (probabilistic and causal reasoning); Sutton and Barto (reinforcement learning); Feigenbaum (expert systems); Dreyfus (the critic the SEP names); Douglas Hofstadter and Stuart Russell. Who earns a page is a collaborative call (see the memory note on importance). Several of these names collide with existing slugs.

### Cited Findings
- Turing Award and Nobel recognition, as in §4. — [Turing Award](https://en.wikipedia.org/wiki/Turing_Award); [Nobel Physics 2024](https://www.nobelprize.org/prizes/physics/2024/summary/)
- Dartmouth proposers: McCarthy, Minsky, Rochester, Shannon. — [Dartmouth proposal](http://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html)
- SEP's named critics and philosophers: Searle, Lucas and Penrose, Dreyfus, Haugeland, Rapaport, Good, Chalmers, Bostrom, Joy. — [SEP](https://plato.stanford.edu/entries/artificial-intelligence/)

### Slug traps (repo check, `docs/positioning/persons/`)
- **`h/hofstadter` is Richard Hofstadter (historian).** Douglas Hofstadter would need `hofstadter-d`, and the plan's leaf list needs correcting.
- **`r/russell` is Bertrand Russell.** Stuart Russell (AIMA) would need `russell-s`.
- **`c/clark` is James Clark.** Andy Clark would need `clark-a` (already flagged in the plan).
- **`m/mitchell` is Melanie Mitchell.** This is correct for AI, but any other Mitchell (e.g. Tom Mitchell, *Machine Learning*, 1997) would need `mitchell-t`.
- `mccarthy`: free. The site's text also mentions Thomas McCarthy (editor, on *The end of philosophy*) and McCarthyism (on Richard Hofstadter's page), so `mccarthy-j` is safer and leaves room.
- `simon`: free, but "Simon" is a common surname. `simon-h` would be safer.
- `minsky`, `newell`, `rosenblatt`, `hinton`, `lecun`, `bengio`, `pearl`, `sutton`, `feigenbaum`, `dreyfus`, `rumelhart`, `mcculloch`, `pitts`, `norvig`: all free.
- Existing multi-person surnames to watch: `morgan` / `morgan-cl` / `morgan-lh`, `wilson` / `wilson-ds` / `wilson-jm`, `wheeler` / `wheeler-d`, `bateson` / `bateson-w`, `gibson-e` / `gibson-j`, `huxley` / `huxley-j`. (The site has no Dutch or ambiguous AI names yet.)

### Inferences
- A cluster that is lean and defensible from the field's side: **McCarthy, Minsky, Newell & Simon** (the symbolic founding, as one page or a subject that carries them), **Rosenblatt** (or a connectionism subject that carries McCulloch & Pitts and Rosenblatt), **Hinton** (with LeCun and Bengio carried on a deep-learning subject), **Pearl** (who also links to the site's causal and probabilistic material and to the existing Wright mention). Dreyfus and Douglas Hofstadter go on the philosophy-of-AI side. Under the subject-wholesale rule, a subject-first build (symbolic AI; connectionism; machine learning) that carries the principals, with person pages only for the few whose own weight exceeds the subject, matches the site's practice.
- Shannon and Turing already exist and can be the landing's first internal leaves for "the word" and "the foundations". Wiener's page anchors the cybernetics split that McCarthy's naming reacted to.

### Gaps
- I did not check whether Hinton, LeCun and Bengio's 2015 *Nature* review "Deep learning" or Sutton and Barto's *Reinforcement Learning* (open PDF from the authors) would serve as lawful open backing. Both are likely, but this is unverified.
- The weight of each candidate within SPLectrum is a discussion call. Nothing here decides it.

## 8. How a "where the thinking is" site might arrange it (for discussion)

### Takeaway
The field's surveys give three usable cuts: **the word and its eras** (Dartmouth → winters → revivals), **approaches** (symbolic, connectionist or neural, probabilistic, evolutionary, hybrid), and **capacities** (search, reasoning, planning, learning, perception, language, action). They also have a **philosophy, ethics and future** coda that each survey includes itself. All four fit the plan's §4.7 branches without strain. Approaches and capacities fill "Technology", the coda fills "Study of AI" and "Discourse", and the eras supply the per-branch histories.

### Cited Findings
- AIMA's capacity spine plus its Part VII coda. — [AIMA](https://aima.cs.berkeley.edu/contents.html)
- SEP's approach split plus its philosophy sections. — [SEP](https://plato.stanford.edu/entries/artificial-intelligence/)
- AI100's question-led and social map (dangers, public sentiment, governance, socioeconomic effects, academia versus industry). — [AI100 2021](https://ai100.stanford.edu/2021-report/Introduction)

### Inferences
- **Landing on AI in general (step 1):** Open with the word (Dartmouth 1955, the seven topics, McCarthy's reason for the name, the "AI effect"). Then a short redirect for readers who arrive with a chatbot in mind. Then the field's two cuts, approaches and capacities, each a headed section with existing leaves (Turing, Shannon, von Neumann, Wiener; evolutionary computation; machine translation; Mitchell, Holland) and external leaves for the founders. Then the definitions of intelligence, using the four-way matrix as the field's own sorting of "like us" against "rational". Then the study side, lightly (philosophy of AI, with Searle, Penrose, Chalmers and Dennett as existing leaves).
- **Generative AI (step 2)** is not one of the field's subfields: it sits inside deep learning and NLP in AIMA. A page could present it as a dated sense of the word plus a technology (generative models, transformers, scale), with its products kept apart. The categorisation would then do the plan's unpicking ("ChatGPT is AI").
- **The model material (step 3)** sits under "Technology → learning → neural networks". The Nobel 2024 citations (Hopfield's associative memory, Hinton's Boltzmann machine) and the Turing Awards for 2018 and 2024 are field-authored markers for its history.
- A risk to note: SEP's logicist framing and AIMA's rational-agent framing are each one school's map. Reporting them as "the field's maps", plural, keeps the landing neutral.

### Gaps
- Current, open, field-authored overviews of the LLM era (Stanford AI Index; the 2025–26 AI100 panel, if any) were not checked. They are needed for steps 2 and 3.
