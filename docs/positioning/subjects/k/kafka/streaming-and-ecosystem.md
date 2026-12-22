---
layout: default
lastmod: 2026-05-29
title: "Streaming and ecosystem"
description: "The Apache Kafka ecosystem: Kafka Streams, Kafka Connect, Confluent's Schema Registry, and the event-sourcing and stream-table patterns it anchors."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Kafka](/positioning/subjects/k/kafka/) > Streaming and ecosystem

# Streaming and ecosystem

Around the core log, Kafka grew a platform for working with streams.

- **Kafka Streams** — a [library for stream processing](#kafka-streams-docs): filtering, mapping, aggregation, windowing, and joins over topics, with local state (backed by [RocksDB](https://en.wikipedia.org/wiki/RocksDB)). It treats a stream and a table as two views of the same log (the **stream–table duality**).
- **Kafka Connect** — a [framework](#kafka-docs) for moving data between Kafka and external systems (databases, stores, services) through reusable connectors, without bespoke code.
- **Confluent** — the company founded by Kafka's creators in 2014. Its ecosystem adds, among other things, the [**Schema Registry**](#confluent-sr) — which made [Apache Avro](/positioning/subjects/a/avro/) a common payload format for Kafka — and a managed cloud service.

## Patterns

Kafka is the backbone of event-driven architectures, of **event sourcing** (the log as the system of record), and of stream–table processing — what [Martin Kleppmann](#kleppmann-2015) called "turning the database inside out": exposing the change log that databases keep internally and building systems around it.

## Adoption

Kafka is widely used as the central nervous system for data in large organisations — moving operational events, metrics, and logs between services, and feeding analytics and stream processing.

## References

- <span id="kafka-docs"></span>**Apache Software Foundation** (n.d.). [Apache Kafka documentation](https://kafka.apache.org/documentation/).
- <span id="kafka-streams-docs"></span>**Apache Software Foundation** (n.d.). [Kafka Streams](https://kafka.apache.org/documentation/streams/). Apache Kafka documentation.
- <span id="confluent-sr"></span>**Confluent** (n.d.). [Schema Registry documentation](https://docs.confluent.io/platform/current/schema-registry/index.html). Confluent Platform documentation.
- <span id="kleppmann-2015"></span>**[Kleppmann, Martin](/positioning/persons/k/kleppmann/)** (2015). [Turning the database inside-out with Apache Samza](https://martin.kleppmann.com/2015/03/04/turning-the-database-inside-out.html). Blog post, 4 March 2015; transcript of a talk at Strange Loop 2014.
