---
layout: default
lastmod: 2026-12-24
title: "Jay Kreps"
description: "Jay Kreps, American software engineer: co-creator of Apache Kafka, author of \"The Log\" on the append-only log under data systems."
summary: 'Jay Kreps is the American software engineer who co-created *Apache Kafka* and co-founded the company Confluent. In the essay "The Log" (2013) he argued that one simple structure, a list of records to which one only adds at the end, lies under databases and the systems that pass data between programs. From such a *log*, he explained, one can rebuild the present state, and machines that follow the same rules and are fed the same log stay alike.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Kreps

# Jay Kreps

{% include person-summary.html %}

Kreps studied computer science at the University of California, Santa Cruz. At [LinkedIn](https://en.wikipedia.org/wiki/LinkedIn) he became lead architect for data infrastructure, and there he built [Kafka](/positioning/subjects/k/kafka/) with [Neha Narkhede](/positioning/persons/n/narkhede/) and [Jun Rao](/positioning/persons/r/rao/), to carry the company's activity and operational data as a single pipeline. Kafka's code was made public in 2011. In 2014 the three founded Confluent, a company built around Kafka, which he led as chief executive. IBM bought it in 2026 ([IBM](#ibm-2026)).

---

## The log

**The log** is an *append-only* list of records in the order in which they came: one only adds at the end, and each entry has a number, in Kafka called its *offset*. In the essay "The Log" Kreps argued that this one structure lies under databases, the copying of data between machines, and the systems that pass data between programs ([2013](#kreps-2013)). He did not invent it, and says so. A short book, [*I ❤ Logs*](#kreps-2014), followed in 2014.

**Log and table.** The log, he writes, is like the list of all that was paid into and out of bank accounts, and a table like the balances now. From the whole log one can work out the table, every earlier state of it, and other tables besides. In that sense, he argues, the log is the more basic of the two ([2013](#kreps-2013)).

**State machine replication.** Two machines that start alike, follow the same fixed rules and get the same input in the same order end up alike. So machines can be kept in step by giving them one log ([2013](#kreps-2013)).

---

## Data in a company

**Data integration: one log for all systems.** Each system writes what happens into one central log, and each reads from it at its own speed. So there is no need to connect every system with every other ([2013](#kreps-2013)).

**Stream processing** is working on data as they come in, not in a batch once a day. He takes it to be the more general case: a daily batch is a stream cut into pieces of one day ([2013](#kreps-2013)).

**Kafka** joins what messaging systems do, passing data between programs, with the log known from databases ([2013](#kreps-2013)).

**Keeping data in Kafka.** Data may well stay there for good, he wrote, and Kafka was designed for it. But it will probably not, he added, replace all databases, since these are mostly about asking questions of the data ([2017](#kreps-2017)).

---

## Criticism

**Kafka should not be the only store**, [Arjun Narayan and George Fraser](#narayan-fraser) objected in 2020: when two customers order the last piece in stock, it cannot refuse one of them. More is told under [the log and the record](/positioning/subjects/k/kafka/the-log-and-the-record/).

---

## References

- <span id="ibm-2026"></span>**IBM** (2026). [IBM completes acquisition of Confluent](https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents). News release, 17 March 2026.
- <span id="kreps-2013"></span>**Kreps, Jay** (2013). [The log: what every software engineer should know about real-time data's unifying abstraction](https://web.archive.org/web/20260612105408/https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying). LinkedIn Engineering blog, 16 December 2013 (linked: archived copy).
- <span id="kreps-2014"></span>**Kreps, Jay** (2014). *I Heart Logs: Event Data, Stream Processing, and Data Integration*. Sebastopol, CA: O'Reilly Media.
- <span id="kreps-2017"></span>**Kreps, Jay** (2017). [It's okay to store data in Kafka](https://www.confluent.io/blog/okay-store-data-apache-kafka/). Confluent blog, 15 September 2017.
- <span id="narayan-fraser"></span>**Narayan, Arjun** and George Fraser (2020). [Kafka is not a database](https://web.archive.org/web/20211219124133/https://materialize.com/kafka-is-not-a-database/). Materialize blog, 8 December 2020 (linked: archived copy, 19 December 2021).
