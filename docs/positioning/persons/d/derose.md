---
layout: default
lastmod: 2026-12-29
title: "Steven DeRose"
description: "Steven DeRose, American computer scientist: descriptive markup, text as a hierarchy of content objects, DynaText, XPath and XPointer."
summary: "Steven DeRose is an American computer scientist who works on how text is marked up for computers, and argued that a document should say what its parts are, not how they should look."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > DeRose

# Steven DeRose

{% include person-summary.html %}

[DeRose](https://en.wikipedia.org/wiki/Steven_DeRose) studied computer science and linguistics at Brown University, taking a doctorate in computational linguistics in 1989. He was a founding partner of Electronic Book Technologies, where he was the chief architect of [DynaText](https://en.wikipedia.org/wiki/Dynatext), a program for reading and searching large electronic books, and later chief scientist of a scholarly technology group at Brown. He also worked on XLink, the W3C language for links between XML documents, and on the Text Encoding Initiative, a standard for texts in the humanities ([résumé](#derose-cv)).

---

## Markup

**Descriptive markup** marks what a part of a text is, not how it should look. *Procedural* markup gives orders: for a long quotation, skip lines and indent. Descriptive markup only says "long quotation", and the look is settled elsewhere. So one file, DeRose, [James Coombs and Allen Renear](#coombs-1987) argued in 1987, can be printed, searched and exchanged.

**Text as a hierarchy.** If markup should name the parts of a text, one has to know what those parts are. A text, DeRose and three colleagues argued in "What is text, really?", is an *ordered hierarchy of content objects* (OHCO): a book is made of chapters, these of sections, these of paragraphs, each inside the next and in a fixed order ([1990](#derose-1990)).

---

## Pointing into a text

**XPath and XPointer.** A text that is built as a tree of parts can also be pointed into, part by part. *XPath* does this inside an XML document; DeRose edited it with [James Clark](/positioning/persons/c/clark/) ([1999](#clark-1999)). *XPointer* uses it to point into a document from outside, following a [URI](/positioning/subjects/u/uri/), so that a link can lead to a single passage. DeRose co-edited this part too ([2002](#derose-2002)). What became of it is told under [XPath](/positioning/subjects/x/xpath/addressing-and-influence/).

---

## Language

**Part-of-speech tagging** is deciding whether a word in a text is used as a noun, a verb and so on. Many words can be either, and to try out all combinations in a long sentence takes too much time. DeRose's program judged by how often kinds of word follow one another and how often the word itself is used as each kind. It was fast enough for long texts, and right for 96 per cent of a million words ([1988](#derose-1988)).

---

## Criticism

**Overlapping hierarchies.** A sentence can run over the end of a line of verse, so lines and sentences cross. Renear, Mylonas and Durand, co-authors of the paper on text as a hierarchy, said that its simple claim fails here. A text can be seen in several ways, often each with its own hierarchy, and even then not everything nests ([1993](#renear-1993)).

---

## References

- <span id="clark-1999"></span>**[Clark, James](/positioning/persons/c/clark/)** and Steven DeRose (eds) (1999). [XML Path Language (XPath) Version 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/). W3C Recommendation, 16 November 1999.
- <span id="coombs-1987"></span>**Coombs, James H.**, Allen H. Renear and Steven J. DeRose (1987). [Markup systems and the future of scholarly text processing](http://xml.coverpages.org/coombs.html). *Communications of the ACM* 30(11): 933–947.
- <span id="derose-1988"></span>**DeRose, Steven J.** (1988). [Grammatical category disambiguation by statistical optimization](https://aclanthology.org/J88-1003/). *Computational Linguistics* 14(1): 31–39.
- <span id="derose-1990"></span>**DeRose, Steven J.**, David G. Durand, Elli Mylonas and Allen H. Renear (1990). [What is text, really?](https://doi.org/10.1007/BF02941632) *Journal of Computing in Higher Education* 1(2): 3–26.
- <span id="derose-2002"></span>**DeRose, Steven**, Eve Maler and Ron Daniel (eds) (2002). [XPointer xpointer() scheme](https://www.w3.org/TR/xptr-xpointer/). W3C Working Draft, 19 December 2002.
- <span id="derose-cv"></span>**DeRose, Steven J.** (2008). [Résumé](http://web.archive.org/web/20101221091044/http://www.derose.net:80/steve/resume/): [education](http://web.archive.org/web/20101221091600/http://www.derose.net/steve/resume/academic.html), [employment](http://web.archive.org/web/20100907025050/http://www.derose.net/steve/resume/work.html), [standards](http://web.archive.org/web/20100612150400/http://derose.net/steve/resume/standardsWork.html). derose.net, archived.
- <span id="renear-1993"></span>**Renear, Allen**, Elli Mylonas and David Durand (1993). [Refining our notion of what text really is: the problem of overlapping hierarchies](https://coverpages.org/ohco1.html). Draft of 6 January 1993.
