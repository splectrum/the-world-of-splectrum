---
layout: default
lastmod: 2026-12-25
title: "Apache Avro"
description: "Apache Avro, a data serialization system: schemas defined in JSON, compact binary encoding, and the schema carried with the data, with no generated code."
index_name: "Avro"
field: "data serialization, software engineering"
summary: "Apache Avro is a system for data serialization: it turns data into bytes to be stored or sent, and handles calls between programs over a network. Doug Cutting and Sharad Agarwal created it for Hadoop, and it is now most visibly used with Kafka. Its schemas are written in JSON, its data are encoded in a compact binary form, and the schema is kept with the data, so that a program needs no code generated beforehand and can reconcile the schema the data was written with against the one it expects."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Apache Avro

# Apache Avro

{% include subject-summary.html %}

A *schema* describes the form of the data: which fields there are and of what type. The current release is [1.12.2](https://avro.apache.org/blog/releases/) (August 2026); the canonical reference is the [Avro specification](#avro-spec).

## Design philosophy

Four choices set Avro apart from the binary serialization formats it grew up beside, [Apache Thrift](https://en.wikipedia.org/wiki/Apache_Thrift) and [Protocol Buffers](https://en.wikipedia.org/wiki/Protocol_Buffers):

- **The schema travels with the data.** An Avro [object container file](/positioning/subjects/a/avro/protocols-and-containers/) embeds the writer's schema in its header; in remote calls, client and server make sure in a handshake that each has the other's protocol, with its schemas. The bytes cannot be read without the schema.
- **Code generation is not required.** Thrift and Protocol Buffers lean on classes generated from a schema and compiled into the program. Avro can do this too, but its native mode is dynamic: a schema read at runtime is enough to read or write conforming data. This suits dynamic languages and systems where schemas are discovered at run time.
- **No field tags in the data.** Protocol Buffers tag every field with a number that must stay stable across versions. Avro writes field values in schema order with nothing between them — no tags, no names, no delimiters. Fields are matched by name at read time, not by position or number in the stream.
- **Compactness.** With no tags or field names in the payload and integers written in a variable-length encoding, the encoded form is small. The schema, held once per file or once per connection, carries the structure the bytes omit.

## Origin

Avro was created by [Doug Cutting](/positioning/persons/c/cutting/) and Sharad Agarwal. Cutting had already written [Lucene](https://en.wikipedia.org/wiki/Apache_Lucene) and, with Mike Cafarella, [Hadoop](https://en.wikipedia.org/wiki/Apache_Hadoop). The format was proposed as a Hadoop sub-project in 2009. Hadoop needed a serialization format and a wire protocol for moving data between processes written in different languages, and the existing options required code generation and stable field tags that sat awkwardly with Hadoop's dynamic, multi-language environment. Avro's answer was to keep the schema with the data and resolve differences at read time. It graduated to a top-level [Apache](https://www.apache.org/) project in May 2010 and is now used well beyond its origin — most visibly in the [Apache Kafka](/positioning/subjects/k/kafka/) ecosystem, in [Apache Spark](https://en.wikipedia.org/wiki/Apache_Spark), and across data lakes and pipelines where schemas change over time. [Martin Kleppmann](/positioning/persons/k/kleppmann/) explains how readers cope with such change in [a post of 2012](#kleppmann-2012) and in [*Designing Data-Intensive Applications*](#kleppmann-2017) (first edition, ch. 4).

## Pages

- [Schemas and encoding](/positioning/subjects/a/avro/schemas-and-encoding/) — schemas defined in JSON, the primitive and complex type system, and the binary and JSON encodings.
- [Schema resolution](/positioning/subjects/a/avro/schema-resolution/) — the writer's-schema / reader's-schema model, matching by name, defaults and aliases, type promotion, and the schema evolution this enables.
- [Protocols and containers](/positioning/subjects/a/avro/protocols-and-containers/) — object container files, the RPC protocol layer and its handshake, and logical types layered over the base types.
- [Implementations and use](/positioning/subjects/a/avro/ecosystem/) — implementations across languages, the Confluent Schema Registry as a major user, and where Avro is used in practice.

## References

- <span id="avro-spec"></span>**Apache Software Foundation** (n.d.). [Apache Avro specification](https://avro.apache.org/docs/++version++/specification/). Apache Avro documentation.
- <span id="kleppmann-2012"></span>**[Kleppmann, Martin](/positioning/persons/k/kleppmann/)** (2012). [Schema evolution in Avro, Protocol Buffers and Thrift](https://martin.kleppmann.com/2012/12/05/schema-evolution-in-avro-protocol-buffers-thrift.html). Blog post, 5 December 2012.
- <span id="kleppmann-2017"></span>**[Kleppmann, Martin](/positioning/persons/k/kleppmann/)** (2017). *Designing Data-Intensive Applications*. Sebastopol, CA: O'Reilly Media. Second edition, with Chris Riccomini, 2026 ([publisher's page](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/)).
