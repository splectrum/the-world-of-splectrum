---
layout: default
lastmod: 2026-12-31
title: "Apache Kafka"
description: "Apache Kafka, a system for passing on events: the log, several machines and their copies, streams of data, and the limits of the design."
index_name: "Kafka"
field: "event streaming, software engineering"
summary: "Apache Kafka is a system for moving and storing streams of events: programs write records to a lasting log, and others read them from it, each keeping its own place."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Apache Kafka

# Apache Kafka

{% include subject-summary.html %}

In a web shop somebody places an order. The warehouse has to know, and so do the accounts, the program that sends the e-mails, and next week perhaps a program that nobody has thought of yet. Apache Kafka is a system for passing on such news. Programs send it a record of each thing that happens (an *event*). Kafka keeps the records in the order in which they come, and every other program reads them when it wants to.

It was built around 2010 at [LinkedIn](https://en.wikipedia.org/wiki/LinkedIn) by [Jay Kreps](/positioning/persons/k/kreps/), [Neha Narkhede](/positioning/persons/n/narkhede/) and [Jun Rao](/positioning/persons/r/rao/) ([2011](#kreps-2011)), and has been open source since 2011. It belongs to the [Apache Software Foundation](https://www.apache.org/), where changes are proposed in public and voted on. Confluent, a company that the three founded in 2014 and that sells software and services around Kafka, was bought by IBM in March 2026 ([IBM](#ibm-2026)). The current release is [4.4](#kafka-4-4) (October 2026), and the [Kafka documentation](#kafka-docs) is the authority on how it works.

---

## The design and its use

**Lines between systems.** At LinkedIn every system needed data from many others. If each is joined to each in both directions, ten systems need ninety lines, and every new one adds more. To make the data of each system available to all the others is called *data integration*. Kafka's answer is one log in the middle, to which each system needs only one line ([Kreps](#kreps-2013), 2013).

**[The Kafka log](/positioning/subjects/k/kafka/the-log-and-the-record/).** Kafka adds each record at the end of a list, a *log*, and changes nothing that stands there. Reading takes nothing away. So many programs can read the same records, each at its own speed, and a program can go back and read them again. How often a record counts if something fails is a question of *delivery guarantees*. Whether one can keep all one's data in this way, as *event sourcing* does, is disputed.

**[A distributed system](/positioning/subjects/k/kafka/distribution-and-durability/).** One machine can hold and serve only so much, and it can fail. Kafka divides its logs over several machines and keeps copies. One can choose how sure to be that nothing gets lost, at a price in speed. The machines are called *brokers*, the keeping of copies *replication*, and the programs that share the reading a *consumer group*.

**[Stream processing](/positioning/subjects/k/kafka/streaming-and-ecosystem/).** The records can also be worked on while they come in: counted, sorted, joined with others. Kafka comes with programs for this, and with others for moving data in and out. What is difficult about it is that a stream never ends, and that some records come late (*event time* and *windows*).

**Uses.** The [project](#kafka-intro) names, among others, payments and orders as they come in, the tracking of lorries and parcels, readings from machines and from patients in hospital, and the joining of the parts of a large company. It compares the passing on of events with the central nervous system of the body.

**Predecessors.** Databases have long kept a log of their changes, and *messaging systems* pass data between programs. In most of these a message is taken away once it has been delivered. Kafka joined the two: a messaging system that keeps a log ([Kreps, Narkhede and Rao](#kreps-2011), 2011).

**Licences.** Kafka itself may be used, changed and sold by anyone. Some of the programs around it that come from Confluent, such as its registry of schemas, have been under another licence since 2018 ([Kreps](#kreps-2018), 2018). One may use and change them, but not offer them as a service that competes with Confluent's own. Confluent itself therefore calls them *source-available* and not open source ([Confluent](#confluent-licence)).

---

## Limits of the design

**Running it.** Kafka is a system of several machines that has to be looked after. A machine that is added gets no old data by itself, for instance, and somebody has to move some to it. LinkedIn wrote in [2025](#linkedin-2025) that Kafka had become more and more difficult to enlarge and to run there, with some ten thousand machines, and that it was moving to a system of its own.

**Distance.** The copies are meant to stand close together. For places far apart one runs a Kafka in each, and copies the records from one to the other (*geo-replication*).

**The cost of copies.** In the cloud the copies often stand in separate data centres of one region, and one pays for the traffic between them. Old records can already be [moved to cheaper storage](/positioning/subjects/k/kafka/distribution-and-durability/#speed-and-storage). A plan to keep all records there, so that Kafka's machines need not copy them to each other, was [accepted in principle](#kip-1150) in 2026 and has not been built yet.

---

## Other systems of this kind

[Pulsar](https://pulsar.apache.org/docs/next/concepts-architecture-overview/) also keeps a log, but stores it on other machines than those that serve it. [Redpanda](https://docs.redpanda.com/streaming/current/get-started/architecture/) can be used by the same programs as Kafka and is built differently inside. [Kinesis](https://docs.aws.amazon.com/streams/latest/dev/key-concepts.html) is such a log, offered by Amazon as a service.

---

## References

- <span id="kafka-4-4"></span>**Apache Software Foundation** (2026). [Apache Kafka 4.4.0 release announcement](https://kafka.apache.org/blog/2026/10/22/apache-kafka-4.4.0-release-announcement/). 22 October 2026.
- <span id="kafka-docs"></span>**Apache Software Foundation** (n.d.). [Apache Kafka documentation](https://kafka.apache.org/documentation/).
- <span id="kafka-intro"></span>**Apache Software Foundation** (n.d.). [Introduction](https://kafka.apache.org/intro/). Apache Kafka documentation.
- <span id="confluent-licence"></span>**Confluent** (n.d.). [Confluent Community License FAQ](https://www.confluent.io/confluent-community-license-faq/). Confluent website.
- <span id="kip-1150"></span>**Harris, Greg** and others (2026). [KIP-1150: diskless topics](https://cwiki.apache.org/confluence/display/KAFKA/KIP-1150%3A+Diskless+Topics). Kafka Improvement Proposal, accepted in principle, March 2026.
- <span id="ibm-2026"></span>**IBM** (2026). [IBM completes acquisition of Confluent](https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents). News release, 17 March 2026.
- <span id="linkedin-2025"></span>**Karaman, Onur** and Xiongqi Wu (2025). [Introducing Northguard and Xinfra: scalable log storage at LinkedIn](https://www.linkedin.com/blog/engineering/infrastructure/introducing-northguard-and-xinfra). LinkedIn Engineering blog, 25 June 2025.
- <span id="kreps-2011"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)**, [Neha Narkhede](/positioning/persons/n/narkhede/) and [Jun Rao](/positioning/persons/r/rao/) (2011). [Kafka: a distributed messaging system for log processing](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf). *NetDB '11*, Athens.
- <span id="kreps-2013"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2013). [The log: what every software engineer should know about real-time data's unifying abstraction](https://web.archive.org/web/20260612105408/https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying). LinkedIn Engineering blog, 16 December 2013 (linked: archived copy).
- <span id="kreps-2018"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2018). [License changes for Confluent Platform](https://www.confluent.io/blog/license-changes-confluent-platform/). Confluent blog, 14 December 2018.
