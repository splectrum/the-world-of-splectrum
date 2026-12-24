---
layout: default
lastmod: 2026-12-24
title: "Neha Narkhede"
description: "Neha Narkhede, software engineer from India: one of the three creators of Apache Kafka, co-founder of Confluent and of Oscilar."
summary: 'Neha Narkhede is a software engineer and entrepreneur from India, working in the United States, and one of the three creators of Apache Kafka, a system that keeps messages between programs in a lasting log. She has explained how applications can be built around such a log (*event sourcing*), and co-founded the companies Confluent and Oscilar.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Narkhede

# Neha Narkhede

{% include person-summary.html %}

[Narkhede](https://en.wikipedia.org/wiki/Neha_Narkhede) grew up in Pune and studied computing there, and took a master's degree at Georgia Tech. She worked at Oracle and then at LinkedIn, first on search, and then leading the teams for Kafka and for stream processing. In 2014 she co-founded Confluent, a company built around Kafka, with [Jay Kreps](/positioning/persons/k/kreps/) and [Jun Rao](/positioning/persons/r/rao/), and was its chief technology officer and later, until 2020, its chief product officer. In 2021 she co-founded Oscilar, which she leads and which sells a platform against fraud and other risks ([interview](#narkhede-fr)).

---

## Ideas

**[Apache Kafka](/positioning/subjects/k/kafka/)** is a system that takes messages from programs and keeps them in a log, an ordered file that is only added to. Other programs read them at their own speed, by their position in the log, and can go back and read them again. She built it at LinkedIn with Kreps and Rao ([2011](#kreps-2011)), and is co-author of [*Kafka: The Definitive Guide*](#narkhede-2017b) (2017).

**Event sourcing** is storing each change as an event in a log, instead of overwriting what was there. Other programs read the log and each builds its own view of the state, and new ones can be added later. The pattern is not hers; she argued that Kafka suits it, and named the price: it is unfamiliar, and the data is harder to query ([2016](#narkhede-2016)).

**Exactly-once semantics** means that each message takes effect one time, neither lost nor counted twice. A sender that gets no answer sends again. Kafka, she reported in 2017, numbers what is sent, drops the repeats, and can write to several places wholly or not at all. This was the work of many engineers. Some call this impossible. She answered that it is hard but can be done, if the programs that send and read do their part ([2017a](#narkhede-2017)).

---

## References

- <span id="kreps-2011"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)**, Neha Narkhede and [Jun Rao](/positioning/persons/r/rao/) (2011). [Kafka: a distributed messaging system for log processing](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf). *NetDB '11*, Athens.
- <span id="narkhede-2016"></span>**Narkhede, Neha** (2016). [Event sourcing, CQRS, stream processing and Apache Kafka: what's the connection?](https://www.confluent.io/blog/event-sourcing-cqrs-stream-processing-apache-kafka-whats-connection/) Confluent blog, 7 September 2016.
- <span id="narkhede-2017"></span>**Narkhede, Neha** and Guozhang Wang (2017a). [Exactly-once semantics are possible: here's how Kafka does it](https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/). Confluent blog, 30 June 2017.
- <span id="narkhede-2017b"></span>**Narkhede, Neha**, Gwen Shapira and Todd Palino (2017b). *Kafka: The Definitive Guide*. Sebastopol, CA: O'Reilly Media.
- <span id="narkhede-fr"></span>**Narkhede, Neha** (n.d.). [Winning with open and closed source products](https://review.firstround.com/podcast/winning-with-open-and-closed-source-products-neha-narkhede-co-founder-at-confluent-and-oscilar.md). Interview with Brett Berson, First Round Review.
