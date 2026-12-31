---
layout: default
lastmod: 2026-12-31
title: "URI Syntax"
description: "URI syntax: the parts of an address by an example, relative references, percent-encoding, when two addresses are the same, and look-alikes."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [URI](/positioning/subjects/u/uri/) > URI Syntax

# URI Syntax

How does a program know what to do with an address? It reads it by fixed rules, which are the same for every kind of **URI** (Uniform Resource Identifier). They were last set out as a whole in 2005 ([RFC 3986](#berners-lee-2005)). What an address names is told under [what a URI identifies](/positioning/subjects/u/uri/identity-and-significance/).

---

## The parts

```
https://library.example.org/books/moby-dick?page=12#whale
```

**Scheme.** `https` says what kind of address this is, and by which rules the rest has to be read. Every URI has one, and it ends with a colon. Other schemes are `mailto`, `tel` for telephone numbers and `file` for something on one's own computer. A public [list](#iana-schemes) is kept of them.

**Authority.** `library.example.org` says who is responsible for what follows, here the owner of this name. It is written after two slashes. It may also carry a number (the *port*) and, before an `@`, the name of a user. Not every URI has an authority: in `mailto:anna@example.org` there are no slashes, and the `@` is a part of the path.

**Path.** `/books/moby-dick` says which thing it is, among all that this owner has. The slashes go from the larger to the smaller, as with folders.

**Query.** `?page=12` says what one would like to have of it. What is written here depends on the owner.

**Fragment.** `#whale` points to a place inside what is fetched, or to something that it describes. The browser does not send this part, but fetches the page and then looks for the place. How one can point into a document more exactly is told under [XPath](/positioning/subjects/x/xpath/addressing-and-influence/).

---

## Short forms

**Relative references.** "Next door" means something once one knows where the speaker stands. On the page `https://example.org/books/moby-dick` the short form `ahab` means `https://example.org/books/ahab`, and `../maps` means `https://example.org/maps`. Whoever links their own pages in this way can move all of them together, and no link has to be mended.

---

## Which characters?

**Reserved characters and percent-encoding.** Signs such as `/`, `?` and `#` divide an address into its parts. If one of them belongs to a name, it is written with a percent sign and a code of two characters. The question mark in the title *Who?* becomes `%3F`, so that nobody takes it for the beginning of the next part. A space becomes `%20`.

**Other scripts.** A URI has only the letters of English, the digits and a few signs. An *Internationalized Resource Identifier* (IRI) may have the letters of all scripts, as in `https://example.org/größe` ([Martin Dürst and Michel Suignard](#duerst-2005), 2005). For older programs it is turned back into a URI: such letters in the path become codes with percent signs, and the name of the site gets a special form that begins with `xn--`.

---

## When are two addresses the same?

**Normalisation.** `HTTPS://Example.org/` and `https://example.org/` are the same, since in the scheme and the name of the site capitals do not count. In the path they do. Before comparing addresses one can tidy them up in such ways. This finds many pairs that are the same, and never all of them. For nothing stops an owner from giving two addresses to one page.

**Two standards.** What should a program do with `http:////example.com`? Read by RFC 3986 it has no name of a site, and `http` does not allow that. Browsers guess what was meant, and the [standard of the browser makers](#whatwg-url) writes down how they do it. They want one standard that says what programs really do. But browsers are not the only programs that read addresses, objects [Daniel Stenberg](#stenberg-2016) (2016), who wrote one of the others. If one program checks an address and another opens it, and they read it differently, a forbidden address can slip through ([2022](#stenberg-2022)).

---

## Look-alike addresses

**User information.** In `https://mybank.example@evil.example/` the site is *evil.example*. All that stands before the `@` counts as the name of a user. In links on the Web this part is no longer allowed ([RFC 9110](#rfc-9110), 2022), and it lends itself to deceit.

**Homograph attacks.** The Cyrillic *а* looks like the Latin *a*. In 2017 [Xudong Zheng](#zheng-2017) registered a name all in Cyrillic letters, which browsers showed as *apple.com*. Chrome and others now show suspicious names in the form with `xn--`. This has a price: a rule that is too strict makes honest names unreadable for people who do not write in Latin letters ([Chromium](#chromium-idn)).

---

## References

- <span id="berners-lee-2005"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and [Larry Masinter](/positioning/persons/m/masinter/) (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.
- <span id="chromium-idn"></span>**Chromium** (n.d.). [Internationalized domain names (IDN) in Google Chrome](https://chromium.googlesource.com/chromium/src/+/main/docs/idn.md). The Chromium Projects.
- <span id="duerst-2005"></span>**Dürst, Martin** and Michel Suignard (2005). [Internationalized Resource Identifiers (IRIs)](https://datatracker.ietf.org/doc/html/rfc3987). RFC 3987. Internet Engineering Task Force.
- <span id="rfc-9110"></span>**[Fielding, Roy T.](/positioning/persons/f/fielding/)**, Mark Nottingham and Julian Reschke (eds.) (2022). [*RFC 9110: HTTP Semantics*](https://www.rfc-editor.org/rfc/rfc9110.html). Internet Engineering Task Force. Section 4.2.4.
- <span id="iana-schemes"></span>**[Internet Assigned Numbers Authority](https://en.wikipedia.org/wiki/Internet_Assigned_Numbers_Authority)** (n.d.). [Uniform Resource Identifier (URI) schemes](https://www.iana.org/assignments/uri-schemes/uri-schemes.xhtml).
- <span id="stenberg-2016"></span>**[Stenberg, Daniel](https://en.wikipedia.org/wiki/Daniel_Stenberg)** (2016). [My URL isn't your URL](https://daniel.haxx.se/blog/2016/05/11/my-url-isnt-your-url/). 11 May 2016.
- <span id="stenberg-2022"></span>**[Stenberg, Daniel](https://en.wikipedia.org/wiki/Daniel_Stenberg)** (2022). [Don't mix URL parsers](https://daniel.haxx.se/blog/2022/01/10/dont-mix-url-parsers/). 10 January 2022.
- <span id="whatwg-url"></span>**WHATWG** (n.d.). [URL Standard](https://url.spec.whatwg.org/). Living Standard.
- <span id="zheng-2017"></span>**Zheng, Xudong** (2017). [Phishing with Unicode domains](https://www.xudongz.com/blog/2017/idn-phishing/). 14 April 2017.
