---
layout: default
lastmod: 2026-12-24
title: "Roy Fielding (1965–)"
description: "Roy Fielding, American computer scientist who set out REST, the architectural style of the Web, and co-wrote HTTP and URI."
summary: 'Roy Fielding is the American computer scientist who set out *REST*, the style of architecture behind the Web, in his dissertation of 2000. A style, for him, is a set of rules on how the parts of a system work together. In REST every request stands on its own, things are named by addresses, and links in each answer show what can be done next. He also co-wrote the standards for *HTTP* and *URI* and co-founded the Apache web server.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Fielding

# Roy Fielding (1965–)

{% include person-summary.html %}

[Fielding](https://roy.gbiv.com/) was born in Laguna Beach, California, in 1965. He studied at Reed College and at the University of California, Irvine, where he took his doctorate in 2000. From 1994 he worked in the groups that set the standards of the Web. He co-founded the [Apache HTTP Server](https://httpd.apache.org/ABOUT_APACHE.html) project, whose server was within a year the most used on the Web, and chaired the Apache Software Foundation from 1999 to 2002. He has been at Adobe since 2010 ([vita](https://roy.gbiv.com/vita.html)).

---

## REST

**REST**, *Representational State Transfer*, is an *architectural style*: a named set of constraints on how the parts of a system work together. It is the style he set out for the Web, not a protocol or a product ([dissertation](#fielding-2000), 2000).

**How it came about.** He worked it out in 1994 and 1995, while he wrote the standards for HTTP, as a model of how the Web should work, and used it to find flaws and test additions before they were put into use ([2000](#fielding-2000)).

**The constraints.** The program that asks (the client) and the one that answers (the server) are kept apart. Each request carries all that is needed to understand it (*stateless*). Answers say whether they may be stored and used again (*cached*). All parts deal with each other in one general way (a *uniform interface*), which he calls the central feature of REST: things are named, handled through representations, messages explain themselves, and links lead on. The system is built in *layers*, none seeing past the next. Code may be sent to the client, if wanted ([2000](#fielding-2000)).

**Resources and representations.** Whatever can be named can be a *resource*: a document, today's weather in Los Angeles, a person. What travels is a *representation* of its present state. So an author links to the thing, and the link holds when the content changes ([2000](#fielding-2000)).

**No centre.** Everything is reached through one scheme of addresses, across organisations that nobody controls together. So there is no central store of links, and an author chooses the address ([2000](#fielding-2000)).

**Hypermedia as the engine of application state** (later shortened to *HATEOAS*). The possible next steps come with each answer, as links and forms. The client needs only a first address and the standard kinds of document ([2000](#fielding-2000); [2008](#fielding-2008)).

**What is not REST.** In 2008 he complained that any interface using HTTP was being called a REST interface. If links in the answers do not drive it, he wrote, it is not REST ([2008](#fielding-2008)).

---

## Standards

**HTTP** is the protocol by which a browser asks for pages. With [Berners-Lee](/positioning/persons/b/berners-lee/) and Henrik Frystyk he described the version then in common use, HTTP/1.0 ([1996](#berners-lee-1996)). He was, in his own words, the "primary architect" of HTTP/1.1 ([1999](#fielding-1999); [dissertation](#fielding-2000)) and an editor of the standard of [2022](#fielding-2022).

**URI** is the general form of web addresses. He wrote the rules for relative addresses ([1995](#fielding-1995)), and with Berners-Lee and [Larry Masinter](/positioning/persons/m/masinter/) the general syntax ([1998](#berners-lee-1998); [2005](#berners-lee-2005)).

**What an address may name.** In 2005 he reported the decision of the World Wide Web Consortium's architecture group: an address that returns a page stands for a document, and one that sends the browser on may stand for anything. This is told under [identity and significance](/positioning/subjects/u/uri/identity-and-significance/) ([2005](#fielding-2005)).

---

## References

- <span id="berners-lee-1996"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, Roy T. Fielding and Henrik Frystyk (1996). [Hypertext Transfer Protocol – HTTP/1.0](https://datatracker.ietf.org/doc/html/rfc1945). RFC 1945. Internet Engineering Task Force.
- <span id="berners-lee-1998"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, Roy T. Fielding and [Larry Masinter](/positioning/persons/m/masinter/) (1998). [Uniform Resource Identifiers (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc2396). RFC 2396. Internet Engineering Task Force.
- <span id="berners-lee-2005"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, Roy T. Fielding and [Larry Masinter](/positioning/persons/m/masinter/) (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.
- <span id="fielding-1995"></span>**Fielding, Roy T.** (1995). [Relative Uniform Resource Locators](https://datatracker.ietf.org/doc/html/rfc1808). RFC 1808. Internet Engineering Task Force.
- <span id="fielding-1999"></span>**Fielding, Roy T.**, Jim Gettys, Jeffrey Mogul, Henrik Frystyk, [Larry Masinter](/positioning/persons/m/masinter/), Paul Leach and [Tim Berners-Lee](/positioning/persons/b/berners-lee/) (1999). [Hypertext Transfer Protocol – HTTP/1.1](https://datatracker.ietf.org/doc/html/rfc2616). RFC 2616. Internet Engineering Task Force.
- <span id="fielding-2000"></span>**Fielding, Roy Thomas** (2000). [*Architectural Styles and the Design of Network-based Software Architectures*](https://ics.uci.edu/~fielding/pubs/dissertation/top.htm). PhD dissertation, University of California, Irvine.
- <span id="fielding-2005"></span>**Fielding, Roy T.** (2005). [[httpRange-14] Resolved](https://lists.w3.org/Archives/Public/www-tag/2005Jun/0039.html). www-tag mailing list, 18 June 2005.
- <span id="fielding-2008"></span>**Fielding, Roy T.** (2008). [REST APIs must be hypertext-driven](https://roy.gbiv.com/untangled/2008/rest-apis-must-be-hypertext-driven). *Untangled*, 20 October 2008.
- <span id="fielding-2022"></span>**Fielding, Roy T.**, Mark Nottingham and Julian Reschke (eds) (2022). [HTTP Semantics](https://datatracker.ietf.org/doc/html/rfc9110). RFC 9110. Internet Engineering Task Force.

---

See also: [URI](/positioning/subjects/u/uri/)
