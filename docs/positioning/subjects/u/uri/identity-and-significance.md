---
layout: default
lastmod: 2026-12-24
title: "Identity and significance"
description: "What a URI identifies: resource and representation, URI, URL and URN, the httpRange-14 dispute, link rot and persistent identifiers."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [URI](/positioning/subjects/u/uri/) > Identity and significance

# Identity and significance

A web address can stay while the page behind it changes. So what does it name? A **URI** (Uniform Resource Identifier) identifies a **resource**; what comes over the line when one opens it is a **representation** of the resource's state at that moment. An address for the weather report of Oaxaca names the report; today's page is one representation of it ([Ian Jacobs and Norman Walsh](#jacobs-2004), 2004, the W3C's account of the Web's architecture).

A resource can be anything: a document, a service, a person, a printed book ([RFC 3986](#berners-lee-2005)). URIs are used beyond the Web too, for mail addresses (`mailto:`), telephone numbers (`tel:`) and the names of many other things.

---

## URI, URL and URN

A **URL** (locator) says how to get to the resource; a **URN** begins with `urn:` and is meant as a lasting name. RFC 3986 advises the general term *URI*, since the line cannot always be drawn. The [standard browsers follow](#whatwg-url) calls all of them *URL*.

---

## What a URI identifies

Can a URI name my car, and not a page about my car? People say *Moby Dick* of the whale and of the book and are understood; a URI, [Tim Berners-Lee](/positioning/persons/b/berners-lee/) held ([2002](#berners-lee-2002)), should not be used in two senses like this. In Berners-Lee's view a plain `http` address names a document, and only a **fragment** (the part after `#`) can name something else.

In 2005 the W3C's Technical Architecture Group settled the question, known as **httpRange-14**, differently: if the server returns a page, the URI names a document; if it answers with the redirect **303 See Other**, the URI may name anything ([Roy Fielding](#fielding-2005) reports the decision). So one can say that Bob dislikes Alice's home page but likes Alice ([Leo Sauermann and Richard Cyganiak](#sauermann-2008), 2008). This matters above all for the **Semantic Web** and **linked data**, where URIs name things for machines.

[Patrick Hayes and Harry Halpin](#hayes-2008) (2008) object that reaching something and referring to it are different, and that no rule for servers fixes what a name means. In [2012](#hayes-2012) Hayes still disliked the rule, but granted that it was useful.

---

## Link rot and persistent identifiers

An address promises nothing about how long it will work. More than a third of the web pages that existed in 2013 were gone ten years later ([Pew Research Center](#pew-2024), 2024): **link rot**. In science, technology and medicine one article in five has links that lead nowhere or to changed content (**reference rot**; [Martin Klein and others](#klein-2014), 2014).

"URIs don't change: people change them", writes Berners-Lee ([1998](#berners-lee-1998b)): addresses carry things that will change, such as an author's name, the word *draft* or a file type. **Persistent identifiers** such as the **DOI** keep a name fixed while the place it leads to is updated; URNs have the same aim. Permanence is not a matter of technique, Berners-Lee holds: somebody has to keep it up.

---

## One way of linking

Any resource can link to any other through one scheme of addressing, without asking permission. Only the schemes and the domain names go back to central registers. [Roy Fielding](/positioning/persons/f/fielding/) built the architectural style **REST** on this. The parts of an address are told under [syntax](/positioning/subjects/u/uri/the-syntax/).

---

## References

- <span id="berners-lee-1998b"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (1998). [Cool URIs don't change](https://www.w3.org/Provider/Style/URI). W3C.
- <span id="berners-lee-2002"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (2002). [What do HTTP URIs identify?](https://www.w3.org/DesignIssues/HTTP-URI.html) 27 July 2002.
- <span id="berners-lee-2005"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.
- <span id="fielding-2005"></span>**[Fielding, Roy T.](/positioning/persons/f/fielding/)** (2005). [[httpRange-14] Resolved](https://lists.w3.org/Archives/Public/www-tag/2005Jun/0039.html). www-tag mailing list, 18 June 2005.
- <span id="hayes-2012"></span>**Hayes, Patrick J.** (2012). [Re: Change Proposal for HttpRange-14](https://lists.w3.org/Archives/Public/public-lod/2012Mar/0326.html). public-lod mailing list, March 2012.
- <span id="hayes-2008"></span>**Hayes, Patrick J.** and Harry Halpin (2008). [In defense of ambiguity](https://doi.org/10.4018/jswis.2008040101). *International Journal on Semantic Web and Information Systems* 4(2): 1–18.
- <span id="jacobs-2004"></span>**Jacobs, Ian** and Norman Walsh (eds) (2004). [Architecture of the World Wide Web, Volume One](https://www.w3.org/TR/webarch/). W3C Recommendation, 15 December 2004.
- <span id="klein-2014"></span>**Klein, Martin** and others (2014). [Scholarly context not found: one in five articles suffers from reference rot](https://doi.org/10.1371/journal.pone.0115253). *PLoS ONE* 9(12): e115253.
- <span id="pew-2024"></span>**Pew Research Center** (2024). [When online content disappears](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/). 17 May 2024.
- <span id="sauermann-2008"></span>**Sauermann, Leo** and Richard Cyganiak (eds) (2008). [Cool URIs for the Semantic Web](https://www.w3.org/TR/cooluris/). W3C Interest Group Note, 3 December 2008.
- <span id="whatwg-url"></span>**WHATWG** (n.d.). [URL Standard](https://url.spec.whatwg.org/). Living Standard.
