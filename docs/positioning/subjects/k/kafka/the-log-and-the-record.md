---
layout: default
lastmod: 2026-12-31
title: "The Kafka Log"
description: "The Kafka log: records, topics and partitions, reading and replay, how often a record counts, event sourcing, and whether a log is enough."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Kafka](/positioning/subjects/k/kafka/) > The Kafka log

# The Kafka Log

A list of balances says how much each person has now. A list of payments says that Alice paid Bob 200 dollars at such a time. From a complete list of payments one can work out the balances, but not the payments from the balances. Kafka keeps lists of the second kind. Such a list, to which one only adds at the end, is called a *log*. What stands in it, how is it read, and what is it good for?

---

## What stands in the log

**Record.** One entry is a *record*, also called an *event* or a *message*. It has a *value*, which says what happened, and a time. It can also have a *key*, which says whom or what it is about, such as Alice's account. Kafka does not look into the value, which to it is only a row of bytes. The programs that write and read have to agree on what it means, as told under [Avro Implementations and Use](/positioning/subjects/a/avro/ecosystem/).

**Topic and partition.** Records of one sort go into one *topic*, such as all payments. A topic can grow too large for one machine, and so it is divided into *partitions*. Each partition is a log of its own. A record's number in its partition is called its *offset*, and it never changes.

**Order.** Within a partition the records stay in the order in which they came. Between partitions no order is kept. If two records must stay in order, they need the same key, since Kafka puts records with the same key into the same partition. So everything about Alice's account stays in order. This changes if partitions are added later, for then the records of a key may go to another one.

---

## Reading the log

**Producer and consumer.** A program that writes records is a *producer*, and one that reads them is a *consumer*. The consumer asks for records when it is ready for them (*pull*). If it is slow it falls behind and catches up later, and is not flooded.

