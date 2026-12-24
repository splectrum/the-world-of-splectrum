# James Clark — checked material for the rework

2026-12-24. **REWRITE**: a list of tools and specifications that does not say what any of them does; one credit is wrong. Checked at the source named. **B** = his own [biography page](http://www.jclark.com/bio.htm); **K** = interview with Eugene Eric Kim, *Dr. Dobb's*, 2001; **D** = his paper *The Design of RELAX NG*; **BL** = his blog; **W** = Wikipedia.

## Life

Born London, 1964. Mathematics and philosophy at Merton College, Oxford. Visited Thailand in 1995 and "eventually moved there"; set up the Thai Open Source Software Center; from November 2004 promoted open source for a Thai government agency (B), until 2006 (W).

## Main ideas

- **XML** (1998) — *used by derose*. Held. A way to mark up text and data so that any program can read its structure: a simple subset of the older SGML. Clark was technical lead of the group that made it (B; XML 1.0, appendix G).
- **Simplicity before everything** — *field*. **Held only as a remark in the page's voice; now has his own words.** SGML was hard to build software for. While XML was being made, he wrote that no single feature of SGML is the trouble, but "the huge weight of hundreds of little features", and that the group must be "absolutely fanatical" about leaving them out (mailing list, 12 September 1996). Later: XML "isn't going to win any prizes for technical elegance", but it was simple enough to be accepted widely (K).
- **XSLT** (1999) — *used by xpath*. Held. A language for turning one XML document into another, for example a web page. Clark was the only editor of version 1.0.
- **XPath** (1999) — *used by xpath, derose*. Held. The language for pointing to places inside an XML document, written like a file path. Made so that XSLT and XPointer could share one way of doing this (XPath 1.0, introduction). Edited with Steven DeRose.
- **RELAX NG** (2001) — *field*. Held as a name. A schema says which elements a kind of document may have, and in what order. RELAX NG joined Clark's TREX to RELAX, by Murata Makoto, and became an international standard (ISO/IEC 19757-2; B). It does only this one job, treats elements and attributes alike as far as it can, and rests on the theory of tree automata (D). Of the W3C's own schema language he said that it is "very complicated" (K, speaking for TREX).
- **Free tools** — *field*. Held. *groff* (1990, W), the free version of the Unix typesetting program, his first big project; the SGML parsers *sgmls* and *SP*; *Jade*; *expat*, an XML parser in C used inside Mozilla, Apache, Perl and Python (K). (A *parser* reads the marked-up text for a program.)
- **DSSSL** (1996) — *field*. **Not held properly.** The international standard for transforming and styling SGML, most of which he wrote (B). XSL is its counterpart for XML, and XSLT came out of XSL (B).
- **Later** — *field*. *MicroXML* (2010 proposal, BL): a much smaller XML. *Ballerina*: language design and specification since 2018, at WSO2 (BL).

## Firm words

- **The name "XML"**: his suggestion, says Jon Bosak, who chaired the group ([The birth of XML](http://web.archive.org/web/20120804024400/http://java.sun.com/xml/birth_of_xml.html)). Correct as "credited with".
- **The empty-element tag `<.../>`**: **not his.** W says so without a source. In September 1996 Michael Sperberg-McQueen listed the idea under the names Huitfeldt and DeRose, and DeRose wrote the form `<ART/>` in his [reply](https://lists.w3.org/Archives/Public/w3c-sgml-wg/1996Sep/0093.html) of 12 September. DeRose claims "most of the credit or blame" on his own CV. Delete it here.
- "Embedded in countless systems": name the four programs.

## Critics

None needed. His own limit: XML came to be used for things "for which it was not very well-suited" (BL, 2019).

## Present page: to correct

- "In 1995 he moved to Bangkok": in 1995 he visited; the year of the move is not given (B; W says 1995).
- "Made XML processable", "practical, dependable", "the recurring mark is …": verdicts in page voice.

## References

Keep `clark-1999`, `clark-1999b`, `clark-2001`. Add:

- <span id="bray-1998"></span>**[Bray, Tim](https://en.wikipedia.org/wiki/Tim_Bray)**, Jean Paoli and C. M. Sperberg-McQueen (eds) (1998). [Extensible Markup Language (XML) 1.0](https://www.w3.org/TR/1998/REC-xml-19980210). W3C Recommendation, 10 February 1998.
- <span id="clark-1996"></span>**Clark, James** (1996). [Re: short-tag considered unhealthy](https://lists.w3.org/Archives/Public/w3c-sgml-wg/1996Sep/0057.html). W3C SGML Working Group mailing list, 12 September 1996.
- <span id="clark-design"></span>**Clark, James** (n.d.). [The design of RELAX NG](https://relaxng.org/jclark/design.html).
- <span id="kim-2001"></span>**Kim, Eugene Eric** (2001). [A triumph of simplicity: James Clark on markup languages and XML](http://web.archive.org/web/20250605053359/https://www.drdobbs.com/a-triumph-of-simplicity-james-clark-on-m/184404686). *Dr. Dobb's Journal*, July 2001.

*See also* names URI, which the page never mentions.

## Linking pages

- **xpath index**, **the-model**, **addressing-and-influence**: no error.
- **derose**: no error about Clark.
