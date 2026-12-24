# Jun Rao: checked material for the rework

2026-12-24. **LIGHT, with one addition**: the facts hold, but the page names no idea of his own. His account of how Kafka keeps copies in step is the one to add.

Checked in: the Kafka paper of 2011 (K); his LinkedIn post of 2013 (R); Wang and others 2015 (V); his biographies at San José State University 2023 (S) and O'Reilly 2018; Confluent's podcast page (P); Narkhede's interview (FR); Kenneth Ross's list of publications (KR).

## Life

From China; went to the United States for his doctorate (P), at Columbia. Then more than ten years at IBM research (P), at its Almaden centre, on databases and distributed systems (S). At LinkedIn, senior staff engineer; his biography says that he "led the development of Kafka" (S). Co-founded Confluent in 2014 with Kreps and Narkhede.

- **Columbia**: the university's own page refuses access; a search summary of it gives 2000. Supported by five papers and reports with Ross of Columbia, 1997 to 2001 (KR). Say Columbia, without the year.
- Dates of birth: none found.
- "Led": Kreps is called lead architect, Narkhede led the streams team. Keep to "one of the three who built it".
- Chair of Kafka's managing committee: S, 2023; Kafka's page today lists him as member. Leave out, or date it.

## Main ideas

- **Apache Kafka** — *used by kreps, narkhede, kafka/index*. Held. One of its three authors (K). Narkhede says he came as the database specialist, and that this shaped the idea of Kafka as a log of changes, as databases keep one (FR). **The second half is not held** and says best what he brought.
- **Replication: the in-sync replicas** (2013) — *field; touches distribution-and-durability*. **Not held.** Each part of the log is kept on several machines. One is the *leader*: it takes all that is written, and the others copy it in the same order. A message counts as safe once every copy that is keeping up has it. A copy that falls behind is taken off the list, and put back when it has caught up. If the leader fails, one from the list takes over (R).
- **Why not a majority vote** (2013) — *field*. **Not held.** Many systems wait for more than half of the copies. Kafka waits for all that keep up. So with three copies it can lose two and go on, where a vote could lose only one. The price is that a slow copy holds things up; he accepted this, since the machines stand in one data centre (R; the same in V).
- **Spinnaker** (2011), with Eugene Shekita and Sandeep Tata — *field*. Not held. An experimental data store, described with his IBM colleagues, that does use the majority method (*Paxos*). He knew both ways. Optional.
- **Indexes that suit the processor's fast memory** (1999, 2000), with Ross — *field*. Not held. Titles only read (KR). Optional, half a sentence.

## Firm words

- "One of the three creators": right.
- He did not invent either way of keeping copies in step: he says that both are known in the literature (R).
- R speaks of what "we" chose: the design is a team's, and he is the one who explains it.

## Critics

None found with him as target. No *Criticism* section.

## Present page

- "Around 2010": V says 2010. Public in January 2011 (LinkedIn's announcement).
- See also *Avro*: the page says nothing of Avro; it can go.
- No external link on his name: he has no Wikipedia page. Link S.

## References

None on the page. Add `kreps-2011` as in `submissions/narkhede-tov-notes.md` (there with links for Kreps and Rao; here Rao unlinked and Narkhede linked), and:

- <span id="rao-2011"></span>**Rao, Jun**, Eugene J. Shekita and Sandeep Tata (2011). [Using Paxos to build a scalable, consistent, and highly available datastore](https://doi.org/10.14778/1938545.1938549). *Proceedings of the VLDB Endowment* 4(4): 243–254. (Only if cited.)
- <span id="rao-2013"></span>**Rao, Jun** (2013). [Intra-cluster replication in Apache Kafka](https://web.archive.org/web/20231226222500/https://engineering.linkedin.com/kafka/intra-cluster-replication-apache-kafka). LinkedIn Engineering blog, 3 February 2013 (linked: archived copy).
- <span id="sjsu-2023"></span>**San José State University** (2023). [Leveraging data in motion in a cloud-first world](https://www.sjsu.edu/cs/community-and-events/cs-talks/spring-2023/rao.php). Announcement of a talk by Jun Rao, with biography.
- <span id="wang-2015"></span>**Wang, Guozhang** and others (2015). [Building a replicated logging system with Apache Kafka](https://doi.org/10.14778/2824032.2824063). *Proceedings of the VLDB Endowment* 8(12): 1654–1655. (Narkhede, Rao and Kreps among the authors; last page UNCHECKED.)

## Linking pages

- *kreps*, *narkhede*, *kafka/index*: no error.
- *distribution-and-durability* tells of leader, followers and in-sync copies without a source for the design; `rao-2013` would serve. If Rao's page tells the choice against a majority vote, that page can link to it.
