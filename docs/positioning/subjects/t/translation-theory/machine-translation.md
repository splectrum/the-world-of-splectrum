---
layout: default
lastmod: 2026-12-31
title: "Machine Translation"
description: "Machine translation: from rules to neural networks and language models, how good it is, what it does to translators, and whether it understands."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Translation theory](/positioning/subjects/t/translation-theory/) > Machine Translation

# Machine Translation

Hold a telephone over a menu, and it shows the dishes in your own language. Machine translation is translation done by a computer program. It was one of the first uses of computers for anything but numbers ([Dorothy Kenny](#kenny-2022), 2022). The programs have been built in four ways, one after another. How good they are, and whether they understand anything, is disputed.

---

## The first hopes

**Weaver's memorandum.** Computers had broken secret codes in the war. Perhaps a Russian text is really English in a strange code, wrote the mathematician [Warren Weaver](#weaver-1949) (1949). [Norbert Wiener](/positioning/persons/w/wiener/) had told him that words have edges too vague for that. But Weaver also saw a way out: a word can be settled by its neighbours. Is *fast* here quick, or firmly fixed?

**The Georgetown–IBM experiment.** In January 1954 a computer translated more than sixty chosen Russian sentences into English, with 250 words and six rules. In five years the thing might be done, said one of its makers. It was meant to win money for research, and it did ([John Hutchins](#hutchins-2004), 2004).

**The box in the pen.** "The box was in the pen." We know that this *pen* is a playpen, since a box does not fit into a writing pen. A machine would have to know such things about the whole world, argued [Yehoshua Bar-Hillel](#bar-hillel-1960) (1960), and he thought that hopeless. He argued for people and machines working together.

**The ALPAC report.** There is no useful machine translation, and none is in sight, found a committee of the American government in [1966](#alpac-1966). The money then largely stopped for some twenty years ([Hutchins](#hutchins-1996), 1996).

---

## Four ways of building one

**Rule-based translation.** People write dictionaries and rules of grammar for each pair of languages. This works where little is said and always in the same words. From 1977 a Canadian system turned the weather forecasts from English into French every day, with about a fifth left to people ([Benoît Thouin](#thouin-1982), 1982). But nobody can write down everything about a language.

**Statistical translation.** The proceedings of the Canadian parliament are kept in English and in French. From a great many such pairs a machine can count how often one word goes with another. From English texts it can count which words usually follow one another. It then takes the likeliest sentence ([Peter Brown and others](#brown-1990), 1990).

**Neural translation.** A *neural network* is a program with millions of inner numbers. It is shown human translations, and the numbers are changed little by little, until what it gives comes close to them. At first it had to press a whole sentence into one list of numbers before writing the translation ([Ilya Sutskever and others](#sutskever-2014), 2014). Then it learnt to look back, at each new word, to the words that matter for it ([Dzmitry Bahdanau and others](#bahdanau-2014), 2014). This is called *attention*. The *transformer* is built on it alone, and was first tried out on translation ([Ashish Vaswani and others](#vaswani-2017), 2017).

**Large language models** are transformers trained on text of every kind. Nobody built them for translating. In one that was studied, only a small part of the text it had read was translated text ([Eleftheria Briakou and others](#briakou-2023), 2023). Translating is one of the many things that one can ask of them.

---

## How good is it?

**Automatic scores.** To judge thousands of sentences by hand is slow. So one lets a program count how many short runs of words a translation shares with one made by a person (*BLEU*; [Kishore Papineni and others](#papineni-2002), 2002). But a good translation may use quite other words. Newer programs therefore compare meanings, and people still have the last word.

**The yearly comparison.** Every year researchers enter their systems in a comparison (*WMT*), and people judge the results. In [2026](#kocmi-2026) the best system was among the best in 17 of 23 pairs of languages. Human translations were judged beside them, and were among the best in 8 of the 12 pairs that had one. That people do not always come out on top shows how hard translating is, write the organisers. It may also show the taste of the judges ([Tom Kocmi and others](#kocmi-2026), 2026).

**Human parity.** In 2018 a team at Microsoft claimed to have translated Chinese news as well as people ([Hany Hassan and others](#hassan-2018), 2018). Judges who see the whole text, and not single sentences, find the human one better, answered [Samuel Läubli and others](#laubli-2018) (2018). A sentence may be right by itself and still not fit the one before.

**Gender bias.** "The doctor asked the nurse to help her." The doctor is a woman, and yet in Spanish it became *el doctor*, a man. All the systems that were tested in 2019 made such mistakes ([Gabriel Stanovsky and others](#stanovsky-2019), 2019). In 2026 most got it right when the text showed who was meant. When it did not, all that could be tested followed the stereotype. A few avoided the choice by writing *they* ([Kocmi and others](#kocmi-2026), 2026).

**Languages with few texts.** The machine learns from what has been written and translated, and for most languages of the world that is little. A project at Meta set out to cover two hundred of them ([2022](#nllb-2022)). In a comparison of [2025](#kocmi-2025) what came out in Maasai was still mostly unusable.

**Novels.** Readers with training preferred the work of professional translators to that of language models, which was more literal and less varied ([Ran Zhang and others](#zhang-2025), 2025). To count mistakes, as is usually done, did not show this difference.

---

## What it does to translators

**Translation memory.** A program keeps every sentence that a translator has done, and offers it again when the same or a like one comes up. Translators have worked with this since long before the machine wrote whole texts for them.

**Post-editing.** More and more translators correct what a machine has made ([Joss Moorkens](#moorkens-2022), 2022). It goes faster, and pays less. Large firms cut the work into small, closely watched pieces, as factories once did, argues [Moorkens](#moorkens-2020) (2020). And the machine still lives from the work of people, since it has learnt from their translations ([Kenny](#kenny-2022), 2022).

---

## Does it understand?

**The shallowness objection.** A couple have everything twice, his car and her car, his towels and her towels. In French *his* and *her* are the same word here, and the program that put this into French did not notice that the point was lost. It does not think of cars or towels at all, but only shifts words about, objected [Douglas Hofstadter](#hofstadter-2018) (2018), who writes on minds and machines. To say that it does not read, answered [Jeffrey Shallit](#shallit-2018) (2018), is like saying that an aeroplane does not fly because it does not flap its wings.

**Form without meaning.** An octopus taps the cable between two people on two islands. It learns which signals follow which, and one day it answers in the place of one of them. For small talk this does. Then the other calls that a bear is coming, and asks what can be done with a few sticks. The octopus has never seen a stick or a bear, and has no useful answer. This is how [Emily Bender and Alexander Koller](#bender-2020) (2020) picture a system that has learnt from text alone. To translate well it may not need to understand, they grant.

**Meaning as relation.** Much of what a word means lies in how it hangs together with other words and ideas, argue [Steven Piantadosi and Felix Hill](#piantadosi-2022) (2022), and this part a language model may well have.

An older form of the dispute is the *Chinese room* of [John Searle](/positioning/persons/s/searle/), told on his page. What language models show about grammar is told under [nativism](/positioning/subjects/n/nativism/).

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
- <span id="kenny-2022"></span>**Kenny, Dorothy** (2022). [Human and machine translation](https://doi.org/10.5281/zenodo.6759976). In Dorothy Kenny (ed.), *Machine Translation for Everyone: Empowering Users in the Age of Artificial Intelligence*. Berlin: Language Science Press.
- <span id="kocmi-2025"></span>**Kocmi, Tom** and others (2025). [Findings of the WMT25 General Machine Translation Shared Task: time to stop evaluating on easy test sets](https://aclanthology.org/2025.wmt-1.22/). *Proceedings of the Tenth Conference on Machine Translation*, 355–413.
- <span id="kocmi-2026"></span>**Kocmi, Tom** and others (2026). [Findings of the WMT26 General Machine Translation Shared Task: contrastive dynamic human evaluation at scale](https://aclanthology.org/2026.wmt-main.48/). *Proceedings of the Eleventh Conference on Machine Translation*, 873–923.
- <span id="laubli-2018"></span>**Läubli, Samuel**, Rico Sennrich and Martin Volk (2018). [Has machine translation achieved human parity?](https://aclanthology.org/D18-1512.pdf) EMNLP 2018, 4791–4796.
- <span id="moorkens-2020"></span>**Moorkens, Joss** (2020). ["A tiny cog in a large machine"](https://doras.dcu.ie/24968). *Translation Spaces* 9(1): 12–34.
- <span id="moorkens-2022"></span>**Moorkens, Joss** (2022). [Ethics and machine translation](https://doi.org/10.5281/zenodo.6759984). In Dorothy Kenny (ed.), *Machine Translation for Everyone*, 121–140. Berlin: Language Science Press.
- <span id="nllb-2022"></span>**NLLB Team** (2022). [No language left behind: scaling human-centered machine translation](https://arxiv.org/abs/2207.04672). arXiv.
- <span id="papineni-2002"></span>**Papineni, Kishore**, Salim Roukos, Todd Ward and Wei-Jing Zhu (2002). [BLEU: a method for automatic evaluation of machine translation](https://doi.org/10.3115/1073083.1073135). *Proceedings of the 40th Annual Meeting of the Association for Computational Linguistics*: 311–318.
- <span id="piantadosi-2022"></span>**Piantadosi, Steven T.** and Felix Hill (2022). [Meaning without reference in large language models](https://arxiv.org/abs/2208.02957). arXiv.
- <span id="shallit-2018"></span>**[Shallit, Jeffrey](https://en.wikipedia.org/wiki/Jeffrey_Shallit)** (2018). [Doug Hofstadter, flight, and AI](https://recursed.blogspot.com/2018/02/doug-hofstadter-flight-and-ai.html). *Recursivity*, 2 February.
- <span id="stanovsky-2019"></span>**Stanovsky, Gabriel**, Noah A. Smith and Luke Zettlemoyer (2019). [Evaluating gender bias in machine translation](https://aclanthology.org/P19-1164.pdf). ACL 2019, 1679–1684.
- <span id="sutskever-2014"></span>**[Sutskever, Ilya](https://en.wikipedia.org/wiki/Ilya_Sutskever)**, Oriol Vinyals and Quoc V. Le (2014). [Sequence to sequence learning with neural networks](https://arxiv.org/abs/1409.3215). NIPS 2014.
- <span id="thouin-1982"></span>**Thouin, Benoît** (1982). [The METEO system](https://aclanthology.org/www.mt-archive.info/Aslib-1981-Thouin.pdf). In Veronica Lawson (ed.), *Practical Experience of Machine Translation*, 39–44. Amsterdam: North-Holland.
- <span id="vaswani-2017"></span>**Vaswani, Ashish** and others (2017). [Attention is all you need](https://arxiv.org/abs/1706.03762). NIPS 2017.
- <span id="weaver-1949"></span>**[Weaver, Warren](https://en.wikipedia.org/wiki/Warren_Weaver)** (1949). [Translation](https://aclanthology.org/www.mt-archive.info/Weaver-1949.pdf). Memorandum, Rockefeller Foundation, 15 July 1949.
- <span id="zhang-2025"></span>**Zhang, Ran**, Wei Zhao and Steffen Eger (2025). [How good are LLMs for literary translation, really? Literary translation evaluation with humans and LLMs](https://doi.org/10.18653/v1/2025.naacl-long.548) *Proceedings of NAACL 2025*: 10961–10988. [arXiv:2410.18697](https://arxiv.org/abs/2410.18697).
