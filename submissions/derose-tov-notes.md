# DeRose — checked material for the rework

2026-12-24. **REWRITE**: the main idea gets one line, his thesis on text is missing, and "founder" and "first" have no source. Checked at the source named. **CV** = his own pages of 2008, [archived](http://web.archive.org/web/20101221091044/http://www.derose.net:80/steve/resume/); **CRD** = `coombs-1987`, open copy; **RMD** = Renear and others 1993, open; **W** = Wikipedia.

## Life

Born 1960 (W, no source: UNCHECKED; leave the title without dates). Brown University: degrees in computer science and in linguistics, 1982; PhD in computational linguistics, 1989. A founding partner of Electronic Book Technologies, 1989–96; chief scientist of Brown's Scholarly Technology Group until 2001; National Center for Biotechnology Information 2005–08 (CV). Nothing later checked.

## Main ideas

- **Descriptive markup** (1987, with James Coombs and Allen Renear) — *used by xpath*. Held in one line. Mark what a part of a text *is*, not how it should look. The paper's example: for a long quotation, *procedural* markup tells the program to skip lines and indent; *descriptive* markup only says "long quotation" (`<lq>`), and the look is settled elsewhere (CRD).
  - So one file can be printed, searched and exchanged, and authors can attend to the text (CRD). **Not held.**
- **What is text, really?** (1990, with David Durand, Elli Mylonas and Renear) — *field*. **NOT HELD**. A text is an *ordered hierarchy of content objects* (OHCO): a book is made of chapters, these of sections, these of paragraphs, each inside the next and in a fixed order (RMD).
- **DynaText** (1990) — *used by xpath ("hypertext")*. Held. A program for reading and searching large electronic books marked up in SGML, with contents page, links and changeable styles. He was its chief architect (CV; W on DynaText).
- **XPath** (1999) — *used by clark, xpath*. Held. Edited with James Clark. Made to address parts of an XML document, for XSLT and XPointer both (XPath 1.0, introduction).
- **XPointer** — *used by xpath, addressing-and-influence*. Held, correct. Pointing to a place *inside* a document. The framework of 2003 names other editors; the `xpointer()` scheme, which he edited with two others, stayed a draft, 2002 (title pages).
- **XLink** (2001) — *field*. **Not held.** The W3C language for links between XML documents; co-editor (title page).
- **The empty-element tag of XML** — *corrects clark*. **Not held.** In `<br/>` the slash shows that nothing more is coming, without a look at the document's grammar. In September 1996 the idea went under the names Claus Huitfeldt and DeRose, and he wrote the present form (`<ART/>`) in a [message](https://lists.w3.org/Archives/Public/w3c-sgml-wg/1996Sep/0093.html) of 12 September. He claims "most of the credit or blame" (CV, standards).
- **Text Encoding Initiative** — *field*. Held. Standard for encoding texts in the humanities, begun 1987. He chaired its group on links and led its move from SGML to XML (CV).
- **Finding the part of speech** (1988) — *field*. Held only as "computational linguistics". Is *run* a noun or a verb here? His program judged by how often the kinds of word follow one another, fast enough for long texts, and was right in 96 per cent of a million words ([paper](https://aclanthology.org/J88-1003/), abstract).

## Firm words

- "A founder of descriptive markup": **no.** The paper itself credits Charles Goldfarb with showing its advantages (CRD).
- "The first SGML browser": W, on DeRose. W on DynaText says less: the first system to handle SGML documents of any size. UNCHECKED; leave out.
- "Lead designer of XPointer": found as co-editor only.
- "Seminal and widely cited": W's words.

## Critics

**Overlap.** Not everything in a text nests: a sentence can run on over the end of a line of verse, so verse lines and sentences cross. Three of the thesis's own circle, Renear, Mylonas and Durand, said in 1993 that the simple claim "fails us here", and that the reason is not technical: one text can be seen in several ways, each with its own hierarchy (RMD). **Not held**; the one criticism the page needs.

## Present page: to correct

- "Co-edit W3C specifications for XML": he was a member of the group that made XML, not an editor of XML itself (XML 1.0, appendix G).

## References

`coombs-1987`: add the [open copy](http://xml.coverpages.org/coombs.html). Add:

- <span id="derose-1988"></span>**DeRose, Steven J.** (1988). [Grammatical category disambiguation by statistical optimization](https://aclanthology.org/J88-1003/). *Computational Linguistics* 14(1): 31–39.
- <span id="derose-1990"></span>**DeRose, Steven J.**, David G. Durand, Elli Mylonas and Allen H. Renear (1990). [What is text, really?](https://doi.org/10.1007/BF02941632) *Journal of Computing in Higher Education* 1(2): 3–26.
- <span id="renear-1993"></span>**Renear, Allen**, Elli Mylonas and David Durand (1993). [Refining our notion of what text really is: the problem of overlapping hierarchies](https://coverpages.org/ohco1.html). Draft of 6 January 1993.

`derose-2002`, `grosso-2003`: on addressing-and-influence.

## Linking pages

- **clark**: gives the empty-element tag to Clark; see above.
- **xpath index**: "designer of XPointer": co-editor is what the sources show.
- **addressing-and-influence**: no error.
