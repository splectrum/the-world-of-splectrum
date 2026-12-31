---
layout: default
lastmod: 2026-12-31
title: "Uniform Resource Identifier (URI)"
description: "The Uniform Resource Identifier (URI): one way of writing addresses and names for anything, on the Web and beyond, and where it came from."
index_name: "URI"
field: "web architecture, software engineering"
summary: "A Uniform Resource Identifier (URI) is a string of characters that identifies a resource, whether a web page, a file, a book or a concept, in one uniform syntax."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Uniform Resource Identifier (URI)

# Uniform Resource Identifier (URI)

{% include subject-summary.html %}

`https://example.org/recipes/soup` is an address on the Web. `mailto:anna@example.org` is one for mail, and `urn:isbn:9780131103627` names a book, wherever a copy may lie. All three are URIs. A **Uniform Resource Identifier** is a piece of text, written by fixed rules, by which any program can tell which thing is meant. Because the rules are the same for all, a web page can point to a mail address, a book or another page in the same way. This made it possible to link everything on the Web with everything else.

---

## The names

**URL.** *Uniform Resource Locator*: an address that says how to get to a thing. It is like "the third house on the left in Mill Lane".

**URN.** *Uniform Resource Name*: a lasting name that says which thing is meant, and not where it is. It is like "the house where Anna was born", which stays the same when the street is given a new name.

**URI.** The general word for both. One cannot always draw the line, since a web address can serve as a name too. The standard therefore advises saying *URI* ([RFC 3986](#berners-lee-2005)). In everyday speech, and in the [standard that browsers follow](#whatwg-url), all are called *URL*. On these pages *address* is used for any of them, and *web address* for those that begin with `http` or `https`.

---

## What it is for, and how it is written

**[What a URI identifies](/positioning/subjects/u/uri/identity-and-significance/).** The page behind an address can change, and the address stays. What then does it name? Can it name a person or a car? And why do addresses stop working?

**[URI syntax](/positioning/subjects/u/uri/the-syntax/).** The parts of an address, one by one, with an example. Which signs may stand in it? When are two addresses the same? And how can an address deceive?

---

## Where it came from

**One address for everything.** Around 1990 a document could be fetched over the internet in many ways, and each had its own way of saying where it was. [Tim Berners-Lee](/positioning/persons/b/berners-lee/) put the way of fetching in front and the place behind it, in a single line. This was a part of the World Wide Web, along with the language in which pages are written and the rules by which they are sent.

**The standard.** He wrote the rules down in [1994](#berners-lee-1994a) as a report on what the Web was already doing. In [2005](#berners-lee-2005) he gave them their present form, together with [Roy Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/). Such papers are called *RFCs* ("requests for comments"), and are published by the body that looks after the standards of the internet.

---

## References

- <span id="berners-lee-1994a"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)** (1994). [Universal Resource Identifiers in WWW: A Unifying Syntax for the Expression of Names and Addresses of Objects on the Network as used in the World-Wide Web](https://datatracker.ietf.org/doc/html/rfc1630). RFC 1630. Internet Engineering Task Force.
- <span id="berners-lee-2005"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.
- <span id="whatwg-url"></span>**WHATWG** (n.d.). [URL Standard](https://url.spec.whatwg.org/). Living Standard.
