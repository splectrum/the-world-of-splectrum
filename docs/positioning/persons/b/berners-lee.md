---
layout: default
lastmod: 2026-12-29
title: "Tim Berners-Lee (1955–)"
description: "Tim Berners-Lee, the inventor of the World Wide Web: URLs, HTTP and HTML, links that may break, the Semantic Web and Solid."
summary: "Tim Berners-Lee is an English computer scientist who invented the World Wide Web."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Berners-Lee

# Tim Berners-Lee (1955–)

{% include person-summary.html %}

[Berners-Lee](https://www.w3.org/People/Berners-Lee/Longer.html) was born in London in 1955 and took a degree in physics at Oxford in 1976. In 1980 he spent six months as a consultant at [CERN](https://home.cern/), the European laboratory for particle physics, and from 1984 he was back there on a fellowship. In 1994 he moved to MIT and founded the *World Wide Web Consortium* (W3C), which sets the Web's standards. He became a professor at Oxford in 2016, the year for which he received the Turing Award.

---

## The Web

**The World Wide Web** began with a practical trouble. At CERN people came and went, and what they knew got lost. A list or a tree with fixed branches could not hold it, Berners-Lee wrote in a proposal of [1989](#berners-lee-1989). He suggested pages joined by links that can run in any direction. It needed three things: an address for each page (the *URL*), a way to ask for it (*HTTP*), and a language in which to write it (*HTML*). By the end of 1990 he had written the first browser and server, and in 1991 the Web went outside CERN ([1998c](#berners-lee-1998c)). The internet, on which it runs, was there before, and so was *hypertext*, the idea of linked text ([FAQ](#berners-lee-faq)).

**No central store of links.** Earlier systems kept a list of all links, so that none could lead to nothing. Berners-Lee left it out. Anyone could then add a page and link to any other without asking, and the Web could grow without central control. The price is that links break ([FAQ](#berners-lee-faq)). In return a link can point to anything, "be it personal, local or global, be it draft or highly polished" ([1998c](#berners-lee-1998c)).

**The public domain.** In 1993 CERN gave the software away for everyone to use ([CERN](#cern-web)). Had the technology been his property, Berners-Lee thinks, it would probably not have taken off: one cannot propose a space for everyone and keep control of it ([FAQ](#berners-lee-faq)).

---

## Addresses

**[URI](/positioning/subjects/u/uri/)**, *Uniform Resource Identifier*, is the general name for such addresses, of which the URL is the everyday kind. Berners-Lee set out their syntax in [1994](#berners-lee-1994a), and later drew up one general form for them all with [Roy Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) ([2005](#berners-lee-2005)). Everything else on the Web can change, but it must be possible to name a thing, and to name it in the same way everywhere.

**Lasting addresses.** An address does not change by itself, Berners-Lee argued: people change it. So it should leave out whatever is likely to change, such as the author, the subject or the type of file. "Cool URIs don't change" is the title under which he wrote this ([1998b](#berners-lee-1998b)).

**What an address names.** Does the address of a page about a car name the page or the car? The page, he holds. With a `#` and a name behind it, an address can name anything, a car too ([2002](#berners-lee-2002)). The dispute about this is told under [identity and significance](/positioning/subjects/u/uri/identity-and-significance/).

---

## Later work

**The Semantic Web.** Pages are written for people, and a program can show them but not tell what they say. Berners-Lee proposed to add a web of data that programs can use ([1998d](#berners-lee-1998d)). Four rules make such *linked data*: give things URIs, use web addresses so that one can look them up, give useful information there, and link to other things ([2006](#berners-lee-2006)).

**Solid.** The Web, Berners-Lee holds, did not stay as open as he had meant it: each large service keeps the data of its users to itself. In [2009](#berners-lee-2009) he set out another way: people keep their data in a store of their own, and choose which programs may use it. The project *[Solid](#solid)* works this out.

---

## Criticism

**The ambiguity of names.** Can an address say once and for all what it names? In no language is it wholly fixed what a name refers to, and the Web cannot change this, argued [Patrick Hayes and Harry Halpin](#hayes-2008) (2008). They hold that it need not: in use it is mostly clear enough.

---

## References

- <span id="berners-lee-1989"></span>**Berners-Lee, Tim** (1989). [Information management: a proposal](https://www.w3.org/History/1989/proposal.html). Geneva: CERN.
- <span id="berners-lee-1994a"></span>**Berners-Lee, Tim** (1994a). [Universal Resource Identifiers in WWW: A Unifying Syntax for the Expression of Names and Addresses of Objects on the Network as used in the World-Wide Web](https://datatracker.ietf.org/doc/html/rfc1630). RFC 1630. Internet Engineering Task Force.
- <span id="berners-lee-1998b"></span>**Berners-Lee, Tim** (1998b). [Cool URIs don't change](https://www.w3.org/Provider/Style/URI). W3C.
- <span id="berners-lee-1998c"></span>**Berners-Lee, Tim** (1998c). [The World Wide Web: a very short personal history](https://www.w3.org/People/Berners-Lee/ShortHistory.html). W3C.
- <span id="berners-lee-1998d"></span>**Berners-Lee, Tim** (1998d). [Semantic Web road map](https://www.w3.org/DesignIssues/Semantic.html). W3C, Design Issues.
- <span id="berners-lee-2002"></span>**Berners-Lee, Tim** (2002). [What do HTTP URIs identify?](https://www.w3.org/DesignIssues/HTTP-URI.html) 27 July 2002.
- <span id="berners-lee-2005"></span>**Berners-Lee, Tim**, [Roy T. Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.
- <span id="berners-lee-2006"></span>**Berners-Lee, Tim** (2006). [Linked data](https://www.w3.org/DesignIssues/LinkedData.html). W3C, Design Issues.
- <span id="berners-lee-2009"></span>**Berners-Lee, Tim** (2009). [Socially aware cloud storage](https://www.w3.org/DesignIssues/CloudStorage.html). W3C, Design Issues.
- <span id="berners-lee-faq"></span>**Berners-Lee, Tim** (n.d.). [Frequently asked questions](https://www.w3.org/People/Berners-Lee/FAQ.html). W3C.
- <span id="cern-web"></span>**CERN** (n.d.). [Where the web was born](https://home.cern/science/computing/the-birth-of-the-web/where-web-was-born/).
- <span id="hayes-2008"></span>**Hayes, Patrick J.** and Harry Halpin (2008). [In defense of ambiguity](https://doi.org/10.4018/jswis.2008040101). *International Journal on Semantic Web and Information Systems* 4(2): 1–18.
- <span id="solid"></span>**Solid** (n.d.). [Solid](https://solidproject.org/).