**Log and queue.** In a queue each message is handed to one reader and then taken away, as each customer waiting at a counter is served once, by one clerk. In Kafka the records stay, and each reader only remembers how far it has come. So the accounts and the warehouse can read the same orders. And if a program had a fault, one can mend it, set it back and let it read again (*replay*). Since version [4.2](#kafka-4-2) Kafka can also hand out records singly, as a queue does (*share groups*).

**Retention.** How long do the records stay? As long as one sets, by default seven days, whether they have been read or not.

**Compaction.** Of three changes of address only the last may be needed. With *compaction* Kafka keeps at least the latest record for each key and clears away older ones. What is left is in effect a table of how things stand now. How a log and a table can each be made from the other is told under [stream processing](/positioning/subjects/k/kafka/streaming-and-ecosystem/#working-on-a-stream).

---

## How often a record counts

A program reads a payment, books it, and notes how far it has come. What if it fails in between? There are three answers, called *delivery guarantees*.

**At least once.** If it books first and notes afterwards, it may book the same payment again after a failure. Nothing is left out, but something may be done twice. This is what one usually gets.

**At most once.** If it notes first and books afterwards, the payment may never be booked. Nothing is done twice, but something may be left out.

**Exactly once.** For this the booking and the note must both happen or neither (a *transaction*). If the booking is itself a record that is written to Kafka, Kafka can do this. A reader that is set for it then sees only what is complete. If the booking is done in another system, that system must store the note along with the booking ([documentation](#kafka-design)). Some engineers had said that exactly once is impossible. It is hard but possible, answered [Neha Narkhede](/positioning/persons/n/narkhede/) and Guozhang Wang ([2017](#narkhede-2017)), if the programs that send and read do their part.

**Idempotent producer.** A producer that gets no answer sends again, and the record may then arrive twice. Kafka numbers what is sent and drops the repeats, so that sending twice does no more than sending once.

**The Jepsen analysis.** Jepsen is a series of tests that break the network on purpose and look at what a system then does. In 2024 its author [Kyle Kingsbury](#kingsbury-2024) showed that a request that was held up on the way could end not its own transaction but a later one. Payments that belong together could then be booked in part. A change in version [4.0](#kafka-4-0) is meant to prevent this.

---

## The log as an idea

**One structure under many systems.** That the systems of a company can all share one log is told under [Kafka](/positioning/subjects/k/kafka/#the-design-and-its-use). Jay Kreps argued that this simple structure also lies under databases, the keeping of copies and the work on streams ([2013](#kreps-2013)).

**State machine replication.** Give two machines the same start, the same fixed rules and the same input in the same order, and they will end up alike. So a log is enough to keep copies in step. This principle is older than Kafka, and databases work in this way ([Kreps](#kreps-2013), 2013).

**Event sourcing.** A table says that a ship is in Hong Kong. The log also says that it came from San Francisco. In *event sourcing* the events themselves are what is kept, and the present state is worked out from them ([Martin Fowler](#fowler-event-sourcing), 2005). One can then ask how things stood last month. The price is that it is unfamiliar, and that such data is harder to search ([Narkhede](#narkhede-2016), 2016).

**The database turned inside out.** A database hides its log inside. One could make the log the public centre, proposed [Martin Kleppmann](/positioning/persons/k/kleppmann/) ([2015](#kleppmann-2015)), and derive from it the tables and whatever else one needs. Each of them could be thrown away and built again.

---

## Is a log enough?

**Keeping data in Kafka.** [Jay Kreps](/positioning/persons/k/kreps/) holds that data can quite well stay in Kafka for good ([2017](#kreps-2017)). It will probably not replace all databases, he adds, since these are mostly there to answer questions.

**Kafka as the only store.** Two people order the last piece at almost the same moment. Both orders enter the log, and both are accepted, because the program that keeps the stock reads the log only a little later. A database can make one of them wait, and refuse it. So Kafka should not be the only store, object [Arjun Narayan and George Fraser](#narayan-fraser) (2020). They advise putting a database first, and writing to the log what it has decided (*change data capture*).

---

## References

- <span id="kafka-4-0"></span>**Apache Software Foundation** (2025). [Apache Kafka 4.0.0 release announcement](https://kafka.apache.org/blog/2025/03/18/apache-kafka-4.0.0-release-announcement/). 18 March 2025.
- <span id="kafka-4-2"></span>**Apache Software Foundation** (2026). [Apache Kafka 4.2.0 release announcement](https://kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/). 17 February 2026.
- <span id="kafka-design"></span>**Apache Software Foundation** (n.d.). [Design](https://kafka.apache.org/design/). Apache Kafka documentation.
- <span id="fowler-event-sourcing"></span>**Fowler, Martin** (2005). [Event sourcing](https://martinfowler.com/eaaDev/EventSourcing.html). 12 December 2005.
- <span id="kingsbury-2024"></span>**Kingsbury, Kyle** (2024). [Bufstream 0.1.0](https://jepsen.io/analyses/bufstream-0.1.0). Jepsen, 12 November 2024.
- <span id="kleppmann-2015"></span>**[Kleppmann, Martin](/positioning/persons/k/kleppmann/)** (2015). [Turning the database inside-out with Apache Samza](https://martin.kleppmann.com/2015/03/04/turning-the-database-inside-out.html). Blog post, 4 March 2015; transcript of a talk at Strange Loop 2014.
- <span id="kreps-2013"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2013). [The log: what every software engineer should know about real-time data's unifying abstraction](https://web.archive.org/web/20260612105408/https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying). LinkedIn Engineering blog, 16 December 2013 (linked: archived copy).
- <span id="kreps-2017"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2017). [It's okay to store data in Kafka](https://www.confluent.io/blog/okay-store-data-apache-kafka/). Confluent blog, 15 September 2017.
- <span id="narayan-fraser"></span>**Narayan, Arjun** and George Fraser (2020). [Kafka is not a database](https://web.archive.org/web/20211219124133/https://materialize.com/kafka-is-not-a-database/). Materialize blog, 8 December 2020 (linked: archived copy, 19 December 2021).
- <span id="narkhede-2016"></span>**[Narkhede, Neha](/positioning/persons/n/narkhede/)** (2016). [Event sourcing, CQRS, stream processing and Apache Kafka: what's the connection?](https://www.confluent.io/blog/event-sourcing-cqrs-stream-processing-apache-kafka-whats-connection/) Confluent blog, 7 September 2016.
- <span id="narkhede-2017"></span>**[Narkhede, Neha](/positioning/persons/n/narkhede/)** and Guozhang Wang (2017). [Exactly-once semantics are possible: here's how Kafka does it](https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/). Confluent blog, 30 June 2017.
