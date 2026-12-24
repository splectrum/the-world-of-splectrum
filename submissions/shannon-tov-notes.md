# Shannon — checked material for the rework

**REWRITE**: the life takes three paragraphs, the thesis is told twice, and the source coding theorem is not stated (entropy is described under its name).

2026-12-24. Checked in the papers of 1948, 1949 and 1951 and in the obituary by MIT, unless marked UNCHECKED or (Wikipedia).

## Life

Born Petoskey, Michigan, 30 April 1916, grew up in Gaylord. University of Michigan 1936; MIT, master's and doctorate, both 1940; a year at the Institute for Advanced Study. Bell Laboratories 1941–72, in the war on secrecy systems. MIT: visiting 1956, professor 1958–78. Died Medford, Massachusetts, 24 February 2001. National Medal of Science 1966, Kyoto Prize 1985 (Wikipedia).

## Main ideas

- **Information as a quantity; the bit** (field; language/information, entropy, information-and-computation, beyond-words, splectrum, posts 10-24 and 11-16). What counts is not what a message means but which others could have come instead, and how probable they were. The less expected, the more information. A fair coin toss gives one *bit*, "a word suggested by J. W. Tukey". Held.
- **Meaning set aside** (signals-and-codes, beyond-words, splectrum). "These semantic aspects of communication are irrelevant to the engineering problem"; the message is "one selected from a set of possible messages". Held.
- **Entropy of a source** (entropy, post 10-24, wiener, kolchinsky, zenil). *H* = −Σ *p* log *p*, the information a source gives on the average: greatest when all messages are equally likely, nothing when the next is certain. Why the name: its form "will be recognized as that of entropy as defined in certain formulations of statistical mechanics", and he names Boltzmann's *H* theorem (§ 6). This, and that Wiener gives the measure the opposite sign, NOT HELD.
- **Model of communication** (beyond-words, signals-and-codes, post 10-24). Source, transmitter, channel with noise, receiver, destination. Held.
- **Source coding theorem** (field; Theorem 9). A message can be written with about as few bits per symbol as its source has entropy, and on the average never with fewer. The limit of loss-free compression. **NOT HELD.**
- **Channel capacity; noisy-channel coding theorem** (field; signals-and-codes; Theorem 11). Every channel has a highest rate. Below it one can code so that errors become as rare as one likes; above it one cannot. The proof shows that such codes exist, not how to make them. Held.
- **Redundancy** (language/information). What the structure of a language settles in advance. English: "roughly 50%", looking no further than about eight letters (1948); up to 100 letters, "roughly 75%" (1951). Missing letters can therefore be restored. The limit and the 75% NOT HELD.
- **Switching circuits** (field). Master's thesis, written 1937, published 1938: circuits of switches follow Boole's algebra of logic, so they can be calculated and simplified. Ground of digital circuit design. Held twice.
- **Cryptography** (field). 1949, from a confidential report: *perfect secrecy*, when the intercepted text tells the enemy nothing new about the message; possible, but it needs as many keys as messages. *Confusion* and *diffusion*: two ways to hide a language's statistics. Title only.
- **Machines that play and learn** (mccarthy-j). One of the four names under the Dartmouth proposal (1955); edited *Automata Studies* with McCarthy (1956); a paper on programming chess (1950); *Theseus*, a mechanical mouse in a maze (1950, Wikipedia). Dartmouth and *Automata Studies* NOT HELD.
- **Weaver's three levels** (signals-and-codes, beyond-words). Technical, semantic, effectiveness; the theory answers the first. Weaver's, not Shannon's. Told on signals-and-codes: two sentences and a link. Quotations checked earlier in the repo.
- **The name and von Neumann** (told under entropy). One sentence and a link. Asked by Price in 1982, Shannon did not think it had been so (checked in September; page refused today). Whether the two entropies are one: disputed, link to what-entropy-is. Landauer and Bennett can go (information-and-computation).
- Debt to Wiener (wiener): "the first clear-cut formulation of communication theory as a statistical problem". Held; keep.

## Firm words

- *Founder*: usual. Nyquist and Hartley came before, as he says on his first page. NOT HELD: add.
- Circuits: Nakashima worked on them before him, less abstractly (Wikipedia).
- The doctorate "foreshadowed" information theory; the war "shaped the problems": no source; drop.

## Present page

- Gardner: MIT gives "the most **famous**", the page "the most noted". Drop.
- "Appointed professor (1956)": visiting.
- Noise as uncertainty "of the received signal given the sent": his main measure is what stays uncertain about the message once the signal has come (*equivocation*).

## References

Landauer-1961 can go. Copy `mccarthy-1955`, `shannon-1956` from persons/m/mccarthy-j.md. Add:

- <span id="shannon-1950"></span>**Shannon, Claude E.** (1950). [Programming a computer for playing chess](https://doi.org/10.1080/14786445008521796). *Philosophical Magazine* 41(314): 256–275.

The life rests on the [obituary](https://news.mit.edu/2001/shannon) (MIT News, 27 February 2001).

## Linking pages

- subjects/l/language/information/index.md l. 14: "found written English about half redundant" is the 1948 figure, for about eight letters; in 1951 he gave three quarters.
