---
layout: default
lastmod: 2026-12-23
title: "Identity and significance"
description: "What does a web address name? The thing and what one receives, URI, URL and URN, whether it can name a car, why links break, and names meant to last."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [URI](/positioning/subjects/u/uri/) > Identity and significance

# Identity and significance

`https://splectrum.world/` is an address. What is at this address? A page, one would say. But the page can be another tomorrow, and the address stays. So it does not name what one sees at the moment, but something that lasts longer. What is it?

## The thing and what you receive

Nadia wants to know what the weather will be like in Oaxaca. She opens an address, and a page comes. Tomorrow she opens the same address, and another page comes. The address stands for *the weather report for Oaxaca*. This is called the *resource*. What comes over the line is a *representation* of it: what there is to say about it at this moment. The example is from the architects of the Web ([Jacobs and Walsh](#jacobs-2004), 2004).

A resource can be anything: a document, a picture, a service, but also a person, a company or a printed book ([RFC 3986](#berners-lee-2005)). Not every such name is there to be opened. `mailto:` stands before an e-mail address, `tel:` before a telephone number.

## What to call it

A name of this kind is a *URI*, a uniform resource identifier. If it also says how one gets to the thing, it is a *URL*, a locator. A *URN* begins with `urn:` and is meant only as a name, one that lasts. The standard of 2005 advises saying *URI* for all of them, since one cannot always tell the one from the other. Those who build browsers have a [rulebook](#whatwg-url) of their own. They say *URL* for all of it, and find the other words confusing.

## Can it name a car?

Can an address stand for my car, and not for a page about my car? The difference between a car and what a web page says about it is important, "not only when you are buying a car", writes [Tim Berners-Lee](/positioning/persons/b/berners-lee/) ([2002](#berners-lee-2002)). *Moby Dick* weighs over three thousand tons, and *Moby Dick* was finished more than a hundred years ago. The one is a whale and the other a book. People manage with this, but on the Web he wants it clear. A plain web address names a document. Only with a `#` and something after it can it name anything at all.

**A rule.** If the server simply sends a page, the address stands for a document. If it answers *look over there*, the address may stand for anything. So the architects of the Web decided in 2005 ([Roy Fielding](#fielding-2005) reports it). Then one can also say that Bob does not like Alice's homepage, but likes Alice ([Sauermann and Cyganiak](#sauermann-2008), 2008).

**An objection.** To get to something is one thing, and to mean something is another, object [Patrick Hayes and Harry Halpin](#hayes-2008) (2008). What a name means is never wholly fixed, in any language. A rule for servers does not change this. Hayes later wrote that he still disliked the rule, but could see that it was useful ([2012](https://lists.w3.org/Archives/Public/public-lod/2012Mar/0326.html)).

## Why links break

An address says nothing about how long it will hold. Of the web pages of 2013, more than a third could no longer be found ten years later ([Pew Research Center](#pew-2024), 2024). Of articles in science, technology and medicine, one in five has links that lead nowhere or to something else than was meant ([Martin Klein and others](#klein-2014), 2014).

"URIs don't change: people change them," writes Berners-Lee ([1998](#berners-lee-1998b)). They put things into the address that will change: the name of the author, the word *draft*, the kind of file. Then somebody leaves, or one gets new software, and the address no longer fits.

## Names meant to last

There are names that someone promises to look after. A *DOI* is a number for an article, a data set or something else. If the publisher moves, the number stays, and only the place to which it leads is changed. URNs too are meant to last. But that a name lasts is not a matter of technique, says Berners-Lee. Somebody must want it, and keep it up.

## One way of linking

Any resource could link to any other through one addressing scheme. Nobody has to be asked for permission to link to something. Only the first part (`https`, `mailto`) and the names of the computers go back to central registers. How [Roy Fielding](/positioning/persons/f/fielding/) made a style of building systems out of this is told on his page. How an address is put together is told under [syntax](/positioning/subjects/u/uri/the-syntax/).

---

## References

- <span id="berners-lee-1998b"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (1998). [Cool URIs don't change](https://www.w3.org/Provider/Style/URI). W3C.
- <span id="berners-lee-2002"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (2002). [What do HTTP URIs identify?](https://www.w3.org/DesignIssues/HTTP-URI.html) 27 July 2002.
- <span id="berners-lee-2005"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.
- <span id="fielding-2005"></span>**[Fielding, Roy T.](/positioning/persons/f/fielding/)** (2005). [[httpRange-14] Resolved](https://lists.w3.org/Archives/Public/www-tag/2005Jun/0039.html). www-tag mailing list, 18 June 2005.
- <span id="hayes-2008"></span>**Hayes, Patrick J.** and Harry Halpin (2008). [In defense of ambiguity](https://doi.org/10.4018/jswis.2008040101). *International Journal on Semantic Web and Information Systems* 4(2): 1–18.
- <span id="jacobs-2004"></span>**Jacobs, Ian** and Norman Walsh (eds) (2004). [Architecture of the World Wide Web, Volume One](https://www.w3.org/TR/webarch/). W3C Recommendation, 15 December 2004.
- <span id="klein-2014"></span>**Klein, Martin** and others (2014). [Scholarly context not found: one in five articles suffers from reference rot](https://doi.org/10.1371/journal.pone.0115253). *PLoS ONE* 9(12): e115253.
- <span id="pew-2024"></span>**Pew Research Center** (2024). [When online content disappears](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/). 17 May 2024.
- <span id="sauermann-2008"></span>**Sauermann, Leo** and Richard Cyganiak (eds) (2008). [Cool URIs for the Semantic Web](https://www.w3.org/TR/cooluris/). W3C Interest Group Note, 3 December 2008.
- <span id="whatwg-url"></span>**WHATWG** (n.d.). [URL Standard](https://url.spec.whatwg.org/). Living Standard.
