# Melanie Mitchell: research note for the rebuild of `docs/positioning/persons/m/mitchell.md`

**Marks.** [C] checked in an opened source, named. "Via" = quoted as that source gives it. [U] not verified. [S] my suggestion.

**Sources opened**
- **M1** CV: https://melaniemitchell.me/MitchellCV.pdf
- **M2** Santa Fe Institute profile: https://www.santafe.edu/people/profile/melanie-mitchell
- **M3** Chapter in *Complexity: 5 Questions*, 2008: https://melaniemitchell.me/EssaysContent/Mitchell5Q.pdf
- **M4** On the study of complexity, 2014.
- **M5** "Analogy-making as a complex adaptive system", 2001.
- **M6** With Forrest, "Royal Road functions" (handbook entry), 1998.
- **M7** With Crutchfield and Das, on cellular automata, 1996.
- **M8** On the barrier of meaning, 2020.
- **M9** "Abstraction and analogy-making", 2021.
- **M10** "Why AI is harder than we think", 2021.
- **M11** With Krakauer, on understanding in language models, 2023.
- **M12** With Lewis, on analogy in language models, 2024.
- **M13** Beger and others, with Mitchell, on performance and competence, version of October 2026.
- **M14** Forbus, Gentner, Markman and Ferguson, 1998.
- **M15** Webb, Holyoak and Lu, 2023. **M16** Their reply, 2024.

Addresses of M4–M16 are in section 6.

## 1. Findings: status

| Finding | State |
|---|---|
| Quotation "If there is a general science of complexity, it is still in its extreme infancy" | Not found in any source opened. [U] Do not keep; use the 2014 wording (idea 4). |
| N12, l.36: "precisely what deep learning systems do not do" | A 2019 verdict in the present tense. Date it, then give the later work (ideas 5, 6). |
| N12, l.32: Horgan, "ironic science" | Horgan's book not opened. [U] Leave to the CAS page. |
| N29, N36 | Critics in section 4; "a sober view of AI" is a verdict, cut. |
| l.12: worked "with Holland's group" | Too weak. Holland was her co-advisor. [C, M3] |
| Copycat has no fixed representation | Half right. It builds its view of each puzzle; its network of concepts is given in advance. [C, M5] |

## 2. Life

- A degree in mathematics. [C, M3] No birth year found. Born in Los Angeles, studied at Brown. [U]
- She read Douglas Hofstadter's *Gödel, Escher, Bach* and went to Michigan to work with him. PhD in computer science, 1990, on Copycat, with Hofstadter; John Holland became co-advisor. [C, M1, M3]
- Santa Fe Institute 1992–99, directing its Adaptive Computation programme; then Los Alamos, Santa Fe again, and the Oregon Graduate Institute. [C, M1]
- Portland State University 2004–20, professor of computer science. Professor at the Santa Fe Institute since 2020. [C, M1, M2]

## 3. Key ideas

**1. Analogy as perception: Copycat (thesis 1990; *Analogy-Making as Perception*, 1993).**
- Analogy is "the perception of two or more non-identical objects or situations as being the 'same' at some abstract level". [C, M5] It is everyday: a friend tells of a late flight and lost luggage, and you say: "The same thing happened to me". [C, M5]
- **The puzzles.** If *abc* changes to *abd*, what does *ijk* change to? Most say *ijl*. And *iijjkk*? *iijjll* treats each pair as one letter: "letter" has slipped to "group". [C, M5]
- *xyz* is harder: *z* has no successor. One answer is *xyd*. Another reads from the other end and gives *wyz*: last becomes first, successor becomes predecessor. [C, M5]
- This **conceptual slippage**, one concept giving way to a near one, is what the program is about. [C, M5]
- **How it works.** Many small agents, none of which sees the whole, look for links and groups. A network of concepts lights up as things are noticed. A "temperature" measures order: when little fits, choices are more random; as order grows, they settle. There is no central control. She compares it to ants on scent trails: most follow the strong trail, some still wander. [C, M5]
- *mrrjjj*, 1,000 runs: *mrrkkk* came 705 times, *mrrjjjj* 42 times. The rare one sees the lengths 1-2-3 and makes them 1-2-4. It ended at a lower temperature (21 against 43): the program judged it better. [C, M5]

**2. Where a genetic algorithm stumbles: the Royal Road (1992–93, with Stephanie Forrest and John Holland).**
- A genetic algorithm breeds solutions by selection, mutation and recombination. The team made a problem from ready building blocks, on which it should shine. A simple rival, changing one symbol at a time, did better. When a good block spread, useless symbols beside it spread too: "hitchhiking". [C, M6]
- Figures in `holland-research.md`, section 4. One home, one pointer. [S]

