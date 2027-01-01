---
layout: default
lastmod: 2026-12-31
title: "The XPath Navigation Model"
description: "How XPath finds its way in a document: nodes, steps, axes, node tests and predicates, what a path yields, and two common mistakes."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [XPath](/positioning/subjects/x/xpath/) > The XPath Navigation Model

# The XPath Navigation Model

In a family tree one can ask for somebody's children, their parents, or their elder brothers and sisters. **XPath** treats a document in the same way. Each part has a place in a tree, and a *path* says how to get from one place to others. Here is a small document in XML, on which most examples of this page can be tried:

```
<catalog>
  <book year="1851"><title>Moby-Dick</title></book>
  <book year="2003"><title>Whales</title></book>
</catalog>
```

---

## A document as a tree

**Nodes.** Each place in the tree is called a *node*. The catalogue is one, with two books below it, and in each book there is a title. Such named parts are called *elements*. The words *Moby-Dick* are a node too, a piece of text. What is written inside the brackets of an element, such as the year, is called an *attribute*.

**Does every text fit into a tree?** A quotation may begin in one paragraph and end in the next. Then the two overlap, and neither lies inside the other. This objection to such trees is told as *overlapping hierarchies* on the page of [Steven DeRose](/positioning/persons/d/derose/).

---

## Paths and steps

**Steps.** `/catalog/book/title` has three steps, divided by slashes. Each starts from where the last one ended, and so the path gives both titles. A path that begins with a slash starts at the top of the document. One without it, such as `book/title`, starts from wherever one happens to be (the *context node*).

**Axis.** In which direction does the step go? This is its *axis*. Mostly it goes down to the children, and then nothing is written. But one can also go up to the parent (`..` for short), to all that lies below (`//`), or to those that come before or after under the same parent. From a title, `../@year` goes up to its book and gives the year. Those that lead onwards in the document are called *forward* axes, and those that lead back or up *reverse* axes.

**Short and full form.** `/catalog/book` is short for `/child::catalog/child::book`. In the full form every axis is written out. There are thirteen, and only a few of them have a short form.

**Node test.** Which nodes does one want, in that direction? Mostly one gives a name, such as `title`. `*` takes elements of any name, and `text()` takes pieces of text.

**Predicate.** One can add a condition in square brackets. `@year` is the attribute *year*, and so `//book[@year > 2000]` gives only the second book. A number alone counts places, beginning with one: `/catalog/book[1]` is the first book of the catalogue.

**Functions.** A condition can also make use of ready-made functions. `count()` counts, `contains()` looks for a word, and `last()` is the number of the last place. `/catalog/book[contains(title, 'Whale')]` gives the second book.

**The order of conditions.** Conditions are applied one after the other. Take a list of paragraphs, some of them warnings. `para[5][@type="warning"]` is the fifth paragraph, if it is a warning. `para[@type="warning"][5]` is the fifth warning ([XPath 1.0](#clark-1999)).

---

## What a path yields

**Node-sets.** In the first version a path gives a set of nodes, which may be empty. One can also ask for a number, a piece of text, or yes or no. `count(//book)` gives 2.

**Sequences.** Since version 2.0 the result is a *sequence*: a list in a fixed order, in which the same thing may stand twice. Each item has a type, so that a date can be told from a mere piece of text. One can also go through a list and do something with each item ([XPath 2.0](#berglund-2007)). In version 3 one can hand on a way of calculating as if it were a value. So from a means of pointing there grew a small programming language ([XPath 3.1](#robie-2017)).

---

## Two common mistakes

**Namespaces.** One writes `//title`, sees a title in the document, and gets nothing. The document has given its elements a kind of family name (a *namespace*), and in version 1.0 a bare `title` means one without. The path is allowed, and the answer is empty without any warning.

**Comparing with a set.** Is one of these marbles red? Is one of them not red? Of the same bag both can be true. In the same way `//book/@year = 1851` is true here, and so is `//book/@year != 1851`. Both ask whether there is *at least one*. Whoever means "none is from 1851" has to write `not(//book/@year = 1851)`.

---

## References

- <span id="berglund-2007"></span>**Berglund, Anders**, Scott Boag, Don Chamberlin, Mary F. Fernández, Michael Kay, Jonathan Robie and Jérôme Siméon (eds) (2007). [XML Path Language (XPath) 2.0](https://www.w3.org/TR/2007/REC-xpath20-20070123/). W3C Recommendation, 23 January 2007.
- <span id="clark-1999"></span>**[Clark, James](/positioning/persons/c/clark/)** and [Steven DeRose](/positioning/persons/d/derose/) (eds) (1999). [XML Path Language (XPath) Version 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/). W3C Recommendation, 16 November 1999.
- <span id="robie-2017"></span>**Robie, Jonathan**, Michael Dyck and Josh Spiegel (eds) (2017). [XML Path Language (XPath) 3.1](https://www.w3.org/TR/xpath-31/). W3C Recommendation, 21 March 2017.
