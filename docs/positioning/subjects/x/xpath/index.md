---
layout: default
lastmod: 2026-12-31
title: "XPath (XML Path Language)"
description: "XPath, the XML Path Language, a small language for pointing to places in a document built like a tree: what it was made for, and its versions."
index_name: "XPath"
field: "query language, software engineering"
summary: "XPath is a language for finding and selecting parts of tree-structured documents, such as those written in XML."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > XPath (XML Path Language)

# XPath (XML Path Language)

{% include subject-summary.html %}

"The titles of all books in the catalogue that cost less than ten euros." **XPath** (*XML Path Language*) is a small language for saying such things to a computer. It points to places in a document that is built like a tree, with parts inside parts, as a book has chapters, chapters have sections and sections have paragraphs. `/catalog/book[price < 10]/title` means: go to the catalogue, in it to the books whose price is less than ten, and in each of these to the title. It is a [domain-specific language](/positioning/subjects/d/domain-specific-languages/), made for one task and mostly used inside other languages.

---

## How it works and what it is used for

**[The XPath navigation model](/positioning/subjects/x/xpath/the-model/).** How can one find one's way in a tree? Steps, directions and conditions, what comes out in the end, and where one easily goes wrong.

**[XPath in use](/positioning/subjects/x/xpath/addressing-and-influence/).** What is it used for? Pointing into a document, testing websites, asking questions of data. What are its dangers, how fast can it be, and what are its relatives?

---

## What it was made for

**XML.** The *Extensible Markup Language* is a way of writing down documents and data so that the parts are named: `<title>Moby-Dick</title>`. It has been used for books, invoices, office documents and much else.

**XSLT and XPointer.** One language, *XSLT*, turns such documents into others, for example into web pages, and has to say which part is to be changed into what. Another, *XPointer*, was to let a link lead to a place inside a document. Both needed a way of pointing. So one was made for both in 1999, edited by [James Clark](/positioning/persons/c/clark/) and [Steven DeRose](/positioning/persons/d/derose/) ([XPath 1.0](#clark-1999)).

---

## Versions

**XPath 1.0** (1999) finds parts of a document, and can count and compare a little. It is still the version most widely built in, in browsers for example, though it is no longer looked after.

**XPath 2.0 and 3.** The later versions ([2007](#berglund-2007), [2014](#robie-2014), [2017](#robie-2017)) made of it a language in which one can calculate. They are the core of *XQuery*, a language for asking questions of large collections of documents. What changed is told under [the navigation model](/positioning/subjects/x/xpath/the-model/#what-a-path-yields).

---

## References

- <span id="berglund-2007"></span>**Berglund, Anders**, Scott Boag, Don Chamberlin, Mary F. Fernández, Michael Kay, Jonathan Robie and Jérôme Siméon (eds) (2007). [XML Path Language (XPath) 2.0](https://www.w3.org/TR/2007/REC-xpath20-20070123/). W3C Recommendation, 23 January 2007.
- <span id="clark-1999"></span>**[Clark, James](/positioning/persons/c/clark/)** and [Steven DeRose](/positioning/persons/d/derose/) (eds) (1999). [XML Path Language (XPath) Version 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/). W3C Recommendation, 16 November 1999.
- <span id="robie-2014"></span>**Robie, Jonathan**, Don Chamberlin, Michael Dyck and John Snelson (eds) (2014). [XML Path Language (XPath) 3.0](https://www.w3.org/TR/xpath-30/). W3C Recommendation, 8 April 2014.
- <span id="robie-2017"></span>**Robie, Jonathan**, Michael Dyck and Josh Spiegel (eds) (2017). [XML Path Language (XPath) 3.1](https://www.w3.org/TR/xpath-31/). W3C Recommendation, 21 March 2017.

---

See also: [URI](/positioning/subjects/u/uri/)
