# Gastaldi — checked material for the rework

2026-12-24. **REWRITE of the form**: the facts hold (one attribution apart), but the page is built from quotations and titles, and the ideas are hard to find. Checked at the source named unless marked. **G21** = `gastaldi-2021a`, **GP** = `gastaldi-2021b` (author's versions on his site); **N** = `bradley-2024`; **T** = `gastaldi-2025`; **I** = `gastaldi-2026a`. **EN** = earlier note, checked twice, not reopened: `git show 509b41b8^:plan/why-a-cathedral/persons/gastaldi-research.md`.

## Life

Degree in political science, Rosario, Argentina (2004); philosophy and mathematics in Paris; doctorate Bordeaux 2014 (EN). Taught philosophy and the history of ideas at the art school of Montpellier from 2012; Marie Skłodowska-Curie fellow at ETH Zurich 2019–2023; now at ETH's Institute for Machine Learning, where he is taking a second doctorate, in computer science (his site, news to November 2026). No birth year and no nationality in any source: give neither.

## Main ideas

- **The structuralist hypothesis** (G21, § 5.2 and 6) — *field; used by structuralism, category-theory-of-language*. Held. Meaning is the effect of structure: which words can stand where conveys meaning only because a hidden structure decides which values are possible. The name is his ("what we can call"). Units are not there first and then put together; they arise when a shapeless stream is cut up, sound and meaning at once.
- **What word embeddings show** (G21) — *used by structuralism, category-theory-of-language*. Held. A *word embedding* gives each word a list of numbers, learned from the words around it. This amounts to compressing a table of words against their contexts. He asks what theory of meaning follows, and answers: not that meaning is use, as is commonly said, but structuralism, from Harris back to Saussure and Hjelmslev.
- **Game rather than tool** (G21, § 4.3) — *field*. Held. On this view language is less like a hammer, which each uses as he likes, than like chess, where rules fix which moves count. The image is Wittgenstein's word turned to Gastaldi's end. Wittgenstein himself also compares words to tools (*Philosophical Investigations* § 11; EN), so do not give the contrast as his. Gastaldi adds that the rules of language are looser, and that play can make new ones.
- **Paradigms as types** (GP, with Luc Pellissier) — *used by category-theory-of-language*. Held. A *paradigm* is a class of units that can replace one another in a place: *me*, *you*, *her*. In proof theory a *type* can be defined by what its members combine with. The two authors propose to treat paradigms as such types.
- **Formal concepts and a return to structuralism** (N, with Bradley and Terilla) — *used by bradley-td, terilla, structuralism, category-theory-of-language*. Held, but *formal concept* is not explained. It is a class of words together with the contexts they share, each fixing the other, for example the vowels among the letters. The three argue that this mathematics supports a return to structuralism. The claim is theirs together, not his alone.
- **Types and nuclei** (I) — *used by terilla, category-theory-of-language*. Held. Types from linear logic and the fixed points of a construction in category theory are, in the paper's setting, the same objects. Preprint; pure mathematics, no language data.
- **Tokenisation** (T) — *used by terilla*. Held without the result: the exact conditions under which cutting text into pieces keeps the statistics of the text right.
- **Signs in the history of logic** — *field*. Held. The thesis: logic became mathematical by way of work on signs (EN). One sentence on the later chapters.

## Firm words and present statements to correct

- "He argues that word embeddings work because they implicitly factorise a table": that word2vec does so was **shown by Omer Levy and Yoav Goldberg** (2014), and he reports it as theirs (G21, § 3.1). His own part is what it means for a theory of meaning.
- "Reads language models": G21 treats word embeddings, not language models. N says that present models do *not* show the structure at work in them.

## Critics

**Form alone gives no meaning**: Bender and Koller (2020), who take meaning to be the relation of form to what a speaker intends. They wrote before N and do not answer him; N answers them. No criticism of the structuralist hypothesis by name was found (EN, one search).

## References

Can go: `gastaldi-2016`, `gastaldi-2022`, `gastaldi-2024`, `sriraman-2024`, `manning-1999`, unless a sentence uses them. Add `harris-1954` from `subjects/s/structuralism.md`, and

- <span id="levy-2014"></span>**Levy, Omer** and Yoav Goldberg (2014). [Neural word embedding as implicit matrix factorization](https://papers.nips.cc/paper/5477-neural-word-embedding-as-implicit-matrix-factorization). *Advances in Neural Information Processing Systems* 27.

## Linking pages

- structuralism and category-theory-of-language both give the factorisation as what Gastaldi "argued": credit Levy and Goldberg (2014).
- category-theory-of-language calls the calculus of I "of the Lambek kind": right for the present version ("Lambek-like").
- bradley-td, terilla: no error. The post *The Cathedral Cavern* names him without a link; nothing in it conflicts.
