---
layout: default
lastmod: 2026-12-22
title: "Uniform Resource Identifier (URI)"
description: "The Uniform Resource Identifier (URI): one syntax for identifying any resource, the addressing layer beneath the Web, whether it locates a thing, names it, or both."
index_name: "URI"
field: "web architecture, software engineering"
summary: "A Uniform Resource Identifier (URI) is a string that identifies a resource, whether a web page, a file, a book or a concept, in a single uniform syntax: the addressing layer of the Web. A URL also says how to reach the resource; a URN is meant as a lasting name; one URI can be both locator and name. Tim Berners-Lee introduced it with the Web, and its syntax is standardised in RFC 3986 by Berners-Lee, Roy Fielding and Larry Masinter."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Uniform Resource Identifier (URI)

# Uniform Resource Identifier (URI)

{% include subject-summary.html %}

It serves much besides the Web: an agreement that lets anything be named and referred to the same way, whether or not it can be fetched.

A **URL** ([Uniform Resource Locator](https://en.wikipedia.org/wiki/URL)) identifies a resource by how to locate and access it (`https://example.org/page`); a **URN** ([Uniform Resource Name](https://en.wikipedia.org/wiki/Uniform_Resource_Name)) identifies a resource by a persistent name independent of location (`urn:isbn:9780131103627`). Both are URIs and share one syntax. The standard does not sort every URI into one or the other: it can be a locator, a name, or both.

The organising idea is uniform identification: one syntax to identify any kind of resource, so systems can refer to things without agreeing in advance what kind of thing each is. That uniformity is what let the Web link arbitrary resources, and what makes URIs reusable far beyond the browser.

## Origin

The URL was introduced by [Tim Berners-Lee](/positioning/persons/b/berners-lee/) as part of the World Wide Web at [CERN](https://en.wikipedia.org/wiki/CERN) around 1990 — the addressing scheme that, with HTTP and HTML, made the Web work. The syntax was then standardised through a lineage of [IETF](https://www.ietf.org/) specifications:

- [RFC 1630](#berners-lee-1994a) (1994; Berners-Lee) — the first formal URI syntax.
- [RFC 1738](#berners-lee-1994b) (1994; Berners-Lee, [Masinter](#berners-lee-1994b), McCahill) — defined URLs.
- [RFC 2396](#berners-lee-1998) (1998; Berners-Lee, [Fielding](#berners-lee-1998), [Masinter](#berners-lee-1998)) — separated the generic URI syntax, and changed the "U" from "Universal" to "Uniform."
- [RFC 3986 / STD 66](#berners-lee-2005) (2005; Berners-Lee, Fielding, Masinter) — the current standard.

## Pages

- [The syntax](/positioning/subjects/u/uri/the-syntax/) — the generic five-part grammar (scheme, authority, path, query, fragment), percent-encoding, absolute and relative references, and IRIs.
- [Identity and significance](/positioning/subjects/u/uri/identity-and-significance/) — the resource and what one receives, URI, URL and URN, whether an address can name a car, why links break, and names meant to last.

## Persons

- [Tim Berners-Lee](/positioning/persons/b/berners-lee/) — introduced the URL as part of the World Wide Web.
- [Roy Fielding](/positioning/persons/f/fielding/) — co-author of the URI generic-syntax RFCs.
- [Larry Masinter](/positioning/persons/m/masinter/) — co-author of the URI RFCs; internet and web standards.

## References

- <span id="berners-lee-1994a"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (1994). [Universal Resource Identifiers in WWW: A Unifying Syntax for the Expression of Names and Addresses of Objects on the Network as used in the World-Wide Web](https://datatracker.ietf.org/doc/html/rfc1630). RFC 1630. Internet Engineering Task Force.
- <span id="berners-lee-1994b"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Larry Masinter](/positioning/persons/m/masinter/) and Mark McCahill (1994). [Uniform Resource Locators (URL)](https://datatracker.ietf.org/doc/html/rfc1738). RFC 1738. Internet Engineering Task Force.
- <span id="berners-lee-1998"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) (1998). [Uniform Resource Identifiers (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc2396). RFC 2396. Internet Engineering Task Force.
- <span id="berners-lee-2005"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.

---

See also: [XPath](/positioning/subjects/x/xpath/)
