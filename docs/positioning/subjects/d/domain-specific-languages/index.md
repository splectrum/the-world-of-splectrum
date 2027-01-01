---
layout: default
lastmod: 2026-12-31
title: "Domain-Specific Languages (DSL)"
description: "What a domain-specific language (DSL) is: a computer language for one field, such as SQL; its history, what restriction gains, and its critics."
index_name: "Domain-specific languages (DSL)"
field: "software engineering, notation"
summary: "A domain-specific language (DSL) is a computer language made for one problem area and not for every kind of program, such as SQL for databases or CSS for the look of web pages."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Domain-Specific Languages (DSL)

# Domain-Specific Languages (DSL)

{% include subject-summary.html %}

Languages made for one field are nearly as old as programming itself. The name *domain-specific language* was in use by the 1990s. How such languages are best made has since been studied by computer scientists such as Arie van Deursen and Marjan Mernik, and made widely known among programmers by [Martin Fowler](#fowler-2010). *Domain* means the field or the kind of problem that the language is made for. Such a language gives up generality, and what it gets in return is the question of the subject. Why should a language that can do less be worth having? And are the notations of chemistry or music, which are much older, languages of this kind?

---

## What counts as one

**The definition.** A DSL has a notation and concepts that give it "expressive power focused on, and usually restricted to, a particular problem domain", in the words of [Arie van Deursen, Paul Klint and Joost Visser](#van-deursen-2000) (2000). In SQL, for instance, one speaks of tables, rows and conditions, and of nothing else. The opposite is a **general-purpose language**, such as Python or Java, in which any kind of program can be written. Small DSLs are also known as **little languages**, after an article by [Jon Bentley](#bentley-1986) (1986).

**Where the line runs.** Between the two there is no sharp line, hold [Marjan Mernik, Jan Heering and Anthony Sloane](#mernik-2005) (2005), since a language can be more or less tied to its field. For [Fowler](#fowler-2006) (2006) what counts is what a language is meant for: one and the same language can be used as a DSL by some and not by others.

**Must it run on a machine?** Van Deursen and his colleagues count only languages in which one can write programs that are carried out. Mernik and his colleagues do not ask this. There are languages that only describe something, such as the form of a text or the grammar of another language, and their users gain from them too, since tools can check what is written and help to write it ([2005](#mernik-2005)).

**[Domain-specific notation beyond software](/positioning/subjects/d/domain-specific-languages/the-pattern-beyond-software/)**: if a language need not run on a machine, are the signs of chemistry and the notes of music DSLs as well? [David Wile](#wile-2001) (2001) says this of music. The page tells of such notations, and of what a notation does for those who think in it.

---

## How such languages are made

**[Making a domain-specific language](/positioning/subjects/d/domain-specific-languages/making-a-dsl/)**: how do the concepts of a field become a language? It can be built inside an existing language (*internal*) or given a syntax of its own (*external*), and there are tools for the work, the *language workbenches*. The page also asks when a language is worth its cost, and what studies have found. What one gains by the restriction itself is told further below.

---

## History

**Early languages for one field.** APT, for steering machine tools, was made in 1957–58 ([Mernik and others](#mernik-2005), 2005). FORTRAN began as a language for numerical work and COBOL as one for business, but both grew more general, and they are not usually counted as DSLs ([van Deursen and others](#van-deursen-2000), 2000).

**Embedded languages.** In Lisp a programmer can add new forms to the language by **macros**, which rewrite a piece of program before it runs; [Timothy Hart](#hart-1963) proposed them in 1963. In this way small languages have long been built inside Lisp. [Paul Hudak](#hudak-1998) (1998) did the same in Haskell without macros, and called the results *domain-specific embedded languages*. They are the *internal* languages of the [page on making them](/positioning/subjects/d/domain-specific-languages/making-a-dsl/#internal-languages).

**Many small languages side by side.** On the operating system Unix, from the 1970s on, each task got a little language: *sed* and *awk* for changing text, *make* for building programs. The output of one can be passed on to the next through a *pipe*, so that several small languages together do what none could do alone.

**Languages of the web.** The World Wide Web brought such languages into wide use. HTML gives the structure of a page, [CSS](#lie-1996) (1996) its look, and [XPath](/positioning/subjects/x/xpath/) ([1999](#clark-1999)) finds the parts of a document written in XML.

**Infrastructure as code.** Whole networks of computers are now described in this way. In [Terraform](#hashicorp-terraform)'s language one writes down which servers and networks there should be, and the program sets them up. The description can then be kept, tested and changed like any other program ([Fowler](#fowler-2016), 2016).

**Language-oriented programming** makes a method of all this. First design a language that suits the problem, then write the system in it, and separately write the program that translates the language, proposed [Martin Ward](#ward-1994) (1994). [Sergey Dmitriev](#dmitriev-2004) (2004) and [Fowler](#fowler-2005) (2005) took the name up for a similar idea.

---

## What restriction gains

**Closeness to the field.** In a DSL one writes in the terms of the field. A person who knows the field can then read a program, find what is wrong in it, and perhaps write one. That those without training in programming would write their own programs was already the hope for COBOL, [Fowler](#fowler-2008c) (2008) remarks, and he has his doubts. The greater gain is for him that the experts can read what the programmers wrote, so that the two can talk about it.

**Saying what, not how.** Some of these languages are **declarative**: one says what is wanted, and the system finds out how to get it. In SQL the user asks for the customers in a certain city, and does not say in which order the tables are to be searched. The language rests on the *relational model* of [Edgar Codd](#codd-1970) (1970), in which all data are held in tables. [Donald Chamberlin and Raymond Boyce](#chamberlin-1974) (1974) made the language for it.

**Checking and speeding up.** A program that processes a DSL knows the field. It can look for mistakes in the terms of the field, and find faster ways to do the work. With a general-purpose language this is usually not feasible, since there anything may be meant ([Mernik and others](#mernik-2005), 2005).

**The rule of least power** draws the general lesson: use the least powerful language that will do. The less a language can say, the more can be found out about what is said in it, and the more others can do with it. [Tim Berners-Lee and Noah Mendelsohn](#berners-lee-2006) (2006) gave this advice for the World Wide Web. A table of weather data can be read by any program and put to new uses. If the same data are produced by a program, one must run it to know what it will show.

**Catastrophic backtracking.** Even a small language can hide a great deal of work. A *regular expression* describes a pattern in text and is far from a full programming language. Yet in many systems some short patterns take an enormous time to match, because the program tries one possibility after another. This is what is meant by *catastrophic backtracking*. It comes from the method of the program, and other methods avoid it ([Russ Cox](#cox-2007), 2007).

**Turing-completeness.** A language is called *Turing-complete* if it can in principle compute whatever any program can. SQL has been so since 1999, when queries that build on their own results came into the standard ([Hirn and Grust](#hirn-2023), 2023). Of such a language no program can tell in every case whether what is written in it will come to an end.

---

## Criticism

**Shivers's objection to little languages.** Whoever designs a small language must make variables, loops and procedures once more, and hurries through them to get to the interesting part. So [Olin Shivers](#shivers-1996) (1996) explained why he found the whole approach "inefficient, fragile, error-prone, inexpressive, and difficult to compose". He proposed to build the small language inside a powerful general one, which has all this already. The advocates of this way often think that too much is made of syntax, note [Mernik and his colleagues](#mernik-2005) (2005), who hold against them that the notation should be as close as possible to that of the field.

**The configuration complexity clock** is a story by the programmer [Mike Hadlow](#hadlow-2012) (2012). Values written into a program are moved out into settings. The settings grow into rules, and the rules into a DSL. In the end the team is "hard coding everything, except now in a much crappier language".

**Language cacophony.** If every task has its own language, there are too many to learn. This is a common objection to languages with a syntax of their own, says [Fowler](#fowler-2005) (2005). He answers that they are small and simple, and so easier to learn, and that a library for the same task would have to be learned as well.

---

## References

- <span id="bentley-1986"></span>**[Bentley, Jon](https://en.wikipedia.org/wiki/Jon_Bentley_(computer_scientist))** (1986). [Programming pearls: little languages](https://doi.org/10.1145/6424.315691). *Communications of the ACM* 29(8): 711–721.
- <span id="berners-lee-2006"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** and Noah Mendelsohn, eds. (2006). [The rule of least power](https://www.w3.org/2001/tag/doc/leastPower.html). W3C TAG finding.
- <span id="chamberlin-1974"></span>**[Chamberlin, Donald D.](https://en.wikipedia.org/wiki/Donald_Chamberlin)** and [Raymond F. Boyce](https://en.wikipedia.org/wiki/Raymond_F._Boyce) (1974). [SEQUEL: a structured English query language](https://doi.org/10.1145/800296.811515). In *Proceedings of the ACM SIGFIDET Workshop on Data Description, Access and Control*, 249–264.
- <span id="clark-1999"></span>**[Clark, James](/positioning/persons/c/clark/)** and [Steven DeRose](/positioning/persons/d/derose/) (eds) (1999). [XML Path Language (XPath) Version 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/). W3C Recommendation, 16 November 1999.
- <span id="codd-1970"></span>**[Codd, E. F.](https://en.wikipedia.org/wiki/Edgar_F._Codd)** (1970). [A relational model of data for large shared data banks](https://doi.org/10.1145/362384.362685). *Communications of the ACM* 13(6): 377–387.
- <span id="cox-2007"></span>**[Cox, Russ](https://en.wikipedia.org/wiki/Russ_Cox)** (2007). [Regular expression matching can be simple and fast](https://swtch.com/~rsc/regexp/regexp1.html). swtch.com.
- <span id="dmitriev-2004"></span>**Dmitriev, Sergey** (2004). [Language oriented programming: the next programming paradigm](https://resources.jetbrains.com/storage/products/mps/docs/Language_Oriented_Programming.pdf). JetBrains *onBoard*.
- <span id="fowler-2005"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2005). [Language workbenches: the killer-app for domain specific languages?](https://martinfowler.com/articles/languageWorkbench.html) martinfowler.com, 12 June 2005.
- <span id="fowler-2006"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2006). [DSL boundary](https://martinfowler.com/bliki/DslBoundary.html). martinfowler.com, 1 August 2006.
- <span id="fowler-2008c"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2008). [Business readable DSL](https://martinfowler.com/bliki/BusinessReadableDSL.html). martinfowler.com, 15 December 2008.
- <span id="fowler-2010"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))**, with Rebecca Parsons (2010). *Domain-Specific Languages*. Addison-Wesley.
- <span id="fowler-2016"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2016). [Infrastructure as code](https://martinfowler.com/bliki/InfrastructureAsCode.html). martinfowler.com, 1 March 2016.
- <span id="hadlow-2012"></span>**Hadlow, Mike** (2012). [The configuration complexity clock](https://mikehadlow.blogspot.com/2012/05/configuration-complexity-clock.html). Code Rant, 7 May 2012.
- <span id="hart-1963"></span>**Hart, Timothy P.** (1963). [MACRO definitions for LISP](https://dspace.mit.edu/handle/1721.1/6111). MIT AI Memo 57.
- <span id="hashicorp-terraform"></span>**HashiCorp** (n.d.). [Terraform language documentation](https://developer.hashicorp.com/terraform/language).
- <span id="hirn-2023"></span>**Hirn, Denis** and Torsten Grust (2023). [A fix for the fixation on fixpoints](https://mail.vldb.org/cidrdb/papers/2023/p14-hirn.pdf). CIDR 2023.
- <span id="hudak-1998"></span>**[Hudak, Paul](https://en.wikipedia.org/wiki/Paul_Hudak)** (1998). [Modular domain specific languages and tools](https://doi.org/10.1109/ICSR.1998.685738). *ICSR 1998*, 134–142.
- <span id="lie-1996"></span>**Lie, Håkon Wium** and Bert Bos (1996). [Cascading Style Sheets, level 1](https://www.w3.org/TR/REC-CSS1/). W3C Recommendation, 17 December 1996.
- <span id="mernik-2005"></span>**Mernik, Marjan**, Jan Heering and Anthony M. Sloane (2005). [When and how to develop domain-specific languages](https://doi.org/10.1145/1118890.1118892). *ACM Computing Surveys* 37(4): 316–344.
- <span id="shivers-1996"></span>**Shivers, Olin** (1996). [A universal scripting framework, or Lambda: the ultimate "little language"](https://doi.org/10.1007/BFb0027798). *LNCS* 1179: 254–265.
- <span id="van-deursen-2000"></span>**van Deursen, Arie**, Paul Klint and Joost Visser (2000). [Domain-specific languages: an annotated bibliography](https://doi.org/10.1145/352029.352035). *ACM SIGPLAN Notices* 35(6): 26–36.
- <span id="ward-1994"></span>**Ward, Martin P.** (1994). [Language oriented programming](https://www.gkc.org.uk/martin/papers/middle-out-t.pdf). *Software — Concepts and Tools* 15: 147–161. Author's version, dated October 1994, with later references.
- <span id="wile-2001"></span>**Wile, David S.** (2001). [Supporting the DSL spectrum](https://hrcak.srce.hr/file/69424). *Journal of Computing and Information Technology* 9(4): 263–287.
