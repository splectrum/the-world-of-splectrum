# Doug Cutting — checked material for the rework

2026-12-24. **REWRITE**, short: it lists projects without saying plainly what they do, and hardly has a source; the year of birth has none. Checked at the source named. **W** = Wikipedia; **A** = Apache pages and board minutes; **Q** = Cafarella and Cutting, "Building Nutch" (2004); **IW**, **CIO**, **Reg** = interviews with him in *InformationWeek* (2016), *CIO* (2016) and *The Register* (2010); **ML** = his messages on the Hadoop list, April 2009.

## Life

Stanford, bachelor's degree 1985 (W). Wrote search engines at Xerox PARC, Apple and Excite (A). Joined Yahoo! in January 2006 (IW) and Cloudera in August 2009 (Reg), where he was chief architect (IW, CIO). Chairman of the Apache Software Foundation, September 2010 to June 2013 (A). What he has done since about 2019: UNCHECKED.

**Year of birth: no source found** (not in W, Wikidata or the interviews). "1961" stands in the title, the heading, the text and the persons index, "19 August" in the text. Take the day out; for the title Jules must choose between "Doug Cutting" without dates and keeping an unsourced year.

## Main ideas

- **Lucene** — *used by avro*. Held. A library for searching text, which programmers build into their own programs. Like the index of a book, it lists for each word the texts in which it occurs (an *inverted index*; Lucene documentation). Written in his spare time in late 1997 and early 1998 (A), released as open source in 2000 (interview, opensource.com, 2014). It joined Apache in 2001 (W). Elasticsearch and Solr are built on it (W).
- **Nutch** (from 2002, with Mike Cafarella) — *field*. Held; **the reason is missing**. A search engine for the web that anyone may read and run. Search engines decide what people find, they wrote, and their workings are secret; open code would let everyone see how results are ranked (Q).
- **Hadoop** (2006, with Cafarella) — *used by avro*. Held; **how it works is missing**. It stores and processes very large amounts of data on many ordinary computers at once. Files are cut into blocks and spread over the machines, the program is sent to where the data are, and the failure of a machine is expected and made good (W, IW). It grew out of Nutch, which could not cope with the whole web, and follows two papers by Google, on its file system (2003) and on MapReduce (2004) (IW, CIO).
- **Avro** (2009, with Sharad Agarwal) — *used by avro*. Held. A format for storing data and passing them between programs. The description of the data, the *schema*, travels with them, so that a program can open a file and read it without code made for it beforehand. He proposed it because Thrift and Protocol Buffers need such code for each kind of data, which is "awkward in dynamic environments" (ML).
- **Scatter/Gather** (1992) — *field*. Held in the life only. A way to browse a large collection: the computer sorts the texts into groups, the reader picks some, and these are sorted again. UNCHECKED (paper not opened).

## Firm words

- **"Created Hadoop"**: with Mike Cafarella. The summary's "created or co-created" is right; the first sentence of the life names him alone.
- **"Created Avro"**: he and Sharad Agarwal were "the sole authors of this software to date" (ML, 2 April 2009).
- **Hadoop follows Google's design**: his was the open version, not the idea.
- **Lucene "first released in 1999"**: W says written in 1999; Apache's page says 1997–98, released 2000. Use the last two.
- **V-Twin**: "a primary author" becomes "the primary author" (W, after *JavaWorld*).
- **The toy elephant**: his son's (IW, CIO); *yellow* UNCHECKED.

## Critics

None needed.

## Present page: to correct

- "Lucene established the pattern Cutting's later work would follow": page voice.
- "For roughly a decade, the central platform of the 'big data' era": no source; say "widely used".

## References

Keep `cutting-1992`, `dean-2004`, `ghemawat-2003`. Add:

- <span id="cafarella-2004"></span>**[Cafarella, Mike](https://en.wikipedia.org/wiki/Mike_Cafarella)** and Doug Cutting (2004). [Building Nutch: open source search](https://doi.org/10.1145/988392.988408). *ACM Queue* 2(2): 54–61. Open copy: [University of Michigan](https://web.eecs.umich.edu/~michjc/papers/cutting.pdf).
- <span id="cutting-2009"></span>**Cutting, Doug** (2009). [[PROPOSAL] new subproject: Avro](https://www.mail-archive.com/general@hadoop.apache.org/msg00146.html). Hadoop general mailing list, 2 April 2009.
- <span id="terdoslavich-2016"></span>**Terdoslavich, William** (2016). [Hadoop at 10: Doug Cutting on making big data work](https://www.informationweek.com/software-services/hadoop-at-10-doug-cutting-on-making-big-data-work). *InformationWeek*.

## Linking pages

- **avro/index**: "created by Doug Cutting" (summary, *Origin*, *Persons*) leaves out Sharad Agarwal, and "creator of Hadoop" leaves out Cafarella. Suggest "created by Doug Cutting and Sharad Agarwal" and "co-creator of Hadoop". The rest agrees.