**3. Evolved cellular automata (1993–96, with James Crutchfield, Rajarshi Das and others).**
- **The task:** a row of 149 cells, each black or white. Each sees only itself and three neighbours on either side. All must end black if black was in the majority at the start, white if not. No cell sees the whole. [C, M7]
- If each cell follows its local majority, black and white blocks freeze side by side. [C, M7]
- A genetic algorithm bred better rules. Most just spread blocks of one colour. Some did more: boundaries between patterns travel along the row like signals, and where they meet, the information they carry is combined. She and Crutchfield call these "particles". [C, M7]

**4. What kind of science complexity is (*Complexity: A Guided Tour*, 2009; essays 2008, 2014).**
- The study of complexity is "the attempt to find common principles underlying the behavior of complex systems—systems in which large collections of components interact in nonlinear ways". [C, M4]
- Her example, from Nigel Franks: a hundred army ants on a flat surface walk in circles until they die of exhaustion; half a million form a "superorganism" with "collective intelligence". [C, M4]
- On definition: "I don't think there is a single good definition". [C, M3]
- On standing: "As yet, Complexity is not a single unified science; rather, to paraphrase William James, it is still 'the hope of a science'. I believe that this hope has great promise." [C, M4]

**5. The barrier of meaning (*Artificial Intelligence: A Guide for Thinking Humans*, 2019; papers 2020–21).**
- The phrase is Gian-Carlo Rota's (1986): "I wonder whether or when artificial intelligence will ever crash the barrier of meaning." [C, via M8]
- **Bridges.** A vision program can label a photo of the Golden Gate "a bridge". People also follow "bridging the gender gap", "the bridge of a song" and "water under the bridge". [C, M9] So idea 1 returns: to have a concept is to be able to stretch it. [S]
- Her verdict in 2021: "no current AI system is anywhere close to a capability of forming humanlike abstractions or analogies". [C, M9] **Give it with its date.**
- **Four fallacies (2021)** behind over-confident forecasts: that narrow intelligence is on a continuum with general intelligence; that what is easy for us is easy for machines; that words like "learn" and "understand" for programs are harmless (Drew McDermott's "wishful mnemonics"); that intelligence is all in the brain. [C, M10]

**6. Testing language models (2023–26).**
- With David Krakauer she sets out the debate over whether such models understand language, and leaves it open. "It could thus be argued that" AI has made "machines with new modes of understanding, most likely new species in a larger zoo of related concepts". [C, M11]
- With Martha Lewis she returned to the letter puzzles, now with shuffled alphabets. People stayed good at them. The GPT models' performance "declines sharply". [C, M12]
- With Claas Beger and others she asked models to state the rule they had used in visual puzzles. Right answers often came from rules "based on less abstract, more domain-specific concepts". A score alone can overrate a model on text and underrate it on images: "the risk of mistaking performance for competence". [C, M13]

## 4. Critics and replies

**Kenneth Forbus, Dedre Gentner, Arthur Markman and Ronald Ferguson (1998): analogy only looks like perception.** They answer David Chalmers, Robert French and Hofstadter (1992), who had held up Copycat against their own program. The claim that analogy is high-level perception, "while in some ways an attractive metaphor, is too vague to be useful as a technical proposal". Copycat works in one small world built for it: its "operation is entirely domain-specific. This, to us, is the ultimate inflexibility". It cannot be reminded of an old case. Analogy, for them, is one general process of matching structures, the same in every field. [C, M14] **The best critic for the page.** In 2021 she names limits herself: its network of concepts was built by hand, not learned. [C, M9]

**Taylor Webb, Keith Holyoak and Hongjing Lu (2023, 2024): the models can do it.** They found GPT-3 "matching or even surpassing human capabilities in most settings", letter puzzles included. [C, M15] To the shuffled alphabets they replied that the failure comes from "a specific difficulty with counting, rather than a general inability to solve analogy problems": allowed to run code to count, GPT-4 did as well as people. [C, M16] Lewis and Mitchell answered: to count positions "violates the spirit of the letter-string domain"; one only needs to grasp what "successor" means in the new alphabet. [C, M12]

## 5. What other pages attribute

- CAS *Contested receptions*, l.22: her "working criteria", with "not deducible from the components alone" and "sufficient conditions". Not confirmed. [U] The 2014 definition (idea 4) can stand in.
- Same page, l.36, "chapters 17–19" against Horgan: [U].
- CAS *Key persons*, l.22: "best contemporary synthesis", "clearest pedagogical voice": unsourced praise. "Student of Holland and Hofstadter": backed.
- Seed, ring, glossary: nothing.

## 6. References ready to paste

Existing entries, unchanged on the page: `mitchell-1992`, `mitchell-1993`, `mitchell-1996`, `mitchell-2009`, `mitchell-2019`. New:

- <span id="beger-2026"></span>**Beger, Claas**, and others, with Melanie Mitchell (2026). [Distinguishing performance from competence in evaluations of humanlike abstract reasoning](https://arxiv.org/abs/2510.02125). *NeurIPS 2026*, Track on Evaluations and Datasets.
- <span id="forbus-1998"></span>**Forbus, Kenneth D.**, [Dedre Gentner](https://en.wikipedia.org/wiki/Dedre_Gentner), Arthur B. Markman and Ronald W. Ferguson (1998). [Analogy just looks like high level perception](https://www.qrg.northwestern.edu/papers/Files/Analogy_Just_Looks_Like_1998_Gentner.pdf). *Journal of Experimental & Theoretical Artificial Intelligence* 10(2): 231–257.
- <span id="lewis-2024"></span>**Lewis, Martha** and Melanie Mitchell (2024). [Evaluating the robustness of analogical reasoning in large language models](https://arxiv.org/abs/2411.14215). arXiv:2411.14215.
- <span id="mitchell-1996b"></span>**Mitchell, Melanie**, [James P. Crutchfield](https://en.wikipedia.org/wiki/James_P._Crutchfield) and Rajarshi Das (1996). [Evolving cellular automata with genetic algorithms: a review of recent work](https://melaniemitchell.me/PapersContent/evca-review.pdf).
- <span id="mitchell-1998"></span>**Mitchell, Melanie** and [Stephanie Forrest](https://en.wikipedia.org/wiki/Stephanie_Forrest) (1998). [Fitness landscapes: Royal Road functions](https://melaniemitchell.me/PapersContent/handbook-of-ec-rr.pdf). In *Handbook of Evolutionary Computation*.
- <span id="mitchell-2001"></span>**Mitchell, Melanie** (2001). [Analogy-making as a complex adaptive system](https://melaniemitchell.me/PapersContent/amcas.pdf). In Lee Segel and Irun Cohen (eds), *Design Principles for the Immune System and Other Distributed Autonomous Systems*. New York: Oxford University Press.
- <span id="mitchell-2014"></span>**Mitchell, Melanie** (2014). [How can the study of complexity transform our understanding of the world?](https://melaniemitchell.me/EssaysContent/MitchellBigQuestionsEssay.pdf) *Big Questions Online*.
- <span id="mitchell-2020"></span>**Mitchell, Melanie** (2020). [On crashing the barrier of meaning in artificial intelligence](https://doi.org/10.1609/aimag.v41i2.5259). *AI Magazine* 41(2): 86–92.
- <span id="mitchell-2021"></span>**Mitchell, Melanie** (2021). [Abstraction and analogy-making in artificial intelligence](https://arxiv.org/abs/2102.10717). *Annals of the New York Academy of Sciences* 1505(1): 79–101.
- <span id="mitchell-2021b"></span>**Mitchell, Melanie** (2021). [Why AI is harder than we think](https://arxiv.org/abs/2104.12871). arXiv:2104.12871.
- <span id="mitchell-2023"></span>**Mitchell, Melanie** and [David C. Krakauer](https://en.wikipedia.org/wiki/David_Krakauer) (2023). [The debate over understanding in AI's large language models](https://arxiv.org/abs/2210.13966). *Proceedings of the National Academy of Sciences* 120(13).
- <span id="webb-2023"></span>**Webb, Taylor**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak) and Hongjing Lu (2023). [Emergent analogical reasoning in large language models](https://arxiv.org/abs/2212.09196). *Nature Human Behaviour* 7(9): 1526–1541.
- <span id="webb-2024"></span>**Webb, Taylor**, [Keith J. Holyoak](https://en.wikipedia.org/wiki/Keith_Holyoak) and Hongjing Lu (2024). [Evidence from counterfactual tasks supports emergent analogical reasoning in large language models](https://arxiv.org/abs/2404.13070). arXiv:2404.13070.

## 7. Open checks and blocked

- None of her books was opened; they are reported through the papers.
- M9, M11, M12, M15 and M16 were read in the arXiv copies.
- External biography link: M2 answers. Blocked: ACM *Ubiquity*.

## 8. Placement and discard

**Placement options [S]**
- Thread: seeing one thing as another (1), parts that compute together (3), the test put to machines (5, 6).
- *Hofstadter* has a page: link him.

**Discard:** other prizes; reviews in praise (N26); Horgan.
