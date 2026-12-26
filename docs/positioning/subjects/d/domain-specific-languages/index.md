---
layout: default
lastmod: 2026-12-26
title: "Domain-Specific Languages (DSL)"
description: "What a domain-specific language (DSL) is: a computer language for one problem area, such as SQL; its history, what restriction gains, and its critics."
index_name: "Domain-specific languages (DSL)"
field: "software engineering, notation"
summary: "A domain-specific language (DSL) is a computer language made for one problem area and not for every kind of program, such as SQL for databases or CSS for the look of web pages."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Domain-Specific Languages (DSL)

# Domain-Specific Languages (DSL)

{% include subject-summary.html %}

SQL, CSS and regular expressions, which describe patterns in text, are domain-specific languages: each gives up generality to say more, more briefly, within its field. Such a language is called *internal*, in Martin Fowler's terms, when it is built inside another language, and *external* when it has a syntax of its own. Older notations, such as those of music and chemistry, are often compared with them.

Two pages go further: [Making a domain-specific language](/positioning/subjects/d/domain-specific-languages/making-a-dsl/), on the ways to build one, when it pays and what it costs; and [Notation beyond software](/positioning/subjects/d/domain-specific-languages/the-pattern-beyond-software/), on chemical and botanical names, mathematical and musical notation, and whether notation shapes thought.

---

## What counts as one

