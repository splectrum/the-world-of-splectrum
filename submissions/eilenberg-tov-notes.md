# Eilenberg — checked material for the rework

2026-12-24. Checked at the source named unless marked UNCHECKED. **SEP** = `marquis-2019`. **MT** = [MacTutor](https://mathshistory.st-andrews.ac.uk/Biographies/Eilenberg/). **H** = `hatcher-2002`. Older findings: `git show f8b77218:submissions/eilenberg-research.md`; what is checked there stands. The papers of 1942 and 1945 could not be opened; they are cited through SEP and MT.

## What linking pages rely on

- ct/what-is-category-theory, ct/index: origin in algebraic topology in the 1940s; natural transformations as the starting point, categories and functors as the means. **Told as a riddle; "algebraic topology" missing.**
- mac-lane: the papers of 1942–45; constructions that follow from the structure against those that need an arbitrary choice; joint work until about 1954. **1942 missing; choice only in "nothing to choose".**
- ct/enriched-category-theory: "Closed Categories" (La Jolla 1965, published 1966). **Told, title missing.**
- carnap: *functor* taken from Carnap, "told under Eilenberg". Held.
- lawvere: his doctorate under Eilenberg at Columbia, 1963; category theory as a tool for comparing parts of mathematics. Tool held; pupil missing.
- rosen-r: his algebra course at Columbia. Nothing needed.
- Posts 2030-01-01, 2030-01-04 (no link): 1940s, with Mac Lane, for relations between mathematical structures. Held.

## Names to restore

- **Category theory.** With Mac Lane. A general theory of mathematical structures and the maps between them.
- **Algebraic topology.** Their field: it studies shapes, called *spaces*, by attaching algebra to them, such as groups.
- **Objects and morphisms** (arrows; in 1945 "mappings"). A **category** has objects, morphisms between them, **composition** of morphisms that meet, which is associative, and an **identity** morphism for each object. The definition of 1945 has five axioms and does not rest on sets; objects could be left out (SEP).
- **Functor.** Sends objects to objects and morphisms to morphisms, and keeps composition and identities. Homology is an example (SEP).
- **Natural transformation.** Relates two functors so that it fits with every morphism. **Natural or canonical** means: without arbitrary choices. A finite-dimensional vector space matches its double dual naturally; to match it with its single dual one must choose a basis (Leinster). Whether the paper of 1945 opens with this example: UNCHECKED.
- **Order of the ideas.** The aim was the natural transformation; functors were defined for it, and categories for functors. "[T]he whole concept of a category is essentially an auxiliary one" (1945, p. 247, in SEP).
- **Dates.** 1942, "Natural isomorphisms in group theory": *functor* and *natural isomorphism*, for groups only. 1945, "General theory of natural equivalences": *category* and *natural transformation*, and the general theory (MT, SEP).
- **Homology.** Attaches to each space a series of groups; roughly, they record its holes in each dimension. Many methods existed.
- **Eilenberg–Steenrod axioms.** Stated in 1945 without proofs; proofs in *Foundations of Algebraic Topology*, 1952 (MT). They say what every homology theory must satisfy, not how to build it. For finite complexes, or compact polyhedra, they fix the ordinary theory for given coefficients ([Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Steenrod-Eilenberg_axioms), H § 2.3). **Not** "essentially unique" without this limit. The number is counted as seven or four, by what one puts in the definition: leave it out.
- **Homological algebra.** With Cartan (1956). The methods of homology as a part of pure algebra. The two invented the name (MT).
- **Closed category** (with Kelly, 1966). The morphisms between two objects form an object of the category itself.
- **Automata theory** (1974–76). Finite automata read words with a limited number of states. **Eilenberg's variety theorem** (1976): certain classes of the languages they recognise match one to one with classes of finite monoids, simple algebraic structures (Pin).

## Critics and their targets

- "General abstract nonsense": Steenrod's phrase, spread by the founders themselves.
- Feferman (1977) answers category theory as a foundation, not Eilenberg. Can go; told with Lawvere.

## Present statements to correct

- "with a word from Aristotle and Kant": SEP adds C. S. Peirce; Mac Lane names only the first two. May stand.
- "The word comes from … Carnap": right, but for Carnap a functor was a sign, not a mapping ([MacTutor, words](https://mathshistory.st-andrews.ac.uk/Miller/mathword/f/)).
- The disc proof is cited in the text only, with no entry under References. It can go.

## References to add

- `eilenberg-1942`: copy from `persons/m/mac-lane.md`.
- <span id="leinster-2014"></span>**[Leinster, Tom](https://en.wikipedia.org/wiki/Tom_Leinster)** (2014). [*Basic Category Theory*](https://arxiv.org/abs/1612.09375). Cambridge: Cambridge University Press.
- <span id="pin-2025"></span>**[Pin, Jean-Éric](https://en.wikipedia.org/wiki/Jean-%C3%89ric_Pin)** (2025). [*Mathematical Foundations of Automata Theory*](https://www.irif.fr/~jep/PDF/MPRI/MPRI.pdf). Lecture notes, version of 24 March 2025.

## Linking pages

- **mac-lane**: "Mac Lane's account of the origin … canonical … arbitrary choices" has no reference. The content is right; that it is his own account is UNCHECKED.
- **mac-lane** summary, "founding papers of 1942–45": right, but categories come only in 1945.
- **carnap**: "Mathematics took the word *functor* from it": right; see the change of meaning above.
- Posts: no error.
