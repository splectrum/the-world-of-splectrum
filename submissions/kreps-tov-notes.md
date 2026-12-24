# Jay Kreps — checked material for the rework

2026-12-24. **REWRITE, short**: the facts mostly hold, but the one idea is given in a single sentence, the three things it explains are not told, and two offices are out of date. Checked at the source named unless marked. **L** = "The log" (`kreps-2013`), read in the archived copy. **S** = "It's okay to store data in Kafka" (2017), read. **WK** = Wikipedia, *Apache Kafka*. *I Heart Logs* was not open.

## Life

- Joined LinkedIn about six years before December 2013 (L), so around 2007. Lead architect for data infrastructure there (biography at S; ODBMS.org).
- Kafka: built at LinkedIn with Neha Narkhede and Jun Rao, open-sourced in January 2011 (WK). "Around 2010" for the building: UNCHECKED.
- Confluent: founded 2014 with Narkhede and Rao, listed on the stock exchange in June 2021 (WK). **IBM completed its purchase on 17 March 2026**; its release still calls him "CEO and Co-founder" (IBM newsroom). His office since then: UNCHECKED. Write "co-founded Confluent in 2014 and led it as CEO", with no present tense.
- Degrees at Santa Cruz: only on profile sites, which disagree on the years. UNCHECKED; keep without years or leave out.
- Anthropic's board: he joined in May 2024 (its announcement). Its company page, opened today, does not list him. Leave out.

## Main ideas

- **The log** — *field; used by kafka/index, the-log-and-the-record*. Held, in one sentence. A log is a list of records in the order in which they came; one only adds at the end, and each entry has a number. It records what happened and when (L).
- **Log and table** — *used by the-log-and-the-record* (the bank). **Not held.** The log is like the list of all that was paid in and out, the table like the balances now. From the whole log one can work out the table, and every earlier state of it; from the table alone one cannot. In that sense, he says, the log is the more fundamental (L).
- **Same input, same order, same result** — *used by the-log-and-the-record*. **Not held** (only the name "state-machine replication"). Two machines that start alike, follow the same fixed rules and get the same input in the same order end alike. So machines are kept in step by giving them one log. He calls it the *State Machine Replication Principle* (L).
- **One log for all the systems of a company** (*data integration*) — *field; used by the-log-and-the-record*. Half held. Each system writes what happens into a central log, and each reads from it at its own speed. So one need not join every system with every other (L).
- **Stream processing** — *field*. **Not held.** Working on data as they come in, not in daily batches. For him this is the more general case: a daily batch is a stream cut into pieces of one day (L).
- **Kafka** — *used by narkhede, rao, kafka/index*. Held. It joined what messaging systems do with the log known from databases (L).
- **Keeping data in Kafka** (2017) — *used by the-log-and-the-record*. **Not held.** Data may well stay there for good; Kafka was designed for it. But it will probably not replace all databases, since these are mostly about queries (S).

## Firm words

- The log is not his invention. He says so: he does not know where it began, and finds it as early as IBM's System R (L).
- "Influential", "gave a generation of … systems a shared way to talk": no source.

## Critics

- Narayan and Fraser (2020): Kafka should not be the only store, since it cannot refuse one of two conflicting orders. Told, with his answer, on *the-log-and-the-record* (not reopened); one sentence and a link.

## Present page

- "has led it as CEO", and the same in description and summary: date it.
- That the book expands the essay (also on *kafka/index*): UNCHECKED.
- See also *Avro*: the page says nothing of Avro. It can go.

## References

Keep both. Add:

- `<span id="kreps-2017"></span>**Kreps, Jay** (2017). [It's okay to store data in Kafka](https://www.confluent.io/blog/okay-store-data-apache-kafka/). Confluent blog, 15 September 2017.`
- `<span id="ibm-2026"></span>**IBM** (2026). [IBM completes acquisition of Confluent](https://newsroom.ibm.com/2026-03-17-ibm-completes-acquisition-of-confluent,-making-real-time-data-the-engine-of-enterprise-ai-and-agents). News release, 17 March 2026.` Only if the sale is named.

## Linking pages

- *kafka/index*, Persons: "co-founder and CEO of Confluent" is stale in the same way. "optimised for writing": the source is *Kafka: The Definitive Guide* (2017), chapter 1, as WK quotes it: "a system optimized for writing". The book was not opened.
- *the-log-and-the-record* gives the principle to the book of 2014. It stands in the essay of 2013; whether also in the book: UNCHECKED.
- *narkhede*, *rao*: "the company built around Kafka" still holds. No post, seed or ring page.
