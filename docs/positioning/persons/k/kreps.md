---
layout: default
lastmod: 2026-05-29
title: "Jay Kreps"
description: "American software engineer: co-creator of Apache Kafka, author of the essay 'The Log', and co-founder and CEO of Confluent, the company built around Kafka."
summary: 'An American software engineer who co-created Apache Kafka at LinkedIn and co-founded Confluent, the company built around it, which he leads as CEO. His essay "The Log" (2013) argued that an append-only log underlies replication, messaging and data integration.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Kreps

# Jay Kreps

Jay Kreps, the American software engineer who co-created [Apache Kafka](/positioning/subjects/k/kafka/), studied computer science at the University of California, Santa Cruz (bachelor's and master's). As an engineer and later lead architect for data infrastructure at [LinkedIn](https://en.wikipedia.org/wiki/LinkedIn), he and his colleagues [Neha Narkhede](/positioning/persons/n/narkhede/) and [Jun Rao](/positioning/persons/r/rao/) built Kafka around 2010 to carry the company's event and operational data as a single pipeline; it was open-sourced in 2011.

In 2013 he wrote the influential essay "[The Log: what every software engineer should know about real-time data's unifying abstraction](#kreps-2013)," arguing that an ordered, append-only log is the structure common to database replication, messaging, and data integration; he expanded it into the short O'Reilly book [*I ❤ Logs*](#kreps-2014) (2014). In 2014 he co-founded [Confluent](https://www.confluent.io/), the company built around Kafka, with Narkhede and Rao and has led it as CEO, including through its 2021 public listing. He joined the board of directors of Anthropic in 2024.

---

## The log

Kreps's best-known idea is the argument of "[The Log](#kreps-2013)": that a single structure — an ordered, append-only sequence of records — underlies database replication, state-machine replication, and data integration, and that making it a shared piece of infrastructure simplifies how systems are built and kept consistent. The essay generalises from Apache Kafka, built some three years earlier; the [subject pages](/positioning/subjects/k/kafka/) carry the full treatment of the system. The log essay gave a generation of event-driven and streaming systems a shared way to talk about what they were doing.

---

## References

- <span id="kreps-2013"></span>**Kreps, Jay** (2013). [The log: what every software engineer should know about real-time data's unifying abstraction](https://web.archive.org/web/20260612105408/https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying). LinkedIn Engineering blog, 16 December 2013 (linked: archived copy).
- <span id="kreps-2014"></span>**Kreps, Jay** (2014). *I Heart Logs: Event Data, Stream Processing, and Data Integration*. Sebastopol, CA: O'Reilly Media.

---

See also: [Apache Avro](/positioning/subjects/a/avro/)
