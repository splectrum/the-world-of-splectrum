---
layout: default
lastmod: 2026-12-30
title: "Larry Masinter"
description: "Larry Masinter, American computer scientist: URL, URN and URI standards, the data URL, file upload in web forms and Interlisp."
summary: "Larry Masinter is an American computer scientist who helped to write the standards of the Web, above all those for its addresses."
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Masinter

# Larry Masinter

{% include person-summary.html %}

[Masinter](https://en.wikipedia.org/wiki/Larry_Masinter) took a doctorate at Stanford in 1980 and worked at Xerox PARC and later at AT&T and Adobe. He chaired the groups for URIs and for HTTP at the [IETF](https://www.ietf.org/), and sat on the [W3C](https://www.w3.org/)'s Advisory Board and its Technical Architecture Group. These two bodies set the standards of the Internet and of the Web ([his own site](#masinter-nd)).

---

## Addresses and names

**The URL**, Uniform Resource Locator, is a string that says where something is and how to get it. With [Tim Berners-Lee](/positioning/persons/b/berners-lee/) and Mark McCahill Masinter wrote down as a standard the form of address the Web was already using ([RFC 1738](#berners-lee-1994), 1994).

**The URN**, Uniform Resource Name, is a lasting *name*, as against an address. With Karen Sollins he set out what it must do: mean the same everywhere, never be given to two things, and stay valid when the thing moves or is gone ([RFC 1737](#sollins-1994), 1994).

**The URI**, Uniform Resource Identifier, is the general name for such strings, whether address, name or both. The thing named may be a person or a printed book. With Berners-Lee and [Roy Fielding](/positioning/persons/f/fielding/) he brought the rules for full and for shortened addresses into one form for them all ([RFC 2396](#berners-lee-1998), 1998; [RFC 3986](#berners-lee-2005), 2005, is the standard today). More is told under [URI](/positioning/subjects/u/uri/).

**The data URL**, an address that begins with `data:`, carries the thing itself, so that a small picture can stand inside a page with no second request ([RFC 2397](#masinter-1998), 1998).

---

## The Web and programs

**Sending a file through a web form.** Forms took only text and choices. With Ernesto Nebel he proposed a button to choose a file, and a format in which form and file travel together, `multipart/form-data` ([RFC 1867](#nebel-1995), 1995).

**HTTP and the coffee pot.** *HTTP* is the set of rules by which browsers and servers talk, and Masinter was one of the seven authors of its version 1.1 ([RFC 2616](#fielding-1999), 1999). His *coffee pot protocol* was an April Fools' paper in the form of a standard, for coffee pots on the network ([RFC 2324](#masinter-1998b), 1998): a joke meant, he says, to mock unfit extensions of HTTP ([his site](#masinter-nd)). It gave the Web the reply "418 I'm a teapot".

**Interlisp** was a version of Lisp, the [formal language](/positioning/subjects/l/language/formal-languages/) of [John McCarthy](/positioning/persons/m/mccarthy-j/), with its own working environment: tools that edit and check a program and show which parts use which, so that it can grow in small steps ([with Warren Teitelman](#teitelman-1981), 1981; [Interlisp.org](#interlisp-history)). He worked on it, and the team received the ACM Software System Award in 1992 ([his site](#masinter-nd)).

---

## References

- <span id="berners-lee-1994"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, Larry Masinter and Mark McCahill (1994). [Uniform Resource Locators (URL)](https://datatracker.ietf.org/doc/html/rfc1738). RFC 1738. Internet Engineering Task Force.
- <span id="berners-lee-1998"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and Larry Masinter (1998). [Uniform Resource Identifiers (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc2396). RFC 2396. Internet Engineering Task Force.
- <span id="berners-lee-2005"></span>**[Berners-Lee, Tim](/positioning/persons/b/berners-lee/)**, [Roy T. Fielding](/positioning/persons/f/fielding/) and Larry Masinter (2005). [Uniform Resource Identifier (URI): Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986). RFC 3986. Internet Engineering Task Force.
- <span id="fielding-1999"></span>**[Fielding, Roy T.](/positioning/persons/f/fielding/)**, Jim Gettys, Jeffrey Mogul, Henrik Frystyk, Larry Masinter, Paul Leach and [Tim Berners-Lee](/positioning/persons/b/berners-lee/) (1999). [Hypertext Transfer Protocol – HTTP/1.1](https://datatracker.ietf.org/doc/html/rfc2616). RFC 2616. Internet Engineering Task Force.
- <span id="interlisp-history"></span>**Interlisp.org** (n.d.). [History](https://interlisp.org/history/).
- <span id="masinter-1998"></span>**Masinter, Larry** (1998a). [The "data" URL scheme](https://datatracker.ietf.org/doc/html/rfc2397). RFC 2397. Internet Engineering Task Force.
- <span id="masinter-1998b"></span>**Masinter, Larry** (1998b). [Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)](https://datatracker.ietf.org/doc/html/rfc2324). RFC 2324. Internet Engineering Task Force.
- <span id="masinter-nd"></span>**Masinter, Larry** (n.d.). [Home page](https://larrymasinter.net/). larrymasinter.net.
- <span id="nebel-1995"></span>**Nebel, Ernesto** and Larry Masinter (1995). [Form-based File Upload in HTML](https://datatracker.ietf.org/doc/html/rfc1867). RFC 1867. Internet Engineering Task Force.
- <span id="sollins-1994"></span>**Sollins, Karen** and Larry Masinter (1994). [Functional Requirements for Uniform Resource Names](https://datatracker.ietf.org/doc/html/rfc1737). RFC 1737. Internet Engineering Task Force.
- <span id="teitelman-1981"></span>**[Teitelman, Warren](https://en.wikipedia.org/wiki/Warren_Teitelman)** and Larry Masinter (1981). [The Interlisp programming environment](https://doi.org/10.1109/C-M.1981.220410). *Computer* 14(4): 25–33.
