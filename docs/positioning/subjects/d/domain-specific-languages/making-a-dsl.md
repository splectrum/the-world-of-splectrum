---
layout: default
lastmod: 2026-12-31
title: "Making a Domain-Specific Language"
description: "How a domain-specific language is made: finding the concepts, internal and external DSLs, language workbenches, when it pays, and what studies found."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [DSL](/positioning/subjects/d/domain-specific-languages/) > Making a DSL

# Making a Domain-Specific Language

How does one make a language for a single field, and is it worth the trouble? To make a [domain-specific language](/positioning/subjects/d/domain-specific-languages/) (DSL) one has to find the concepts of the field, and then to choose how to build the language. It can live inside an existing language or have a syntax of its own. The first is less work, the second gives more freedom, and *language workbenches* are tools that are meant to lower the price of that freedom. Whether the work pays is a question of its own, and there are some studies of it.

---

## Finding the concepts

**Domain analysis** comes first: what are the things that people in the field speak about, and what can vary? One learns it from documents, from experts, from customers and from the programs that already exist. The result is a list of terms and concepts, and of what all cases have in common and where they differ. What they have in common can be built into the system, and what differs is what the language must be able to say. For this step there are methods, but mostly it is done informally, find [Marjan Mernik, Jan Heering and Anthony Sloane](#mernik-2005) (2005). From the concepts to the language, they add, no clear guidelines lead.

**The semantic model** is [Martin Fowler](#fowler-semantic-model)'s name for the concepts of the field as they stand in a program, apart from any notation. For a shop that sends out orders it may hold customers, goods and prices. The language is then only one way to fill this model, and it can be changed, or replaced by another, while the model stays.

---

## Internal languages

**An internal or embedded DSL** is written inside a general-purpose language, its *host*, and uses the host's syntax in such a way that it reads like a language for the task. jOOQ, for example, is such a language in Java for asking questions of a database. The usual means are function calls chained one after another, operators given a new meaning, and macros, which rewrite a piece of program before it runs. Where it reads and flows like a sentence, one speaks of a *fluent interface* ([Fowler](#fowler-2005b), 2005b). The names *internal* and *external* are Fowler's ([2005a](#fowler-2005)), while others speak of *embedded* languages.

**What it gains and loses.** It takes little work to make, and all the tools and the full power of the host come with it. But the notation can only be what the host allows, and when something goes wrong the message speaks of the host and not of the field. It is also hard to use what one knows of the field to make programs faster ([Mernik and others](#mernik-2005), 2005).

**Language or library?** An ordinary library gives a programmer new words for a task too. In principle there is no difference, says [Fowler](#fowler-2006) (2006). What sets the language apart is that its words are made to be read together, as sentences are, and that maker and user think of it as a language.

---

## External languages

**An external DSL** has a syntax of its own and a program of its own to process it. SQL, CSS and regular expressions are examples. As no host sets limits, the notation can be that which the experts already use.

**How it is processed.** First the text is divided into words and signs (*tokens*). Then a **parser** works out how they belong together. It follows the *grammar*, the rules that say which texts are well formed, and such grammars are studied in [formal language theory](/positioning/subjects/l/language/formal-languages/). The result is a *syntax tree*: in `2 + 3 * 4` the multiplication is one branch of the addition. The tree is checked, for example for names that do not exist. Then it is carried out by an *interpreter*, or translated by a *compiler* into another language. Parsers need not be written by hand, since *parser generators* make them from a grammar.

**What it gains and loses.** Besides the free choice of notation, mistakes can be reported in the terms of the field, and the language can be analysed and made fast. The price is the work. Everything has to be built, down to the editor, and the language is hard to extend later ([Mernik and others](#mernik-2005), 2005).

**Graphical languages.** The notation need not be text. In *domain-specific modelling* one draws, with signs that stand for things in the field, and the program is generated from the drawing ([DSM Forum](#dsm-forum)). A maker of digital watches, for instance, draws the states of a watch and what each button does.

---

## Language workbenches

**A language workbench** is a tool in which one makes a language together with its editor and its checks, so that not everything has to be built anew. The name is [Fowler](#fowler-2005)'s (2005a), and such tools are older ([Erdweg and others](#erdweg-2013), 2013).

**Projectional editing.** Usually one types a text, and the machine finds the tree in it. In some workbenches, such as JetBrains MPS, it is the other way round. The program is stored as a tree, and what is on the screen is a view of it, a *projection*, through which one changes the tree. Nothing has to be parsed. Tables and formulas can therefore be part of a program, and several languages can be mixed in one document. Other workbenches, such as Xtext, work on text.

**Studies of workbenches.** With projectional editing, whoever is used to text has to learn to edit anew. Simple changes are soon easy, but larger ones need much practice, [Thorsten Berger and others](#berger-2016) (2016) saw in an experiment with 19 people. Versions of a program also have to be compared inside the tool ([Voelter and others](#voelter-2014), 2014). When ten workbenches were set the same task, a small language for questionnaires, all needed less code than a plain version by hand. How long the work took was not recorded ([Erdweg and others](#erdweg-2013), 2013).

**Vendor lock-in.** In 2005 there was no common standard by which a language made in one workbench could be moved to another, and whoever chose one was tied to its maker, warned [Fowler](#fowler-2005).

---

## When it is worth making

**What speaks for it.** A language pays where many similar programs have to be written, or where the same task comes back again and again. It also pays where the field already has a notation, or where programs should be checked or made faster in ways that a general-purpose language does not allow. These are among the situations in which DSLs have succeeded, as [Mernik and his colleagues](#mernik-2005) (2005) list them.

**What it costs.** Making a language takes knowledge of the field and skill in making languages, and "few people have both". Often a library is the cheaper solution, Mernik and his colleagues add. Later the language has to be maintained too. Changes that its makers foresaw are easy, but others may mean changing the language itself, and all that was written in it ([van Deursen and Klint](#van-deursen-1998), 1998).

**Does it help?** How to measure the benefit was for Mernik and his colleagues in 2005 still an open question. One can ask whether programs in a DSL are better understood. In an experiment with 36 students of computer science they were, although the students knew the library with which it was compared better than the DSL. It covered one field, the making of screens for users ([Kosar and others](#kosar-2010), 2010). One can also ask the users. At one company most of 18 said that they spent less time writing code and made fewer mistakes ([Hermans and others](#hermans-2009), 2009).

**Adoption.** DSLs are used less than they could be, hold [Federico Tomassetti and Vadim Zaytsev](#tomassetti-2020) (2020), who build them: many developers do not know of them, or think them a risk. Others have objections of principle, and these are told on the [main page](/positioning/subjects/d/domain-specific-languages/#criticism).

---

## References

- <span id="berger-2016"></span>**Berger, Thorsten**, and others (2016). [Efficiency of projectional editing: a controlled experiment](https://doi.org/10.1145/2950290.2950315). In *Proceedings of FSE 2016*, 763–774.
- <span id="dsm-forum"></span>**DSM Forum** (n.d.). [Why domain-specific modeling?](http://www.dsmforum.org/why.html)
- <span id="erdweg-2013"></span>**Erdweg, Sebastian**, and others (2013). [The state of the art in language workbenches](https://doi.org/10.1007/978-3-319-02654-1_11). In *Software Language Engineering*, LNCS 8225, 197–217. Cham: Springer.
- <span id="fowler-2005"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2005a). [Language workbenches: the killer-app for domain specific languages?](https://martinfowler.com/articles/languageWorkbench.html) martinfowler.com, 12 June 2005.
- <span id="fowler-2005b"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2005b). [Fluent interface](https://martinfowler.com/bliki/FluentInterface.html). martinfowler.com, 20 December 2005, updated 23 June 2008.
- <span id="fowler-2006"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (2006). [DSL boundary](https://martinfowler.com/bliki/DslBoundary.html). martinfowler.com, 1 August 2006.
- <span id="fowler-semantic-model"></span>**[Fowler, Martin](https://en.wikipedia.org/wiki/Martin_Fowler_(software_engineer))** (n.d.). [Semantic model](https://martinfowler.com/dslCatalog/semanticModel.html). *DSL Catalog*, martinfowler.com.
- <span id="hermans-2009"></span>**[Hermans, Felienne](https://en.wikipedia.org/wiki/Felienne_Hermans)**, Martin Pinzger and Arie van Deursen (2009). [Domain-specific languages in practice: a user study on the success factors](https://doi.org/10.1007/978-3-642-04425-0_33). In *MODELS 2009*, 423–437.
- <span id="kosar-2010"></span>**Kosar, Tomaž**, and others (2010). [Comparing general-purpose and domain-specific languages: an empirical study](https://doi.org/10.2298/CSIS1002247K). *Computer Science and Information Systems* 7(2): 247–264.
- <span id="mernik-2005"></span>**Mernik, Marjan**, Jan Heering and Anthony M. Sloane (2005). [When and how to develop domain-specific languages](https://doi.org/10.1145/1118890.1118892). *ACM Computing Surveys* 37(4): 316–344.
- <span id="tomassetti-2020"></span>**Tomassetti, Federico** and Vadim Zaytsev (2020). [Reflections on the lack of adoption of domain specific languages](https://ceur-ws.org/Vol-2707/oopslepaper5.pdf). CEUR 2707: 85–94.
- <span id="van-deursen-1998"></span>**van Deursen, Arie** and Paul Klint (1998). [Little languages: little maintenance?](https://ir.cwi.nl/pub/4760) *Journal of Software Maintenance* 10(2): 75–92.
- <span id="voelter-2014"></span>**Voelter, Markus**, and others (2014). [Towards user-friendly projectional editors](https://doi.org/10.1007/978-3-319-11245-9_3). In *Software Language Engineering*, 41–61.
