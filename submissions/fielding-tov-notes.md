# Fielding — checked material for the rework

2026-12-24. **REWRITE**: one idea only, and two errors in it (how REST came about; "coined HATEOAS"). Checked at the source named unless marked UNCHECKED. **D** = dissertation (`fielding-2000`), by section. **V** = his [vita](https://roy.gbiv.com/vita.html) (2012). **H** = his [home page](https://roy.gbiv.com/) (2021). **B** = blog post (2008).

## Life

Born September 1965, Laguna Beach, California (H). Reed College, then the University of California, Irvine: PhD 2000 under Richard N. Taylor (V). From early 1994 in the IETF groups on URI, HTTP and HTML (H). Co-founder of the Apache HTTP Server project (1995); chairman of the Apache Software Foundation 1999–2002 (V). Chief scientist at Day Software from 2002, at Adobe since 2010 (V; still so in RFC 9110, 2022; later UNCHECKED).

## Main ideas

- **REST, Representational State Transfer** — *field; used by uri/identity-and-significance* ("made a style of building systems out of this"). Half held. An *architectural style* is a named set of constraints on how the parts of a system work together (D, abstract). REST is the one he set out for the Web; it is no protocol or product.
- **How it came about** — *field*. Held wrongly. Worked out from October 1994 to August 1995, while he wrote HTTP/1.0 and the first proposal for HTTP/1.1, as a model of how the Web *should* work; improved over five years. It served to find flaws and test extensions beforehand (D 6.1, Conclusions).
- **The constraints** (D 5.1) — *field*. Two missing. Client and server are separate; *stateless*, each request carries all that is needed to understand it; answers say whether they may be *cached*; a *uniform interface*; *layers*, no part sees beyond the next; optionally *code on demand*.
- **The uniform interface** — *field*. Held. "The central feature that distinguishes" REST (D 5.1.5). Four parts: resources are identified; they are handled through representations; messages describe themselves; hypermedia is the engine of application state.
- **Resource and representation** — *used by identity-and-significance* (there from Jacobs and Walsh). **Not held.** Whatever can be named can be a resource: a document, today's weather in Los Angeles, a person. What one receives may change; what the name means must not. What travels is a *representation* of its state (D 5.2.1). So an author can link to the idea, and the link stays when the content changes.
- **One addressing scheme, no centre** — *used by identity-and-significance*. **Not held.** The Web spans organisations that nobody controls together (D 4.1.4). So there is no central server of links; an author picks the identifier (D 5.2.1.1).
- **Hypermedia as the engine of application state** — *field*. Held. The possible next steps come with the answer, as links and forms; the client starts with one address and knows the standard kinds of document (B). The name REST evokes this: a network of pages through which one moves by links (D 6.1).
- **What is called REST** — *field*. **Not held.** In 2008 he complained that every interface using HTTP was called a REST API. If hypertext does not drive it, it is not REST (B).
- **HTTP** — *used by berners-lee*. Held. HTTP/1.0 (1996) with Berners-Lee and Henrik Frystyk; "primary architect" of HTTP/1.1 (his words, D 6.1; RFC 2616, 1999); an editor of the standard of 2022, RFC 9110.
- **URI** — *used by uri/index, berners-lee, masinter*. Held. RFC 2396 (1998), RFC 3986 (2005). Before that, alone, RFC 1808 on relative addresses (1995).
- **What an address may name** — *used by identity-and-significance*. **Not held.** On 18 June 2005 he reported the decision of the W3C's architecture group; it was the group's, not his.
- **Apache** — *field*. Held. One of eight core contributors in February 1995 ([Apache history](https://httpd.apache.org/ABOUT_APACHE.html)).

## Present statements to correct

- "Coined HATEOAS" (summary, life): the phrase is his; the abbreviation is nowhere in the dissertation (whole PDF searched). Say *later abbreviated HATEOAS*.
- "Derived these constraints by analysing what the existing Web's protocols already did well, then naming the style": see above. The early Web had the first three; the others were added to guide its extension (D 5.1.4).
- "A small fixed set of operations": not among his four parts. Drop.
- Waka: no page uses it. Drop.

Critics: none looked for.

## References

Keep all four. Add `berners-lee-1996` from `persons/b/berners-lee.md`; `fielding-2005` from `subjects/u/uri/identity-and-significance.md`; and

- <span id="fielding-1995"></span>**Fielding, Roy T.** (1995). [Relative Uniform Resource Locators](https://datatracker.ietf.org/doc/html/rfc1808). RFC 1808. Internet Engineering Task Force.
- <span id="fielding-2008"></span>**Fielding, Roy T.** (2008). [REST APIs must be hypertext-driven](https://roy.gbiv.com/untangled/2008/rest-apis-must-be-hypertext-driven). *Untangled*, 20 October 2008.
- <span id="fielding-2022"></span>**Fielding, Roy T.**, Mark Nottingham and Julian Reschke (eds) (2022). [HTTP Semantics](https://datatracker.ietf.org/doc/html/rfc9110). RFC 9110. Internet Engineering Task Force.

## Linking pages

- masinter: RFC 3986 "with the same three": its authors are Masinter and two others. Say *with the same two*.
- No other error. No post, seed or ring page names him.
