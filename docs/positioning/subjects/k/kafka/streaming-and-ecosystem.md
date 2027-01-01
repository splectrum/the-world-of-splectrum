---
layout: default
lastmod: 2026-12-31
title: "Stream Processing with Kafka"
description: "Stream processing with Kafka: batch and stream, event time and windows, stream and table, Kafka Streams and Connect, and programs from others."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Kafka](/positioning/subjects/k/kafka/) > Stream processing with Kafka

# Stream Processing with Kafka

A shop can count its orders once a day, after closing. It can also keep the count up to date with every order that comes in. The second is called *stream processing*, since the orders are taken as a stream that never ends. What becomes different when the data is never complete, and with which programs is this done around Kafka?

---

## Working on a stream

**Batch and stream.** A program that works on a *batch* begins when all the data is there. One that works on a *stream* has to give an answer although more is still to come. [Jay Kreps](/positioning/persons/k/kreps/) takes the stream for the more general case: a day's batch is a stream cut into pieces of one day ([2013](#kreps-2013)). A well-built stream system can do all that a batch system does, argues [Tyler Akidau](#akidau-2015) (2015).

**One program or two.** Many firms had two programs for the same count: a quick one on the stream, and a slow and exact one every night. Both had to be kept in step. This is the *Lambda architecture* of [Nathan Marz](#marz-2011) (2011). If the records stay in the log, one program will do, wrote [Kreps](#kreps-2014b) (2014). When it changes, one lets the new version read from the beginning, and goes over to it once it has caught up. This is the *Kappa architecture*.

**Event time.** Someone buys something on a phone that has no connection, and the order arrives three hours later. To which hour does it belong? The time at which it happened (*event time*) is not the time at which the program sees it (*processing time*).

**Window.** One cannot add up a stream that never ends. So one counts by the hour or by the day (a *window*). For orders that come late one has to decide how long to wait for them. Whoever waits long gets a better count, but later.

**Stream and table.** If one carries out all changes in a stream one after the other, one gets a table of how things stand. If one writes down each change of a table, one gets a stream. So each can be made from the other (*stream–table duality*; [documentation](#kafka-streams-docs)). A program can keep its counts in a table and write the changes to Kafka. If its machine fails, another one can build the table again.

---

## Programs that come with Kafka

**Kafka Streams.** [Kafka Streams](#kafka-streams-docs) is a library, a set of ready-made parts for programmers. With it a program can pick out records, count them by window, and join two streams, such as orders with payments. It runs as part of one's own program and needs no further servers.

**Kafka Connect.** Data has to get into Kafka, from a database for instance, and out again, into a search engine. [Kafka Connect](#kafka-docs) does this with *connectors*. For many systems there is one ready to use, and for others one has to be written.

---

## Programs around Kafka

**Schema registry.** Kafka does not know what the bytes in a record mean. Confluent's [Schema Registry](#confluent-sr) keeps the description of their form, the *schema*, for writers and readers. It takes Avro, Protocol Buffers and JSON Schema. How it works is told under [Avro Implementations and Use](/positioning/subjects/a/avro/ecosystem/).

**Stream processors.** [Samza](https://samza.apache.org/), which also comes from LinkedIn, and [Flink](https://flink.apache.org/) are systems of their own for working on streams, and can read from Kafka and write to it. [ksqlDB](https://github.com/confluentinc/ksql), from Confluent, lets one put questions to a stream in the manner of a database.

---

## References

- <span id="akidau-2015"></span>**Akidau, Tyler** (2015). [Streaming 101: the world beyond batch](https://www.oreilly.com/radar/the-world-beyond-batch-streaming-101/). *O'Reilly Radar*, 5 August 2015.
- <span id="kafka-docs"></span>**Apache Software Foundation** (n.d.). [Apache Kafka documentation](https://kafka.apache.org/documentation/).
- <span id="kafka-streams-docs"></span>**Apache Software Foundation** (n.d.). [Kafka Streams](https://kafka.apache.org/documentation/streams/). Apache Kafka documentation.
- <span id="confluent-sr"></span>**Confluent** (n.d.). [Schema Registry documentation](https://docs.confluent.io/platform/current/schema-registry/index.html). Confluent Platform documentation.
- <span id="kreps-2013"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2013). [The log: what every software engineer should know about real-time data's unifying abstraction](https://web.archive.org/web/20260612105408/https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying). LinkedIn Engineering blog, 16 December 2013 (linked: archived copy).
- <span id="kreps-2014b"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2014). [Questioning the Lambda Architecture](https://www.oreilly.com/radar/questioning-the-lambda-architecture/). *O'Reilly Radar*, 2 July 2014.
- <span id="marz-2011"></span>**Marz, Nathan** (2011). [How to beat the CAP theorem](http://nathanmarz.com/blog/how-to-beat-the-cap-theorem.html). Blog post, 13 October 2011.
