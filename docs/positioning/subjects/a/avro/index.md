---
layout: default
lastmod: 2026-12-31
title: "Apache Avro"
description: "Apache Avro turns data into compact bytes and keeps the schema with them: how it differs from similar systems, its limits, and how it works."
index_name: "Avro"
field: "data serialization, software engineering"
summary: "Apache Avro is a system for turning data into compact bytes, to be stored or sent between programs. The description of the data's form, the *schema*, is kept with the data."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Apache Avro

# Apache Avro

{% include subject-summary.html %}

A program that stores data or sends it to another program has to turn it into a row of bytes, and the reader has to know what the bytes mean. Turning data into bytes is called *serialization*. Apache Avro does this with a *schema*, which says which fields there are and of what type. The schema is kept with the data.

[Doug Cutting](/positioning/persons/c/cutting/) and Sharad Agarwal wrote Avro, and Cutting [proposed it](#cutting-2009) in 2009 as a part of [Hadoop](https://en.wikipedia.org/wiki/Apache_Hadoop), a system for storing and processing large amounts of data on many machines. Since May 2010 it has been a project of its own at the [Apache Software Foundation](https://www.apache.org/). The current release is [1.12.2](https://avro.apache.org/blog/releases/) (August 2026), and the [Avro specification](#avro-spec) is the authority on how it works.

---

## The schema and the data

**Untagged data.** Similar systems, such as [Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers) and [Apache Thrift](https://en.wikipedia.org/wiki/Apache_Thrift), give each field a number and write it beside the value. Avro writes the values one after another, without field numbers. This keeps the data small, but nobody can read it without the schema with which it was written.

**Code generation.** The other two usually have a tool write program code from the schema. An Avro program can read the schema while it runs, and so it can handle data whose form was not known when the program was written. Generating code is possible too, as an option.

**The limits of the design** follow from the same choice. A reader needs the exact schema of the writer, and so the schemas have to be stored and handed out somewhere ([Martin Kleppmann](#kleppmann-2012), 2012). For a large file this costs next to nothing, since the schema stands once at its head. For a single small message it would cost too much, and [another way](/positioning/subjects/a/avro/protocols-and-containers/) is needed. Avro also writes record after record. A query that needs only one field of each has to pass over the others, and for this there are formats that store the data by column, such as [Parquet](#parquet).

---

## How it works

- **[Avro Schemas and Encoding](/positioning/subjects/a/avro/schemas-and-encoding/)**: how a schema is written, which types there are, and how values become bytes.
- **[Avro Schema Resolution](/positioning/subjects/a/avro/schema-resolution/)**: how a program reads data that was written with an older or newer schema than its own, and which changes to a schema are safe.
- **[Avro Files, Messages and Remote Calls](/positioning/subjects/a/avro/protocols-and-containers/)**: how the schema goes along with the data in a file, in a single message and in a call from one program to another.
- **[Avro Implementations and Use](/positioning/subjects/a/avro/ecosystem/)**: the languages in which Avro can be used, and its use with Apache Kafka, where a registry keeps the schemas.

---

## References

- <span id="avro-spec"></span>**Apache Software Foundation** (n.d.). [Apache Avro specification](https://avro.apache.org/docs/++version++/specification/). Apache Avro documentation.
- <span id="parquet"></span>**Apache Software Foundation** (n.d.). [Apache Parquet: overview](https://parquet.apache.org/docs/overview/). Apache Parquet documentation.
- <span id="cutting-2009"></span>**[Cutting, Doug](/positioning/persons/c/cutting/)** (2009). [[PROPOSAL] new subproject: Avro](https://www.mail-archive.com/general@hadoop.apache.org/msg00146.html). Hadoop general mailing list, 2 April 2009.
- <span id="kleppmann-2012"></span>**[Kleppmann, Martin](/positioning/persons/k/kleppmann/)** (2012). [Schema evolution in Avro, Protocol Buffers and Thrift](https://martin.kleppmann.com/2012/12/05/schema-evolution-in-avro-protocol-buffers-thrift.html). Blog post, 5 December 2012.
