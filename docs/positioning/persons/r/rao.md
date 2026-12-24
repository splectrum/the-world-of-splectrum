---
layout: default
lastmod: 2026-12-24
title: "Jun Rao"
description: "Jun Rao, distributed-systems engineer: co-creator of Apache Kafka, co-founder of Confluent, on how Kafka keeps copies of its log in step."
summary: 'Jun Rao is an engineer of distributed systems from China, working in the United States, and one of the three creators of Apache Kafka, which keeps messages between programs in a lasting log. He has explained how Kafka keeps copies of the log on several machines in step, and why it does not decide by majority vote.'
---

[Home](/) > [Positioning](/positioning/) > [Persons](/positioning/persons/) > Rao

# Jun Rao

{% include person-summary.html %}

[Rao](https://www.sjsu.edu/cs/community-and-events/cs-talks/spring-2023/rao.php) came from China to the United States for a doctorate at [Columbia University](https://doi.org/10.1145/342009.335449). He then spent more than ten years at IBM's Almaden research centre, on databases and distributed systems, and went to LinkedIn. In 2014 he co-founded Confluent, a company built around Kafka, with [Jay Kreps](/positioning/persons/k/kreps/) and [Neha Narkhede](/positioning/persons/n/narkhede/) ([Confluent](#confluent-2020); [biography](#sjsu-2023)).

---

## Ideas

**[Apache Kafka](/positioning/subjects/k/kafka/)** is a system that takes messages from programs, keeps them in an ordered log and lets other programs read them at their own speed. He built it at LinkedIn with Kreps and Narkhede ([2011](#kreps-2011)). Narkhede says that he came to it as the specialist in databases, and that this shaped the idea of Kafka as a log of changes, such as databases keep ([interview](#narkhede-fr)).

**In-sync replicas** are the copies of the log that keep up with the first, the *leader*. Kafka, Rao explained in 2013, keeps each part of its log (a *partition*) on several machines (*replication*). The leader takes all that is written, and the others copy it in the same order. A message counts as safe once every copy that is keeping up has it. One that fails is taken off the list until it has caught up again, and if the leader fails, one on the list takes over ([2013](#rao-2013)).

**Not a majority vote.** Some systems wait until more than half of the copies (a *quorum*) have a message. Kafka waits for all that keep up, so with three copies it can lose two and go on, where a vote could lose only one. The price is that a slow copy holds things up, which the team accepted, since the machines stand in one data centre. Both methods, he wrote, were already known ([2013](#rao-2013)).

---

## References

- <span id="confluent-2020"></span>**Confluent** (2020). [Distributed systems engineering with Apache Kafka ft. Jun Rao](https://developer.confluent.io/learn-more/podcasts/distributed-systems-engineering-with-apache-kafka-ft-jun-rao/). Podcast, episode 82, 5 February 2020.
- <span id="kreps-2011"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)**, [Neha Narkhede](/positioning/persons/n/narkhede/) and Jun Rao (2011). [Kafka: a distributed messaging system for log processing](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf). *NetDB '11*, Athens.
- <span id="narkhede-fr"></span>**[Narkhede, Neha](/positioning/persons/n/narkhede/)** (n.d.). [Winning with open and closed source products](https://review.firstround.com/podcast/winning-with-open-and-closed-source-products-neha-narkhede-co-founder-at-confluent-and-oscilar.md). Interview with Brett Berson, First Round Review.
- <span id="rao-2013"></span>**Rao, Jun** (2013). [Intra-cluster replication in Apache Kafka](https://web.archive.org/web/20231226222500/https://engineering.linkedin.com/kafka/intra-cluster-replication-apache-kafka). LinkedIn Engineering blog, 3 February 2013 (linked: archived copy).
- <span id="sjsu-2023"></span>**San José State University** (2023). [Leveraging data in motion in a cloud-first world](https://www.sjsu.edu/cs/community-and-events/cs-talks/spring-2023/rao.php). Announcement of a talk by Jun Rao, with biography.
