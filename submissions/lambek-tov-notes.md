# Lambek — checked material for the rework

**REWRITE**, for form only: every fact and quotation checked holds, but the page is a chain of quotations where plain sentences and one worked example should stand.

2026-12-24. Checked in the paper of 1958 (P), his manuscripts *Remarks on the history of categorial grammar* (R) and *From Word to Sentence* (W), Michael Barr's talk of 1997 (B), the McGill resolution of 2014 (M), the *Stanford Encyclopedia* entries by Moortgat (SM), Marquis (SQ) and Coquand (SC), Wikipedia (WP).

## Life

Born Leipzig, 5 December 1922. Had to leave his school in 1938 by a Nazi decree; to England on the Kindertransport, interned, sent to Canada. In the camp he learnt mathematics from Fritz Rothberger, also interned (M). Released 1942. McGill: BA 1945, MSc 1946, PhD 1950 under Hans Zassenhaus, the first in mathematics there (M, WP). Taught there until he retired in 1992. A year in Zürich, 1965–66, turned him to category theory (B). Died 23 June 2014 (WP), aged 91 (M).

"Where Lawvere was spending the year": Lawvere was there from 1964 to 1966 (`submissions/lawvere-tov-notes.md`). Write "where Lawvere was working".

## Main ideas

- **The Lambek calculus (syntactic calculus)** (category-theory-of-language, ct/index, tools). 1958. Whether words form a sentence is found by calculation. Each word gets a type. There are two basic types, n for a name and s for a sentence. Others are built from them: "works" is n\s, a word that needs a name on its left to give a sentence. "John works" is n followed by n\s; that gives s. It is a logic in which order counts and nothing may be dropped or repeated (SM). Held; **the example is NOT HELD.**
- **"All grammars leak"** (category-theory-of-language). His consolation, from Sapir's *Language*. Exact (P). Held; keep.
- **Categorial grammar** (category-theory-of-language, tools). The tradition he stands in; "category" here means type, not the categories of mathematics (R). Held.
- **Pregroup grammars** (harris, category-theory-of-language, tools). 1999. A simpler version: each type has a left and a right partner, its *adjoints*, and neighbours that fit cancel out. He found it after a lecture by Claudia Casadio. In the book he calls it "already implicit in the work of Zellig Harris" (W, exact). Held.
- **Categories as deductive systems** (category-theory-of-language, tools, lawvere). 1968. Read the objects of a category as statements and the arrows as proofs from one to the other. Then logic and category theory have the same rules (SQ). Held.
- **Lambda calculus and cartesian closed categories** (ct/index). 1980; 1986 with P. J. Scott. The lambda calculus writes functions as formulas. With types added, it turns out to be the same thing as a certain kind of category (SC). So proofs, programs and categories correspond: the *Curry–Howard–Lambek correspondence*. The notion of such a category he credits to Lawvere (W). Held.
- **The free topos** (field). He proposed it as a foundation on which mathematicians of different philosophies might agree (SQ). Held.
- **Infinite abacus** (field). 1961. A machine with counters that can compute all a Turing machine can; Marvin Minsky found it independently (B). Held.
- **Rings** (field). *Lectures on Rings and Modules* (1966), "very successful and influential" (B). Held.
- **Fixpoint theorem** (field). 1968; important in computer science (B). NOT HELD; optional.

## Firm words

- He was not the first to give words types. Kazimierz Ajdukiewicz (1935) and Yehoshua Bar-Hillel (1953) came before him, and he names them (P). Bar-Hillel had "essentially the same" notation (R).
- Both kinds of grammar have been shown to be *context-free*: Pentus 1993, Buszkowski 2001 (SM). Held.

## Critics

- **Types describe only a small part of the sentences.** Chomsky, reported in P: the others need transformations. Yet he and Robert Lees encouraged Lambek to go on (R).
- **Some languages are out of reach.** Context-free grammars cannot describe Dutch and Swiss German. Lambek says so himself and had no full answer (W).

## Present page

- No unsupported statement found. All quotations tested against P, R, W, B, M, SM, SQ and SC are exact. Two or three are enough: the leak, Harris, perhaps the resolution.
- The account of the reception can become one sentence: taken up only from the 1980s (SM).
- The footnote on Tarski, Husserl and Leśniewski is in P. That settles Lambek's side of the point in `submissions/older-persons-open-points.md`; Tarski's own text is UNCHECKED.

## References

Can go: `lambek-1961b` if the abacus goes. If Ajdukiewicz and Bar-Hillel are only named, link the persons and drop their entries. Nothing must be added.

## Linking pages

No errors in Harris, Lawvere, ct/index, category-theory-of-language. Vocabulary page (Jules's text): tools/a-z/c/category-theory, correct.

Still open from the queue: a clause under natural-and-formal-languages that these grammars are context-free.

UNCHECKED: the printed book of 2008 (manuscript only); the papers of 1968, 1980 and 1999 themselves.
