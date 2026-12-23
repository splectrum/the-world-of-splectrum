---
layout: default
lastmod: 2026-12-23
title: "Addressing and influence"
description: "Where in the document? XPath's way down, up and sideways, the fifth warning, addresses inside addresses, and what JSONPath took from it."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [XPath](/positioning/subjects/x/xpath/) > Addressing and influence

# Addressing and influence

An address on the Web leads to a document. But where in the document is what I am looking for? In a book one says: chapter five, the second section. In XPath this is `/doc/chapter[5]/section[2]`. XPath answers "where *within* a document".

## Down, up and sideways

A document of this kind is built like a tree. It has chapters, these have sections, and these have paragraphs. A path leads from one to the next, as with folders on a computer. But one can also go in other directions. From a chapter one gets to the one that follows it: `following-sibling::chapter[1]`. One can go up, to the chapter in which a paragraph stands, and one can go backwards. Then the nearest one is number one ([XPath 1.0](#clark-1999), 1999). How such a tree is built is told under [the model](/positioning/subjects/x/xpath/the-model/).

## The fifth warning

In square brackets one says which one is meant. This can be a number or a condition. `chapter[title="Introduction"]` is the chapter with this title. The order matters. In a manual some paragraphs are warnings. Is the fifth paragraph meant, if it is a warning? This is `para[5][@type="warning"]`. Or the fifth of all the warnings? This is `para[@type="warning"][5]`.

## An address inside an address

After a `#` an address on the Web can say which place in the document is meant. For this there was to be *XPointer*. The [framework](#grosso-2003) (2003) became a standard. It lets one name a place, or use other ways of pointing. The one that was built on XPath went furthest. With it one could point from the middle of one paragraph to the middle of another. It stayed a [draft](#derose-2002) (2002). Today there is another way: `#:~:text=` and then the words one is looking for. The big browsers understand it, though its description is still a draft.

## From path to language

At first XPath could find something, count, compare, do simple sums and cut up text. With the later versions it can do much more, for example go through a whole list and put together something new. The [version of 2017](#robie-2017) also reads JSON, another way of writing down data. It is a part of XQuery, a language for questioning whole collections of documents. A group is working on a fourth version. In the browsers there is still only the first.

## Neighbours and an heir

**CSS** says how a web page should look. There too one must say what is meant: `h1 b` means what is bold within a heading. This looks as if it were learnt from XPath. But it was there first, in [1996](#lie-1996).

**JSONPath** did learn from it. In 2007 Stefan Gössner put the two side by side. `/store/book[1]/title` became `$.store.book[0].title`. Both mean the title of the first book. The one begins to count at one, the other at zero. JSONPath took over only what one needs most. One can go down and not up again. In [2024](#gossner-2024) it was published as a proposed standard for the internet.

---

## References

- <span id="clark-1999"></span>**[Clark, James](/positioning/persons/c/clark/)** and [Steven DeRose](/positioning/persons/d/derose/) (eds) (1999). [XML Path Language (XPath) Version 1.0](https://www.w3.org/TR/1999/REC-xpath-19991116/). W3C Recommendation, 16 November 1999.
- <span id="derose-2002"></span>**[DeRose, Steven](/positioning/persons/d/derose/)**, Eve Maler and Ron Daniel (eds) (2002). [XPointer xpointer() scheme](https://www.w3.org/TR/xptr-xpointer/). W3C Working Draft, 19 December 2002.
- <span id="gossner-2024"></span>**Gössner, Stefan**, Glyn Normington and Carsten Bormann (eds) (2024). [JSONPath: query expressions for JSON](https://www.rfc-editor.org/rfc/rfc9535). RFC 9535. Internet Engineering Task Force.
- <span id="grosso-2003"></span>**Grosso, Paul**, Eve Maler, Jonathan Marsh and Norman Walsh (eds) (2003). [XPointer Framework](https://www.w3.org/TR/xptr-framework/). W3C Recommendation, 25 March 2003.
- <span id="lie-1996"></span>**Lie, Håkon Wium** and Bert Bos (1996). [Cascading Style Sheets, level 1](https://www.w3.org/TR/REC-CSS1/). W3C Recommendation, 17 December 1996.
- <span id="robie-2017"></span>**Robie, Jonathan**, Michael Dyck and Josh Spiegel (eds) (2017). [XML Path Language (XPath) 3.1](https://www.w3.org/TR/xpath-31/). W3C Recommendation, 21 March 2017.
