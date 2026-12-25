---
layout: default
lastmod: 2026-12-25
title: "Machine translation"
description: "Machine translation explained: Weaver's memorandum, rules, statistics, neural networks and language models, how good it is, and whether it understands."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Translation theory](/positioning/subjects/t/translation-theory/) > Machine translation

# Machine translation

Machine translation is translation done by a computer program. It was one of the first uses of computers for anything but numbers ([Dorothy Kenny](#kenny-2022), 2022). The programs have been built in four ways, one after another: by rules, by counting, by neural networks and by large language models. How good they are, and whether they understand anything, is disputed.

---

## The first hopes

**Weaver's memorandum.** In a memorandum of 1949 the American mathematician [Warren Weaver](#weaver-1949) proposed using the new computers to translate. He quotes there a letter he had written to [Norbert Wiener](/positioning/persons/w/wiener/): "When I look at an article in Russian, I say 'This is really written in English, but it has been coded in some strange symbols. I will now proceed to decode.'" Wiener had answered that the words of different languages have boundaries too vague for this. Weaver kept the idea, and added others. A word could be settled by its neighbours: is *fast* here rapid, or motionless? Statistics could help, and so could whatever all languages have in common. He did not expect perfect translations.

**The Georgetown–IBM demonstration.** In January 1954 IBM and Georgetown University had a computer translate more than sixty chosen sentences from Russian into English, with 250 words and six rules. Léon Dostert of Georgetown predicted that in five years, perhaps three, the thing might be done for important fields. The demonstration was meant to win funds, and did ([John Hutchins](#hutchins-2004), 2004).

**The box in the pen.** Take the sentence "The box was in the pen". We know that the pen is a playpen for a child, since a box does not fit into a writing pen. A machine would need to know such things about the whole world, argued [Yehoshua Bar-Hillel](#bar-hillel-1960) (1960), and this he thought out of reach. He was for machine and human working together.

**The ALPAC report.** A committee that advised the American government found in [1966](#alpac-1966) that there was no useful machine translation, and no prospect of it in the near future. It recommended the study of language by computer, and help for human translators. American funding then largely stopped for some twenty years ([Hutchins](#hutchins-1996), 1996).

---

## Four ways of building one

**By rules.** People write dictionaries and rules of grammar for each pair of languages. This works where the language is narrow. From 1977 the Canadian system Météo turned weather forecasts from English into French every day. It translated about four fifths of the text, and left the rest to human translators ([Benoît Thouin](#thouin-1982), 1982). But nobody can write down everything that is needed ([Kenny](#kenny-2022), 2022).

**By counting** (*statistical machine translation*). [Peter Brown and others](#brown-1990) at IBM (1990) took the proceedings of the Canadian parliament, which are kept in English and in French. From a great many pairs of sentences the machine worked out how likely one word is to be the translation of another. A second count told it which sequences of words are usual in the language translated into. It then chose the likeliest result.

**By neural networks** (*neural machine translation*). A neural network is a program with millions of inner numbers. It is shown human translations, and the numbers are adjusted until its own output comes close to them ([Kenny](#kenny-2022), 2022). [Ilya Sutskever and others](#sutskever-2014) (2014) had one network turn a sentence into a list of numbers, and a second one write the translation from that list. [Dzmitry Bahdanau and others](#bahdanau-2014) (2014) let the system look back, for each new word, at those parts of the sentence that matter for it. This is called **attention**. Google began to go over to neural translation in 2016 ([Yonghui Wu and others](#wu-2016), 2016). The **transformer** of [Ashish Vaswani and others](#vaswani-2017) (2017), which is built on attention alone, was tested on translation, and most of today's language models are built on it ([Andrea Matarazzo and Riccardo Torlone](#matarazzo-2025), 2025).

**By large language models.** These are trained mostly on text of every kind. In one model that was studied, translations were only a small part of it ([Eleftheria Briakou and others](#briakou-2023), 2023). They translate as one of the many things they can be asked to do.

---

## How good is it?

**The yearly comparison.** Every year researchers enter their systems in a comparison held at the Conference on Machine Translation (WMT). The organisers add other systems, and people judge the results. The best systems, among which the judgements show no clear winner, form the top group. In [2024](#kocmi-2024) the best system was a general language model, in the top group in 9 of 11 language pairs. In [2026](#kocmi-2026) the best was in it in 17 of 23 pairs. Human translations, some of them corrected machine output, are judged alongside; in 2026 they were in the top group in 8 of the 12 pairs that had one. That people do not always come out on top shows how hard translation is, the organisers write, but may also reflect the judges' taste in style and wording ([Tom Kocmi and others](#kocmi-2026), 2026).

**As good as people?** For Chinese news in English a team at Microsoft claimed in 2018 to have reached "human parity" ([Hany Hassan and others](#hassan-2018), 2018). Judges who see whole documents, and not single sentences, prefer the human translation more clearly, answered [Samuel Läubli and others](#laubli-2018) (2018). With professional translators as judges, and with texts first written in Chinese, parity had not been reached, found [Antonio Toral and others](#toral-2018) (2018).

**Where it goes wrong.**

- *Gender.* "The doctor asked the nurse to help her in the procedure": the doctor is a woman, but the Spanish came out as *el doctor*, a man. All the systems that [Gabriel Stanovsky and others](#stanovsky-2019) (2019) tested made such mistakes. In a test of 2026 from Turkish, whose pronoun *o* stands for he, she and it, systems got this right almost always when the text showed whether a man or a woman was meant. When it did not, most still leaned towards the stereotype and towards *he* ([Kocmi and others](#kocmi-2026), 2026).
- *Languages with few texts.* The machine learns from what has been written and translated, and for most languages this is little. A project at Meta set out in [2022](#nllb-2022) to cover two hundred languages. In the comparison of [2025](#kocmi-2025) the output in Maasai was still largely unusable.
- *Figures of speech and wordplay* remain difficult ([Kocmi and others](#kocmi-2026), 2026).

---

## What it does to translators

The machine still lives off the work of human translators, writes [Kenny](#kenny-2022) (2022), and readers need to learn when it can be trusted. Large firms cut the work into small, closely watched tasks, argues [Joss Moorkens](#moorkens-2020) (2020), as factories did under Frederick Taylor's "scientific management". A growing part of the trade is **post-editing**, the correcting of what a machine has translated ([Moorkens](#moorkens-2022), 2022).

---

## Does it understand?

**It only processes text.** Google Translate does not read in the normal human sense, wrote [Douglas Hofstadter](#hofstadter-2018) (2018): "It's processing text" (quoted by [Jeffrey Shallit](#shallit-2018), 2018). [Emily Bender and Alexander Koller](#bender-2020) (2020) imagine an octopus that taps the cable between two people on two islands. It learns which signals follow on which, but not what they are about. Then it cuts the cable and answers in the place of one of them. When the other is chased by a bear, and asks for a way to defend herself with a few sticks, the octopus has no useful answer. Accurate machine translation, they add, may not require understanding at all. [John Searle](/positioning/persons/s/searle/) had argued with his *Chinese room* that working on signs is not yet understanding.

**Replies.** To say that the machine does not read is like saying that an aeroplane does not fly because it does not flap its wings, answered [Shallit](#shallit-2018) to Hofstadter. Much of meaning lies in how concepts are related to one another, argue [Steven Piantadosi and Felix Hill](#piantadosi-2022) (2022), and this part of it language models may have.

---

## References

- <span id="alpac-1966"></span>**Automatic Language Processing Advisory Committee (ALPAC)** (1966). [*Language and Machines: Computers in Translation and Linguistics*](https://aclanthology.org/www.mt-archive.info/ALPAC-1966.pdf). Washington, DC: National Academy of Sciences, National Research Council.
- <span id="bahdanau-2014"></span>**Bahdanau, Dzmitry**, Kyunghyun Cho and Yoshua Bengio (2014). [Neural machine translation by jointly learning to align and translate](https://arxiv.org/abs/1409.0473). ICLR 2015.
- <span id="bar-hillel-1960"></span>**[Bar-Hillel, Yehoshua](https://en.wikipedia.org/wiki/Yehoshua_Bar-Hillel)** (1960). [The present status of automatic translation of languages](https://aclanthology.org/www.mt-archive.info/Bar-Hillel-1960.pdf). *Advances in Computers* 1: 91–163.
- <span id="bender-2020"></span>**[Bender, Emily M.](https://en.wikipedia.org/wiki/Emily_M._Bender)** and Alexander Koller (2020). [Climbing towards NLU: on meaning, form, and understanding in the age of data](https://doi.org/10.18653/v1/2020.acl-main.463). In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics*, 5185–5198.
- <span id="briakou-2023"></span>**Briakou, Eleftheria**, Colin Cherry and George Foster (2023). [Searching for needles in a haystack: on the role of incidental bilingualism in PaLM's translation capability](https://arxiv.org/abs/2305.10266). arXiv.
- <span id="brown-1990"></span>**Brown, Peter F.** and others (1990). [A statistical approach to machine translation](https://aclanthology.org/J90-2002/). *Computational Linguistics* 16(2): 79–85.
- <span id="hassan-2018"></span>**Hassan, Hany** and others (2018). [Achieving human parity on automatic Chinese to English news translation](https://arxiv.org/abs/1803.05567). arXiv.
- <span id="hofstadter-2018"></span>**[Hofstadter, Douglas](https://en.wikipedia.org/wiki/Douglas_Hofstadter)** (2018). [The shallowness of Google Translate](https://www.theatlantic.com/technology/archive/2018/01/the-shallowness-of-google-translate/551570/). *The Atlantic*, 30 January.
- <span id="hutchins-1996"></span>**[Hutchins, W. John](https://en.wikipedia.org/wiki/W._John_Hutchins)** (1996). [ALPAC: the (in)famous report](https://aclanthology.org/www.mt-archive.info/90/MTNI-1996-Hutchins.pdf). *MT News International* 14: 9–12.
- <span id="hutchins-2004"></span>**[Hutchins, W. John](https://en.wikipedia.org/wiki/W._John_Hutchins)** (2004). [The Georgetown–IBM experiment demonstrated in January 1954](https://aclanthology.org/www.mt-archive.info/00/AMTA-2004-Hutchins.pdf). AMTA 2004, 102–114.
- <span id="kenny-2022"></span>**Kenny, Dorothy** (2022). [Human and machine translation](https://doi.org/10.5281/zenodo.6759976). In *Machine Translation for Everyone*. Berlin: Language Science Press.
- <span id="kocmi-2025"></span>**Kocmi, Tom** and others (2025). [Findings of the WMT25 General Machine Translation Shared Task: time to stop evaluating on easy test sets](https://aclanthology.org/2025.wmt-1.22/). *Proceedings of the Tenth Conference on Machine Translation*, 355–413.
- <span id="kocmi-2026"></span>**Kocmi, Tom** and others (2026). [Findings of the WMT26 General Machine Translation Shared Task: contrastive dynamic human evaluation at scale](https://aclanthology.org/2026.wmt-main.48/). *Proceedings of the Eleventh Conference on Machine Translation*, 873–923.
- <span id="kocmi-2024"></span>**Kocmi, Tom**, Eleftherios Avramidis, Rachel Bawden, Ondřej Bojar and others (2024). [Findings of the WMT24 General Machine Translation Shared Task: the LLM era is here but MT is not solved yet](https://doi.org/10.18653/v1/2024.wmt-1.1). In *Proceedings of the Ninth Conference on Machine Translation*, 1–46. [Open copy](https://www2.statmt.org/wmt24/pdf/2024.wmt-1.1.pdf).
- <span id="laubli-2018"></span>**Läubli, Samuel**, Rico Sennrich and Martin Volk (2018). [Has machine translation achieved human parity?](https://aclanthology.org/D18-1512.pdf) EMNLP 2018, 4791–4796.
- <span id="matarazzo-2025"></span>**Matarazzo, Andrea** and Riccardo Torlone (2025). [A survey on large language models with some insights on their capabilities and limitations](https://arxiv.org/abs/2501.04040). arXiv.
- <span id="moorkens-2020"></span>**Moorkens, Joss** (2020). ["A tiny cog in a large machine"](https://doras.dcu.ie/24968). *Translation Spaces* 9(1): 12–34.
- <span id="moorkens-2022"></span>**Moorkens, Joss** (2022). [Ethics and machine translation](https://doi.org/10.5281/zenodo.6759984). In Dorothy Kenny (ed.), *Machine Translation for Everyone*, 121–140. Berlin: Language Science Press.
- <span id="nllb-2022"></span>**NLLB Team** (2022). [No language left behind: scaling human-centered machine translation](https://arxiv.org/abs/2207.04672). arXiv.
- <span id="piantadosi-2022"></span>**Piantadosi, Steven T.** and Felix Hill (2022). [Meaning without reference in large language models](https://arxiv.org/abs/2208.02957). arXiv.
- <span id="shallit-2018"></span>**[Shallit, Jeffrey](https://en.wikipedia.org/wiki/Jeffrey_Shallit)** (2018). [Doug Hofstadter, flight, and AI](https://recursed.blogspot.com/2018/02/doug-hofstadter-flight-and-ai.html). *Recursivity*, 2 February.
- <span id="stanovsky-2019"></span>**Stanovsky, Gabriel**, Noah A. Smith and Luke Zettlemoyer (2019). [Evaluating gender bias in machine translation](https://aclanthology.org/P19-1164.pdf). ACL 2019, 1679–1684.
- <span id="sutskever-2014"></span>**[Sutskever, Ilya](https://en.wikipedia.org/wiki/Ilya_Sutskever)**, Oriol Vinyals and Quoc V. Le (2014). [Sequence to sequence learning with neural networks](https://arxiv.org/abs/1409.3215). NIPS 2014.
- <span id="thouin-1982"></span>**Thouin, Benoît** (1982). [The METEO system](https://aclanthology.org/www.mt-archive.info/Aslib-1981-Thouin.pdf). In Veronica Lawson (ed.), *Practical Experience of Machine Translation*, 39–44. Amsterdam: North-Holland.
- <span id="toral-2018"></span>**Toral, Antonio**, Sheila Castilho, Ke Hu and Andy Way (2018). [Attaining the unattainable? Reassessing claims of human parity in neural machine translation](https://aclanthology.org/W18-6312/). *Proceedings of the Third Conference on Machine Translation*, 113–123.
- <span id="vaswani-2017"></span>**Vaswani, Ashish** and others (2017). [Attention is all you need](https://arxiv.org/abs/1706.03762). NIPS 2017.
- <span id="weaver-1949"></span>**[Weaver, Warren](https://en.wikipedia.org/wiki/Warren_Weaver)** (1949). [Translation](https://aclanthology.org/www.mt-archive.info/Weaver-1949.pdf). Memorandum, Rockefeller Foundation, 15 July 1949.
- <span id="wu-2016"></span>**Wu, Yonghui** and others (2016). [Google's neural machine translation system: bridging the gap between human and machine translation](https://arxiv.org/abs/1609.08144). arXiv.

---

See also: [Philosophy of language](/positioning/subjects/l/language/philosophy-of-language/)
