---
layout: default
lastmod: 2026-12-24
title: "Addressing and influence"
description: "XPath's steps, axes and predicates, pointing into a document with XPointer and text fragments, XQuery, CSS selectors and JSONPath."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [XPath](/positioning/subjects/x/xpath/) > Addressing and influence

# Addressing and influence

**XPath** is a language for saying where something is *within* a document, in the first place an **XML** document, whose elements nest as a tree: chapters holding sections holding paragraphs.

---

## Steps, axes and predicates

A path such as `/doc/chapter[5]/section[2]` is a series of **steps**. Each has an **axis** (the direction: down to children, up to parents, sideways to **siblings**, backwards or forwards), a **node test** (which kind or name) and any number of **predicates**, conditions in square brackets ([XPath 1.0](#clark-1999), 1999; see [the model](/positioning/subjects/x/xpath/the-model/)). Predicates apply in order: `para[5][@type="warning"]` is the fifth paragraph, if it is a warning; `para[@type="warning"][5]` is the fifth warning.

---

## Fragments of a web address

The **fragment identifier**, after `#`, can point to a place inside a document. For XML the [XPointer Framework](#grosso-2003) (2003) became a W3C Recommendation; its scheme built on XPath, which could point from the middle of one paragraph into another, stayed a [draft](#derose-2002) (2002). The major browsers now support **text fragments**, `#:~:text=` followed by the words sought, from a [community group draft](#text-fragments).

---

## From paths to a query language

XPath 1.0 selected nodes and did simple sums and string handling. From version 2.0 ([2007](#berglund-2007)) it works on **sequences** with a richer type system and is the core of **XQuery**; [version 3.1](#robie-2017) (2017) also handles JSON. Version 4.0 is being [drafted](#xpath-40). Web browsers still implement only 1.0.

---

## CSS selectors and JSONPath

**CSS selectors** also pick out parts of a document: `h1 b` is bold text inside a heading. They are older than XPath, going back to [CSS level 1](#lie-1996) (1996).

**JSONPath** took its idea from XPath. Stefan Gössner set the two side by side in [2007](#gossner-2007): `/store/book[1]/title` becomes `$.store.book[0].title`, counting from zero where XPath counts from one. JSONPath keeps only what is most needed, going down and never up, and became a proposed internet standard in [2024](#gossner-2024).

---

## References

- <span id="berglund-2007"></span>**Berglund, Anders**, Scott Boag, Don Chamberlin, Mary F. Fernández, Michael Kay, Jonathan Robie and Jérôme Siméon (eds) (2007). [XML Path Language (XPath) 2.0](https://www.w3.org/TR/2007/REC-xpath20-20070123/). W3C Recommendation, 23 January 2007.
- <span id="clark-1999"></span>**[Clark, James](/positioning/persons/c/clark/)** and [Steven DeRose](/positioning/persons/d/derose/) (eds) (1999). [XML Path Language (XPath) Version 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/). W3C Recommendation, 16 November 1999.
- <span id="derose-2002"></span>**[DeRose, Steven](/positioning/persons/d/derose/)**, Eve Maler and Ron Daniel (eds) (2002). [XPointer xpointer() scheme](https://www.w3.org/TR/xptr-xpointer/). W3C Working Draft, 19 December 2002.
- <span id="grosso-2003"></span>**Grosso, Paul**, Eve Maler, Jonathan Marsh and Norman Walsh (eds) (2003). [XPointer Framework](https://www.w3.org/TR/xptr-framework/). W3C Recommendation, 25 March 2003.
- <span id="gossner-2007"></span>**Gössner, Stefan** (2007). [JSONPath: XPath for JSON](https://goessner.net/articles/JsonPath/).
- <span id="gossner-2024"></span>**Gössner, Stefan**, Glyn Normington and Carsten Bormann (eds) (2024). [JSONPath: query expressions for JSON](https://www.rfc-editor.org/rfc/rfc9535). RFC 9535. Internet Engineering Task Force.
- <span id="lie-1996"></span>**Lie, Håkon Wium** and Bert Bos (1996). [Cascading Style Sheets, level 1](https://www.w3.org/TR/REC-CSS1/). W3C Recommendation, 17 December 1996.
- <span id="robie-2017"></span>**Robie, Jonathan**, Michael Dyck and Josh Spiegel (eds) (2017). [XML Path Language (XPath) 3.1](https://www.w3.org/TR/xpath-31/). W3C Recommendation, 21 March 2017.
- <span id="text-fragments"></span>**Web Platform Incubator Community Group** (2023). [URL Fragment Text Directives](https://wicg.github.io/scroll-to-text-fragment/). Draft Community Group Report, 13 December 2023.
- <span id="xpath-40"></span>**XQuery and XSLT Extensions Community Group (QT4CG)** (n.d.). [XML Path Language (XPath) 4.0](https://qt4cg.org/specifications/xquery-40/xpath-40.html). Editor's draft.
