# Formal languages and computing: research note

Research round for the planned *Formal languages and computing* subsection of the language meta subject (`/positioning/subjects/l/language/formal-languages/`; decision in `plan/language/language-meta-subject.md` §15), 2026-12-21. A working note, not a site page. Nothing here is a decision.

Marks: **[C]** checked against a source that was actually opened, named by its key in the Sources list (section or page given); "as quoted in" means the wording was read in that named secondary source, not in the primary. **[U]** unverified: memory, a search summary, or a source not opened. **Reading:** an inference of this note, not a claim found in a source. "(OCR)" means a scanned original read through its OCR text or as page images; spellings are normalised where the OCR garbled them.

Out of scope by brief: computing as machines and learning (the later AI meta subject); mathematics as language in its own right (its own round).

---

## 0. What the site already holds (grep of `docs/`, read by title)

**Persons with pages** (titles checked):
- **Leibniz** (`/positioning/persons/l/leibniz/`): a paragraph "The universal characteristic": *characteristica universalis*, "Let us calculate!", Frege naming it "as a model in the preface to his *Begriffsschrift*", the formal-language tradition through Russell and the early Wittgenstein. No source given for "calculemus" (found below, §1).
- **Frege**: *Begriffsschrift* (1879) as the founding of predicate logic (quantifiers, variables, function and argument). **Gap:** nothing on what Frege said the notation was *for* (the microscope analogy, the *lingua characteristica* against a mere *calculus ratiocinator*), both checked below.
- **Russell**, **Whitehead** (Alfred North; the page is the process philosopher, and carries *Principia* as his first career): *Principia Mathematica* (1910–13), Russell's paradox and types. (Russell's page calls the theory of types "a patch, not a resolution" in page voice; outside this round, noted for the reviewer.)
- **Carnap**: *Logische Syntax der Sprache* (1934) with its Foreword quoted, the tolerance principle, frameworks, semantic information. **Gap:** no Tarski (the turn to semantics; the Gödel episode), below §1.
- **Wittgenstein**: the *Tractatus* and the later turn; the Leibniz page already ties the later Wittgenstein to abandoning the formal-language ideal.
- **Chomsky**: one paragraph on the hierarchy ("regular, context-free, context-sensitive, recursively enumerable"). **Gap:** no 1956/1959 papers, no automata, no claim about where English sits.
- **Turing**: the 1936 paper, the machine, the universal machine, the halting problem, the Church–Turing thesis (as "informal claim (not a theorem)"; "Church proved an equivalent result using lambda calculus"), Church linked to Wikipedia. **Gap:** the thesis as about human computation; the names (Kleene's); Gandy's distinction from claims about machines.
- **Deutsch** (Church–Turing–Deutsch principle), **von Neumann**, **Wolfram**, **Penrose** (Gödel argument), **Lawvere** (diagonal arguments incl. Tarski's undefinability and the halting problem), **Zermelo**, **Eilenberg** (automata theory, *Automata, Languages, and Machines*), **Shannon**, **Quine**, **Peirce**, **Lambek** (external link only).
- **Name traps:** `hofstadter` is Richard Hofstadter (historian), not Douglas; `wheeler-d` is David Wheeler (EDSAC, the subroutine), not John Archibald Wheeler (`wheeler`); `dahl` is Robert Dahl (political scientist), not Ole-Johan Dahl (Simula); `nelson` is Richard R. Nelson (economist), not Ted Nelson. On Wikipedia, `Gerhard_Jäger` is an Austrian skier and `Theo_Janssen` a footballer: the linguist Gerhard Jäger and the SEP's Theo M. V. Janssen have no English article.
- **No pages:** Tarski, Church, Gödel, Hilbert, Post, Kleene, Montague, Backus, Naur, McCarthy, Floyd, Shieber, Joshi.

**Subjects:**
- **Domain-specific languages** (hub and seven pages): history (FORTRAN "Backus, 1957", COBOL, APL, Lisp macros), external DSLs (parsing, parser generators, PEG, regular expressions "Rooted in formal language theory (Kleene, 1956)"), internal DSLs, workbenches, "the pattern beyond software".
- **Category theory** hub ("Logic and computer science": quantifiers as adjoints, Curry–Howard–Lambek, Moggi's monads, Haskell) and **Category theory of language** (Lambek 1958, DisCoCat, the enriched category of texts; Tarski and Montague named in one sentence on theories of meaning).
- **Thermodynamics / information and computation**, **assembly theory / the algorithmic-information-theory debate** (context-free mentioned), **evolutionary computation** (finite-state machines in Fogel's programme): computation from other sides.
- **Analytic philosophy** (metaphilosophy): the Vienna Circle, Carnap.
- **Language meta subject**: the hub's "Formal languages and computing" paragraph; *Information* landing (Shannon); *Signals and codes* (Bar-Hillel and Carnap on semantic information "for a sentence of a formal language").
- **Language section (not positioning)**: `/language/types/formal/` and `/language/types/software/` (the software page names the Chomsky hierarchy and leaves its relation to software languages as "open territory"). They will link down to the new subsection.
- Earlier research notes on the programming side, not repeated here: `submissions/programming-languages-meaning-research.md` (Floyd's paradigms, Van Roy, Krishnamurthi, Strachey, Felleisen, Morris) and `submissions/ct-programming-languages-and-ai-research.md` (denotational semantics, compiler correctness).

**Nothing anywhere** on: Tarski's object language and metalanguage, the Entscheidungsproblem as Hilbert's (only on Turing's page), BNF/ALGOL, McCarthy's 1960 paper, Montague's claim, Shieber, mildly context-sensitive grammars, Joshi.

---

## 1. Stream one: the formal languages of logic

**Leibniz.**
- The "calculemus" passage, in a fragment Gerhardt prints among the preparatory papers on the general characteristic: "Quo facto, quando orientur controversiae, non magis disputatione opus erit inter duos philosophos, quam inter duos Computistas. Sufficiet enim calamos in manus sumere sedereque ad abacos, et sibi mutuo (accito si placet amico) dicere: calculemus." Just before it: controversies end only when "a vocabulis vagae incertaeque significationis ad characteres determinatos revocemur", so that every fallacy is "error calculi" [C, LEIB-G7 no. XIV, p. 200 (OCR)]. Date of writing not given in what I read [U].
- Word test: *characteristica universalis* is Leibniz's term; "lingua characterica universalis" is Trendelenburg's; Leibniz's other names include "alphabet of human thoughts, calculus philosophicus, calculus ratiocinator, spécieuse générale" [C, SEP-LEIBINF §4].
- Reception, not priority: whether Leibniz influenced modern logic "or whether his ideas were rather not more than ingenious anticipations of later developments, is still disputed" (Couturat for, Lenzen and the Kneales on its small influence) [C, SEP-LEIBINF §1]. Headline only; the mathematics round holds the characteristic as mathematics.

**Frege, *Begriffsschrift* (1879).**
- Title and subtitle: *Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens* (Halle: Louis Nebert) [C, FREGE-1879 title page (OCR)]. The SEP renders it "Concept Notation: A formula language of pure thought, modelled upon that of arithmetic" [C, SEP-FREGE §1]. Word test: "Begriffsschrift" and "Formelsprache" are Frege's; "concept-script" and "concept notation" are translators' choices.
- Why: building arithmetic from logic alone, he "found an obstacle in the inadequacy of language" ("ein Hindernis in der Unzulänglichkeit der Sprache"); the notation is to test "die Bündigkeit einer Schlusskette" and expose every hidden premise [C, FREGE-1879 Vorwort pp. III–IV (OCR)].
- The microscope: the relation of his notation to "der Sprache des Lebens" is that of the microscope to the eye. The eye wins by range and adaptability; for scientific purposes demanding sharp distinctions it is insufficient, and the microscope, "gerade solchen Zwecken auf das vollkommenste angepasst", is "eben dadurch für alle andern unbrauchbar" [C, FREGE-1879 Vorwort p. V (OCR)]. **The best single source for the contrast page (§5).**
- Leibniz in the preface: Leibniz recognised the advantages of a suitable notation, "vielleicht überschätzt"; his idea of "einer allgemeinen Charakteristik, eines calculus philosophicus oder ratiocinator" was "zu riesenhaft" to get beyond preparations; arithmetic, geometric and chemical signs are realisations of Leibniz's thought for single domains, and the *Begriffsschrift* adds a new one, the one "in der Mitte gelegene, welches allen andern benachbart ist" [C, FREGE-1879 pp. V–VI (OCR); footnote to Trendelenburg]. Backing note: the Leibniz page's "named it as a model" holds loosely; "named it as the ideal it took a first step towards, while thinking Leibniz overrated it" is closer.
- Against language: "Wenn es eine Aufgabe der Philosophie ist, die Herrschaft des Wortes über den menschlichen Geist zu brechen", the notation can be a useful tool for philosophers; it too does not render thought purely, but its deviations are of a different kind from language's [C, FREGE-1879 pp. VI–VII (OCR)].
- *Lingua characteristica*, not *calculus ratiocinator*: replying to Schröder, Frege said he was not presenting "an abstract logic in formulas" like Boole but trying "to create a 'lingua characteristica' in the Leibnizian sense, not a mere 'calculus ratiocinator'", while accepting a deductive calculus as a necessary part [C, as quoted in SEP-FREGE §2.7 (Dudman's translation); context in SEP-LEIBINF §1]. Date: SEP-FREGE says an 1882 lecture; SEP-LEIBINF cites "Frege 1883" (lecture 1882, printed 1883 [U]). The SEP points to van Heijenoort (1967) for the later framing [C, SEP-FREGE]; the "logic as language / logic as calculus" labels are van Heijenoort's reception [U].
- Reception: "neither widely understood nor well-received", the two-dimensional notation among the suggested reasons [C, SEP-FREGE §1].

**Whitehead and Russell, *Principia Mathematica* (1910–13).** "Monumental but little read"; to avoid Russell's paradox it introduced "the ramified theory of types" [C, SEP-PM intro]. Gödel's completeness theorem (1930) axiomatised first-order logic "based on the Principia Mathematica" [C, SEP-COMP §1]. Summary only; the person pages hold it.

**Carnap, *Logische Syntax der Sprache* (1934; English 1937).** Two frameworks for mathematics and physics, philosophy as "the logical syntax of the language of science"; "Soon after, Carnap followed Alfred Tarski in making the basic concept of 'truth' language-relative" [C, SEP-CARNAP §1]. The single-language plan (a language containing its own syntax via Gödel's arithmetisation) failed: Gödel told him analyticity cannot be defined "in any metalanguage that can be faithfully represented in the object language", "now familiar to us as Tarski's theorem on the indefinability of truth" [C, SEP-CARNAP §4]. Backing gap for the Carnap page if the subsection says Carnap turned to semantics after Tarski.

**Tarski, truth for formalised languages (1933/1935; 1944).**
- Publications: Polish 1933, *Pojęcie prawdy w językach nauk dedukcyjnych*; German 1935, "Der Wahrheitsbegriff in den formalisierten Sprachen", *Studia Philosophica* 1: 261–405; English (Woodger) "The Concept of Truth in Formalized Languages", 1956/1983 [C, SEP-TARSKI bibliography]. Word test: the Polish title speaks of the languages of the deductive sciences (Reading: my rendering); "formalized languages" enters with the German title.
- The 1933 programme: what counts as a satisfactory definition of "true sentence" for a formal language, and that such definitions exist for a range of them; the definition is given in a metalanguage that contains a copy of the object language, can talk about its syntax, and does not use semantic notions such as "denote" or "mean"; the adequacy test is "Convention T"; because of the liar, a truth definition for L "has to be given in a metalanguage which is essentially stronger than L" [C, SEP-TT §1, §1.1, §1.3].
- In his own words (1944): "The problem of the definition of truth obtains a precise meaning and can be solved in a rigorous way only for those languages whose structure has been exactly specified. For other languages—thus, for all natural, 'spoken' languages—the meaning of the problem is more or less vague, and its solution can have only an approximate character" [C, TARSKI-1944 §6]. A language with names of its own expressions and its own term "true" is "semantically closed", and with ordinary logic such a language is inconsistent [C, §8]. Everyday language seems to be such a language, "But actually the case is not so simple. Our everyday language is certainly not one with an exactly specified structure" [C, §8].
- Object and metalanguage: the first "is 'talked about'", the second is the one "in which we 'talk about' the first"; "these terms ... have only a relative sense", giving "a whole hierarchy of languages" [C, TARSKI-1944 §9]. Word test: "object-language" and "meta-language" with hyphens in Tarski 1944; who coined the terms not checked [U].

**Headline for the stream (two to four sentences).** From Leibniz's project of a characteristic in which disputes would be settled by calculation, Frege (1879) built the first formal language of logic, a notation for testing chains of inference that he likened to a microscope beside the eye. Whitehead and Russell's *Principia* and Carnap's *Logical Syntax* carried the programme into the foundations of mathematics and the language of science. Tarski (1933) showed how truth can be defined for a formalised language, in a stronger metalanguage, and held that for natural languages the question has only an approximate answer.

---

## 2. Stream two: formal language theory

**The technical sense of "formal language".**
- "A formal language is a recursively defined set of strings on a fixed alphabet. As such, it has no meaning, or perhaps better, the meaning of its formulas is given by the deductive system and the semantics" [C, SEP-CL intro, §2]. Formal languages, deductive systems and model-theoretic semantics are mathematical objects [C, SEP-CL §1].
- Wikipedia: a formal language is "a set of strings whose symbols are taken from a set called 'alphabet'"; formal language theory "studies primarily the purely syntactic aspects" and "sprang out of linguistics" [C, W-FL lead]. Word test (important for the landing): in formal language theory the language is the set of strings alone; in logic a formal language usually comes with an interpretation; in programming a language comes with syntax and semantics. The site's Language-section page `/language/types/formal/` gives formal languages an "axiomatic base"; in the field's terms axioms belong to the deductive system, not the language (SEP-CL) — a point for the main session, since that page is not in positioning.

**Chomsky 1956 and 1959; the hierarchy.**
- Chomsky, "Three models for the description of language" (1956): the abstract finds "that no finite-state Markov process that produces symbols with transition from state to state can serve as an English grammar"; phrase structure is more powerful but succeeds "only when limited to a small subset of simple sentences"; hence transformations [C, CHOMSKY-1956 abstract (OCR)]. §2.3: "English is not a finite-state language", shown from nested dependencies (if–then, either–or) with "mirror image properties"; a finite upper bound on sentence length "would serve no useful purpose" [C, CHOMSKY-1956 §2.3 (OCR)]. Grammar's task: "A properly formulated grammar should determine unambiguously the set of grammatical sentences" [C, ibid. §1 (OCR)].
- Chomsky, "On certain formal properties of grammars" (1959): Crossref record checked [C, CR]; text not reached (ScienceDirect 403). That the type 0–3 numbering is set out there [U].
- The hierarchy (Wikipedia's table): Type-3 regular / finite-state automaton; Type-2 context-free / non-deterministic pushdown automaton; Type-1 context-sensitive / linear-bounded non-deterministic Turing machine; Type-0 recursively enumerable / Turing machine; proper inclusions [C, W-CH]. "The general idea of a hierarchy of grammars was first described by Noam Chomsky in 'Three models'"; Schützenberger's role with Chomsky in "The algebraic theory of context free languages" (1963); mathematicians developed automata independently and the grammar types "proved to both resemble and be equivalent in computational power to various machine models" [C, W-CH History]. Context-free languages (their deterministic subset) are "the theoretical basis for the phrase structure of most programming languages", with context-sensitive name resolution in semantic analysis [C, W-CH Type-2]. Automata papers for references: Rabin and Scott (1959), Kuroda (1964) [C, CR records only].
- Jäger and Rogers (2012), the open review: the four levels, "the arguments why neither regular nor context-free grammar is sufficiently expressive to capture all phenomena in the natural language syntax", and two refinements, the mildly context-sensitive languages "located between context-free and context-sensitive" and the sub-regular hierarchy [C, JR-2012 abstract via Europe PMC]. Full text blocked.

**Where natural language sits.**
- Shieber (1985), first paragraph: after Chomsky's hierarchy, the common view was that the context-free class was too restrictive; Gazdar's context-free phrase-structure syntax reopened the issue, and Gazdar and Pullum (1982) "argued compellingly against all previous published arguments" for weak non-context-freeness; Dutch cross-serial clauses (Bresnan et al. 1982) "came quite close" [C, SHIEBER-1985 p. 333 (page image)]. His aim: "Using data collected from native Swiss-German speakers, we will provide a formal proof of the weak non-context-freeness of Swiss German" [C, pp. 333–334]. The data: case-marking held within cross-serial order ("...mer em Hans es huus hälfed aastriiche", "...we helped Hans paint the house") [C, p. 334].
- Joshi (1985): tree-adjoining grammars, whose "power ... is only slightly more than that of context-free grammars (CFGs) in what appears to be just the right way" [C, JOSHI-1985 p. 207 (page image)]. The term "mildly context-sensitive" and the three properties (limited cross-serial dependencies, constant growth, polynomial parsing) are Joshi's per Wikipedia, which also says "there is no generally accepted formal definition" [C, W-MCS]; I did not find the term's page in the scan.
- Reading, headline only: the field places natural language syntax just above context-free, in the mildly context-sensitive region; the hierarchy measures string sets (weak generative capacity), which is why the Swiss German argument had to be about strings, not structures.

**Headline for the stream.** Formal language theory treats a language as a set of strings over an alphabet and a grammar as a finite rule system that generates it. Chomsky (1956) ranked grammars by power and argued that English cannot be generated by a finite-state process; the ranks match classes of automata, from finite-state machines to Turing machines. Whether natural language is context-free was argued for three decades; Shieber (1985) proved Swiss German is not, and the field now places natural language syntax only slightly above context-free.

---

## 3. Stream three: computation

- **The question.** Hilbert sought a decision procedure for mathematics; as a special case, the validity problem for first-order logic, the *Entscheidungsproblem*, which Hilbert and Ackermann called "the main problem of mathematical logic" [C, as quoted in SEP-COMP §1 via Börger, Grädel and Gurevich]. Gödel's completeness (1930) made the valid formulas listable; his incompleteness theorem (1931) showed "there is no complete and computable axiomatization of the first-order theory of the natural numbers" [C, SEP-COMP §1].
- **The answers.** In the 1930s Church (lambda calculus), Gödel (recursive functions), Kleene, Markov, Post and Turing gave independent precise definitions of the computable; "all of these models are exactly equivalent"; Church and Turing independently proved the Entscheidungsproblem unsolvable [C, SEP-COMP §1].
- **Turing 1936.** "The 'computable' numbers may be described briefly as the real numbers whose expressions as a decimal are calculable by finite means" [C, TURING-1936 p. 230]. "We may compare a man in the process of computing a real number to a machine which is only capable of a finite number of conditions"; the tape is "the analogue of paper" [C, p. 231, §1].
- **The thesis and its names.** The Church–Turing thesis is "the assertion that this set S contains every function whose values can be obtained by a method or procedure satisfying the above conditions for effectiveness" [C, SEP-CT §1.2]. Church: "define the notion ... of an effectively calculable function ... by identifying it with the notion of a recursive function" (or λ-definable) [C, as quoted in SEP-CT §1.5, Church 1936a: 356]. Word test: "Kleene seems to have been the first to use the word 'thesis'": "Church's thesis" 1952, "Church-Turing thesis" 1967 ("with a flourish of bias in favor of his mentor Church"); "Some prefer the name Turing-Church thesis"; "Turing machine" "as Church dubbed it in his 1937a review" [C, SEP-CT §1.5–1.6].
- **What it is about** (a headline that shapes reception). "The Church-Turing thesis is about computation as this term was used in 1936, viz. human computation"; human "computers" were people [C, SEP-CT §1.4]. Gandy (1980) separated it from "Thesis M", that whatever a machine can calculate a Turing machine can, which fails for some idealised Newtonian and analogue machines [C, SEP-CT §5.1]. Its physical versions (Deutsch, Wolfram) are a separate question [C, SEP-CT contents §6.4]; the site's Deutsch page holds Deutsch's.
- **Computation and formal languages meet.** The Type-0 grammars generate exactly what Turing machines recognise [C, W-CH]; decision problems in complexity theory "are typically defined as formal languages" [C, W-FL lead]. Complexity: summary at most.

**Headline for the stream.** Hilbert's demand for a decision procedure for logic was answered in 1936 by Church and Turing: no such procedure exists. Several independent definitions of what can be computed by rule (Church's lambda calculus, Gödel's recursive functions, Post's and Turing's machines) turned out equivalent, and the Church–Turing thesis, so named by Kleene, holds that they capture every effective method, in 1936 meaning what a human computer could do by rote.

---

## 4. Stream four: programming languages

- **What one is.** "A formal language designed to express computations", implemented by compilation or interpretation; defined "in terms of syntax (form) and semantics (meaning), and often ... via a formal language specification" [C, W-PL lead, §Definition]. Wikipedia's article carries a "disputed" tag (October 2026, over "Engineered language") [C, W-PL]; use it for dates only.
- **FORTRAN.** Backus's proposal at IBM, late 1953; draft specification November 1954; first manual October 1956, describing it as a "Formula Translating System"; first compiler April 1957 [C, W-FORTRAN History]. "Often considered the first compiled high-level programming language" [C, W-PL]. Backing note: the DSL history page says the name "abbreviates 'Formula Translation'"; the first manual's wording is "Formula Translating System" (minor).
- **Backus 1959 and the syntax/semantics split.** For the international algebraic language (IAL, later ALGOL 58), two requirements: "There must exist a precise description of those sequences of symbols which constitute legal IAL programs", and "For every legal program there must be a precise description of its 'meaning'"; without them two translators would disagree; "Only the description of legal programs has been completed", the semantics deferred to a later paper; the syntax is given by "metalinguistic formulas" [C, BACKUS-1959 Part II, opening (OCR)]. Reading: syntax was formalised first, semantics followed later by other routes (below).
- **ALGOL 60 and BNF.** The *Report on the Algorithmic Language ALGOL 60* (Naur, ed., with Backus, Bauer, Green, Katz, McCarthy, Perlis, Rutishauser, Samelson, Vauquois, Wegstein, van Wijngaarden, Woodger): "The syntax will be described with the aid of metalinguistic formulae", footnoted to Backus 1959; "::=" and "|" are "metalinguistic connectives" [C, ALGOL-60 §1.1]. Naur changed Backus's symbols to "::=" and "|" [C, W-BNF]. Word test: Backus and Naur say "metalinguistic formulae/variables", not "non-terminal", "Chomsky's terminology was not originally used in describing BNF"; "Backus Normal Form" vs "Backus–Naur Form" (Knuth 1964 argued for the latter); Ingerman (1967) proposed "Pāṇini Backus form" [C, W-BNF; Knuth's letter not opened]. ALGOL 60's descendants and "the first use of context-free, BNF grammar" [C, W-PL].
- **Lisp.** McCarthy (1960): Lisp was built at MIT for "the Advice Taker"; it came to rest on "a scheme for representing the partial recursive functions of a certain class of symbolic expressions"; the paper offers "a formalism for defining functions recursively" with "advantages both as a programming language and as a vehicle for developing a theory of computation", and "the universal S-function apply which plays the theoretical role of a universal Turing machine and the practical role of an interpreter"; notation from "Church's λ-notation" [C, MCCARTHY-1960 §1, §2]. The Advice Taker side belongs to the AI meta subject.
- **Semantics.** Floyd (1967) "Assigning meanings to programs"; Hoare (1969) axiomatic semantics; operational and denotational semantics named in the 1970s [C, W-SEM History]. Practice: "Natural language is often used to specify the execution semantics of languages commonly used in practice" [C, W-PL §Dynamic semantics]. Strachey and Scott's denotational semantics are on the CT hub already.
- **Paradigms.** Floyd's Turing lecture (1978/1979) brings in Kuhn's word: "In computer science, one sees several such communities, each speaking its own language and using its own paradigms. In fact, programming languages typically encourage use of some paradigms and discourage others. There are well defined schools of Lisp programming, APL programming, Algol programming, and so on" [C, FLOYD-1979 (Resonance reprint, p. 87)]. Word test: "paradigm" is Kuhn's, adopted by Floyd. The usual classes (imperative, functional, logic, object-oriented) [C, W-PL §Classifications]. The concept-set view (Van Roy) and its critic (Krishnamurthi) are in the earlier note.

**Headline for the stream.** Programming languages are formal languages for expressing computations to be carried out by machine. FORTRAN (1957) made high-level programming practical; for ALGOL, Backus (1959) asked for a precise description of both which programs are legal and what they mean, and gave the first, a notation for syntax that Naur's ALGOL 60 report made standard as BNF. McCarthy's Lisp (1960) was at once a programming language and a theory of computation. Semantics was formalised later and by several routes; programming styles came to be called paradigms, Kuhn's word, by Floyd (1978).

---

## 5. Natural and formal languages: the contrast (candidate first page)

- **Three views in the field** (SEP's own map, the most useful neutral frame): (1) formal languages "accurately exhibit actual features of certain fragments of a natural language", logical forms underlying sentences (Montague, Davidson, Lycan); (2) "held at least in part by Gottlob Frege and Wilhelm Leibniz ... because natural languages are fraught with vagueness and ambiguity, they should be replaced by formal languages", with Quine's "regimented" language as the milder form; (3) "a formal language is a mathematical model of a natural language", as point masses model physical bodies (Corcoran, Shapiro, Cook). "There is no need to adjudicate this matter here" [C, SEP-CL §1].
- **Frege's microscope** (§1): a tool for one purpose, useless for others; it does not claim to replace "die Sprache des Lebens" [C].
- **Tarski's restriction** (§1): exact only for languages of specified structure; for natural languages, approximation by a language that diverges from them "as little as possible" [C, TARSKI-1944 §6].
- **Montague's counter-view**: "There is in my opinion no important theoretical difference between natural languages and the artificial languages of logicians; indeed I consider it possible to comprehend the syntax and semantics of both kinds of languages with a single natural and mathematically precise theory" [C, as quoted in SEP-MS §1, Montague 1970c, 373]. The SEP adds that quoting only the first half invites the objection that "natural languages develop without an a priori set of rules whereas artificial languages have an explicit syntax and are designed for a special purpose", and that Montague's interest followed Quine's *Word and Object* and Chomsky's *Aspects* [C, SEP-MS §1]. Wording conflict: Wikipedia reads "within a single" and "both kinds of language", and continues "On this point I differ from a number of philosophers, but agree, I believe, with Chomsky and his associates" [C, W-MG]; not checked at source (open check 1). Montague semantics: "after the Chomskyan revolution that brought mathematical methods into syntax, now such methods were introduced in semantics"; compositionality in Partee's formulation [C, SEP-MS].
- **Formal grammars for natural language** (§2): Chomsky 1956 (not finite-state), Shieber 1985 (not context-free), Joshi 1985 (only slightly more) [C].
- **Programming languages and natural ones**: "they can allow communication of ideas between people", but "the kinds of ideas that programming languages can express are ultimately limited to the domain of computation" [C, W-PL §Relation to natural languages]; Backus's demand that legality and meaning be exact so that translators agree [C, BACKUS-1959].
- **Ambiguity**: that formal grammars can be ambiguous too, ALGOL 60's dangling *else* the textbook case, is from memory [U]; if used, check it (Knuth's "remaining trouble spots in ALGOL 60" [U]).

**Headline.** Whether a formal language is a cleaned-up natural language, a replacement for it, or a model of it is itself the field's open question (SEP-CL). Frege built his notation as a special-purpose instrument beside ordinary language; Tarski held that exact semantics is possible only for languages of exactly specified structure; Montague answered that there is no important theoretical difference. Formal language theory gives the question a measurable form: how much grammatical power natural languages need.

---

## 6. Map: streams → site holdings → gaps

| Stream | Holds it now | Gap (backing to flow down first) |
|---|---|---|
| Logic: Leibniz | Leibniz page | source for "calculemus" (Gerhardt VII, 200); "model" wording |
| Logic: Frege | Frege page | microscope; Leibniz in the preface; *lingua characteristica* vs *calculus ratiocinator* |
| Logic: *Principia* | Russell, Whitehead | none for a headline |
| Logic: Carnap | Carnap page | Tarski's influence; the single-language plan and its failure |
| Logic: Tarski | Lawvere, Zermelo, CT of language (name only) | no page: object/metalanguage, truth for formalised languages, natural languages |
| Formal language theory | Chomsky page (one paragraph); DSL external page (Kleene, parsing); Eilenberg (automata) | 1956 paper and the finite-state result; automata; natural language placement (Shieber, Joshi) |
| Computation | Turing page; Deutsch; Lawvere | thesis as about human computation; Kleene's names; Church, Gödel, Hilbert, Post external only |
| Programming languages | DSL subject (history, external/internal); CT hub (semantics, monads); Wheeler-D (subroutine) | Backus 1959, ALGOL 60/BNF, McCarthy 1960, Floyd's paradigms: no backing page; the subsection's own page would hold them |
| Natural vs formal | nothing as such | the candidate first page |
| Mathematics of language | CT of language (Lambek, DisCoCat) | none; pointer only |

---

## 7. Person pages (collaborative calls; none admitted by being listed)

- **Tarski**: the strongest case. Principal of truth for formalised languages and of the object-language/metalanguage distinction, which the logic stream turns on; named already on Lawvere, Zermelo and CT of language; Carnap's semantic turn runs through him. Without a page the subsection's logic entry has no backing for its last step.
- **Church**: principal of the computation stream beside Turing (lambda calculus, Church's thesis, the unsolvability proof, "Turing machine" as his name for it); the Turing page already carries him by link. Medium.
- **Montague**: principal of the counter-view and of formal semantics; would also back the linguistics landing's "formal semantics" clause. Medium; could stay external if the contrast page carries his claim with its entry.
- **Backus**: FORTRAN and BNF; already on the DSL history page. Lower; external link may do.
- **McCarthy**: Lisp here, but his weight is AI's (the term, the Advice Taker); defer to the AI meta subject.
- Gödel and Hilbert belong to the mathematics round; Kleene, Post, Naur, Floyd, Shieber (no Wikipedia article), Joshi stay external.

---

## 8. Placement proposal (options, not decisions)

**Landing, `/positioning/subjects/l/language/formal-languages/` ("Formal languages and computing")**, in the form of the linguistics and information landings: an opening on what "formal" means in the field (explicit rules; the three senses of "formal language": strings, logic, programming), then one entry per stream, each introduced on its own terms before pointing on:
1. **The languages of logic**: Leibniz, Frege (1879), *Principia*, Carnap (1934), Tarski (1933) with object and metalanguage → Leibniz, Frege, Russell, Whitehead, Carnap pages; analytic philosophy.
2. **Formal language theory**: alphabet, strings, grammar; Chomsky (1956); the hierarchy and its automata → Chomsky page; DSL external page for parsing in practice.
3. **Computation**: the Entscheidungsproblem, the equivalent definitions, Turing (1936), the thesis and its names → Turing, Deutsch, Lawvere.
4. **Programming languages**: FORTRAN, Backus (1959) and BNF, ALGOL 60, Lisp, syntax and semantics, paradigms → domain-specific languages; CT hub for semantics.
5. **Natural and formal languages** → the first page.
6. **Mathematics applied to natural language**: Lambek, DisCoCat → category theory of language (one or two lines; Montague semantics named here or on the first page).
References at the bottom (landings may carry them).

**First page, option A (recommended): *Natural and formal languages*** (working title). Sections: the three views (SEP-CL); Frege's instrument; Tarski's restriction and the semantically closed language; Montague's counter-view and compositionality; the grammars natural language needs (Chomsky 1956, Gazdar and Pullum, Shieber 1985, Joshi 1985); programming languages beside natural ones (Backus's two requirements; the narrower domain). Holds territory no current page does, and it is where the word "language" is tested across the line natural/formal, which the hub's opening sets up.

**Option B: *Grammars and automata*** (the hierarchy with its machines, where natural and programming languages sit). Could instead be a section of A plus the landing entry; a page only if the main session wants the technical layer.

**Option C: *Computability and the Church–Turing thesis***: mostly backed by the Turing page already; a page would largely restate it. Lower priority; the landing entry and Turing-page backing may suffice.

**Option D: *Syntax and semantics of programming languages***: draws on the two earlier notes; later, and to be weighed against the DSL subject and the CT hub so the material is not split three ways.

**Backing first** (`process/backing-flows-down.md`): Frege (microscope, Leibniz in the preface, 1882/83 reply), Leibniz ("calculemus" source; wording), Chomsky (1956, automata, Swiss German as the field's answer), Turing (human computation, Kleene's names, Gandy), Carnap (Tarski), and Tarski's page if agreed.

---

## 9. Discard list (summary at most, or out)

- Pāṇini as precursor of BNF (Ingerman 1967): a priority claim, reception only; out.
- Torres Quevedo's 1907 notation, Gauss codes, Thue systems: prehistory detail; out.
- The sub-regular hierarchy, LCFRS/MCFG, pumping lemmas: technical; out (one clause at most).
- Complexity theory (P, NP, reductions), the Extended Church–Turing thesis, accelerating Turing machines, hypercomputation: out, or one clause.
- Trendelenburg's reception of Leibniz and the Erdmann edition: out; the influence-vs-anticipation dispute in one clause if at all.
- Frege's two-dimensional notation: a clause on the Frege page at most.
- Programming-language history after 1960 (C, Java, scripting, visual languages), popularity measures, proprietary languages, compiler techniques: out; DSL pages hold the practical side.
- Lisp and the Advice Taker as AI; machine learning on code; LLMs: AI meta subject.
- Leibniz's characteristic as mathematics, Galileo, Wigner: the mathematics round.

---

## 10. References-ready entries

Wikipedia links checked with curl (200) where no site page exists; Crossref records checked for every DOI. Anchors `surname-year`.

- <span id="backus-1957"></span>**[Backus, John W.](https://en.wikipedia.org/wiki/John_Backus)** et al. (1957). [The FORTRAN automatic coding system](https://doi.org/10.1145/1455567.1455599). *Papers presented at the Western Joint Computer Conference*, February 26–28, 1957, 188–198. (Crossref lists 13 authors.)
- <span id="backus-1959"></span>**[Backus, John W.](https://en.wikipedia.org/wiki/John_Backus)** (1959). [The syntax and semantics of the proposed international algebraic language of the Zurich ACM-GAMM Conference](https://softwarepreservation.computerhistory.org/ALGOL/paper/Backus-Syntax_and_Semantics_of_Proposed_IAL.pdf). *Proceedings of the International Conference on Information Processing*, Paris, June 1959. Paris: UNESCO. (No DOI; proceedings pages 125–132 per Wikipedia [U].)
- <span id="carnap-1934"></span>**[Carnap, Rudolf](/positioning/persons/c/carnap/)** (1934). *Logische Syntax der Sprache*. Vienna: Springer. English: [*The Logical Syntax of Language*](https://archive.org/details/logicalsyntaxofl0000carn). London: Kegan Paul, Trench, Trubner, 1937.
- <span id="chomsky-1956"></span>**[Chomsky, Noam](/positioning/persons/c/chomsky/)** (1956). [Three models for the description of language](https://doi.org/10.1109/TIT.1956.1056813). *IRE Transactions on Information Theory* 2(3): 113–124. (Crossref gives the journal's later name, *IEEE Transactions*; open copy at chomsky.info.)
- <span id="chomsky-1959"></span>**[Chomsky, Noam](/positioning/persons/c/chomsky/)** (1959). [On certain formal properties of grammars](https://doi.org/10.1016/S0019-9958(59)90362-6). *Information and Control* 2(2): 137–167.
- <span id="chomsky-1963"></span>**[Chomsky, Noam](/positioning/persons/c/chomsky/)** and [Marcel-Paul Schützenberger](https://en.wikipedia.org/wiki/Marcel-Paul_Sch%C3%BCtzenberger) (1963). [The algebraic theory of context-free languages](https://doi.org/10.1016/S0049-237X(08)72023-8). In P. Braffort and D. Hirschberg (eds), *Computer Programming and Formal Systems*, 118–161. Amsterdam: North-Holland. (Crossref record has no authors; editors and publisher [U].)
- <span id="church-1936"></span>**[Church, Alonzo](https://en.wikipedia.org/wiki/Alonzo_Church)** (1936). [An unsolvable problem of elementary number theory](https://doi.org/10.2307/2371045). *American Journal of Mathematics* 58(2): 345–363.
- <span id="copeland-2023"></span>**[Copeland, B. Jack](https://en.wikipedia.org/wiki/Jack_Copeland)** (2023). [The Church-Turing thesis](https://plato.stanford.edu/entries/church-turing/). *Stanford Encyclopedia of Philosophy* (first published 8 January 1997; substantive revision 18 December 2023).
- <span id="floyd-1979"></span>**[Floyd, Robert W.](https://en.wikipedia.org/wiki/Robert_W._Floyd)** (1979). [The paradigms of programming](https://doi.org/10.1145/359138.359140). *Communications of the ACM* 22(8): 455–460. (Turing Award lecture, 1978.)
- <span id="frege-1879"></span>**[Frege, Gottlob](/positioning/persons/f/frege/)** (1879). [*Begriffsschrift, eine der arithmetischen nachgebildete Formelsprache des reinen Denkens*](https://archive.org/details/11388662). Halle: Louis Nebert.
- <span id="godel-1931"></span>**[Gödel, Kurt](https://en.wikipedia.org/wiki/Kurt_G%C3%B6del)** (1931). [Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I](https://doi.org/10.1007/BF01700692). *Monatshefte für Mathematik und Physik* 38: 173–198.
- <span id="hodges-2022"></span>**[Hodges, Wilfrid](https://en.wikipedia.org/wiki/Wilfrid_Hodges)** (2022). [Tarski's truth definitions](https://plato.stanford.edu/entries/tarski-truth/). *Stanford Encyclopedia of Philosophy* (first published 10 November 2001; substantive revision 21 September 2022).
- <span id="immerman-2021"></span>**[Immerman, Neil](https://en.wikipedia.org/wiki/Neil_Immerman)** (2021). [Computability and complexity](https://plato.stanford.edu/entries/computability/). *Stanford Encyclopedia of Philosophy* (first published 24 June 2004; substantive revision 18 October 2021).
- <span id="jager-2012"></span>**Jäger, Gerhard** and James Rogers (2012). [Formal language theory: refining the Chomsky hierarchy](https://doi.org/10.1098/rstb.2012.0077). *Philosophical Transactions of the Royal Society B* 367(1598): 1956–1970. (No English Wikipedia article for either; `Gerhard_Jäger` is a skier.)
- <span id="janssen-2025"></span>**Janssen, Theo M. V.** and Thomas Ede Zimmermann (2025). [Montague semantics](https://plato.stanford.edu/entries/montague-semantics/). *Stanford Encyclopedia of Philosophy* (first published 7 November 2011; substantive revision 5 February 2025). (`Theo_Janssen` on Wikipedia is a footballer: no link.)
- <span id="joshi-1985"></span>**[Joshi, Aravind K.](https://en.wikipedia.org/wiki/Aravind_Joshi)** (1985). [Tree adjoining grammars: how much context-sensitivity is required to provide reasonable structural descriptions?](https://doi.org/10.1017/CBO9780511597855.007) In David R. Dowty, Lauri Karttunen and Arnold M. Zwicky (eds), *Natural Language Parsing*, 206–250. Cambridge: Cambridge University Press.
- <span id="knuth-1964"></span>**[Knuth, Donald E.](https://en.wikipedia.org/wiki/Donald_Knuth)** (1964). [Backus normal form vs. Backus Naur form](https://doi.org/10.1145/355588.365140). *Communications of the ACM* 7(12): 735–736. (Not opened; ACM 403.)
- <span id="leibniz-1890"></span>**[Leibniz, Gottfried Wilhelm](/positioning/persons/l/leibniz/)** (1890). Fragment XIV of the preparatory papers on the general characteristic. In C. I. Gerhardt (ed.), [*Die philosophischen Schriften*, vol. 7](https://archive.org/details/11172348bsb), 200. Berlin: Weidmann. (Year is the edition's; date of writing [U].)
- <span id="leitgeb-2026"></span>**[Leitgeb, Hannes](https://en.wikipedia.org/wiki/Hannes_Leitgeb)** and André Carus (2026). [Rudolf Carnap](https://plato.stanford.edu/entries/carnap/). *Stanford Encyclopedia of Philosophy* (first published 24 February 2020; substantive revision 2 July 2026).
- <span id="mccarthy-1960"></span>**[McCarthy, John](https://en.wikipedia.org/wiki/John_McCarthy_(computer_scientist))** (1960). [Recursive functions of symbolic expressions and their computation by machine, Part I](https://doi.org/10.1145/367177.367199). *Communications of the ACM* 3(4): 184–195.
- <span id="montague-1970"></span>**[Montague, Richard](https://en.wikipedia.org/wiki/Richard_Montague)** (1970). [Universal grammar](https://doi.org/10.1111/j.1755-2567.1970.tb00434.x). *Theoria* 36(3): 373–398.
- <span id="naur-1960"></span>**[Naur, Peter](https://en.wikipedia.org/wiki/Peter_Naur)** (ed.), [John W. Backus](https://en.wikipedia.org/wiki/John_Backus), [John McCarthy](https://en.wikipedia.org/wiki/John_McCarthy_(computer_scientist)) et al. (1960). [Report on the algorithmic language ALGOL 60](https://doi.org/10.1145/367236.367262). *Communications of the ACM* 3(5): 299–314. (Crossref omits Naur, who was editor, and gives 299–311; the reprint I read lists 13 names.)
- <span id="peckhaus-2024"></span>**Peckhaus, Volker** (2024). [Leibniz's influence on 19th century logic](https://plato.stanford.edu/entries/leibniz-logic-influence/). *Stanford Encyclopedia of Philosophy* (first published 4 September 2009; substantive revision 2 February 2024).
- <span id="post-1936"></span>**[Post, Emil L.](https://en.wikipedia.org/wiki/Emil_Leon_Post)** (1936). [Finite combinatory processes—formulation 1](https://doi.org/10.2307/2269031). *Journal of Symbolic Logic* 1(3): 103–105.
- <span id="rabin-1959"></span>**[Rabin, Michael O.](https://en.wikipedia.org/wiki/Michael_O._Rabin)** and [Dana Scott](https://en.wikipedia.org/wiki/Dana_Scott) (1959). [Finite automata and their decision problems](https://doi.org/10.1147/rd.32.0114). *IBM Journal of Research and Development* 3(2): 114–125.
- <span id="shapiro-2026"></span>**[Shapiro, Stewart](https://en.wikipedia.org/wiki/Stewart_Shapiro)** and Teresa Kouri Kissel (2026). [Classical logic](https://plato.stanford.edu/entries/logic-classical/). *Stanford Encyclopedia of Philosophy* (first published 16 September 2000; substantive revision 17 June 2026).
- <span id="shieber-1985"></span>**Shieber, Stuart M.** (1985). [Evidence against the context-freeness of natural language](https://doi.org/10.1007/BF00630917). *Linguistics and Philosophy* 8(3): 333–343. (No Wikipedia article.)
- <span id="tarski-1935"></span>**[Tarski, Alfred](https://en.wikipedia.org/wiki/Alfred_Tarski)** (1935). Der Wahrheitsbegriff in den formalisierten Sprachen. *Studia Philosophica* 1: 261–405 (Polish original 1933). English: "The concept of truth in formalized languages", in *Logic, Semantics, Metamathematics*, 1956; 2nd ed. 1983, 152–278. (No open copy checked.)
- <span id="tarski-1944"></span>**[Tarski, Alfred](https://en.wikipedia.org/wiki/Alfred_Tarski)** (1944). [The semantic conception of truth and the foundations of semantics](https://doi.org/10.2307/2102968). *Philosophy and Phenomenological Research* 4(3): 341–376. (Open transcription at ditext.com, read.)
- <span id="turing-1936"></span>**[Turing, Alan M.](/positioning/persons/t/turing/)** (1936). [On computable numbers, with an application to the Entscheidungsproblem](https://doi.org/10.1112/plms/s2-42.1.230). *Proceedings of the London Mathematical Society* s2-42(1): 230–265. (Crossref dates the issue 1937; the paper was read 12 November 1936; the field cites 1936.)
- <span id="whitehead-1910"></span>**[Whitehead, Alfred North](/positioning/persons/w/whitehead/)** and [Bertrand Russell](/positioning/persons/r/russell/) (1910–13). [*Principia Mathematica*](https://archive.org/details/cu31924001575244), 3 vols. Cambridge: Cambridge University Press. (Link is vol. 1, 1910.)
- <span id="zalta-2026"></span>**[Zalta, Edward N.](https://en.wikipedia.org/wiki/Edward_N._Zalta)** (2026). [Gottlob Frege](https://plato.stanford.edu/entries/frege/). *Stanford Encyclopedia of Philosophy* (first published 14 September 1995; substantive revision 1 August 2026).
- Also opened, for entries if a page cites them: Kuroda (1964), [Classes of languages and linear-bounded automata](https://doi.org/10.1016/S0019-9958(64)90120-2), *Information and Control* 7(2): 207–223 (Crossref only; [S.-Y. Kuroda](https://en.wikipedia.org/wiki/Sige-Yuki_Kuroda)); Hoare (1969), [An axiomatic basis for computer programming](https://doi.org/10.1145/363235.363259), *CACM* 12(10): 576–580 (Crossref only; [Tony Hoare](https://en.wikipedia.org/wiki/Tony_Hoare)); Linsky and Irvine (2026), [Principia Mathematica](https://plato.stanford.edu/entries/principia-mathematica/), SEP ([Andrew David Irvine](https://en.wikipedia.org/wiki/Andrew_David_Irvine); Linsky has no article); Gómez-Torrente (2023), [Alfred Tarski](https://plato.stanford.edu/entries/tarski/), SEP.

---

## Sources

- SEP-COMP: Immerman, "Computability and Complexity", SEP, rev. 18 Oct 2021 — §1, §2.
- SEP-CT: Copeland, "The Church-Turing Thesis", SEP, rev. 18 Dec 2023 — §§1.2–1.6, 5.1.
- SEP-CL: Shapiro and Kouri Kissel, "Classical Logic", SEP, rev. 17 Jun 2026 — intro, §1, §2.
- SEP-FREGE: Zalta, "Gottlob Frege", SEP, rev. 1 Aug 2026 — §1, §2.1, §2.7.
- SEP-LEIBINF: Peckhaus, "Leibniz's Influence on 19th Century Logic", SEP, rev. 2 Feb 2024 — §1, §4.
- SEP-PM: Linsky and Irvine, "Principia Mathematica", SEP, rev. 10 Mar 2026 — intro.
- SEP-CARNAP: Leitgeb and Carus, "Rudolf Carnap", SEP, rev. 2 Jul 2026 — §1, §4.
- SEP-TT: Hodges, "Tarski's Truth Definitions", SEP, rev. 21 Sep 2022 — §1.
- SEP-TARSKI: Gómez-Torrente, "Alfred Tarski", SEP, rev. 28 Jan 2023 — bibliography only.
- SEP-MS: Janssen and Zimmermann, "Montague Semantics", SEP, rev. 5 Feb 2025 — §1, §2, bibliography.
- FREGE-1879: *Begriffsschrift*, Halle 1879, archive.org 11388662 (OCR text) — Vorwort pp. III–VII.
- LEIB-G7: Gerhardt (ed.), *Die philosophischen Schriften* vol. 7, 1890, archive.org 11172348bsb (OCR text) — no. XIV, p. 200; contents.
- TARSKI-1944: "The Semantic Conception of Truth", PPR 1944, transcription at ditext.com (tarski1.html) — §§6–9.
- CHOMSKY-1956: "Three models for the description of language", chomsky.info PDF (OCR) — abstract, §1, §2.3.
- SHIEBER-1985: author's PDF at eecs.harvard.edu (scan; read as page images) — pp. 333–334.
- JOSHI-1985: scan via web.archive.org of cs.sfu.ca copy (read as page images) — p. 207.
- JR-2012: Jäger and Rogers 2012, abstract via Europe PMC search API.
- TURING-1936: open copy at cs.virginia.edu — pp. 230–231.
- BACKUS-1959: softwarepreservation.computerhistory.org PDF (OCR) — abstract, Part II opening.
- ALGOL-60: CACM 1960 reprint with 1980 corrections, softwarepreservation.org PDF — title page, §1.1.
- MCCARTHY-1960: author's LaTeX version, www-formal.stanford.edu — §1, §2.
- FLOYD-1979: *Resonance* (May 2005) reprint, UMBC course copy — pp. 86–87.
- W-FL, W-CH, W-MCS, W-PL, W-BNF, W-FORTRAN, W-SEM, W-MG: English Wikipedia source text (action=raw), fetched 2026-12-21: "Formal language", "Chomsky hierarchy", "Mildly context-sensitive grammar formalism", "Programming language", "Backus–Naur form", "Fortran", "Semantics (programming languages)", "Montague grammar".
- CR: Crossref API records for every DOI listed in §10.

---

## Open checks

1. **Montague 1970, *Theoria* p. 373**: exact wording ("with" or "within a single"; "languages" or "language") and the following sentence on Chomsky. Until checked, quote as the SEP quotes it.
2. **Chomsky 1959** text (types 0–3 and the hierarchy's first full statement): ScienceDirect 403.
3. **Jäger and Rogers 2012** full text: PMC behind a captcha, Europe PMC full text 500, publisher 403. Abstract only.
4. **Joshi 1985**: where the term "mildly context-sensitive" and the three properties appear (the scan has no text layer; only p. 207 read).
5. **Church 1936** and **Kleene 1952/1967**: wording via SEP-CT only.
6. **Hilbert and Ackermann** "main problem" quote: via SEP-COMP, itself via Börger et al.
7. **Frege's reply to Schröder**: 1882 lecture or 1883 print (SEP-FREGE vs SEP-LEIBINF); "Über den Zweck der Begriffsschrift" not opened.
8. **Knuth 1964** letter (ACM 403) for the BNF naming; **Backus 1959** proceedings pagination.
9. **Ambiguity** in ALGOL 60 (dangling *else*) and Knuth's "trouble spots" paper: memory only.
10. Who coined "metalanguage"/"object language": not checked.
11. Leibniz fragment XIV: date of writing.

## Blocked or unreachable sources

- pmc.ncbi.nlm.nih.gov (reCAPTCHA page), Europe PMC full-text endpoint (500), royalsocietypublishing.org (403): Jäger and Rogers 2012.
- sciencedirect.com (403): Chomsky 1959.
- dl.acm.org (403): Knuth 1964, the CACM originals (open reprints used instead).
- cs.sfu.ca (503): Joshi 1985 (Wayback copy used).
- en.wikipedia.org API: intermittent 429 rate limits; person-link checks done by plain curl status, identity checked where a name could collide.

---

## Cold check (2026-12-21)

Independent check by a second agent. The sources were opened again, not taken from the note. Nothing above was edited and no typos were fixed.

### Confirmed

- **Frege 1879** (archive.org 11388662, OCR): the title page (Halle: Louis Nebert, 1879); "Hindernis in der Unzulänglichkeit der Sprache" and "Bündigkeit einer Schlusskette" (p. IV); the microscope passage, word for word (p. V); Leibniz "vielleicht überschätzt", "zu riesenhaft", the Trendelenburg footnote (p. V), "in der Mitte gelegene, welches allen andern benachbart ist" (p. VI); "die Herrschaft des Wortes über den menschlichen Geist zu brechen" (pp. VI–VII).
- **Leibniz, Gerhardt VII p. 200** (archive.org 11172348bsb, OCR): the Latin as quoted, including "vagae incertaeque significationis", "error calculi", "Computistas" and "calculemus". Berlin: Weidmannsche Buchhandlung, 1890. Piece XIV in the section "Scientia Generalis. Characteristica".
- **Tarski 1944** (ditext.com): the §6 passage, including "as little as possible"; §8 "semantically closed", "But actually the case is not so simple…"; §9 "talked about", "relative sense", "a whole hierarchy of languages". All word for word.
- **Chomsky 1956** (chomsky.info PDF): the abstract; §2.3 "English is not a finite-state language", "mirror image properties", "serve no useful purpose"; §1 "A properly formulated grammar should determine unambiguously…".
- **Shieber 1985**, pp. 333–334 (page images): all three quotations and the Swiss German example.
- **Joshi 1985**, p. 207 (Wayback copy of cs.sfu.ca joshi85.pdf, page image): "(2) the power of TAGs is only slightly more than that of context-free grammars (CFGs) in what appears to be just the right way".
- **SEP-CL**: the three views as quoted, including "held at least in part by Gottlob Frege and Wilhelm Leibniz" (that is the SEP's own wording), Quine's "regimented", Corcoran, Shapiro and Cook, and "no need to adjudicate"; "Formal languages, deductive systems, and model-theoretic semantics are mathematical objects".
- **SEP-CT**: the §1.2 definition of S; the §1.5 Church 1936a: 356 quotation; Kleene 1952 ("Church's thesis") and 1967: 232 ("Church-Turing thesis", "with a flourish of bias in favor of his mentor Church"); "Some prefer the name Turing-Church thesis"; "Turing machine" "as Church dubbed it in his 1937a review"; "viz. human computation"; Gandy's "Thesis M" in §5.1.
- **Turing 1936** (cs.virginia.edu): the p. 230 and p. 231 quotations; "Read 12 November, 1936".
- **Backus 1959** (softwarepreservation PDF): requirements I and II; "Only the description of legal programs has been completed"; "metalinguistic formulas".
- **ALGOL 60 report** (softwarepreservation, CACM 3(5) reprint "with typographical corrections as of June 28, 1980"): the §1.1 wording; "metalinguistic connectives"; the footnote "Cf. J. W. Backus … ICIP Paris, June 1959"; 13 names with Naur as editor.
- **McCarthy 1960** (author's PDF): every quotation, including the Advice Taker, "the universal S-function apply…" and "Church's λ-notation".
- **Floyd 1979**, Resonance reprint: the quotation is word for word. Its page is corrected below.
- **SEP-COMP, SEP-FREGE, SEP-LEIBINF, SEP-CARNAP, SEP-TT, SEP-MS**: every quotation in the note was found as quoted. SEP-FREGE does say "an 1882 lecture before Jena's Society for Medicine and Natural Science". SEP-LEIBINF §1 has "Frege 1883, 1" and Schröder 1880; its §4 has Trendelenburg's term. The publication and revision dates of every SEP entry in §10 and in Sources match the live pages, and so do the authors.
- **Wikipedia** (action=raw, fetched today):
  - W-FL: lead, "purely syntactic", "sprang out of linguistics", decision problems.
  - W-CH: History, the table, Type-2.
  - W-MCS: Joshi's three properties; "no generally accepted formal definition".
  - W-PL: the disputed tag (October 2026); definition; "often considered the first compiled"; ALGOL "first use of context-free, BNF grammar"; Relation to natural languages; dynamic semantics.
  - W-BNF: Chomsky's terminology, Knuth 1964, Ingerman 1967.
  - W-FORTRAN: late 1953, November 1954, October 1956, April 1957.
  - W-SEM: Floyd 1967, Hoare 1969, the 1970s.
  - W-MG: the wording differs from SEP-MS, as the note says.
- **Jäger and Rogers 2012**: the abstract, via the Europe PMC API, as quoted.
- **References**:
  - All 22 DOIs (the 20 in §10 plus Kuroda and Hoare) resolve on Crossref to the named works. Volume, issue, pages and year match.
  - Crossref lists 12 ALGOL 60 authors and leaves out Naur. It lists 13 FORTRAN authors.
  - Every Wikipedia person link goes to the right person: Backus, Schützenberger, Church, Copeland, Floyd, Gödel, Hodges, Immerman, Joshi, Knuth, Leitgeb, McCarthy (computer scientist), Montague, Naur, Post, Rabin, Scott, Shapiro, Tarski, Zalta, Kuroda, Hoare, Irvine.
  - The name traps hold: `Gerhard_Jäger` is an Austrian alpine skier and `Theo_Janssen` a Dutch footballer. Shieber, Linsky, Peckhaus and Zimmermann have no English article.
  - Site slugs, checked by title: leibniz, frege, russell, whitehead (Alfred North), carnap, chomsky, turing.
  - Open copies: Begriffsschrift 1879 first edition ✓; Gerhardt vol. 7, 1890 ✓; Carnap 1937, Kegan Paul ✓.
- **Site holdings** (§0): every claim checked holds, with the exceptions listed below.
  - Person pages: Russell's page says "a patch, not a resolution". Carnap's page quotes the Foreword and does not mention Tarski. The Chomsky paragraph is worded as quoted. The Turing page has "informal claim (not a theorem)", Church's Wikipedia link (line 12) and "Hilbert's Entscheidungsproblem", and nothing on Kleene or Gandy.
  - Name traps on the site: hofstadter, wheeler-d, dahl and nelson are as the note says. None of the 13 listed names has a page.
  - Subjects: the DSL history page has "Backus, 1957" and "Formula Translation", and the external DSLs page has Kleene 1956. The CT hub has Lawvere, Lambek, Moggi and Haskell. Assembly theory has the context-free grammar. Evolutionary computation has Fogel's finite-state machines. The analytic philosophy page exists.
  - The language hub has the "Formal languages and computing" paragraph. Signals and codes, at its new path `information/signals-and-codes.md`, has "for a sentence of a formal language".
  - Language section: `/language/types/formal/` has the heading "## Axiomatic base". `/language/types/software/` has the Chomsky hierarchy and "open territory".

### Corrected

1. **The Principia link is the wrong volume (must fix).** archive.org `cu31924001575244` is **Volume III (1913)**. Its OCR shows "CONTENTS OF VOLUME III", the preface is dated "15 February 1913" and the Cornell call number reads "V.3". The archive metadata says 1910, which misleads. A candidate replacement is `dli.ernet.247278` ("Principia Mathematica Vol 1", 1910 per Digital Library of India metadata). It is not opened: archive.org returned 500.
2. **Denotational semantics is not on the site (must fix).** §4 says "Strachey and Scott's denotational semantics are on the CT hub already". That is wrong: no page under `docs/` names Strachey, Dana Scott or denotational semantics. The CT hub's "Logic and computer science" paragraph has Lawvere, Lambek (Curry–Howard–Lambek), Moggi, Wadler and Haskell. This also affects §8: entry 4's "CT hub for semantics" means Moggi's monads only, and option D needs to be weighed again.
3. **"Metalanguage" is already a SPLectrum term (must fix in the holdings map).** The glossary defines it at `vocabulary/splectrum/index.md` #metalanguage: "*(seed)* — What the seed principles are … A language within the medium, not above the others". It is also used in `seed/index.md` and `seed/pluralism-and-the-coin.md`. Tarski's metalanguage is the opposite in shape: "essentially stronger" than its object language and at the top of "a whole hierarchy of languages". §0's "nothing anywhere on Tarski's object language and metalanguage" is true of Tarski's sense of the word, but it misses this collision. Positioning pages carry no SPLectrum vocabulary, so the subsection uses the word only in Tarski's sense. Whether the glossary needs a note to tell the two senses apart is for the main session.
4. **The "calculemus" source is already on the site.** `positioning/subjects/m/metaphilosophy/western/new-philosophy.md` (line 22) quotes the passage in Latin with an English rendering and the source "(Gerhardt VII 200)". Only the Leibniz page lacks the source, so the backing gap is that page's alone. Add new-philosophy to §0 and §6.
5. **Tarski on the Zermelo page.** §7 says Tarski is "named already on Lawvere, Zermelo and CT of language". The Zermelo page names only the Banach–Tarski paradox (1924) and says nothing on truth. The Lawvere page (undefinability) and CT of language (one sentence) stand.
6. **The SEP-CL quotation joins two sentences (§2).** The intro reads: "The formal language is a recursively defined collection of strings on a fixed alphabet. As such, it has no meaning, or perhaps better, the meaning of its formulas is given by the deductive system and the semantics." §2 reads: "Again, a formal language is a recursively defined set of strings on a fixed alphabet." Quote one passage or the other, not the two spliced together.
7. **The Floyd page.** In the Resonance reprint (May 2005) the quotation is on **p. 88**, not p. 87. Page 87 ends with "Kuhn writes, also:", and the Kuhn block and Floyd's sentence follow on p. 88. In Sources, "pp. 86–87" becomes "pp. 86–88". The page in the CACM original was not checked.
8. **The 1956 English Tarski edition.** The note marks "English (Woodger) 1956/1983" as [C, SEP-TARSKI bibliography], but SEP-TARSKI lists only 1983b: Woodger's translation in *Logic, Semantics, Metamathematics*, 2nd ed., ed. Corcoran, Hackett, pp. 152–278. The 1956 first edition is [U]. SEP-TARSKI also describes the German of 1935 as a "Translation of Tarski 1933 by L. Blaustein, with a postscript added".
9. **The FORTRAN backing note is weaker than it reads (optional).** W-FORTRAN's Naming section gives the first manual's "Formula Translating System" and adds "Other sources suggest the name stands for Formula Translator" (IBM). W-PL itself writes "Fortran (FORmula TRANslation)". The DSL page's gloss is therefore one of the glosses in current use, not an error. If it is changed, use the manual's wording.
10. **A second statement on the Language section page.** `/language/types/formal/` § "Relation to natural languages" says formal languages "are not replacements for natural languages. They are distillations". That takes a side among SEP-CL's three views: against view 2 and near views 1 and 3. Raise it with the "axiomatic base" point; that page is not in positioning.
11. **A backing gap the note did not list.** If the contrast page uses Quine's "regimented" (SEP-CL view 2), the Quine page says nothing on regimentation or canonical notation.

### The note's own selection presented as the field's view

- **§2 headline, "the field now places natural language syntax only slightly above context-free".** This states as the field's view what §2 itself marks as a Reading. The sources support less: Joshi's "appears to be just the right way", Jäger and Rogers's "refinements … relevant to the extant research", and Wikipedia's "no generally accepted formal definition". There are also published arguments that some languages go beyond the mildly context-sensitive class [U, from memory: Radzinski 1991 on Chinese number names; Michaelis and Kracht 1997 on Old Georgian; Kobele 2006 on Yoruba]. Present it as Joshi's mildly context-sensitive hypothesis, widely adopted and contested at the edges, or keep it marked as a Reading.
- **§5 headline and the §5 Frege bullet** ("beside ordinary language"; "does not claim to replace"). SEP-CL, the very frame the note recommends, places Frege in the replacement view "at least in part". The preface supports both readings: the microscope passage (p. V) and "die Herrschaft des Wortes … zu brechen" (pp. VI–VII). A page should carry both, so that it does not contradict its own frame.
- **§1 headline, "the first formal language of logic".** This is a priority claim. Boole's algebra of logic came earlier [U, standard dates 1847/1854], and Frege himself (pp. V–VI) places the Begriffsschrift beside formula languages that already existed. "A formula language of pure thought", in his own words, avoids the claim.
- **§5 headline, last sentence** ("gives the question a measurable form"): this is the note's own reading and is not marked as one.
- **§3 headline, "so named by Kleene".** SEP-CT hedges: "seems to have been the first", "seems to have originated with Kleene". Keep the hedge.
- **§4 headline, "came to be called paradigms … by Floyd (1978)".** This is an unchecked claim about who coined the usage. Floyd was checked only for using Kuhn's word. Say instead that Floyd's lecture applied Kuhn's word.
- **AI:** no intrusion. The Advice Taker, McCarthy's weight and Thesis M appear only as boundary markers, and nothing comes over from Turing 1950. §7's "the term" (McCarthy as the coiner of "artificial intelligence") is unmarked but sits on the boundary only.

### Could not check

- Joshi 1985: where "mildly context-sensitive" and the three properties appear. Only pp. 206–208 were viewed.
- The Montague 1970 wording at the source (open check 1).
- The text of Chomsky 1959; Knuth 1964; the proceedings pages of Backus 1959.
- The page of the Floyd quotation in the CACM original.
- The Principia replacement candidate (archive.org 500 at the time of checking).
- Church 1936 and Hilbert–Ackermann were read through the SEP only, unchanged from the note.

### Must fix before drafting

Corrected 1 (the Principia link), 2 (denotational semantics is not on the site), 3 (the collision with the glossary's "metalanguage"), 6 (the spliced SEP-CL quotation) and 7 (the Floyd page). Also the §2 and §5 headlines, which put the note's reading as the field's view.
