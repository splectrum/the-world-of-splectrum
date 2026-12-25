---
layout: default
lastmod: 2026-12-25
title: "Making a domain-specific language"
description: "How a domain-specific language is made: internal and external DSLs, language workbenches, when one is worth making, its costs, and what studies found."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [DSL](/positioning/subjects/d/domain-specific-languages/) > Making a DSL

# Making a domain-specific language

A [domain-specific language](/positioning/subjects/d/domain-specific-languages/) (DSL) is a computer language for one problem area. It can be built inside an existing language, as an *internal* DSL, or given a syntax of its own, as an *external* one; tools called *language workbenches* help with the making. The words *internal* and *external* are [Martin Fowler](#fowler-2005)'s (2005). The contrast is older: [Arie van Deursen, Paul Klint and Joost Visser](#van-deursen-2000) (2000) set *embedded* languages beside those with a compiler of their own.

---

## Internal languages

An **internal** or **embedded DSL** is written in the syntax of a general-purpose language, its *host*, which is used in such a way that the result reads like a language for the task. RSpec, for describing how a program should behave, is built in this way in Ruby, and jOOQ, for database queries, in Java. The usual means are function calls chained one after another, blocks of code handed to a function, macros, which rewrite a piece of program before it runs ([Fowler](#fowler-2005), 2005), and operators given a new meaning ([Mernik and others](#mernik-2005), 2005). An interface made to read and flow like a language is called a *fluent interface*, a term of Fowler and Eric Evans ([2005](#fowler-2005b)).

**What it gains and loses.** It takes little work to make, and the tools and the full power of the host come with it. But the notation can only be what the host allows, mistakes are reported in the terms of the host, and it is hard to use knowledge of the field to make programs faster ([Mernik, Heering and Sloane](#mernik-2005), 2005).

**Language or library?** An ordinary library also gives a programmer new words for a task. Fundamentally there is no difference, says [Fowler](#fowler-2006) (2006): an internal DSL is a library's interface with a fancy name. Yet it feels different to use, he finds, and what counts for him is the intention of its maker and its user.

---

## External languages

An **external DSL** has its own syntax, and a program of its own to process it. SQL, CSS and regular expressions are examples.

**How it is processed.** The text is usually first divided into words and signs. A **parser** then works out how they belong together, following the *grammar*, the rules that say which texts are well formed ([formal language theory](/positioning/subjects/l/language/formal-languages/) studies such grammars). The result is a tree: in `2 + 3 * 4` the multiplication is one branch of the addition. The tree is checked for sense, for example whether the names used in it exist, and is then either carried out (by an *interpreter*) or translated into another language (by a *compiler*). Parsers need not be written by hand: *parser generators* such as Yacc and ANTLR make them from a grammar.

**What it gains and loses.** The notation can come close to the one that experts already use, mistakes can be reported in their terms, and the language can be analysed and made fast. The price is the work: everything has to be built, the design often lacks coherence, and the language is hard to extend later ([Mernik and others](#mernik-2005), 2005).

---

## Language workbenches

A **language workbench** is a tool for making languages together with the editors and checks for them. [Fowler](#fowler-2005) (2005) gave it the name; such tools existed long before ([Erdweg and others](#erdweg-2013), 2013).

**Projectional editing.** In some workbenches, such as JetBrains MPS, the user does not edit a text. The program is stored as a tree, and what is on the screen is a view of it, a *projection*, through which the tree is changed. Nothing has to be parsed, so tables and formulas can be part of a program, and several languages can be mixed in one document. Fowler's first definition asked for this kind of editing; by [2008](#fowler-2008d) he also counted tools that work on text. Xtext is one of these ([Erdweg and others](#erdweg-2013), 2013).

**What users meet.** In MPS, versions of a program have to be compared and merged inside the tool, and editing is unfamiliar; the problems are serious but can be much reduced, found [Markus Voelter and others](#voelter-2014) (2014). In an experiment with 19 people simple editing was soon efficient, while larger changes needed much experience ([Berger and others](#berger-2016), 2016). [Fowler](#fowler-2005) (2005) warned of being tied to one maker: there was no standard for moving a language to another workbench, so that it would have to be made again.

**Do they save code?** [Sebastian Erdweg and others](#erdweg-2013) (2013) compared ten workbenches in which the same small language, for questionnaires, had been made. All took less code than a simple version written by hand, though the time spent was not measured, and no kind of workbench proved the best.

---

## When it is worth making

**When.** [Mernik, Heering and Sloane](#mernik-2005) (2005) list nine situations in which DSLs have succeeded. Among them are a field that already has a notation, a repetitive task that can be automated, a family of similar programs, and programs that need to be analysed or made faster in ways that a general-purpose language does not allow.

**Cost.** To make a DSL takes knowledge of the field and skill in making languages, and "few people have both", write [Mernik and his colleagues](#mernik-2005) (2005); a library is often the cheaper solution, they add. Afterwards the language must be maintained too. Changes that its makers foresaw become easy, but others may mean changing the language itself ([van Deursen and Klint](#van-deursen-1998), 1998).

**What studies found.** In an experiment by [Tomaž Kosar and others](#kosar-2010) (2010) 36 students of computer science answered questions about programs clearly better with a DSL than with a library in a general-purpose language, although they knew the library better. The experiment covered one field, the making of screens for users. In a survey by [Felienne Hermans, Martin Pinzger and van Deursen](#hermans-2009) (2009) most of 18 users of one company's DSL reported that they spent less time on writing code and made fewer mistakes. How to measure the benefits was for [Mernik and his colleagues](#mernik-2005) in 2005 still an open problem.

**Adoption.** DSLs are used less than they could be, hold [Federico Tomassetti and Vadim Zaytsev](#tomassetti-2020) (2020), who build DSLs and write from experience: many developers do not know them, or think them a risk. The objections of principle are told under [domain-specific languages](/positioning/subjects/d/domain-specific-languages/).

---

## References

- <span id="berger-2016"></span>**Berger, Thorsten**, and others (2016). [Efficiency of projectional editing: a controlled experiment](https://doi.org/10.1145/2950290.2950315). In *Proceedings of FSE 2016*, 763–774.
- <span id="erdweg-2013"></span>**Erdweg, Sebastian**, Tijs van der Storm, Markus Völter, Meinte Boersma, Remi Bosman, William R. Cook, Albert Gerritsen, Angelo Hulshout, Steven Kelly, Alex Loh, Gabriël D. P. Konat, Pedro J. Molina, Martin Palatnik, Risto Pohjonen, Eugen Schindler, Klemens Schindler, Riccardo Solmi, Vlad A. Vergu, Eelco Visser, Kevin van der Vlist, Guido H. Wachsmuth and Jimi van der Woning (2013). [The state of the art in language workbenches](https://doi.org/10.1007/978-3-319-02654-1_11). In *Software Language Engineering*, Lecture Notes in Computer Science, 197–217. Cham: Springer.
- <span id="fowler-2005b"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2005). [Fluent interface](https://martinfowler.com/bliki/FluentInterface.html). martinfowler.com, 20 December 2005, updated 23 June 2008.
- <span id="fowler-2005"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2005). [Language workbenches: the killer-app for domain specific languages?](https://martinfowler.com/articles/languageWorkbench.html) martinfowler.com, 12 June 2005.
- <span id="fowler-2006"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2006). [DSL boundary](https://martinfowler.com/bliki/DslBoundary.html). martinfowler.com, 1 August 2006.
- <span id="fowler-2008d"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2008). [Language workbench](https://martinfowler.com/bliki/LanguageWorkbench.html). martinfowler.com, 9 September 2008.
- <span id="hermans-2009"></span>**[Hermans, Felienne](https://en.wikipedia.org/wiki/Felienne_Hermans)**, Martin Pinzger and Arie van Deursen (2009). [Domain-specific languages in practice: a user study on the success factors](https://doi.org/10.1007/978-3-642-04425-0_33). In *MODELS 2009*, 423–437.
- <span id="kosar-2010"></span>**Kosar, Tomaž**, and others (2010). [Comparing general-purpose and domain-specific languages: an empirical study](https://doi.org/10.2298/CSIS1002247K). *Computer Science and Information Systems* 7(2): 247–264.
- <span id="mernik-2005"></span>**Mernik, Marjan**, Jan Heering and Anthony M. Sloane (2005). [When and how to develop domain-specific languages](https://doi.org/10.1145/1118890.1118892). *ACM Computing Surveys* 37(4): 316–344.
- <span id="tomassetti-2020"></span>**Tomassetti, Federico** and Vadim Zaytsev (2020). [Reflections on the lack of adoption of domain specific languages](https://ceur-ws.org/Vol-2707/oopslepaper5.pdf). CEUR 2707: 85–94.
- <span id="van-deursen-1998"></span>**van Deursen, Arie** and Paul Klint (1998). [Little languages: little maintenance?](https://ir.cwi.nl/pub/4760) *Journal of Software Maintenance* 10(2): 75–92.
- <span id="van-deursen-2000"></span>**van Deursen, Arie**, Paul Klint and Joost Visser (2000). [Domain-specific languages: an annotated bibliography](https://doi.org/10.1145/352029.352035). *ACM SIGPLAN Notices* 35(6): 26–36.
- <span id="voelter-2014"></span>**Voelter, Markus**, and others (2014). [Towards user-friendly projectional editors](https://doi.org/10.1007/978-3-319-11245-9_3). In *Software Language Engineering*, 41–61.
