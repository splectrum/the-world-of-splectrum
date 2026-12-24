---
layout: default
lastmod: 2026-12-24
title: "James Clark (1964–)"
description: "James Clark, British software developer: XML, XSLT and XPath, the RELAX NG schema language, and free tools such as groff and expat."
summary: 'James Clark is a British programmer who helped make the common languages of marked-up text. He was technical lead of the group that made XML, edited XSLT and, with Steven DeRose, XPath, was one of the designers of the schema language RELAX NG, and wrote widely used free software. He argued that such languages must be kept simple.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Clark

# James Clark (1964–)

{% include person-summary.html %}

[Clark](https://en.wikipedia.org/wiki/James_Clark_(programmer)) was born in London in 1964 and studied mathematics and philosophy at Oxford. He visited Thailand in 1995, later moved there and promoted open-source software ([biography](#clark-bio)).

---

## Markup

**XML** is a way of marking up text and data so that any program can read its structure. It is a much simpler form of an older standard, [SGML](https://en.wikipedia.org/wiki/Standard_Generalized_Markup_Language) ([XML 1.0](#bray-1998), 1998). He was technical lead of the group that made it ([biography](#clark-bio)); the name was his suggestion, according to [Jon Bosak](#bosak-nd), who chaired the group.

**Simplicity.** A markup language, he argued, must be kept small. The trouble with SGML, he wrote while XML was being made, is "the huge weight of hundreds of little features", and the group had to be "absolutely fanatical" about leaving them out ([1996](#clark-1996)). XML, he said later, "isn't going to win any prizes for technical elegance", but was simple enough to be widely accepted ([interview](#kim-2001), 2001).

**XSLT**, which he edited, is a language for turning one XML document into another, such as a web page ([1999b](#clark-1999b)).

**[XPath](/positioning/subjects/x/xpath/)** is a way of pointing to places inside an XML document, written like a file path. He edited it with [DeRose](/positioning/persons/d/derose/) ([1999a](#clark-1999)).

**RELAX NG** is a *schema* language: it says which elements a kind of document may have, and in what order. It joined his own language, TREX, with Murata Makoto's RELAX ([2001](#clark-2001)). It does only this one job, checking a document's structure, and rests on a piece of mathematics, the theory of tree automata ([design](#clark-design)). The W3C's own schema language he called "very complicated" ([interview](#kim-2001)).

**DSSSL**, most of which he wrote, is the international standard for changing the form and layout of SGML documents; XSLT grew out of its counterpart for XML ([biography](#clark-bio)).

---

## Free software

**Free tools.** He wrote *groff*, a free version of the Unix typesetting program, and *expat*, a *parser*: a part that reads marked-up text for a program. It was used in Mozilla, Apache, Perl and Python ([Eugene Kim](#kim-2001)). He also wrote two parsers for SGML, *sgmls* and *SP* ([biography](#clark-bio)).

---

## References

- <span id="bosak-nd"></span>**Bosak, Jon** (n.d.). [The birth of XML](http://web.archive.org/web/20120804024400/http://java.sun.com/xml/birth_of_xml.html).
- <span id="bray-1998"></span>**[Bray, Tim](https://en.wikipedia.org/wiki/Tim_Bray)**, Jean Paoli and C. M. Sperberg-McQueen (eds) (1998). [Extensible Markup Language (XML) 1.0](https://www.w3.org/TR/1998/REC-xml-19980210). W3C Recommendation, 10 February 1998.
- <span id="clark-1996"></span>**Clark, James** (1996). [Re: short-tag considered unhealthy](https://lists.w3.org/Archives/Public/w3c-sgml-wg/1996Sep/0057.html). W3C SGML Working Group mailing list, 12 September 1996.
- <span id="clark-1999"></span>**Clark, James** and [Steven DeRose](/positioning/persons/d/derose/) (eds) (1999a). [XML Path Language (XPath) Version 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/). W3C Recommendation, 16 November 1999.
- <span id="clark-1999b"></span>**Clark, James** (ed.) (1999b). [XSL Transformations (XSLT) Version 1.0](https://www.w3.org/TR/1999/REC-xslt-19991116). W3C Recommendation, 16 November 1999.
- <span id="clark-2001"></span>**Clark, James** and Murata Makoto (eds) (2001). [RELAX NG Specification](https://relaxng.org/spec-20011203.html). OASIS Committee Specification, 3 December 2001.
- <span id="clark-bio"></span>**Clark, James** (n.d.). [Biography](http://www.jclark.com/bio.htm). jclark.com.
- <span id="clark-design"></span>**Clark, James** (n.d.). [The design of RELAX NG](https://relaxng.org/jclark/design.html).
- <span id="kim-2001"></span>**Kim, Eugene Eric** (2001). [A triumph of simplicity: James Clark on markup languages and XML](http://web.archive.org/web/20250605053359/https://www.drdobbs.com/a-triumph-of-simplicity-james-clark-on-m/184404686). *Dr. Dobb's Journal*, July 2001.
