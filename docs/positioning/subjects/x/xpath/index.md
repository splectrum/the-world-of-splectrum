---
layout: default
lastmod: 2026-12-24
title: "XPath (XML Path Language)"
description: "XPath, the XML Path Language for navigating tree-structured documents: location paths of steps along axes that select nodes, grown into a query language."
index_name: "XPath"
field: "query language, software engineering"
summary: "XPath, the XML Path Language, is a language for navigating and selecting within tree-structured documents: a location path of steps returns the nodes that match. Defined by the W3C in 1999 with James Clark and Steven DeRose as editors, it began as the addressing core shared by XSLT and XPointer and grew, alongside XQuery, into a full query language for trees."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > XPath (XML Path Language)

# XPath (XML Path Language)

{% include subject-summary.html %}

The organising idea is the location path: navigation expressed as steps along **axes**. `/catalog/book/title` reads like a file path, but the model beneath is richer — each step chooses an **axis** (which direction to move: child, descendant, ancestor, parent, sibling, attribute, self…), a **node test** (which nodes to keep), and optional **predicates** (conditions). XPath turns "where in this structure" into a precise, composable expression.

## Origin

XPath was defined by the [W3C](https://www.w3.org/) in 1999, with [James Clark](#clark-1999) and [Steven DeRose](#clark-1999) as editors, to serve two specifications at once: [XSLT](https://en.wikipedia.org/wiki/XSLT) (transforming XML) and [XPointer](https://en.wikipedia.org/wiki/XPointer) (addressing into XML). [XPath 1.0](#clark-1999) (1999) remains widely used, and is the version built into browsers; [2.0](#berglund-2007) (2007) realigned it onto a sequence-based data model shared with [XQuery](https://en.wikipedia.org/wiki/XQuery), and [3.0](#robie-2014) (2014) / [3.1](#robie-2017) (2017) extended it further — the arc from a compact path syntax to a full, typed query language.

## Pages

- [The navigation model](/positioning/subjects/x/xpath/the-model/) — location paths and steps, the axis/node-test/predicate structure, the compact and full syntaxes, and what a path yields.
- [Addressing and influence](/positioning/subjects/x/xpath/addressing-and-influence/) — directions and conditions in a path, XPointer, the later versions, CSS selectors as an older neighbour, and JSONPath, which took up XPath's idea.

## Persons

- [James Clark](/positioning/persons/c/clark/) — co-editor of the XPath 1.0 specification.
- [Steven DeRose](/positioning/persons/d/derose/) — co-editor of XPath 1.0 and of the `xpointer()` scheme of XPointer; descriptive markup, XML, and hypertext.

## References

- <span id="berglund-2007"></span>**Berglund, Anders**, Scott Boag, Don Chamberlin, Mary F. Fernández, Michael Kay, Jonathan Robie and Jérôme Siméon (eds) (2007). [XML Path Language (XPath) 2.0](https://www.w3.org/TR/2007/REC-xpath20-20070123/). W3C Recommendation, 23 January 2007.
- <span id="clark-1999"></span>**[Clark, James](/positioning/persons/c/clark/)** and [Steven DeRose](/positioning/persons/d/derose/) (eds) (1999). [XML Path Language (XPath) Version 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/). W3C Recommendation, 16 November 1999.
- <span id="robie-2014"></span>**Robie, Jonathan**, Don Chamberlin, Michael Dyck and John Snelson (eds) (2014). [XML Path Language (XPath) 3.0](https://www.w3.org/TR/xpath-30/). W3C Recommendation, 8 April 2014.
- <span id="robie-2017"></span>**Robie, Jonathan**, Michael Dyck and Josh Spiegel (eds) (2017). [XML Path Language (XPath) 3.1](https://www.w3.org/TR/xpath-31/). W3C Recommendation, 21 March 2017.

---

See also: [URI](/positioning/subjects/u/uri/) · [Domain-Specific Languages](/positioning/subjects/d/domain-specific-languages/)
