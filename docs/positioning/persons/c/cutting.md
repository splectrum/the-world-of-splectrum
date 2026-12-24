---
layout: default
lastmod: 2026-05-29
title: "Doug Cutting (1961–)"
description: "American software engineer who created the open-source projects Lucene, Nutch, Hadoop and Avro, the infrastructure of text search and big-data processing."
summary: 'An American software engineer who chaired the Apache Software Foundation from 2010. Known for the open-source projects he created or co-created: the Lucene search library, the Nutch web crawler, Hadoop for distributed storage and processing of large datasets, and the Avro serialization system.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Cutting

# Doug Cutting (1961–)

[Doug Cutting](https://en.wikipedia.org/wiki/Doug_Cutting), the American software engineer who created [Lucene](https://en.wikipedia.org/wiki/Apache_Lucene) and [Hadoop](https://en.wikipedia.org/wiki/Apache_Hadoop), was born Douglass Read Cutting on 19 August 1961; he earned a B.A. from Stanford University in 1985. His early career ran through research and industry search work — Xerox PARC, where he worked on the [Scatter/Gather](#cutting-1992) document-clustering algorithm; Apple, where he was a primary author of the V-Twin text-search framework; and the search engine company Excite, where he was a chief designer. He later led the Hadoop project full-time at Yahoo!, and subsequently joined the data company Cloudera as its Chief Architect. He was elected to the board of directors of the [Apache Software Foundation](https://www.apache.org/) in 2009 and served as its chairman from 2010.

---

## Lucene

Lucene is a high-performance text search and indexing library, written in Java and first released by Cutting in 1999. Rather than a finished search application, it is a library: it provides the indexing structures and query machinery on which search features can be built. It became a top-level Apache project and the foundation of a large ecosystem, including the search servers Solr and Elasticsearch. Lucene established the pattern Cutting's later work would follow — a focused, reusable component released as open source.

---

## Nutch and Hadoop

[Nutch](https://en.wikipedia.org/wiki/Apache_Nutch), begun with [Mike Cafarella](https://en.wikipedia.org/wiki/Mike_Cafarella) around 2002, was an open-source web crawler and search engine built on Lucene. Its ambition — to index the web — ran into the problem of scale: storing and processing data across many machines reliably. Google's published papers on its [distributed file system](#ghemawat-2003) (2003) and on [MapReduce](#dean-2004) (2004) described an approach, and Cutting and Cafarella implemented their own version of these ideas within Nutch.

That distributed-computing layer grew into a project of its own: Hadoop, a framework for distributed storage and batch processing of very large datasets across clusters of commodity hardware. The name came from Cutting's young son's yellow toy elephant. Developed full-time at Yahoo! and released through Apache, Hadoop became, for roughly a decade, the central platform of the "big data" era — the substrate beneath a wide ecosystem of data tools.

---

## Avro

Avro grew from Hadoop's need to serialize data and to move it between processes written in different languages. Cutting proposed it as a Hadoop sub-project in 2009. Its design choice — to carry the schema with the data and resolve schema differences at read time, rather than relying on generated code and stable field tags — suited Hadoop's dynamic, multi-language setting. The [Apache Avro subject pages](/positioning/subjects/a/avro/) carry the full treatment of the system itself.

---

## References

- <span id="cutting-1992"></span>**Cutting, Douglass R.**, David R. Karger, Jan O. Pedersen and John W. Tukey (1992). [Scatter/Gather: a cluster-based approach to browsing large document collections](https://doi.org/10.1145/133160.133214). In *Proceedings of the 15th Annual International ACM SIGIR Conference on Research and Development in Information Retrieval*, 318–329. New York: ACM.
- <span id="dean-2004"></span>**Dean, Jeffrey** and Sanjay Ghemawat (2004). [MapReduce: simplified data processing on large clusters](https://www.usenix.org/legacy/event/osdi04/tech/full_papers/dean/dean.pdf). In *Proceedings of the 6th Symposium on Operating Systems Design and Implementation (OSDI '04)*, 137–150. San Francisco: USENIX Association.
- <span id="ghemawat-2003"></span>**Ghemawat, Sanjay**, Howard Gobioff and Shun-Tak Leung (2003). [The Google file system](https://doi.org/10.1145/945445.945450). In *Proceedings of the 19th ACM Symposium on Operating Systems Principles (SOSP '03)*, 29–43. New York: ACM.
