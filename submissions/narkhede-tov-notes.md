# Neha Narkhede: checked material for the rework

2026-12-24. **LIGHT**: the facts mostly hold. The page needs the summary, one short life and two or three named ideas from her own texts; now it only points to Kafka.

Checked in: the Kafka paper of 2011 (K); Wang and others 2015 (V); her Confluent posts; her interview with First Round Review (FR); Oscilar's own site (O); Wikipedia (W).

## Life

Grew up in Pune, studied computing there; master's at Georgia Tech, 2007; Oracle, then LinkedIn (W). At LinkedIn first on the search system, then on Kafka; she led the streams team (FR; biography at her post of 2015). Co-founded Confluent in 2014 with Kreps and Rao; chief technology officer, later chief product officer (FR), until 2020 (W). Co-founded Oscilar in 2021 (W), which she leads (O).

- "Briefly" at Oracle: no source; drop.
- Birth year (1984 or 1985) W only: leave out.
- Seat on Confluent's board: UNCHECKED since IBM bought it in March 2026; leave out.
- "Is an American software engineer": W says "technology entrepreneur", from India. Both can be said.

## Main ideas

- **Apache Kafka** — *used by kreps, rao, kafka/index*. Held. One of its three authors. It joins what log collectors and messaging systems do: programs write messages into a log, others read them at their own speed, by position (*offset*), and can go back and read again (K). Built in 2010 (V), made public in January 2011 (LinkedIn's announcement).
- **Why it was open-sourced** — *field*. Not held. She says they saw it as a foundation that others should be able to change and build on, and found nothing like it (FR). Optional.
- **Confluent** — *used by kafka/index*. Held.
- **Event sourcing with Kafka** (2016) — *field*. **Not held.** One stores each change as an event in a log instead of overwriting the state. Other programs read the log and each builds its own view. New programs can be added later. She also names the price: it is unfamiliar, and harder to query.
- **Exactly-once** (2017) — *field; touches the-log-and-the-record*. **Not held.** If a sender gets no answer it sends again, and a message may count twice. Kafka now numbers the batches and drops repeats, and can write to several places wholly or not at all. The post explains it; the work was done, she says, by Confluent's engineers with the community over more than a year.
- **KSQL** (2017) — *field*. Not held. Queries in the manner of SQL that keep running as new data come in. She announced it; do not call it hers. Optional.
- ***Kafka: The Definitive Guide*** (2017), with Gwen Shapira and Todd Palino — *field*. **Not held** (W; publisher's page refused access).

## Firm words

- "Co-creator", "one of three": right. K has three authors: Kreps, Narkhede, Rao.
- Neither the log nor event sourcing is her invention; she calls event sourcing a pattern that is "rising in popularity".
- "Helped turn Kafka … into the platform a company and an ecosystem were built around": no source; drop.
- Oscilar: its own words are a platform for "onboarding, credit, fraud, and compliance risks". Held in substance.

## Critics

None found on her own work. That exactly-once is impossible is an objection she reports and answers in the post: it needs the help of the program that reads. *The-log-and-the-record* tells this without her. No *Criticism* section needed.

## Present page

- See also *Avro*: the page says nothing of Avro; it can go.
- "Reframes messaging around …": plain words instead.

## References

None on the page. Add:

- <span id="kreps-2011"></span>**[Kreps, Jay](/positioning/persons/k/kreps/)**, Neha Narkhede and [Jun Rao](/positioning/persons/r/rao/) (2011). [Kafka: a distributed messaging system for log processing](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf). *NetDB '11*, Athens, 12 June 2011.
- <span id="narkhede-2016"></span>**Narkhede, Neha** (2016). [Event sourcing, CQRS, stream processing and Apache Kafka: what's the connection?](https://www.confluent.io/blog/event-sourcing-cqrs-stream-processing-apache-kafka-whats-connection/) Confluent blog, 7 September 2016.
- <span id="narkhede-2017"></span>**Narkhede, Neha** (2017). [Exactly-once semantics are possible: here's how Kafka does it](https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/). Confluent blog, 30 June 2017 (with Guozhang Wang).
- <span id="narkhede-2017b"></span>**Narkhede, Neha**, Gwen Shapira and Todd Palino (2017). *Kafka: The Definitive Guide*. Sebastopol, CA: O'Reilly Media.
- <span id="narkhede-fr"></span>**Narkhede, Neha** (n.d.). [Winning with open and closed source products](https://review.firstround.com/podcast/winning-with-open-and-closed-source-products-neha-narkhede-co-founder-at-confluent-and-oscilar.md). Interview with Brett Berson, First Round Review.

## Linking pages

- *kreps*, *rao*, *kafka/index*: no error. *kafka/index* can say "in 2010" for "around 2010" (V).
- *kafka/index* gives the origin of the name without a source; it is in her book, chapter 1, as W quotes it.