**The definition.** For [Arie van Deursen, Paul Klint and Joost Visser](#van-deursen-2000) (2000) a DSL is a language whose notation and concepts give it "expressive power focused on, and usually restricted to, a particular problem domain". [Martin Fowler](#fowler-2008b) (2008) puts it as "a computer programming language of limited expressiveness focused on a particular domain". The opposite is a **general-purpose language**, such as Python or Java, in which any kind of program can be written.

**A matter of degree.** [Marjan Mernik, Jan Heering and Anthony Sloane](#mernik-2005) (2005) see no sharp line between the two: a language can be more or less tied to its field. [Fowler](#fowler-2006) (2006) speaks of a large grey area, in which it matters what the language is intended for.

**Must it run on a machine?** Van Deursen and his colleagues count only languages that can be executed. Mernik and his colleagues do not ask this, and note that the literature is divided.

**Names.** The name *domain-specific language* was in use by the 1990s; [Martin Ward](#ward-1994) has it in 1994. Such languages have also been called *special-purpose*, *application-oriented* and *task-specific*. Small ones are known as **little languages**, the title of an article by [Jon Bentley](#bentley-1986) (1986); the *fourth-generation languages* were mostly made for work with databases ([Mernik and others](#mernik-2005), 2005).

---

## History

**Early languages.** APT, for steering machine tools, dates from 1957–58, and [Mernik and his colleagues](#mernik-2005) name it as an early example. FORTRAN, made for numerical work, and COBOL, made for business, also began with one field in view. They grew more general, and are not usually regarded as DSLs ([van Deursen and others](#van-deursen-2000), 2000).

**SQL** rests on the relational model of [Edgar Codd](#codd-1970) (1970), in which data are held in tables. [Donald Chamberlin and Raymond Boyce](#chamberlin-1974) (1974) made a query language for it, SEQUEL, later SQL. The user says which data are wanted, and the system works out how to find them; a language of this kind is called **declarative**.

**The Unix tools.** On the operating system Unix many small languages work side by side: *sed* and *awk* for changing text, *make* for building programs. The output of one can be passed on to the next through a *pipe* ([Shivers](#shivers-1996), 1996).

**Languages inside languages.** In Lisp a programmer can add new forms to the language itself by **macros**, which rewrite a piece of program before it runs; [Timothy Hart](#hart-1963) proposed them in 1963. They have long been used to build small languages inside Lisp, wrote [Paul Hudak](#hudak-1998) (1998). Hudak built such languages in Haskell without macros, and called them *domain-specific embedded languages*. [Fowler](#fowler-2005) (2005) named languages of this kind *internal*, and those with a syntax of their own *external*.

**The web and after.** The World Wide Web brought languages for single tasks into wide use: HTML for the structure of a page, which [van Deursen and others](#van-deursen-2000) (2000) count among the DSLs, [CSS](#lie-1996) (1996) for its look, and [XPath](/positioning/subjects/x/xpath/) ([1999](#clark-1999)) for finding the parts of a document written in XML. Later ones describe computer systems: in [Terraform](#hashicorp-terraform)'s language one writes down which servers and networks there should be, and Terraform sets them up.

**Language-oriented programming.** [Ward](#ward-1994) (1994) proposed a way of working under this name: first design a language suited to the problem, then write the system in it, and separately write the program that translates that language. [Sergey Dmitriev](#dmitriev-2004) (2004) and [Fowler](#fowler-2005) (2005) used the same name for a similar idea, and Fowler's book [*Domain-Specific Languages*](#fowler-2010) followed in 2010.

---

## What restriction gains

**The rule of least power.** Use the least powerful language that will do, advised [Tim Berners-Lee and Noah Mendelsohn](#berners-lee-2006) (2006) for the World Wide Web. The less powerful a language is, they argued, the more can be done with what is written in it: such a text is easier to analyse, and to use again for another purpose.

**Checking and speeding up.** A processor that knows the field can look for mistakes in the terms of the field, and find faster ways to do the work. In a general-purpose language this is usually not feasible, hold [Mernik and his colleagues](#mernik-2005) (2005).

**How far the restriction goes** differs. A language is **Turing-complete** if it can in principle compute whatever any program can. SQL became so in 1999, when recursive queries, which build on their own results, entered the standard ([Hirn and Grust](#hirn-2023), 2023).

**Limits of the gain.** A regular expression describes a pattern and is no full programming language. Yet in many programming languages, Perl and Python among them, matching a text against certain patterns could take a very long time: Perl needed more than a minute for a text of 29 letters. Other methods avoid this ([Cox](#cox-2007), 2007). In 2019 a badly written expression used up the computing power of the company Cloudflare, and its service was down for 27 minutes ([Graham-Cumming](#graham-cumming-2019), 2019).

---

## Criticism

**Little languages are badly made languages.** [Olin Shivers](#shivers-1996) (1996) called the approach "inefficient, fragile, error-prone, inexpressive, and difficult to compose". Whoever designs a little language, he argued, must make variables, loops and procedures anew, and is tempted to hurry through them to get to the interesting parts. He proposed to build the small language inside a powerful general one. Advocates of building inside another language often say that too much effort goes into syntax, note [Mernik and his colleagues](#mernik-2005) (2005), who answer that syntax should not be underestimated, and should be as close as possible to the notation of the field.

**They grow into poor general-purpose languages.** In a story told by the programmer [Mike Hadlow](#hadlow-2012) (2012) values written into a program are moved out into settings, the settings turn into rules and the rules into a DSL, until the team is "hard coding everything, except now in a much crappier language". Hadlow had seen many teams get about halfway, as far as the rules, and none go the whole way.

**There are too many to learn.** [Fowler](#fowler-2005) (2005) calls this objection the *language cacophony*. His answer is that DSLs are small and simple, and so easier to learn, and that programmers already have to learn many frameworks ([2008](#fowler-2008b)).

**Users will not write their own programs.** That experts without training in programming would do so was already the hope for COBOL, [Fowler](#fowler-2008c) (2008) remarks, and he doubts it for DSLs. He sees more value in a language which such experts can read, so that they can talk about it with the programmers.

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
- <span id="fowler-2008b"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2008). [DSL Q & A](https://martinfowler.com/bliki/DslQandA.html). martinfowler.com, 9 September 2008.
- <span id="fowler-2010"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))**, with Rebecca Parsons (2010). *Domain-Specific Languages*. Addison-Wesley.
- <span id="graham-cumming-2019"></span>**[Graham-Cumming, John](https://en.wikipedia.org/wiki/John_Graham-Cumming)** (2019). [Details of the Cloudflare outage on July 2, 2019](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/). Cloudflare blog.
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
