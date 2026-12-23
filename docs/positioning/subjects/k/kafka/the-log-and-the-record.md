---
layout: default
lastmod: 2026-12-23
title: "The log and the record"
description: "Kafka keeps lists of what happened. What a record is, why reading does not remove it, how long it stays, and whether such a log can be a database."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Kafka](/positioning/subjects/k/kafka/) > The log and the record

# The log and the record

Alice pays Bob 200 dollars. What should one write down? One can write into a table how much each of them has now. Or one can write into a list: Alice paid Bob 200 dollars, at such and such a time. From the list one can always work out the table. From the table one can no longer see what happened. Kafka keeps such lists.

## A list that only grows

Such a list is called a *log*. One only adds at the end. Nothing in it is changed, and everything has its place, which is called its *offset*. Every bank has such a list of what came in and went out, and the balance follows from it. The comparison comes from [Jay Kreps](/positioning/persons/k/kreps/) ([2013](#kreps-2013)), one of those who made Kafka. A ship is another example. A table says that the ship is now in Hong Kong. From the log it also knows that it came from San Francisco ([Martin Fowler](#fowler-event-sourcing), 2005).

## What is in a record?

One entry is called a *record*, or also an *event* or a *message*. It has these parts ([documentation](#kafka-docs)):

- **Key**: whom or what it is about. *Alice*.
- **Value**: what happened. *Paid Bob 200 dollars*. For Kafka this is just a row of bytes. What they mean is for those to know who write and read them.
- **Timestamp**: when it was made, or when it was added to the list.
- **Headers**: further notes about it, if one wants any.
- **Offset**: its number in the list. Kafka gives it, and it never changes.

## One topic, many partitions

Records of the same sort come into one *topic*, as papers go into a folder: all payments, for example. If there are too many for one machine, the topic is divided into *partitions*, and each can be on another machine. The order is certain only within a partition. So one takes care that all records with the same key come into the same one. Then everything about Alice is in the right order. If Carol's records are in another partition, one cannot say for certain which came first. If one adds partitions later, a key may from then on go to another one.

## Reading at your own speed

If one takes a letter out of the letter box, it is gone. In Kafka a record stays where it is when it has been read. Each reader fetches records when they are ready for them, and remembers how far they have got. A second reader can read the same list for another purpose, slowly or quickly. And one can go back. If there was a mistake in the program, one repairs it and reads the last week again. In this Kafka is unlike a queue at a counter, where each is served once. Since version 4.2 it can also be used like this: several readers share the records among themselves, and each is dealt with by one of them.

## How long is it kept?

As long as one lays down. If one says nothing, it is seven days. One can also say that for every key at least the latest value is to stay. If a user has changed their e-mail address three times, one needs only the last one. This is called *compaction*.

## Once, or twice?

A reader breaks down in the middle of its work. Has it dealt with the last record or not? If it reads it again, something may happen twice. If it leaves it out, something may be missing. Normally Kafka goes the first way: each record arrives at least once. Within Kafka one can also make sure that everything counts exactly once, by joining several steps into one that happens wholly or not at all. If another system has a part in it, that system must help.

## One log for many systems

Two machines that begin alike, follow the same fixed rules and get the same things in the same order come to the same result. So one can give all the systems of a company the same log, says Kreps ([2014](#kreps-2014)): the search, the store for reports, the copies kept for speed. Each works through it at its own speed, and in the end all know the same. One need not join each with each.

## Is it a database?

A shop has one piece left. Two people order it at almost the same moment. Both orders come into the log, and both are accepted, since the list of the stock is a little behind. A database can prevent this: it can let the one wait until the other is done, or refuse one of them. So one should not take Kafka as the only store, object [Arjun Narayan and George Fraser](#narayan-fraser) (2020). Each of the two led a company that sold software for data when they wrote this. They advise putting a database in front, and writing into the log what it has decided.

Kreps thinks one may well keep data in Kafka for good ([2017](#kreps-2017)). But it will probably not replace all databases, he writes, for they are mostly there to answer questions.

How the partitions are spread over many machines is told under [distribution](/positioning/subjects/k/kafka/distribution-and-durability/).

---

## References

- <span id="fowler-event-sourcing"></span>**Fowler, Martin** (2005). [Event sourcing](https://martinfowler.com/eaaDev/EventSourcing.html). 12 December 2005.
- <span id="kafka-docs"></span>**Apache Software Foundation** (n.d.). [Apache Kafka documentation](https://kafka.apache.org/documentation/).
- <span id="kreps-2013"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2013). [The log: what every software engineer should know about real-time data's unifying abstraction](https://web.archive.org/web/20260612105408/https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying). LinkedIn Engineering blog, 16 December 2013 (linked: archived copy).
- <span id="kreps-2014"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2014). *I Heart Logs: Event Data, Stream Processing, and Data Integration*. Sebastopol, CA: O'Reilly Media.
- <span id="kreps-2017"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)** (2017). [It's okay to store data in Kafka](https://www.confluent.io/blog/okay-store-data-apache-kafka/). Confluent blog, 15 September 2017.
- <span id="narayan-fraser"></span>**Narayan, Arjun** and George Fraser (2020). [Kafka is not a database](https://web.archive.org/web/20211219124133/https://materialize.com/kafka-is-not-a-database/). Materialize blog, 8 December 2020 (linked: archived copy, 19 December 2021).
