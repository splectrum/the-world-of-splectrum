# Masinter: checked material for the rework

2026-12-24. **REWRITE**: the page lists documents and never says what one of them does. The facts hold, with three small corrections. Checked in: **S** = [his own site](https://larrymasinter.net/); the RFCs themselves, by number; **W** = Wikipedia; **M** = [Medley Interlisp Project](https://interlisp.org/history/). No year of birth found: leave the title without dates.

## Life

Doctorate at Stanford, 1980, on analysing whole programs in an interactive system (S). At Xerox PARC from 1976 (W). Worked on Interlisp until about 1986, then chief scientist of Xerox Artificial Intelligence Systems (S). Later at AT&T Labs and Adobe (W). Chair of the IETF's URI group until 1995 and of its HTTP group until 2000; W3C Advisory Board 1998–2001 and Technical Architecture Group 2008–12 (S). ACM Fellow 1999 (S). Retired (W).

## Main ideas

- **The URL** (1994) — *used by uri/index, berners-lee*. Held, one clause. RFC 1738, edited with Tim Berners-Lee and Mark McCahill, wrote down the form of the addresses the Web had used since 1990: a string that says where something is and how to get it.
- **The URN** (1994) — *field; the name is used by uri/index and identity-and-significance*. **NOT HELD.** With Karen Sollins he set out what a lasting *name* must do, as against an address: mean the same everywhere, never be given to two things, and stay valid when the thing moves or is gone (RFC 1737, section 2).
- **One syntax for all URIs** (1998, 2005) — *used by uri/index, berners-lee, fielding*. Held without content. With Berners-Lee and Roy Fielding. RFC 2396 merged the rules for full and for relative addresses into one form for every kind of address. It says that a URI can be a locator, a name or both, and that a resource may be a person or a printed book. RFC 3986 replaced it and is Internet Standard 66.
- **The `data:` address** (1998) — *field*. Held as a name only. The address *contains* the thing: a small picture can stand in the page itself, with no second request. Meant for short values (RFC 2397, his alone).
- **Sending a file through a web form** (1995) — *field*. **NOT HELD.** With Ernesto Nebel. Web forms took only text and choices; the proposal added a button to choose a file, and the format in which form and file travel, `multipart/form-data` (RFC 1867; his later version is RFC 7578, 2015).
- **HTTP/1.1** (1999) — *used as a reference by fielding*. Held in a word. One of its seven authors, and chair of the group (RFC 2616; S). Not its architect: Fielding claims that.
- **The coffee pot protocol** (1998) — *field*. **NOT HELD.** An April Fools' standard for coffee pots on the network. In his words, "a joke with a serious purpose": to mock unfit extensions of HTTP (S). It is the source of the reply "418 I'm a teapot" (RFC 2324, 2.3.2).
- **Interlisp** — *field*. Held as a name only. A version of Lisp with its own working environment: tools that edit and check a program and show which parts use which, so that it can grow in small steps (M). Described with Warren Teitelman (1981). In 1992 the team received the ACM Software System Award (S, M).

## Firm words

- "Best known as a co-author of the URI specifications": no source. Say *one of the authors*.
- "A long run of RFCs": 26 ([IETF list](https://datatracker.ietf.org/person/Larry%20Masinter)).
- "Defined URLs": RFC 1738 set the standard; the addresses are Berners-Lee's.

## Critics

None looked for; no page needs one.

## Present page: to correct

- "At Xerox PARC … a principal scientist": his own site says *chief scientist of Xerox Artificial Intelligence Systems*; W has "principal scientist" of that same company.
- "Internationalisation work": he lists a draft revision of the standard for addresses in other scripts, and calls it abandoned. Drop.
- "The unglamorous but essential business": verdict in page voice.

## References

Keep all four. `fielding-1999` is on `persons/f/fielding.md`. Add:

- <span id="masinter-1998b"></span>**Masinter, Larry** (1998). [Hyper Text Coffee Pot Control Protocol (HTCPCP/1.0)](https://datatracker.ietf.org/doc/html/rfc2324). RFC 2324. Internet Engineering Task Force.
- <span id="nebel-1995"></span>**Nebel, Ernesto** and Larry Masinter (1995). [Form-based File Upload in HTML](https://datatracker.ietf.org/doc/html/rfc1867). RFC 1867. Internet Engineering Task Force.
- <span id="sollins-1994"></span>**Sollins, Karen** and Larry Masinter (1994). [Functional Requirements for Uniform Resource Names](https://datatracker.ietf.org/doc/html/rfc1737). RFC 1737. Internet Engineering Task Force.
- <span id="teitelman-1981"></span>**[Teitelman, Warren](https://en.wikipedia.org/wiki/Warren_Teitelman)** and Larry Masinter (1981). [The Interlisp programming environment](https://doi.org/10.1109/C-M.1981.220410). *Computer* 14(4): 25–33.

UNCHECKED: the 1981 article beyond its abstract.

## Linking pages

- **uri/index**, on RFC 2396: "changed the 'U' from 'Universal' to 'Uniform'". Not so: "Uniform Resource Identifier" already stands in RFC 1866 (1995) and RFC 1945 (1996), and RFC 2396 claims no such change. Drop the clause.
- **berners-lee**, **fielding**: no error. No post, seed or ring page names him.
