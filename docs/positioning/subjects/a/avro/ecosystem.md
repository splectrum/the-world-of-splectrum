---
layout: default
lastmod: 2026-12-31
title: "Avro Implementations and Use"
description: "The languages in which Avro can be used, its place in Hadoop and Apache Kafka, and the schema registry that keeps the schemas and checks changes."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Avro](/positioning/subjects/a/avro/) > Avro Implementations and Use

# Avro Implementations and Use

Avro is a specification, and programs in many languages carry it out. They read the same [schemas](/positioning/subjects/a/avro/schemas-and-encoding/) and follow the same rules, so that data written in one language can be read in another. Avro is used above all where data is kept longer than the programs that wrote it, and passes between many of them.

---

## Implementations

**Languages.** The Apache project publishes [implementations](#avro-docs) for Java, C, C++, C#, Python, Ruby, Perl, PHP, Rust and JavaScript. The one for [Rust](https://crates.io/crates/apache-avro) is now kept in a repository of its own. Others come from outside. For JavaScript there is [`avsc`](https://github.com/mtth/avsc) beside the official [`avro-js`](https://www.npmjs.com/package/avro-js). For other languages, among them Go, Scala, Haskell and Elixir, there are only outside implementations.

---

## Use

**Avro and Hadoop.** Avro was made for the files of Hadoop, where one file may hold millions of records with the same schema, and may be read years later by a program in another language. Systems for processing large amounts of data that came after it, such as [Apache Spark](https://en.wikipedia.org/wiki/Apache_Spark), read and write Avro files too.

**Avro and Kafka.** In [Apache Kafka](/positioning/subjects/k/kafka/) programs exchange single messages, and many programs may read the same message long after it was written. What works for a file, a schema at its head, does not work for them. The usual answer there is a server that keeps the schemas.

**The schema registry.** The best known such server is the [Schema Registry](#confluent-sr) of the company Confluent. It gives each schema a number. A message begins with one byte for the version of the format and four for this number, and then follows the data. The reader asks the registry for the schema and keeps it. In a newer form the message carries only the data, and a longer identifier of the schema stands in its header. The registry has its own format for this and does not use the [single-object encoding](/positioning/subjects/a/avro/protocols-and-containers/) of the Avro specification. Besides Avro it also takes Protocol Buffers and JSON Schema.

**Checks before writing.** The registry can also refuse a new schema that would break what others rely on. One chooses which kind of [compatibility](/positioning/subjects/a/avro/schema-resolution/) it must have. The default is *backward*: whoever has the new schema must be able to read the data written with the last one. A mistake is then found when the schema is registered, and not when a reader fails.

---

## References

- <span id="avro-docs"></span>**Apache Software Foundation** (n.d.). [Apache Avro documentation](https://avro.apache.org/docs/); [downloads](https://avro.apache.org/project/download/).
- <span id="confluent-sr"></span>**Confluent** (n.d.). [Schema Registry documentation](https://docs.confluent.io/platform/current/schema-registry/index.html). Confluent Platform documentation.
