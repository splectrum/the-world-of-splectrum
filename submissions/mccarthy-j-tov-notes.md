# John McCarthy: checked material for the rework

2026-12-24. **REWRITE**: nearly every statement is right, but the page is built from about fifty quotations; Lisp, the situation calculus and circumscription are never explained. Read on [his own site](http://www-formal.stanford.edu/jmc/): the works by year below, his history of Lisp (**L**), reminiscences of time-sharing (**T**), [biography](http://www-formal.stanford.edu/jmc/biography.html) (**B**). Also the *Stanford Encyclopedia* on the frame problem (**SF**) and AI (**SA**), and the Computer History Museum (**CHM**).

## Life

Born Boston, 4 September 1927; mathematics at the California Institute of Technology, 1948; doctorate at Princeton, 1951 (B). At Dartmouth in 1955. At MIT from 1957 on a fellowship, assistant professor there from 1958, when he and Marvin Minsky began its Artificial Intelligence Project (T, L). Professor at Stanford from 1962 to the end of 2000 (his site); founding head of its Artificial Intelligence Laboratory (CHM: 1965). Turing Award 1971 (B). Died 24 October 2011 (CHM). The ACM's biography refused access today, so "until 1980" is UNCHECKED.

## Main ideas

- **The name "artificial intelligence"** (1955) — *shannon*. Held. It stands in the title of the proposal, with Minsky, Nathaniel Rochester and Claude Shannon, for a summer of study at Dartmouth. Its guess: every feature of intelligence can be described so exactly that a machine can imitate it. He chose the name partly to keep clear of *cybernetics* (1989).
- **Lisp** (1958; paper 1960) — *formal-languages*. Half held. A language for working with symbols and lists, not only numbers. A function may call itself (*recursion*); a program is written as a list, like the data, so programs can handle programs. The paper gave one function, *eval*, that can carry out any Lisp program. Steve Russell saw that this could be run, and wrote it by hand as an interpreter (L).
- **Conditional expressions** — *field*. Held. "If this, then that, otherwise the other" as something with a value (L).
- **Garbage collection** — *field*. **NOT HELD.** The system itself finds the memory a program no longer uses and frees it (L).
- **Time-sharing** (1957–59) — *field*. Held. Many people use one computer at once, and each seems to have it to himself (T).
- **The Advice Taker** (1958) — *field*. Held. A program that is told facts in sentences and draws conclusions from them, so that it improves without being rewritten. His example: from facts like "my car is at home" it works out how to get to the airport.
- **Logic as the way to AI** — *field*. Held. Write down what everyone knows in logic, and let the machine reason from it.
- **The situation calculus** (1969, with Patrick Hayes) — *field*. Named only. A *situation* is the state of the world at one moment; an action leads from one to the next.
- **The frame problem** (1969) — *dennett*. Held. In logic one must also state all that an action does *not* change: does someone who looks up a number still have his telephone? The list never ends. Philosophers, Dennett first, widened it: how does one know what matters? (SF)
- **Circumscription** (1980) — *field*. Named only. A rule for jumping to conclusions: assume that nothing stands in the way unless you know of it. A boat will cross the river, unless one is told that an oar is missing.
- **Machines with beliefs** (1979) — *searle*. Held. One may say that a machine, even a thermostat, has beliefs, if this tells of the machine what it would tell of a person.
- **Proving programs right** — *field*. **NOT HELD.** He wanted a mathematics of computing (1963). His paper with James Painter calls itself "the first in which the correctness of a compiler is proved" (1967).

## Firm words

- "Coined the term": his own claim, and CHM's; SA says "coined there", at the meeting of 1956. The proposal is older.
- Lisp was not the first of its kind: he met a list language in 1956, from Newell, Shaw and Simon (L).

## Critics

- **Yehoshua Bar-Hillel** (1958): no program could sort the facts that matter from all others. Reply: true for real problems, but the difficulties of principle show in the small case. Keep.
- **Hubert Dreyfus**: the statistical approach won ground from logic (SA).

## Present page: to correct

- Teddington: **November 1958 is right**. The 1960 paper gives "Nov. 24–27, 1958"; "December" on his site is a slip.

## References

Can go with their sentences: `bringsjord-2018`, `dreyfus-1965`. Add:

- <span id="mccarthy-1967"></span>**McCarthy, John** and James Painter (1967). [Correctness of a compiler for arithmetic expressions](https://doi.org/10.1090/psapm/019/0242403). In *Mathematical Aspects of Computer Science*, Proceedings of Symposia in Applied Mathematics 19, 33–41. Providence, RI: American Mathematical Society.

## Linking pages

- **formal-languages**: no error. Its line on proving programs begins with 1966; his paper of 1963 came before.
- **dennett**, **shannon**, **naur**: no error.
