---
layout: default
lastmod: 2026-12-31
title: "What a URI Identifies, and for How Long"
description: "What a URI identifies: resource and representation, page or thing, opacity, link rot, and identifiers that are meant to last, such as the DOI."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [URI](/positioning/subjects/u/uri/) > What a URI Identifies, and for How Long

# What a URI Identifies, and for How Long

An address on the Web, a **URI** (*Uniform Resource Identifier*), can stay while the page behind it changes every day. What then does it name? And how long does it go on working? The first question is about meaning, the second about people who keep, or do not keep, what they have promised. How an address is written is told under [URI syntax](/positioning/subjects/u/uri/the-syntax/).

---

## What does an address name?

**Resource and representation.** Under one address one finds the weather report for Oaxaca in Mexico. Today it says rain, tomorrow sun. The address names the report (the *resource*). What comes over the line is how it stands at this moment (a *representation*). The same report could also be sent in Spanish, or as a picture ([Ian Jacobs and Norman Walsh](#jacobs-2004), 2004). [Roy Fielding](/positioning/persons/f/fielding/) described the Web as a whole in this way, as told on his page.

**Anything can be a resource.** A document is one, or a service. A person can be one too, or a printed book that cannot be fetched at all ([RFC 3986](#berners-lee-2005)).

**Page or thing?** Can an address name my car, or only a page about my car? If I say that *Moby Dick* is long, I can mean the whale or the book, and people understand. A program does not. So an address should not be used for two things, held [Tim Berners-Lee](/positioning/persons/b/berners-lee/) ([2002](#berners-lee-2002)). On his view a plain web address names a document. To name something else one adds a `#` and a word: the document tells about the car, and `#car` is the car.

**httpRange-14.** The dispute is known by this name, its number on a list of open questions. It was decided in 2005 by the group that watches over the design of the Web. If a page comes back, the address names a document. If the answer is instead *see elsewhere* (code 303), the address may name anything, and the page to which it sends one tells about it ([Fielding](#fielding-2005), 2005). So Alice and her home page can have two addresses. Then one can say that Bob dislikes the page and likes Alice ([Leo Sauermann and Richard Cyganiak](#sauermann-2008), 2008).

**The objection from reference.** To reach a thing and to speak of it are two matters. A name means what people use it for, and no rule for computers can settle that, object [Patrick Hayes and Harry Halpin](#hayes-2008) (2008). [Hayes](#hayes-2012) later granted that the rule has its use (2012).

**Linked data.** For whom does all this matter? Mostly for programs. If each town, river and person has an address, one can write down facts about them which any program can join with others (the *Semantic Web*). This is told on the page of [Berners-Lee](/positioning/persons/b/berners-lee/).

---

## What an address does not tell

**Opacity.** A number on a house does not say who lives there. In the same way one should not conclude from an address what is behind it. One that ends in `.html` may bring a picture. This is of use to the owners: they can change what is there and leave the address alone. But people do read addresses, and are glad of those that tell something, as [Jacobs and Walsh](#jacobs-2004) (2004) grant.

**Who decides how addresses are built?** Suppose that a standard says that every site must have its calendar under `/calendar`. Then it takes something away from the owners, who may already use this address for something else. Nobody but the owner should lay down such things, advises [Mark Nottingham](#nottingham-2020) (2020).

---

## Will it still work?

**Linking without asking.** I can link to your page without asking you, and no list is kept of who links to what. This is what let the Web grow so fast. For the same reason nobody is told when a page is moved, and the link then leads nowhere.

**Link rot.** Of the web pages that existed in 2013 more than a third were gone ten years later ([Pew Research Center](#pew-2024), 2024). A page may also still be there and say something else. The two together are called *reference rot*. Of the articles in science and medicine that point to web pages at all, seven in ten have at least one link that has rotted in this way ([Martin Klein and others](#klein-2014), 2014).

**Lasting addresses.** "URIs don't change: people change them", wrote [Berners-Lee](#berners-lee-1998b) (1998). They do so mostly because the address told too much: the name of a clerk who has left, or the word *draft*. He advises leaving out of an address whatever will change.

**Persistent identifiers.** Someone who moves house tells the post office, and letters still arrive under the old address. A *DOI* (digital object identifier) works like this for articles. The publisher tells the [office](#doi-foundation) when an article is moved, and the number stays. The names that begin with `urn:` have the same aim ([Peter Saint-Andre and John Klensin](#saint-andre-2017), 2017).

**Limits of such identifiers.** A DOI stops working when the publisher no longer reports where the text has gone. The same DOI can also bring different answers, depending on how one asks ([Klein and Lyudmila Balakireva](#klein-2020), 2020). No technique makes a name last, holds Berners-Lee ([1998](#berners-lee-1998b)). Somebody must want to look after it, and whoever does so can look after a plain web address just as well.

**Keeping the content.** Or one keeps what was there, and not only its address. Archives store copies of web pages with their date. With the rules called *Memento* one can ask for a page as it was on a given day ([Herbert Van de Sompel and others](#van-de-sompel-2013), 2013). This works only if somebody has made a copy.

---

## References

- <span id="berners-lee-1998b"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (1998). [Cool URIs don't change](https://www.w3.org/Provider/Style/URI). W3C.
- <span id="berners-lee-2002"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (2002). [What do HTTP URIs identify?](https://www.w3.org/DesignIssues/HTTP-URI.html) 27 July 2002.
- <span id="berners-lee-2005"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.
- <span id="doi-foundation"></span>**DOI Foundation** (n.d.). [What is a DOI?](https://www.doi.org/the-identifier/what-is-a-doi/)
- <span id="fielding-2005"></span>**[Fielding, Roy T.](/positioning/persons/f/fielding/)** (2005). [[httpRange-14] Resolved](https://lists.w3.org/Archives/Public/www-tag/2005Jun/0039.html). www-tag mailing list, 18 June 2005.
- <span id="hayes-2008"></span>**Hayes, Patrick J.** and Harry Halpin (2008). [In defense of ambiguity](https://doi.org/10.4018/jswis.2008040101). *International Journal on Semantic Web and Information Systems* 4(2): 1–18.
- <span id="hayes-2012"></span>**Hayes, Patrick J.** (2012). [Re: Change Proposal for HttpRange-14](https://lists.w3.org/Archives/Public/public-lod/2012Mar/0326.html). public-lod mailing list, March 2012.
- <span id="jacobs-2004"></span>**Jacobs, Ian** and Norman Walsh (eds) (2004). [Architecture of the World Wide Web, Volume One](https://www.w3.org/TR/webarch/). W3C Recommendation, 15 December 2004.
- <span id="klein-2014"></span>**Klein, Martin** and others (2014). [Scholarly context not found: one in five articles suffers from reference rot](https://doi.org/10.1371/journal.pone.0115253). *PLoS ONE* 9(12): e115253.
- <span id="klein-2020"></span>**Klein, Martin** and Lyudmila Balakireva (2020). [On the persistence of persistent identifiers of the scholarly web](https://arxiv.org/abs/2004.03011). arXiv:2004.03011.
- <span id="nottingham-2020"></span>**Nottingham, Mark** (2020). [URI design and ownership](https://datatracker.ietf.org/doc/html/rfc8820). RFC 8820. Internet Engineering Task Force.
- <span id="pew-2024"></span>**Pew Research Center** (2024). [When online content disappears](https://www.pewresearch.org/data-labs/2024/05/17/when-online-content-disappears/). 17 May 2024.
- <span id="saint-andre-2017"></span>**Saint-Andre, Peter** and John Klensin (2017). [Uniform Resource Names (URNs)](https://datatracker.ietf.org/doc/html/rfc8141). RFC 8141. Internet Engineering Task Force.
- <span id="sauermann-2008"></span>**Sauermann, Leo** and Richard Cyganiak (eds) (2008). [Cool URIs for the Semantic Web](https://www.w3.org/TR/cooluris/). W3C Interest Group Note, 3 December 2008.
- <span id="van-de-sompel-2013"></span>**[Van de Sompel, Herbert](https://en.wikipedia.org/wiki/Herbert_Van_de_Sompel)**, Michael L. Nelson and Robert Sanderson (2013). [HTTP framework for time-based access to resource states: Memento](https://datatracker.ietf.org/doc/html/rfc7089). RFC 7089. Internet Engineering Task Force.
