---
layout: default
lastmod: 2026-12-31
title: "Kafka as a Distributed System"
description: "Kafka as a distributed system: brokers and partitions, consumer groups, leader and followers, what is lost when a machine fails, and KRaft."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Apache Kafka](/positioning/subjects/k/kafka/) > Kafka as a distributed system

# Kafka as a Distributed System

A log on one machine is lost when that machine breaks down, and one machine can only take in so much. So Kafka runs on several machines, divides the work among them and keeps copies. How do the copies stay the same, what is lost when a machine fails, and how can all this be fast?

---

## Dividing the work

**Broker.** A machine that keeps logs and serves them is a *broker*, and several together form a *cluster*. The [partitions](/positioning/subjects/k/kafka/the-log-and-the-record/) of a topic lie on different brokers, so that many can write and read at the same time.

**The choice of key.** Records with the same key go to the same partition. This keeps them in order, but the load may become uneven. If half of all orders come from one large customer, the partition of that customer has too much to do while others are idle (a *hot partition*). Without a key Kafka spreads the records over the partitions, a batch at a time.

**Consumer group.** Several consumers can share the work as a *group*. Each partition is then read by one of them, and so order is kept. If there are more consumers than partitions, some have nothing to do. When one fails, the others take over its partitions (*rebalancing*). Formerly the whole group had to stop for this. With newer methods, the latest of them ready since version [4.0](#kafka-4-0), only what has to move is moved.

---

## Copies

**Leader and followers.** A partition can be kept on several brokers, commonly on three (*replication*). One copy is the *leader*, to which everything is written. The others, the *followers*, copy it in the same order. If the leader fails, a follower takes its place.

**In-sync replicas.** Not every follower is always up to date. Kafka keeps a list of those that are, the *in-sync replicas*, and only a copy on this list can take over without losing records.

**Confirmation** (*acks*). When may a producer take it that its record is safe? It can choose ([documentation](#kafka-design)):

- It waits for **no answer**. This is fastest, and a record can be lost without anyone noticing.
- It waits for **the leader**. A record is lost if the leader fails before others have copied it.
- It waits for **all that are in sync**, which is the default. A record is then safe as long as one of these copies is left.

If only one copy is still in sync, *all* means only that one. So one can also set how many there must be at least. With fewer, Kafka refuses to write.

**All or a majority.** Other systems wait until more than half of the copies have a record. Kafka waits for all that keep up. With three copies it can therefore lose two and go on, where a majority vote could lose only one. The price is that a slow copy holds things up. This the builders accepted, since the copies were to stand in one data centre ([Jun Rao](/positioning/persons/r/rao/), [2013](#rao-2013)).

**Unclean leader election.** Suppose that every copy that was in sync has failed, and only an older one is at hand. Should Kafka go on with it and lose what is missing, or stand still until a better one is back? By default it waits. One can choose the other way, if going on matters more than losing nothing. The older copy then becomes leader, and this is called an *unclean* election.

---

## Speed and storage

**Reading and writing in sequence.** Kafka writes everything to disk, and disks are thought of as slow. They are slow mainly when they have to jump about. Kafka writes at the end and reads from front to back, which goes fast. It sends many records together. And it lets the operating system pass them from the disk to the network, without taking them through its own program first (*zero copy*; [Kreps, Narkhede and Rao](#kreps-2011), 2011). This last step is not possible where the traffic is encrypted.

**Tiered storage.** Old records take up room on the brokers. Since version 3.9 they can be moved to cheaper storage outside, while the new ones stay ([documentation](#kafka-docs)).

---

## Who keeps the overview?

**ZooKeeper.** Which brokers are there, and which copy is the leader? For this Kafka long used another system, [Apache ZooKeeper](https://zookeeper.apache.org/). Whoever ran Kafka had two systems to run.

**KRaft.** Since 2022 Kafka can do it alone, and since version 4.0 ([2025](#kafka-4-0)) it no longer uses ZooKeeper. A few of its servers, the *controllers*, keep this overview in a log of their own, and a majority of them has to agree on each entry. The method for this is called [Raft](https://en.wikipedia.org/wiki/Raft_(algorithm)), and so Kafka's form of it is called [*KRaft*](#kafka-kraft).

---

## References

- <span id="kafka-4-0"></span>**Apache Software Foundation** (2025). [Apache Kafka 4.0.0 release announcement](https://kafka.apache.org/blog/2025/03/18/apache-kafka-4.0.0-release-announcement/). 18 March 2025.
- <span id="kafka-design"></span>**Apache Software Foundation** (n.d.). [Design](https://kafka.apache.org/design/). Apache Kafka documentation.
- <span id="kafka-docs"></span>**Apache Software Foundation** (n.d.). [Apache Kafka documentation](https://kafka.apache.org/documentation/).
- <span id="kafka-kraft"></span>**Apache Software Foundation** (n.d.). [KRaft](https://kafka.apache.org/44/operations/kraft/). Apache Kafka documentation, version 4.4.
- <span id="kreps-2011"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)**, [Neha Narkhede](/positioning/persons/n/narkhede/) and [Jun Rao](/positioning/persons/r/rao/) (2011). [Kafka: a distributed messaging system for log processing](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf). *NetDB '11*, Athens.
- <span id="rao-2013"></span>**[Rao, Jun](/positioning/persons/r/rao/)** (2013). [Intra-cluster replication in Apache Kafka](https://web.archive.org/web/20231226222500/https://engineering.linkedin.com/kafka/intra-cluster-replication-apache-kafka). LinkedIn Engineering blog, 3 February 2013 (linked: archived copy).
