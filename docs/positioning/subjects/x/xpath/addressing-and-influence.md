---
layout: default
lastmod: 2026-12-31
title: "XPath in Use"
description: "XPath in use: pointing into documents, testing websites, injection, speed and streaming, and its relatives CSS selectors and JSONPath."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [XPath](/positioning/subjects/x/xpath/) > XPath in Use

# XPath in Use

Who needs to point to a place inside a document? A link that is to lead to the third paragraph, somebody who looks for all invoices from May, a program that tests a web shop. **XPath** has been used for all of these. How a path is read is told under [the navigation model](/positioning/subjects/x/xpath/the-model/).

---

## Pointing into a document

**Fragments.** In a web address what follows the `#` points to a place inside the page, as told under [URI syntax](/positioning/subjects/u/uri/the-syntax/). Usually the author has to have put a name there. But what if I want to link to a sentence to which nobody gave a name?

**XPointer.** XPath was made partly for this. With it one can count the way there: `#xpointer(/book/chapter[2]/para[3])` leads to the third paragraph of the second chapter. The plan went further: a link should also be able to mark a stretch that begins in the middle of one paragraph and ends in another ([DeRose and others](#derose-2002), 2002). The whole scheme stayed a draft. Only a simple [framework](#grosso-2003) for such links became a standard (2003).

**Text fragments.** On the Web today one does it by quoting. After `#:~:text=` one writes the words that are to be found, and browsers go to them ([draft](#text-fragments), 2023). This survives when a paragraph is put in before them, and fails when the words are changed.

---

## Asking questions of data

**In other languages.** Which invoices are from May? `//invoice[month = 5]` finds them. By itself XPath only finds. In *XSLT* each such path is followed by what is to be made of the parts that were found, a line in a table for example. In *XQuery* one can join what was found in several documents, as one looks up the customer for each invoice ([XPath 3.1](#robie-2017)). Many databases that keep XML take such paths too.

**Scraping.** Web pages too are trees. Somebody who wants to follow the prices of a hundred shops writes a path for each of them, and a program fetches the numbers every night. When a shop changes its page, the path has to be written anew.

---

## Testing websites

**Locators.** A program tests a web shop, and must find the button *Pay*. It can be told: third box, second row, first button. Then the test fails as soon as somebody adds a row. For this reason the makers of [Selenium](#selenium-locators), a tool for such tests, advise using XPath only if nothing simpler will do. Those of [Playwright](#playwright-locators) advise looking for what a person would see.

**Absolute and relative paths.** What breaks is a path that tells the whole way from the top. `//button[text()='Pay']` looks for the word, wherever it stands, and survives a new row. Testers call the first an *absolute* and the second a *relative* path, though both begin at the top of the document: the second only does not tell the way.

---

## Dangers and speed

**XPath injection.** A form asks for my name, and the program puts it into a path. Instead of a name somebody types `' or '1'='1`. Now the path asks for all whose name is empty *or* for whom one is one, and so it finds everybody. One should therefore never paste into a path what a stranger has typed ([OWASP](#owasp-xpath)).

**How hard is it to follow a path?** In 2002 the usual programs took about twice as long for each small addition to a path, and so a slightly longer one could take for ever. They went through the same places again and again. If one writes down what has already been found, this does not happen, showed [Georg Gottlob, Christoph Koch and Reinhard Pichler](#gottlob-2002) (2002).

**Streaming.** One can read a letter aloud while it comes out of the printer. But for "the last word but one" one has to wait for the end. A document that is too large to be kept as a whole can be read once from front to back. Paths that lead only onwards can then be followed, and those that go back or up mostly cannot. The third version of XSLT has rules for telling them apart ([Michael Kay](#kay-2017), 2017).

---

## Relatives

**CSS selectors** pick out the parts of a web page to which a rule of style applies: `h1 b` is bold text inside a heading. They are older than XPath ([Håkon Wium Lie and Bert Bos](#lie-1996), 1996). For a long time they could only look downwards and onwards. With `:has()` they can now also pick the figure that contains a caption, which had been possible only with XPath ([MDN](#mdn-has)).

**JSONPath.** Much data today is written not in XML but in *JSON*, a simpler form. In [2007](#gossner-2007) Stefan Gössner carried the idea over: `/store/book[1]/title` becomes `$.store.book[0].title`, since here one counts from zero. JSONPath can only go down, and never up. It became a [proposed standard](#gossner-2024) of the internet in 2024.

**XSLT in browsers.** The language for which XPath was made is to disappear from web browsers. The makers of Chrome announced in 2025 that they would [remove it](#chrome-2025) by the end of 2026, since hardly anybody uses it there and the code that runs it is old and not safe.

---

## References

- <span id="chrome-2025"></span>**Chrome for Developers** (2025). [Removing XSLT for a more secure browser](https://developer.chrome.com/docs/web-platform/deprecating-xslt). 29 October 2025.
- <span id="derose-2002"></span>**[DeRose, Steven](/positioning/persons/d/derose/)**, Eve Maler and Ron Daniel (eds) (2002). [XPointer xpointer() scheme](https://www.w3.org/TR/xptr-xpointer/). W3C Working Draft, 19 December 2002.
- <span id="gottlob-2002"></span>**[Gottlob, Georg](https://en.wikipedia.org/wiki/Georg_Gottlob)**, Christoph Koch and Reinhard Pichler (2002). [Efficient algorithms for processing XPath queries](https://www.vldb.org/conf/2002/S04P02.pdf). In *Proceedings of the 28th VLDB Conference*, Hong Kong, 95–106.
- <span id="grosso-2003"></span>**Grosso, Paul**, Eve Maler, Jonathan Marsh and Norman Walsh (eds) (2003). [XPointer Framework](https://www.w3.org/TR/xptr-framework/). W3C Recommendation, 25 March 2003.
- <span id="gossner-2007"></span>**Gössner, Stefan** (2007). [JSONPath: XPath for JSON](https://goessner.net/articles/JsonPath/).
- <span id="gossner-2024"></span>**Gössner, Stefan**, Glyn Normington and Carsten Bormann (eds) (2024). [JSONPath: query expressions for JSON](https://www.rfc-editor.org/rfc/rfc9535). RFC 9535. Internet Engineering Task Force.
- <span id="kay-2017"></span>**[Kay, Michael](https://en.wikipedia.org/wiki/Michael_Kay_(software_engineer))** (ed.) (2017). [XSL Transformations (XSLT) Version 3.0](https://www.w3.org/TR/xslt-30/). W3C Recommendation, 8 June 2017.
- <span id="lie-1996"></span>**Lie, Håkon Wium** and Bert Bos (1996). [Cascading Style Sheets, level 1](https://www.w3.org/TR/REC-CSS1/). W3C Recommendation, 17 December 1996.
- <span id="mdn-has"></span>**MDN Web Docs** (n.d.). [:has()](https://developer.mozilla.org/en-US/docs/Web/CSS/:has). Mozilla.
- <span id="owasp-xpath"></span>**[OWASP](https://en.wikipedia.org/wiki/OWASP)** (n.d.). [XPath injection](https://owasp.org/www-community/attacks/XPATH_Injection). Open Worldwide Application Security Project.
- <span id="playwright-locators"></span>**Playwright** (n.d.). [Other locators](https://playwright.dev/docs/other-locators). Microsoft.
- <span id="robie-2017"></span>**Robie, Jonathan**, Michael Dyck and Josh Spiegel (eds) (2017). [XML Path Language (XPath) 3.1](https://www.w3.org/TR/xpath-31/). W3C Recommendation, 21 March 2017.
- <span id="selenium-locators"></span>**Selenium** (2022). [Tips on working with locators](https://www.selenium.dev/documentation/test_practices/encouraged/locators/). Last modified 10 February 2022.
- <span id="text-fragments"></span>**Web Platform Incubator Community Group** (2023). [URL Fragment Text Directives](https://wicg.github.io/scroll-to-text-fragment/). Draft Community Group Report, 13 December 2023.
