---
layout: default
lastmod: 2026-12-24
title: "Alfred Tarski (1901–1983)"
description: "Alfred Tarski: the semantic conception of truth, Convention T, object language and metalanguage, the undefinability theorem and logical consequence."
summary: 'Alfred Tarski was the Polish-American logician who showed how *truth* can be defined exactly for a formal language. The definition has to be given, he argued, in a second, richer language (*metalanguage*), since a language that speaks of its own truth runs into the paradox of the liar. No consistent formal language strong enough for arithmetic can define its own truth (*undefinability theorem*). For everyday languages an exact definition is not possible, he held. He also said exactly what it means that one sentence follows from others (*logical consequence*), and was one of the founders of *model theory*.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Tarski

# Alfred Tarski (1901–1983)

{% include person-summary.html %}

[Tarski](https://plato.stanford.edu/entries/tarski/) was born in Warsaw in 1901 as Alfred Tajtelbaum, and changed his name in 1923. He took his doctorate in 1924 under Stanisław Leśniewski. Until 1939 he taught at a high school and held minor posts at the university. In August 1939 he travelled to a congress in the United States, and the war kept him there. From 1942 he taught at Berkeley, where he built up a school of logic. He died in 1983.

---

## Truth

**The semantic conception of truth** is Tarski's name for his account of truth as a relation between sentences and what they speak about. He wanted to catch in exact form what [Aristotle](/positioning/persons/a/aristotle/) had said: to say of what is that it is, is true. He carried this out in ["The concept of truth in formalized languages"](#tarski-1935) (1933).

**Convention T** is the test that a definition of truth has to pass. From the definition one must be able to prove, for each sentence of the language, a sentence such as this: "Schnee ist weiss" is true if and only if snow is white. Here English speaks about a sentence of German. On the left stands the name of the sentence, and on the right its translation. Convention T is not itself the definition, and it takes for granted that we know what a translation is ([1933](#tarski-1935)).

**Satisfaction** is the idea with which Tarski builds the definition. An expression with a gap in it is *satisfied* by the things of which it holds. "*x* is a city" is satisfied by London, but not by the Thames ([Jan Woleński](#wolenski-iep)). First one lays down what satisfies the simplest expressions, and then, step by step, what satisfies those that are put together from them. With this it is also settled which sentences are true.

**Object language and metalanguage.** Truth for one language, the *object language*, is defined in another, the *metalanguage*. This can say all that the first can say, and can also speak about its sentences. The metalanguage can in turn become the object of a third, and so there is a whole *hierarchy of languages* ([1944](#tarski-1944)).

**The liar paradox** is the reason for the two languages. "This sentence is false" is false if it is true, and true if it is false. A language that can name its own sentences and call them true or false (*semantically closed*) is inconsistent, Tarski argued, as long as ordinary logic holds ([1944](#tarski-1944)). The diagnosis came from his teacher Leśniewski ([Woleński](#wolenski-iep)).

**The undefinability theorem.** If a system is consistent and strong enough for arithmetic, truth for its sentences cannot be defined in its own language. A stronger language can define it. The theorem usually bears Tarski's name, and he published it. [Kurt Gödel](/positioning/persons/g/godel/) had found it before him, in 1930, but had not printed it ([Panu Raatikainen](#raatikainen-2025)). The proof is of the same kind as the one Gödel used for incompleteness. What such proofs have in common is told under [F. William Lawvere](/positioning/persons/l/lawvere/).

**Natural languages.** An exact definition of truth is possible only for languages whose structure is exactly laid down, Tarski held. For the languages that people speak it can, for him, only be approximate ([1944](#tarski-1944)). [Donald Davidson](/positioning/persons/d/davidson/) nevertheless took such a definition as his model for a theory of what sentences of a natural language mean ([1967](#davidson-1967)). More is told under [natural and formal languages](/positioning/subjects/l/language/formal-languages/natural-and-formal-languages/).

**Truth as correspondence.** Whether Tarski's definition is a *correspondence theory*, on which truth is agreement with reality, is disputed. He sometimes suggested it himself, but later had reservations about words like *agreement*. His definition speaks of no facts, and those who hold other theories of truth can use it as well ([Michael Glanzberg](#glanzberg-2025); [Woleński](#wolenski-iep)). [Karl Popper](/positioning/persons/p/popper/) understood it as a correspondence theory.

---

## Logic and mathematics

**Logical consequence.** A sentence follows from others, on Tarski's definition of [1936](#tarski-1936), if it is true in every *model* in which they are true. A model is an interpretation of the words other than the logical ones, such as *and*, *not* and *all*. The thought was already in use, as he said himself, and new was the exact form ([Mario Gómez-Torrente](#gomez-torrente-2023)).

**Logical notions.** In a lecture of 1966 Tarski proposed that a notion is logical if it stays the same however one exchanges the things in the world for one another ([1986](#tarski-1986)).

**Model theory** studies how sentences of a formal language are related to the structures in which they are true. Tarski was one of its founders, with Anatoly Maltsev and Abraham Robinson, and gave it its name in 1954 ([Wilfrid Hodges](#hodges-2026)). With [Robert Vaught](#tarski-1957) he gave, in 1957, the definition of truth in a structure on which today's rests.

**A decision method for the real numbers.** Tarski found a method that settles for every sentence of the algebra of the real numbers, and of elementary geometry, whether it is true ([1948](#tarski-1948)). Gödel's incompleteness theorem does not apply here, since this theory cannot express the arithmetic of whole numbers.

**The Banach–Tarski paradox.** A ball can be cut into finitely many pieces from which two balls can be put together, each as large as the first. Tarski proved this with [Stefan Banach](#banach-1924) in 1924. The proof needs the *axiom of choice*, which is told under [Ernst Zermelo](/positioning/persons/z/zermelo/).

---

## Criticism

**A language can speak of its own truth.** What people say in everyday life cannot be sorted into fixed levels of language, objected [Saul Kripke](#kripke-1975) (1975). He described a language with a truth predicate of its own, in which some sentences are neither true nor false.

**The definition does not tell us what truth is**, objected [Hilary Putnam](#putnam-1985) (1985).

**What ties words to things stays open.** For the simplest words Tarski only lists what they stand for, objected [Hartry Field](#field-1972) (1972), and does not explain it.

---

## References

- <span id="banach-1924"></span>**[Banach, Stefan](https://en.wikipedia.org/wiki/Stefan_Banach)** and Alfred Tarski (1924). [Sur la décomposition des ensembles de points en parties respectivement congruentes](https://doi.org/10.4064/fm-6-1-244-277). *Fundamenta Mathematicae* 6: 244–277.
- <span id="davidson-1967"></span>**[Davidson, Donald](/positioning/persons/d/davidson/)** (1967). [Truth and meaning](https://doi.org/10.1007/BF00485035). *Synthese* 17(1): 304–323.
- <span id="field-1972"></span>**[Field, Hartry](https://en.wikipedia.org/wiki/Hartry_Field)** (1972). [Tarski's theory of truth](https://doi.org/10.2307/2024879). *The Journal of Philosophy* 69(13): 347–375.
- <span id="glanzberg-2025"></span>**[Glanzberg, Michael](https://en.wikipedia.org/wiki/Michael_Glanzberg)** (2025). [Truth](https://plato.stanford.edu/entries/truth/). *Stanford Encyclopedia of Philosophy* (first published 13 June 2006; substantive revision 27 June 2025).
- <span id="gomez-torrente-2023"></span>**Gómez-Torrente, Mario** (2023). [Alfred Tarski](https://plato.stanford.edu/entries/tarski/). *Stanford Encyclopedia of Philosophy* (first published 30 October 2006; substantive revision 28 January 2023).
- <span id="hodges-2026"></span>**[Hodges, Wilfrid](https://en.wikipedia.org/wiki/Wilfrid_Hodges)** and [H. Dugald Macpherson](https://en.wikipedia.org/wiki/Dugald_Macpherson) (2026). [Model theory](https://plato.stanford.edu/entries/model-theory/). *Stanford Encyclopedia of Philosophy* (first published 10 November 2001; substantive revision 14 December 2026).
- <span id="kripke-1975"></span>**[Kripke, Saul A.](/positioning/persons/k/kripke/)** (1975). [Outline of a theory of truth](https://doi.org/10.2307/2024634). *The Journal of Philosophy* 72(19): 690–716.
- <span id="putnam-1985"></span>**[Putnam, Hilary](/positioning/persons/p/putnam/)** (1985). [A comparison of something with something else](https://doi.org/10.2307/468979). *New Literary History* 17(1): 61–79. Reprinted in *Words and Life*, 330–350. Cambridge, MA: Harvard University Press, 1994.
- <span id="raatikainen-2025"></span>**Raatikainen, Panu** (2025). [Gödel's incompleteness theorems](https://plato.stanford.edu/entries/goedel-incompleteness/). *Stanford Encyclopedia of Philosophy* (first published 11 November 2013; substantive revision 8 October 2025).
- <span id="tarski-1935"></span>**Tarski, Alfred** (1935). Der Wahrheitsbegriff in den formalisierten Sprachen. *Studia Philosophica* 1: 261–405 (Polish original 1933). English: "The concept of truth in formalized languages", in *Logic, Semantics, Metamathematics*, 2nd edition, 152–278. Hackett, 1983.
- <span id="tarski-1936"></span>**Tarski, Alfred** (1936). Über den Begriff der logischen Folgerung. In *Actes du Congrès International de Philosophie Scientifique*, fasc. 7, 1–11. Paris: Hermann (Polish version 1936). English: "On the concept of logical consequence", in *Logic, Semantics, Metamathematics*, 2nd edition, 409–420. Hackett, 1983.
- <span id="tarski-1944"></span>**Tarski, Alfred** (1944). [The semantic conception of truth and the foundations of semantics](https://doi.org/10.2307/2102968). *Philosophy and Phenomenological Research* 4(3): 341–376.
- <span id="tarski-1948"></span>**Tarski, Alfred** (1948). *A Decision Method for Elementary Algebra and Geometry*. Santa Monica: RAND Corporation. [2nd edition, revised](https://www.rand.org/pubs/reports/R109.html), prepared for publication with the assistance of J. C. C. McKinsey. Berkeley: University of California Press, 1951.
- <span id="tarski-1957"></span>**Tarski, Alfred** and [Robert L. Vaught](https://en.wikipedia.org/wiki/Robert_Lawson_Vaught) (1957). [Arithmetical extensions of relational systems](https://www.numdam.org/item/CM_1956-1958__13__81_0/). *Compositio Mathematica* 13(2): 81–102.
- <span id="tarski-1986"></span>**Tarski, Alfred** (1986). [What are logical notions?](https://doi.org/10.1080/01445348608837096) Edited by John Corcoran. *History and Philosophy of Logic* 7(2): 143–154. Lecture of 1966.
- <span id="wolenski-iep"></span>**[Woleński, Jan](https://en.wikipedia.org/wiki/Jan_Wole%C5%84ski)** (n.d.). [The semantic theory of truth](https://iep.utm.edu/s-truth/). *Internet Encyclopedia of Philosophy*.

---

See also: [Philosophy of language](/positioning/subjects/l/language/philosophy-of-language/)
