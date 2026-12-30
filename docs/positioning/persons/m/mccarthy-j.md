---
layout: default
lastmod: 2026-12-30
title: "John McCarthy (1927–2011)"
description: "John McCarthy, computer scientist: the name artificial intelligence, Lisp, time-sharing, logic-based AI, the frame problem and circumscription."
summary: "John McCarthy was an American computer scientist who gave artificial intelligence its name, and held that a thinking machine should reason in logic from what everyone knows."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > McCarthy (John)

# John McCarthy (1927–2011)

{% include person-summary.html %}

[McCarthy](https://amturing.acm.org/award_winners/mccarthy_1118322.cfm) was born in Boston in 1927, and took a doctorate at Princeton in 1951. He began an artificial intelligence project at MIT with Marvin Minsky in 1958, and was professor at Stanford from 1962, where he founded its AI laboratory. With Claude Shannon he edited [*Automata Studies*](#shannon-1956) (1956). McCarthy received the Turing Award in 1971 and died in 2011.

---

## Artificial intelligence

**The name *artificial intelligence*** stands in the title of a proposal of 1955, by McCarthy, Minsky, Nathaniel Rochester and [Claude Shannon](/positioning/persons/s/shannon/), for a summer's study at Dartmouth. The proposal's guess was that every feature of intelligence can be described so exactly that a machine can imitate it ([proposal](#mccarthy-1955)). He chose the name partly to keep clear of the *cybernetics* of [Norbert Wiener](/positioning/persons/w/wiener/) ([1989](#mccarthy-1989)).

**Logic-based AI.** The way to a thinking machine, he argued, is to write down in logic what everyone knows and let the machine reason from it. His first proposal of this kind was the *Advice Taker* ([1959](#mccarthy-1959)). It would be told facts in sentences and draw conclusions from them, and so it could learn something new without being rewritten. McCarthy held to this way consistently ([Richmond Thomason](#thomason-2024)).

**Machines with beliefs.** One may say that a machine, even a thermostat, has beliefs, he held, if this tells of the machine what it would tell of a person ([1979](#mccarthy-1979)). Against [Searle](/positioning/persons/s/searle/)'s Chinese Room he answered that it confuses the man who follows the rules with the process those rules carry out ([note](#mccarthy-chinese)).

---

## Common sense

**The situation calculus** is a way of writing about change in logic: a *situation* is the state of the world at one moment, and an action leads from one to the next ([with Patrick Hayes](#mccarthy-1969), 1969).

**The frame problem** is the name he and Hayes gave to a difficulty in this method: one must also state all that an action does *not* change. Does someone who looks up a number still have a telephone? With many actions and many facts the list grows out of hand ([1969](#mccarthy-1969)). Philosophers, among them [Daniel Dennett](#dennett-1984b), widened it: how does one know what matters? The technical problem is by now more or less solved, [Murray Shanahan](#shanahan-2016) reports.

**Circumscription** is a rule for jumping to conclusions: assume that nothing stands in the way unless you know of it ([1980](#mccarthy-1980); [1986](#mccarthy-1986)). A boat will cross the river, unless one is told that an oar is missing. He made it because no list of conditions for an action is ever complete, and later applied it to the frame problem too ([1986](#mccarthy-1986)). It is a form of *non-monotonic* reasoning: a conclusion may be withdrawn when more is known.

---

## Programming

**Lisp** is a [formal language](/positioning/subjects/l/language/formal-languages/) for working with symbols and lists, not only numbers. A function may call itself (*recursion*), and a program is written as a list, like the data, so that programs can handle programs. One function in his paper, *eval*, can carry out any Lisp program; Steve Russell saw that it could serve to run Lisp, and wrote it in machine code by hand ([1960](#mccarthy-1960); [history](#mccarthy-1978)).

**Conditional expressions and garbage collection.** Two things in it have since passed into many languages. In a *conditional expression*, "if this, then that, otherwise the other" is something that has a value and can stand inside a larger formula. This was, by his own account, his invention ([1978](#mccarthy-1978)). In *garbage collection* the system itself finds the memory that a program no longer uses and frees it ([1960](#mccarthy-1960)).

**Time-sharing** lets many people use one computer at once, each as if in sole control of it. Before, one handed in a program and came back later for the result, and a small mistake could cost a day. McCarthy pressed for time-sharing from 1957 ([reminiscences](#mccarthy-1983)).

**Proving programs right.** He wanted a mathematics of computing, and with James Painter proved a small *compiler* correct. A compiler translates a program into the machine's own code; theirs did so for sums ([1967](#mccarthy-1967)).

---

## Criticism

**Bar-Hillel on relevance.** No program could divide all facts into those that matter to a problem and those that do not, [Yehoshua Bar-Hillel](#mccarthy-1959) objected. McCarthy agreed that real problems need a far more complex model, but held that the difficulties of principle show already in small ones.

**Dreyfus on digital programs.** Digital programs leave out basic ways in which people handle information, [Hubert Dreyfus](#dreyfus-1965) argued. For McCarthy this did not follow. Logic had long lacked a way to reason from what is only usually so, and such a way had since been found, he answered in [1996](#mccarthy-1996). Nobody can conclude from slow progress that a problem will never be solved, he added.

---

## References

- <span id="dennett-1984b"></span>**[Dennett, Daniel C.](/positioning/persons/d/dennett/)** (1984). Cognitive wheels: the frame problem of AI. In Christopher Hookway (ed.), *Minds, Machines and Evolution*. Cambridge: Cambridge University Press. [Offprint](https://dl.tufts.edu/concern/pdfs/7d279568g) in the Daniel C. Dennett papers, Tufts Digital Library.
- <span id="dreyfus-1965"></span>**[Dreyfus, Hubert L.](https://en.wikipedia.org/wiki/Hubert_Dreyfus)** (1965). [Alchemy and artificial intelligence](https://www.rand.org/pubs/papers/P3244.html). P-3244. Santa Monica: RAND Corporation. [Scan](https://www.rand.org/content/dam/rand/pubs/papers/2006/P3244.pdf).
- <span id="mccarthy-1955"></span>**McCarthy, John**, [Marvin L. Minsky](https://en.wikipedia.org/wiki/Marvin_Minsky), [Nathaniel Rochester](https://en.wikipedia.org/wiki/Nathaniel_Rochester_(computer_scientist)) and [Claude E. Shannon](/positioning/persons/s/shannon/) (1955). [A proposal for the Dartmouth Summer Research Project on Artificial Intelligence](http://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html). 31 August 1955.
- <span id="mccarthy-1959"></span>**McCarthy, John** (1959). [Programs with common sense](http://www-formal.stanford.edu/jmc/mcc59.html). In *Proceedings of the Teddington Conference on the Mechanization of Thought Processes*, 75–91. London: Her Majesty's Stationery Office. The author's copy prints the discussion with [Yehoshua Bar-Hillel](https://en.wikipedia.org/wiki/Yehoshua_Bar-Hillel).
- <span id="mccarthy-1960"></span>**McCarthy, John** (1960). [Recursive functions of symbolic expressions and their computation by machine, Part I](https://doi.org/10.1145/367177.367199). *Communications of the ACM* 3(4): 184–195.
- <span id="mccarthy-1967"></span>**McCarthy, John** and James Painter (1967). [Correctness of a compiler for arithmetic expressions](https://doi.org/10.1090/psapm/019/0242403). In *Mathematical Aspects of Computer Science*, Proceedings of Symposia in Applied Mathematics 19, 33–41. Providence, RI: American Mathematical Society.
- <span id="mccarthy-1969"></span>**McCarthy, John** and [Patrick J. Hayes](https://en.wikipedia.org/wiki/Pat_Hayes) (1969). [Some philosophical problems from the standpoint of artificial intelligence](http://www-formal.stanford.edu/jmc/mcchay69.html). In B. Meltzer and D. Michie (eds), *Machine Intelligence 4*, 463–502. Edinburgh: Edinburgh University Press.
- <span id="mccarthy-1978"></span>**McCarthy, John** (1978). [History of Lisp](https://doi.org/10.1145/960118.808387). *ACM SIGPLAN Notices* 13(8): 217–223. Reprinted in Richard L. Wexelblat (ed.), [*History of Programming Languages*](https://doi.org/10.1145/800025.1198360), 173–185. New York: Academic Press, 1981. [Author's copy](http://www-formal.stanford.edu/jmc/history/lisp/lisp.html), dated 12 February 1979.
- <span id="mccarthy-1979"></span>**McCarthy, John** (1979). [Ascribing mental qualities to machines](http://www-formal.stanford.edu/jmc/ascribing.html).
- <span id="mccarthy-1980"></span>**McCarthy, John** (1980). [Circumscription—a form of non-monotonic reasoning](https://doi.org/10.1016/0004-3702(80)90011-9). *Artificial Intelligence* 13(1–2): 27–39.
- <span id="mccarthy-1983"></span>**McCarthy, John** (1983). [Reminiscences on the history of time sharing](http://www-formal.stanford.edu/jmc/history/timesharing/timesharing.html). Stanford University.
- <span id="mccarthy-1986"></span>**McCarthy, John** (1986). [Applications of circumscription to formalizing common-sense knowledge](https://doi.org/10.1016/0004-3702(86)90032-9). *Artificial Intelligence* 28(1): 89–116.
- <span id="mccarthy-1989"></span>**McCarthy, John** (1989). [Review of *The Question of Artificial Intelligence*, ed. Brian Bloomfield](http://www-formal.stanford.edu/jmc/reviews/bloomfield/bloomfield.html). *Annals of the History of Computing*.
- <span id="mccarthy-1996"></span>**McCarthy, John** (1996). [Review of Hubert Dreyfus, *What Computers Still Can't Do*](https://doi.org/10.1016/0004-3702(95)00086-0). *Artificial Intelligence* 80(1): 143–150. [Author's copy](http://www-formal.stanford.edu/jmc/reviews/dreyfus/dreyfus.html).
- <span id="mccarthy-chinese"></span>**McCarthy, John** (n.d.). [John Searle's Chinese Room argument](http://www-formal.stanford.edu/jmc/chinese.html). Stanford University; online by 2001; page last dated 10 June 2007.
- <span id="shanahan-2016"></span>**[Shanahan, Murray](https://en.wikipedia.org/wiki/Murray_Shanahan)** (2016). [The frame problem](https://plato.stanford.edu/entries/frame-problem/). *Stanford Encyclopedia of Philosophy* (first published 23 February 2004; substantive revision 8 February 2016).
- <span id="shannon-1956"></span>**[Shannon, Claude E.](/positioning/persons/s/shannon/)** and John McCarthy (eds) (1956). [*Automata Studies*](https://doi.org/10.1515/9781400882618). Annals of Mathematics Studies 34. Princeton: Princeton University Press.
- <span id="thomason-2024"></span>**[Thomason, Richmond](https://en.wikipedia.org/wiki/Richmond_Thomason)** (2024). [Logic-based artificial intelligence](https://plato.stanford.edu/entries/logic-ai/). *Stanford Encyclopedia of Philosophy* (first published 27 August 2003; substantive revision 27 February 2024).
