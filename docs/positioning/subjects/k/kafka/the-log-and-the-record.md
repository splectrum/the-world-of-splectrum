---
layout: default
lastmod: 2026-12-24
title: "The log and the record"
description: "Kafka's commit log: records, topics and partitions, pull-based reading and replay, retention, delivery guarantees, and whether a log is a database."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Kafka](/positioning/subjects/k/kafka/) > The log and the record

# The log and the record

[Kafka](/positioning/subjects/k/kafka/) keeps what has happened in a **log** (*commit log*), an *append-only* list to which records are added at the end and in which nothing is changed. A table of balances says how much each person has now; a log says that Alice paid Bob 200 dollars at such a time. The table can be worked out from the log, but not the log from the table.

---

## Records, topics and partitions

One entry is a **record**, also called an *event* or a *message*, with these parts ([documentation](#kafka-docs)):

- **Key**: whom or what it is about.
- **Value**: what happened. To Kafka it is only a row of bytes.
- **Timestamp**: when it was made, or added to the log.
- **Headers**: further notes, if any.
- **Offset**: its number in the log, given by Kafka and never changed.

Records of one sort belong to a **topic**, such as all payments, and a topic is divided into **partitions**, which can lie on different machines. Order is guaranteed only within a partition. Records with the same key go to the same one, so that all about Alice stays in order, though a key may move if partitions are added later. See [distribution and durability](/positioning/subjects/k/kafka/distribution-and-durability/).

---

## Producers, consumers and replay

**Producers** write records and **consumers** read them. Reading does not remove a record: each consumer *pulls* records when ready and keeps its own offset, so that several can read the same log for different purposes, and one can go back and **replay** it, for instance after mending a fault in a program. This sets Kafka apart from a queue, in which each message is served once; since version 4.2 it can also be used that way, with **share groups**.

---

## Retention and compaction

Records are kept as long as one sets, by default seven days. With **compaction** at least the latest value for every key is kept: of a user's three changes of address only the last is needed.

---

## Delivery guarantees

If a consumer fails in mid-work, reading the last record again may do something twice, and skipping it may lose it. By default Kafka delivers **at least once**. Within Kafka, **transactions** can make a number of steps happen wholly or not at all, so that each record counts **exactly once**; where another system takes part, that system must help.

---

## The log as a unifying abstraction

[Jay Kreps](/positioning/persons/k/kreps/), one of those who made Kafka, holds that one simple structure, the **commit log**, underlies databases, the copying of data between machines and the passing of data between systems ([2013](#kreps-2013)). Machines that start alike, follow the same fixed rules and receive the same input in the same order end up alike (**state machine replication**; [2013](#kreps-2013)). In the same way, he argues, all the systems of a company can read one log, each at its own speed, instead of each being joined to each (**data integration**; [2013](#kreps-2013); [2014](#kreps-2014)). Keeping the events themselves as the record is called **event sourcing**: a table says that a ship is in Hong Kong, the log also that it came from San Francisco ([Martin Fowler](#fowler-event-sourcing), 2005).

---

## Log and database

Kreps holds that it is quite reasonable to keep data in Kafka for good, though it will probably not replace all databases, which are mostly there to answer questions ([2017](#kreps-2017)). [Arjun Narayan and George Fraser](#narayan-fraser) (2020) object that Kafka should not be the only store. A shop has one piece left and two people order it at almost the same moment: both orders enter the log and both are accepted, because the list of stock lags behind, where a database can make one wait or refuse it. They advise putting a database in front, and writing to the log what it has decided. Kreps led a company that sells software around Kafka, and the two critics each led a company that sold software for data.

---

## References

- <span id="kafka-docs"></span>**Apache Software Foundation** (n.d.). [Apache Kafka documentation](https://kafka.apache.org/documentation/).
- <span id="fowler-event-sourcing"></span>**Fowler, Martin** (2005). [Event sourcing](https://martinfowler.com/eaaDev/EventSourcing.html). 12 December 2005.
- <span id="kreps-2013"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2013). [The log: what every software engineer should know about real-time data's unifying abstraction](https://web.archive.org/web/20260612105408/https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying). LinkedIn Engineering blog, 16 December 2013 (linked: archived copy).
- <span id="kreps-2014"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2014). *I Heart Logs: Event Data, Stream Processing, and Data Integration*. Sebastopol, CA: O'Reilly Media.
- <span id="kreps-2017"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2017). [It's okay to store data in Kafka](https://www.confluent.io/blog/okay-store-data-apache-kafka/). Confluent blog, 15 September 2017.
- <span id="narayan-fraser"></span>**Narayan, Arjun** and George Fraser (2020). [Kafka is not a database](https://web.archive.org/web/20211219124133/https://materialize.com/kafka-is-not-a-database/). Materialize blog, 8 December 2020 (linked: archived copy, 19 December 2021).
