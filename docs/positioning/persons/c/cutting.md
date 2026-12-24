---
layout: default
lastmod: 2026-12-24
title: "Doug Cutting (1961–)"
description: "Doug Cutting, American software engineer: the Lucene search library, the Nutch web search engine, Hadoop for very large data and Avro."
summary: 'Doug Cutting is an American software engineer who has built open-source tools for handling large amounts of text and data. He wrote Lucene, a library for searching text, and created, with others, the search engine Nutch, the Hadoop system for very large data and the Avro data format.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Cutting

# Doug Cutting (1961–)

{% include person-summary.html %}

[Cutting](https://en.wikipedia.org/wiki/Doug_Cutting) took a degree at Stanford in 1985, wrote search software at Xerox PARC, Apple and Excite, joined Yahoo! in 2006 ([William Terdoslavich](#terdoslavich-2016)) and the data company Cloudera in 2009, and chaired the [Apache Software Foundation](https://www.apache.org/) from 2010 to 2013.

---

## Search

**[Lucene](https://en.wikipedia.org/wiki/Apache_Lucene)** is a library for searching text, which programmers build into their own programs. Like the index of a book, it lists for each word the texts in which it occurs (an *inverted index*). He wrote it [in his spare time](#apache-lucene) in 1997–98 and released it as open source in 2000 ([Terdoslavich](#terdoslavich-2016)); the search servers Solr and Elasticsearch are built on it.

**[Nutch](https://en.wikipedia.org/wiki/Apache_Nutch)**, begun with Mike Cafarella in 2002, was a search engine for the web, built on Lucene, that anyone could read and run. People depend on search engines to find their way on the web, they wrote, yet the workings are secret; they hoped that open code would let everyone see how results are ranked ([Cafarella and Cutting](#cafarella-2004), 2004).

**Scatter/Gather** is a way of browsing a large collection: the computer sorts the texts into groups, the reader picks some, and these are sorted again (with David Karger, Jan Pedersen and John Tukey, [1992](#cutting-1992)).

---

## Data

**[Hadoop](https://en.wikipedia.org/wiki/Apache_Hadoop)** (2006), made with Cafarella, is a system that stores and processes very large amounts of data, "big data", on many ordinary computers at once. Files are cut into blocks spread over the machines, the program is sent to where the data are, and a failing machine is expected and made good. It grew out of Nutch, which could not cope with the whole web ([Terdoslavich](#terdoslavich-2016)), and follows two papers by Google, on its [file system](#ghemawat-2003) and on [MapReduce](#dean-2004).

**[Avro](/positioning/subjects/a/avro/)**, written with Sharad Agarwal and proposed in 2009 as part of Hadoop, is a format for storing data and passing them between programs. The description of the data, the *schema*, travels with them, so that a program can read a file without code made for it beforehand ([2009a](#cutting-2009); [2009b](#cutting-2009b)).

---

## References

- <span id="apache-lucene"></span>**Apache Software Foundation** (n.d.). [Who we are](https://svn.apache.org/repos/asf/lucene/java/tags/lucene_1_4_1/docs/whoweare.html). Lucene project page.
- <span id="cafarella-2004"></span>**[Cafarella, Mike](https://en.wikipedia.org/wiki/Mike_Cafarella)** and Doug Cutting (2004). [Building Nutch: open source search](https://doi.org/10.1145/988392.988408). *ACM Queue* 2(2): 54–61. Open copy: [University of Michigan](https://web.eecs.umich.edu/~michjc/papers/cutting.pdf).
- <span id="cutting-1992"></span>**Cutting, Douglass R.**, David R. Karger, Jan O. Pedersen and John W. Tukey (1992). [Scatter/Gather: a cluster-based approach to browsing large document collections](https://doi.org/10.1145/133160.133214). In *Proceedings of the 15th Annual International ACM SIGIR Conference on Research and Development in Information Retrieval*, 318–329. New York: ACM.
- <span id="cutting-2009"></span>**Cutting, Doug** (2009a). [[PROPOSAL] new subproject: Avro](https://www.mail-archive.com/general@hadoop.apache.org/msg00146.html). Hadoop general mailing list, 2 April 2009.
- <span id="cutting-2009b"></span>**Cutting, Doug** (2009b). [Message on Avro and generated code](https://www.mail-archive.com/general@hadoop.apache.org/msg00150.html). Hadoop general mailing list, 3 April 2009.
- <span id="dean-2004"></span>**Dean, Jeffrey** and Sanjay Ghemawat (2004). [MapReduce: simplified data processing on large clusters](https://www.usenix.org/legacy/event/osdi04/tech/full_papers/dean/dean.pdf). In *Proceedings of the 6th Symposium on Operating Systems Design and Implementation (OSDI '04)*, 137–150. San Francisco: USENIX Association.
- <span id="ghemawat-2003"></span>**Ghemawat, Sanjay**, Howard Gobioff and Shun-Tak Leung (2003). [The Google file system](https://doi.org/10.1145/945445.945450). In *Proceedings of the 19th ACM Symposium on Operating Systems Principles (SOSP '03)*, 29–43. New York: ACM.
- <span id="terdoslavich-2016"></span>**Terdoslavich, William** (2016). [Hadoop at 10: Doug Cutting on making big data work](https://www.informationweek.com/software-services/hadoop-at-10-doug-cutting-on-making-big-data-work). *InformationWeek*.
