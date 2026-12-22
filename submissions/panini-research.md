# Pāṇini (c. 5th–4th century BCE): research note for a new person page

Research round, 2026-12-22, for the new-person programme (language improvement plan: non-Western traditions, "Pāṇini on the linguistics side"). Whether Pāṇini gets a page stays a collaborative call; this note is the material and a proposal, not a decision. Ancient author: the text is cited by sūtra number, the edition and translation read are named, and the dates are given as ranges with their conflicts.

**Marks.**
- **[C]** checked against a source opened in this round, named by its key (list in § 7). "As quoted in X" means the wording is X's quotation.
- **[U]** unverified: memory, a search summary, or a source that could not be opened.
- Sūtras are cited as chapter.quarter.sūtra (1.1.68). Sanskrit is quoted from the GRETIL e-texts (G1, G2 in § 7); English renderings are named: Vasu (1891), Kiparsky, or "the note's gloss" (mine, for orientation only, **not for quotation**).
- Vasu's translation was read in the OCR text of a library scan; the OCR is rough ("eaeli" for "each"), so every Vasu quotation needs a look at the page image before it goes on a page.

---

## 1. What the site already holds

No page `docs/positioning/persons/p/panini.md`; the slug is free; no other Pāṇini or Panini on the site [C, grep of `docs/`, `_site` excluded]. **One page names him** [C, grep for Pāṇini, Panini, Aṣṭādhyāyī, Ashtadhyayi, Kāśikā, vyākaraṇa, grammarian]:

| Page | What it says of Pāṇini | Link now |
|---|---|---|
| `subjects/m/metaphilosophy/india/index.md` l.20 | "[Pāṇini](#panini-1969)'s grammar forms *āstika* and *nāstika* for a person whose opinion is "there is" or "there is not", and its commentary, the [*Kāśikā*](#panini-1969), says of what: "the other world"." | in-text → entry `panini-1969` (twice) |
| same, l.44 | entry `panini-1969`: "**[Pāṇini](https://en.wikipedia.org/wiki/P%C4%81%E1%B9%87ini)**. *Aṣṭādhyāyī* 4.4.60, with the *Kāśikā* of Vāmana and Jayāditya. Sanskrit text after the edition by Aryendra Sharma, Hyderabad: Osmania University, 1969–85; [GRETIL e-text](…sa_pANini-aSTAdhyAyI.txt)." | author link Wikipedia |
| `subjects/m/metaphilosophy/india/nyaya.md` l.31 | "Allahabad: Pāṇini Office" (a publisher's name in the Kaṇāda entry) | none; not a mention of the person |

Checks on that one use:
- Sūtra 4.4.60 reads *asti-nāsti-diṣṭaṃ matiḥ* [C, G1, G2]: the page's statement of what the rule forms holds.
- **Flag 1.** The linked GRETIL file is the sūtra text alone, "Extracted from: Vamana & Jayaditya: Kasikavrtti … [SEE SEPARATE FILE]" [C, G1 header]. The *Kāśikā*'s gloss ("the other world") is not in the file the entry links, and no Kāśikā file was found on GRETIL under the names tried [C, four 404s]. The quotation's source needs naming (the page says English without a named translator is rendered from the original): queue it.
- **Flag 2.** The same file lacks sūtras 1.1.46–1.1.75: it runs from 1.1.45 straight to 1.2.1 (3,951 sūtras) [C, G1, parsed]. GRETIL's second file of the text (G2: 3,958 sūtras) has them [C]. For 4.4.60 this does no harm; for a Pāṇini page it matters, because the rules about the grammar's own language (1.1.49, 1.1.60, 1.1.66–68, 1.1.71) sit in the gap.

**Not on** [C, grep]: the linguistics landing and *Language change* (the history starts with William Jones, 1786), *Formal languages* (Backus, Naur, BNF), `persons/c/chomsky.md` (generative grammar), `persons/s/saussure.md`, *Natural and formal languages*, the Tarski page (metalanguage). The coverage report counts this as the Western lean of the language subject. An earlier note discarded "Pāṇini as precursor of BNF (Ingerman 1967)" as a priority claim, reception only [C, `submissions/formal-languages-research.md` l.183]: this note keeps that line (§ 2.7).

**Name traps** [C, W]: "Panini" bare is a disambiguation page; the article is `Pāṇini`, as the site links it. **Patañjali:** the grammarian of the *Mahābhāṣya* (c. 150 BCE) shares a name with the Patañjali of the *Yogasūtra*, which the site's *Investigative science* page dates "around 400 CE" and links to Wikipedia's single article `Patanjali` ("the name of one or more authors"). A Pāṇini page must say "the grammarian Patañjali" and not suggest the two are one. **Kātyāyana:** Wikipedia's article is "grammarian, mathematician and Vedic priest" (identities merged). **Bhartṛhari** is planned as a page of his own (`bhartrhari`): the tradition's philosophy of language is told there.

---

## 2. Findings

### 2.1 Life and date [detail: the life paragraph; little is known, say so]

- "The historical facts of his life are unknown, except only what can be inferred from his works, and legends recorded long after" [C, W lead]. Model for the opening: the Nāgārjuna page ("almost nothing is known with certainty").
- **Date: the sources disagree; give a range.** SEP: "Pāṇini (400 bce)" [C, S1 §2]. Kiparsky (1994): "ca. 500 B.C." [C, KE]. IEP (in its Bhartṛhari entry): "Pânini (7th century BCE)" [C, I1 §2]. Wikipedia: "dated variously by most scholars between the 6th–5th and 4th centuries BCE"; it reports Cardona (1997) for "no earlier than 400 BCE" and von Hinüber (1989) and Falk (1993), from the coins the grammar names, for the mid-fourth century, followed by Houben and Bronkhorst [C, W; the works themselves U]. Proposal: title "c. 5th–4th century BCE", life paragraph "probably the fourth century BCE; older estimates go back to the sixth or seventh". The dispute is detail unless the page hangs something on it (it does not).
- **Place:** Śalātura in Gandhāra, near the meeting of the Indus and Kabul rivers (present-day north-west Pakistan), on the evidence of the epithet *Śālāturīya* in later inscriptions and of Xuanzang's seventh-century report [C, W; primaries U]. One clause, as tradition.
- **Predecessors he names.** "The Aṣṭādhyāyī itself cites a number of earlier grammarians, whose works have not survived" [C, KE]. In the sūtras: Śākalya (1.1.16, 8.3.19), Kāśyapa (1.2.25), Śākaṭāyana (3.4.111, 8.3.18), Senaka (5.4.112), Āpiśali (6.1.92), Sphoṭāyana (6.1.123), Bhāradvāja (7.2.63), Gārgya, Kāśyapa and Gālava together (8.4.67) [C, G1/G2]. So the grammar is the oldest that survives, not the first: predecessor rule satisfied by naming them and the Prātiśākhyas (next point).
- **Background.** "The science of language in India probably has its ultimate intellectual roots in the richly developed science of ritual (Staal 1988)"; the technique "probably evolved from related but less sophisticated methods like those used in the Prātiśākhyas", the treatises on Vedic recitation [C, KE §2].
- **Transmission.** "Thanks to the practice of verbatim oral transmission, the text of the Aṣṭādhyāyī has been transmitted rather accurately" [C, K26 §1]; "The problems lie in its interpretation" [C, KE §2]. Whether it was composed in writing is debated [C, W]: a clause or out.

### 2.2 The grammar and its parts [detail: this is what the page is for]

- Name: *Aṣṭādhyāyī*, "eight chapters"; each chapter (*adhyāya*) has four quarters (*pāda*) [C, G1 numbering; W]. "A system of about 4000 grammatical rules" [C, KE; K09]. Counts differ by recension: 3,959 and 3,996 both stand in Wikipedia's one article [C, W]; G2 has 3,958 [C]. Write "about 4,000".
- Four components: the *Aṣṭādhyāyī*; the *Śivasūtras*, "the inventory of phonological segments, partitioned by markers (anubandhas)"; the *Dhātupāṭha*, "a list of about 2000 verbal roots"; the *Gaṇapāṭha*, lists of words that particular rules apply to. "While none of the components is intelligible in isolation, together they constitute a complete integrated system of grammar" [C, KE §1].
- Aim, in Kiparsky's words: "to provide a complete, maximally concise, and theoretically consistent analysis of Sanskrit grammatical structure" [C, KE §1].
- What it describes: "the spoken language (bhāṣā) of Pāṇini's time", with "rules on Vedic usage and on regional variants"; "It is entirely synchronic: variants are simply treated as alternate forms" [C, KE §1]. In the text: 113 sūtras carry *chandas-* ("in the Veda") [C, counted in G2]; "of the Easterners" (*prācām*) at 1.1.75, 3.1.90, 3.4.18 [C, G2]. SEP: he treats regional, scriptural (*chandas*) and contemporary (*bhāṣā*) usage as "sub-domains of a unified language, which is not restricted by any temporality" [C, S1 §2].
- How a derivation runs: roots and stems take affixes, and the string is then changed by replacement rules; "any applicable rule, no matter where it occurs in the grammar, is to be applied to a form, and the resulting form is again subjected to any applicable rules, until no more rules are applicable" [C, KE §3]. Chapters 1–5 build words and relate them; chapters 6–8 give the sound changes in combination (Kiparsky's "roughly", with his warning in § 2.7) [C, KE §4].

### 2.3 Rules and meta-rules [detail: the brief's headline; bears on the site's *metalanguage* material]

- **Four kinds of rule** (Kiparsky's division): "(1) definitions (saṃjñā), (2) metarules (paribhāṣā), (3) headings (adhikāra), and (4) operational rules"; "Metarules constrain the application of other rules throughout the grammar" [C, KE §3]. Word test: *paribhāṣā* is the tradition's term; "metarule" is Kiparsky's rendering; Vasu has "key to interpretation" and calls 1.1.68 "a rule of interpretation" [C, V1].
- **The first rule is a definition.** 1.1.1 *vṛddhir ād-aic* [C, G1]: "ā, ai and au are called vṛddhi" (Vasu; the letters are Devanagari in his print, so the OCR is unusable for them: [C] for "are called vriddhi", the letters from the sūtra).
- **A language for stating rules.** "The Aṣṭādhyāyī is formulated in a morphologically, syntactically, and lexically regimented form of Sanskrit"; the cases mark the parts of a rule: what is replaced stands in the genitive, the replacement in the nominative, the left context in the ablative, the right context in the locative ("A → B / C _ D"); "This use of the cases to mark the elements of rules is absolutely consistent"; "Pāṇini's metalanguage allows ambiguity but not inconsistency" [C, KE §3]. The rules that set this up:
  - 1.1.49 *ṣaṣṭhī sthāne-yogā* [C, G2]: "The force of the genitive case in a sūtra is that of the phrase "in the place of"" (Vasu) [C, V1].
  - 1.1.66 *tasminn iti nirdiṣṭe pūrvasya* [C, G2]: a term in the locative means the operation applies to what precedes it; 1.1.67 *tasmād ity uttarasya*: a term in the ablative, to what follows [C, V1, paraphrased from Vasu's long renderings].
- **A word in a rule stands for itself.** 1.1.68 *svaṃ rūpaṃ śabdasyāśabdasaṃjñā* [C, G2]. Vasu: "In this Grammar, when an operation is directed with regard to a word, the individual form of the word possessing meaning is to be understood, except with regard to a word which is a definition" [C, V1 OCR, "he"/"excef)t" normalised]; his comment: "As when a person is called to bring a 'cow,' he brings the animal cow, and not the letters c, o, w" [C, V1]. Kiparsky: "ordinary language expressions denote their own form and technical term denote their referents. Thus, the expression gauḥ 'cow' in a grammatical rule refers only to the word gauḥ" [C, KE §3]. Later readers compare this with the distinction of use and mention [U as a named comparison: no source opened; do not state without one].
- **Abbreviations.** The sounds are listed in fourteen groups, each closed by a marker; a sound plus a later marker names every sound between them. 1.1.71 *ādir antyena sahetā* [C, G2]: "An initial letter, with a final it letter as a final, is the name of itself and of the intervening letters" (Vasu; "it" is Devanagari in his print) [C, V1]. Markers themselves are defined and deleted: 1.3.2 *upadeśe 'j anunāsika it*, 1.3.3 *hal antyam*, 1.3.9 *tasya lopaḥ* [C, G1]. "Of the 292 pratyāhāras of two or more segments which can be formed from the Śivasūtras, 42 are used in the rules" [C, KE §5].
- **One worked rule.** 6.1.77 *iko yaṇ aci* [C, G1]: three words, a genitive, a nominative and a locative, which by the conventions above say that i, u, ṛ, ḷ are replaced by y, v, r, l before a vowel [C, KE §5, his example].
- **Zero.** 1.1.60 *adarśanaṃ lopaḥ* [C, G2]: "The substitution of a blank (lopa) signifies disappearance" (Vasu) [C, V1]; Kiparsky: deletion "is treated as replacement by a null element (defined as invisibility)" [C, KE §3]. Word test: "zero" is the modern linguists' word; the sūtra says *adarśana*, "non-appearance".
- **Economy.** Rules are shortened "by systematically omitting repeated expressions from them" (*anuvṛtti*); a heading (*adhikāra*) "must be read into every rule in the domain", some over "a thousand rules"; the principle is *lāghava* ("economy") [C, KE §3]. Examples of one-word headings: 3.1.1 *pratyayaḥ* ("affix"), 3.1.91 *dhātoḥ* ("after a root"), 1.4.23 *kārake* [C, G1; the glosses are the note's].
- **General and special rules.** "If the set of forms to which rule A is applicable is properly included in the set of forms to which rule B is applicable, then A is automatically interpreted as superseding B in the shared domain (a convention which has been taken over in modern linguistics)" [C, KE §3].
- **Rule conflict and order.** 1.4.2 *vipratiṣedhe paraṃ kāryam* [C, G1]: "in case of conflict, the last (rule) is to be applied" (Kiparsky) [C, K09]; "When rules of equal force prohibit each other, then the last in the order herein given is to take effect" (Vasu) [C, V1 OCR, normalised]. 8.2.1 *pūrvatrāsiddham* [C, G1] opens the last three quarters, whose rules "must be applied exactly in the order listed" [C, KE §3]. **How far 1.4.2 reaches is disputed, and this changes the headline**: the tradition took it as general; "Modern scholars agree that the former is intended to apply only in the section which provides definitions (1.4–2.3)" [C, KE §3]; the remaining principles "must be inferred", and Kiparsky and S. D. Joshi propose a *siddha* principle in their place, a claim he calls "more controversial" [C, KE §3]. The page should not present 1.4.2 as the grammar's general tie-breaker.
- **A recent claim.** Rishi Rajpopat's Cambridge thesis *In Pāṇini We Trust* (2022; record dated 2021) reads 1.4.2 as choosing the rule that applies to the right-hand part of a word; the university announced that scholars had "misinterpreted this metarule" for "the last 2,500 years" [C, CAM; DataCite record]. Critics: Peter Scharf's review (23 December 2022) sets out "how his proposed interpretation of 1.4.2 … falls short of his claim" [C, SCH p. 1]; Kiparsky (2026): "My conclusion, sadly, is (1) that Rajpopat's theory of SOI interactions is ill-defined, and (2) that his theory of DOI interaction is wrong" [C, K26 §3.1]. One sentence with both critics, or out (§ 6).

### 2.4 Sentences: the kārakas [summary, 2–3 sentences]

- 1.4.23 *kārake* heads the section [C, G1]: roles of participants in relation to the action. 1.4.54 *svatantraḥ kartā*: "Whatever the speaker chooses as the independent, principal and absolute source of action is called kartā or agent" (Vasu) [C, V1]; 1.4.49 *kartur īpsitatamaṃ karma*: the object is what the agent most wants to reach [C, G1; V1 paraphrased]; also instrument (1.4.42), locus (1.4.45), point of departure (1.4.24) [C, G1].
- Kiparsky: "A sentence is seen as a little drama played out by an Agent and a set of other actors"; "every kāraka must be expressed (abhihita) by a morphological element, and none can be expressed by more than one"; the kārakas make "the category of 'subject' unnecessary" [C, KE §4]. The grammar "says nothing about word order" [C, KE §4].

### 2.5 The commentators [summary; the tradition's afterlife is not the person page's]

- Kātyāyana's notes (*vārttika*) and Patañjali's *Mahābhāṣya*, "the 'Great Commentary'", which "incorporates and discusses" them; "Pāṇini, Kātyāyana, and Patañjali are referred to as the 'three sages' (muṇitraya)" [C, KE §2]. SEP dates the two "200–100 bce" [C, S1 §2]; IEP has Patañjali "around 150 BCE" [C, I1]. The *Mahābhāṣya* opens *atha śabdānuśāsanam*, "now the instruction in words" [C, G3; the note's gloss]. **Trap:** Vasu prints that line at the head of his translation as if it opened the grammar [C, V1]; the sūtra text begins at 1.1.1 [C, G1, G2].
- The *Kāśikā* of Vāmana and Jayāditya (seventh century [U]) "provides an explicit rule-by-rule paraphrase"; modern translations "are largely based on it" [C, KE §2]. Bhaṭṭoji Dīkṣita's *Siddhāntakaumudī* rearranges the rules by topic for teaching [C, KE §2]. One sentence each at most.
- Philosophy: SEP on Kātyāyana and Patañjali holding the relation of word and meaning to be established and, for Patañjali, eternal; "Bhartṛhari's Vākyapadīya deals with topics in the philosophy of language from a grammatically sophisticated point of view" [C, S1 §2; KE §2]. Pointer to the Bhartṛhari page when built; nothing more here.
- Kiparsky (2026): Kielhorn (1887) "had already shown conclusively that Patañjali had no direct paramparā line of connection to Pāṇini" [C, K26 §1]: the commentators interpret, they do not transmit his intention. A clause.

### 2.6 Word test

- **Own or the tradition's:** *sūtra*, *saṃjñā*, *paribhāṣā*, *adhikāra*, *anuvṛtti*, *pratyāhāra*, *it* (marker; *anubandha* is the later word), *lopa*, *kāraka*, *vipratiṣedha*, *asiddha*, *vyākaraṇa* ("analysis") for the discipline, *śabdānuśāsana* (Patañjali's word) [C, G1–G3; KE].
- **Modern readers':** "generative grammar", "metalanguage", "metarule", "algorithm", "zero", "morphology/syntax/phonology" (Kiparsky: "one should beware of mechanically imposing categories of Western linguistics on it" [C, KE §4]), "formal system", "context-sensitive". The page uses them as readers' descriptions, attributed.
- **"Sanskrit":** the grammar's own word for what it describes is *bhāṣā*, "the spoken language" [C, KE §1; five sūtras with *bhāṣāyām*, G2]; that he calls it Sanskrit nowhere [U].

### 2.7 Reception in modern linguistics [summary, attributed; **no priority claims in page voice**]

- Kiparsky: "Western grammatical theory has been influenced by it at every stage of its development for the last two centuries. The early 19th century comparativists learned from it the principles of morphological analysis. Bloomfield modeled both his classic Algonquian grammars and the logical-positivist axiomatization of his Postulates on it. Modern linguistics acknowledges it as the most complete generative grammar of any language yet written" [C, KE §1]. This is one scholar's account, a generative linguist's: attribute it.
- Bloomfield's phrase, "One of the greatest monuments of human intelligence" [C, as quoted in KE §6; the place, *Language* (1933), p. 11, U].
- Chomsky calling the grammar a generative grammar "in essentially the contemporary sense" (*Aspects*, 1965, preface) [U: memory; the lending copy could not be searched, § 9]. Not for the page until read.
- The counterweight, in Kiparsky's own words: "Each school of linguistics seems to fashion its own portrait of Pāṇini"; the grammar's devices "seem to uncannily anticipate ideas of modern linguistic theory (if only because many of them were originally borrowed from Pāṇini in the first place)" [C, K09 §1.1]; and the warning against "anachronistic judgments" [C, K09 §1.1].
- A critic with the reply: "Whitney's attempt to discredit Pāṇini on matters of fact was almost unanimously repudiated by Sanskritists (Bühler 1894, von Schroeder 1895, Thieme 1935)" [C, K09 n. 1; Whitney's own text U]. Whitney is on the site (*Language change*, Schleicher); a clause, or out.
- Ingerman (1967), "'Pāṇini–Backus form' suggested", *Communications of the ACM* 10(3): 137 [C, CR, title and place; content U]: a proposal to rename Backus normal form. Reception only; out unless *Formal languages* wants one sentence.

---

## 3. Page proposal (person template; Democritus and Nāgārjuna as models)

Front matter: `title: "Pāṇini (c. 5th–4th century BCE)"` (options: "(c. 4th century BCE)", following the SEP and the recent dating; "(fl. c. 400 BCE)"). Description (proposal, 147 characters): "Pāṇini, ancient Indian grammarian: the Aṣṭādhyāyī, a grammar of Sanskrit in about 4,000 rules, with rules about its own rules and its own notation."

**Life (no heading).** First sentence (proposal): "Of Pāṇini, the grammarian of the [*Aṣṭādhyāyī*](#panini-1969), almost nothing is known beyond what his grammar shows." **Form question:** there is no SEP or IEP entry on Pāṇini to link from his name; the SEP entry that treats him is *Language and testimony in classical Indian philosophy* (Deshpande), which can be linked from a phrase and gets its entry. Then § 2.1: probable date and the range; Śalātura in Gandhāra by later report; the earlier grammarians he names; the tradition of Vedic recitation behind the method; transmitted orally; read ever since through Kātyāyana, the grammarian Patañjali and the *Kāśikā*.

**Sections:**

1. `## The grammar`
   - **Eight chapters and three lists** (§ 2.2: about 4,000 rules; *Śivasūtras*, *Dhātupāṭha*, *Gaṇapāṭha*).
   - **What it describes** (§ 2.2: the spoken language, Vedic and regional usage; no history; how a derivation runs).
2. `## Rules and meta-rules`
   - **Kinds of rule** (§ 2.3: definitions, meta-rules, headings, operations; 1.1.1).
   - **A language for rules** (§ 2.3: the cases, 1.1.49, 1.1.66–67; a word stands for itself, 1.1.68; abbreviations, 1.1.71; one worked rule, 6.1.77; zero, 1.1.60).
   - **Economy** (§ 2.3: *anuvṛtti*, headings, general and special rules).
   - **Which rule wins** (§ 2.3: 1.4.2 and 8.2.1; the scope of 1.4.2 as the modern reading has it, with Kiparsky named; Rajpopat and his critics in one sentence, optional).
3. `## Sentences` — **The kārakas** (§ 2.4), one paragraph.
4. `## Readers`
   - **The commentators** (§ 2.5: three or four sentences; pointer to Bhartṛhari).
   - **Modern linguistics** (§ 2.7: Kiparsky's account attributed; Bloomfield's phrase as he quotes it; his own caution; Whitney a clause). Not a Legacy section: it reports who read the grammar and how, with the counterweight.

Length: 1,000–1,300 words of body. No closer proposed. **See also:** [Linguistics](/positioning/subjects/l/language/linguistics/) and [Formal languages](/positioning/subjects/l/language/formal-languages/) if the body does not link them; the India landing links to him, not he to it, unless the body mentions it.

**Sūtra quotation, two options:** (a) Sanskrit by number with Vasu's rendering named (public domain, one entry, quotations to be checked on the page images); (b) Sanskrit by number with Kiparsky's glosses and paraphrase, no Vasu. Proposal: (a) for 1.1.68 and 1.4.2, where Vasu's sentence is worth having, (b) elsewhere.

**Index entry** (`docs/positioning/persons/index.md`, P: first entry, before Pauli l.331; roster line l.328 before Wolfgang Pauli): `- [Pāṇini (c. 5th–4th century BCE)](/positioning/persons/p/panini/) · grammarian<span class="kw">An ancient Indian grammarian whose *Aṣṭādhyāyī* describes Sanskrit in about 4,000 short rules. Known for rules about rules (*paribhāṣā*), a technical notation of markers and abbreviations, the ordering of general and special rules, and the *kāraka* roles; modern linguists read it as a generative grammar.</span>` Roster: `[Pāṇini](/positioning/persons/p/panini/)`. Check clause by clause against the built page; the last clause stays attributed ("modern linguists read it as").

---

## 4. References-ready entries

Ancient-works form: no year after the author; the edition's year at the end; the anchor on the edition's year; his name bold and unlinked on his own page.

- `panini-1969` **Pāṇini**. *Aṣṭādhyāyī*, cited by chapter, quarter and sūtra. Sanskrit text after the edition by Aryendra Sharma, Hyderabad: Osmania University, 1969–85; [GRETIL e-text](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_pANini-aSTAdhyAyI.txt). **Form question (one work, one entry text):** the India landing's entry reads "*Aṣṭādhyāyī* 4.4.60, with the *Kāśikā* of Vāmana and Jayāditya. Sanskrit text after …". Copying it exactly would put "4.4.60" on a page that cites twenty other sūtras. Proposal: the same text with "cited by chapter, quarter and sūtra" in place of "4.4.60, with the *Kāśikā* of Vāmana and Jayāditya", as the rule's passage clause allows; and, because the linked file lacks 1.1.46–75 (Flag 2), add: "sūtras 1.1.46–75 from GRETIL's [second e-text](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_pANini-aSTAdhyAyI-alt.txt) (input by W. P. Lehmann)". Jules's call.
- `vasu-1891` **[Vasu, Śrīśa Chandra](https://en.wikipedia.org/wiki/Sris_Chandra_Basu)** (tr.) (1891). [*The Ashṭádhyáyí of Páṇini*, Book I](https://archive.org/details/in.gov.ignca.27182). Allahabad: Indian Press. [C: title page "Translated into English [by] Srisa Chandra Vasu … Allahabad: Indian Press. 1891", OCR; the diacritics of the printed title U; the whole work is eight books, 1891–98; a Toronto scan of Book VI is `ashtadhyayitrans06paniuoft`, 1897, Benares: Panini Office, C. The linked scan is an Indian government library digitisation of a public-domain book.]
- `kiparsky-1994` **[Kiparsky, Paul](https://en.wikipedia.org/wiki/Paul_Kiparsky)** (1994). [Pāṇinian linguistics](https://web.stanford.edu/~kiparsky/Papers/encycl.pdf). In R. E. Asher (ed.), *The Encyclopedia of Language and Linguistics*. Oxford: Pergamon. [author's copy, C; year, editor, publisher and pages U: the copy is headed only "The Encyclopedia of Language and Linguistics"]
- `kiparsky-2009` **[Kiparsky, Paul](https://en.wikipedia.org/wiki/Paul_Kiparsky)** (2009). [On the architecture of Pāṇini's grammar](https://doi.org/10.1007/978-3-642-00155-0_2). In Gérard Huet, Amba Kulkarni and Peter Scharf (eds), *Sanskrit Computational Linguistics* (Lecture Notes in Computer Science 5402), 33–94. Berlin: Springer. [C, CR for title, series and pages; editors and volume number U; author's copy read: https://web.stanford.edu/~kiparsky/Papers/hyderabad.pdf]
- `deshpande-2020` **Deshpande, Madhav** (2020). [Language and testimony in classical Indian philosophy](https://plato.stanford.edu/entries/language-india/). *Stanford Encyclopedia of Philosophy* (first published 20 August 2010; substantive revision 13 June 2020). [C; no Wikipedia article under "Madhav M. Deshpande" or "Madhav Deshpande"]
- `patanjali-1880` **Patañjali**. *Vyākaraṇa-Mahābhāṣya*. Sanskrit text ed. Franz Kielhorn, Bombay, 1880–85; [GRETIL e-text](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_pataJjali-vyAkaraNamahAbhASya.txt). [only if the page quotes its opening; the e-text cites Kielhorn's pages ("ka_i,1.1") C; the edition's years and place U. **Not** the site's `patanjali-1914`, which is the *Yogasūtra*.]
- `bloomfield-1933` as on the linguistics landing (copy): **[Bloomfield, Leonard](https://en.wikipedia.org/wiki/Leonard_Bloomfield)** (1933). [*Language*](https://archive.org/details/language0000leon). New York: Henry Holt. [only if the phrase is quoted, and then "as Kiparsky quotes it" until p. 11 is read]
- If the Rajpopat sentence is kept: `rajpopat-2022` **Rajpopat, Rishi** (2022). [*In Pāṇini We Trust: Discovering the Algorithm for Rule Conflict Resolution in the Aṣṭādhyāyī*](https://doi.org/10.17863/CAM.80099). PhD thesis, University of Cambridge [DataCite gives 2021, the university 2022]; `scharf-2022` **Scharf, Peter M.** (2022). [Review of *In Pāṇini We Trust*](https://sanskritlibrary.org/pub/scharf-ReviewOfRajpopat-InPaniniWeTrust.pdf). The Sanskrit Library, 23 December 2022; `kiparsky-2026` **[Kiparsky, Paul](https://en.wikipedia.org/wiki/Paul_Kiparsky)** (2026). [Reparsing Pāṇini](https://web.stanford.edu/~kiparsky/Papers/panini-2026.rev.pdf). Author's manuscript [venue U; it cites "Rajpopat 2025", a book version, U].

---

## 5. Ripple list (if the page is built)

One page, two places, plus two flags:
1. `metaphilosophy/india/index.md` l.44: entry `panini-1969`, author link Wikipedia → `/positioning/persons/p/panini/`. In-text l.20 stays routed to the entry.
2. Same entry, **Flag 1**: the *Kāśikā* quotation ("the other world") is credited to a file that holds only the sūtras; name the text actually read, or queue it (`plan/person-housekeeping/queue.md`, subject section).
3. Same entry, **Flag 2**: nothing to change there; record that the file is incomplete.
4. `nyaya.md` l.31 ("Pāṇini Office"): unchanged.

Backing that flows the other way (proposals, Jules's call):
- The linguistics landing: one sentence that the oldest surviving grammar is Pāṇini's, before the history that starts in 1786; the language plan's cross-link step asks for this.
- *Formal languages* or *Natural and formal languages*: one sentence on a rule-language with its own notation, only with a source for the comparison (§ 2.3, use and mention: none yet).
- The Bhartṛhari page (planned) points here for the grammar; this page points there for the philosophy.
- `plan/person-housekeeping/candidates.md`: Pāṇini leaves the list when built.

---

## 6. Discard list

- Legends (Śiva revealing the fourteen sound-lists; death by a lion; the dull pupil): out, or the Śiva story in a clause where the *Śivasūtras* are named (Kiparsky tells it [C, KE §5]).
- The poems attributed to him (*Jāmbavatīvijaya*); his mother's name; whether he was a Brahmin; whether he wrote [W].
- The dating arguments (coins, *yavanānī*, the Nanda king): detail; the range is enough.
- Counts of sūtras by recension; the 261 lists of the *Gaṇapāṭha*; the 292 possible abbreviations (42 used): at most one of these, as colour.
- The *siddha* principle, *antaraṅga*, word-integrity, *asiddhavat* (6.4.22): the specialists' reconstruction of rule order; one clause that the order of application is still argued over, with Kiparsky named.
- Rajpopat's thesis: widely reported in 2022 and rejected by the two specialists read; one sentence with both, or out. Proposal: out of the first build, kept here.
- Formal-language classifications of the grammar (context-sensitive, Turing-equivalent), Backus–Naur comparisons, "father of linguistics", "the Indian Euclid": priority and ranking claims from Wikipedia; out.
- Saussure's and Bopp's debt to the Sanskrit grammarians: the tradition's afterlife; out of a person page.
- Later schools (Cāndra, Kātantra, Navya grammar, Nāgeśa's *Paribhāṣenduśekhara*): out.

---

## 7. Sources opened

- **G1** GRETIL, *Aṣṭādhyāyī*, sūtra text extracted from Aryendra Sharma's edition of the *Kāśikā* (Hyderabad, 1969–85), input Mari Minamino; 3,951 sūtras, lacking 1.1.46–75. The file the site's entry links.
- **G2** GRETIL, *Aṣṭādhyāyī*, second e-text (input W. P. Lehmann; source edition not stated), 3,958 sūtras. https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_pANini-aSTAdhyAyI-alt.txt
- **G3** GRETIL, Patañjali, *Vyākaraṇa-Mahābhāṣya* (opening line only).
- **V1** Śrīśa Chandra Vasu, *The Ashṭádhyáyí of Páṇini*, Book I (Allahabad: Indian Press, 1891), OCR text of the scan of the Central Archaeological Library copy: https://archive.org/details/in.gov.ignca.27182 (sūtras 1.1.1, 1.1.49, 1.1.60, 1.1.66–68, 1.1.71, 1.4.2, 1.4.23, 1.4.49, 1.4.54 read). Book IV (DLI scan) was tried for 4.4.60: its OCR is unreadable.
- **KE** Paul Kiparsky, "Pāṇinian linguistics", author's copy, whole text. https://web.stanford.edu/~kiparsky/Papers/encycl.pdf
- **K09** Paul Kiparsky, "On the architecture of Pāṇini's grammar", author's copy, §1 and the passages on 1.4.2. https://web.stanford.edu/~kiparsky/Papers/hyderabad.pdf
- **K26** Paul Kiparsky, "Reparsing Pāṇini" (2026 manuscript), §§1, 3.1. https://web.stanford.edu/~kiparsky/Papers/panini-2026.rev.pdf
- **S1** Madhav Deshpande, "Language and testimony in classical Indian philosophy", *SEP* (rev. 13 June 2020), §2. https://plato.stanford.edu/entries/language-india/
- **I1** Stephanie Theodorou, "Bhartrihari (c. 450–510 C.E.)", *IEP*, §2 (its remarks on Pāṇini and Patañjali). https://iep.utm.edu/bhartrihari/
- **CAM** University of Cambridge, "Solving grammar's greatest puzzle" (press story on Rajpopat's thesis). https://www.cam.ac.uk/stories/solving-grammars-greatest-puzzle
- **SCH** Peter M. Scharf, review of Rajpopat, 23 December 2022 (p. 1). https://sanskritlibrary.org/pub/scharf-ReviewOfRajpopat-InPaniniWeTrust.pdf
- **CR** Crossref (Kiparsky 2009; Ingerman 1967) and DataCite (Rajpopat) records.
- **W** English Wikipedia through the API: "Pāṇini" (full text), identity checks (Pāṇini, Panini, Patanjali, Kātyāyana, Mahabhashya, Aṣṭādhyāyī, Paul Kiparsky, Frits Staal, George Cardona, Sris Chandra Basu, Otto von Böhtlingk, William Dwight Whitney).
- Site and notes: grep of `docs/`, `submissions/`, `plan/` (§ 1).

## 8. Open checks

1. Every Vasu quotation against the page images (V1), above all 1.1.68 and 1.4.2.
2. The *Kāśikā* on 4.4.60 ("the other world"), for the India landing: the text read and where.
3. Bloomfield, *Language* (1933), p. 11: the sentence and its page.
4. Chomsky, *Aspects of the Theory of Syntax* (1965), preface: the sentence on Pāṇini, before any mention.
5. Kiparsky 1994: volume and pages in the *Encyclopedia of Language and Linguistics*; whether the print date is 1994.
6. The dating literature in its own words (Cardona 1997; von Hinüber 1989; Falk 1993), if the page says more than a range.
7. Śalātura and Xuanzang: a source better than Wikipedia.
8. A named source for the comparison of 1.1.68 with use and mention, before it is made on any page.
9. The *Kāśikā*'s date and authors (seventh century, Vāmana and Jayāditya) from a source.
10. Whether the site's India entry should link GRETIL's second file as well (Flag 2).

## 9. Blocked sources

- Britannica (403): https://www.britannica.com/biography/Panini-Indian-grammarian
- DTIC copy of Chomsky's *Aspects* (403): https://apps.dtic.mil/sti/pdfs/AD0616323.pdf ; archive.org lending copies of *Aspects* (`aspectsoftheoryo00chom`) and of Bloomfield's *Language* (`language0000leon`): text and search-inside not available without borrowing.
- GRETIL directory listing (403); single files open. No *Kāśikā* file found under the names tried.
- Wikipedia REST API: 429 after about a dozen calls; the batch action API worked after a pause.

---

## Cold check (2026-12-22)

Independent check, by a reader who did not write the note. It wins over the body where the two differ.

**Opened again this round:** G1, G2 and G3 (parsed anew), KE, K09, K26, S1, I1, CAM and SCH in full text; the Crossref and DataCite records; the Wikipedia API (full text of "Pāṇini"; identity checks); grep of `docs/`.

**Opened new:**
- **VI** the page images of Vasu's Book I, same scan as V1: title page, Preface, Introduction p. 1, pp. 36, 55–56, 59–61, 64, 167–169, 172, 191.
- **KA** GRETIL's *Kāśikā* file, found through GRETIL's index page (https://gretil.sub.uni-goettingen.de/gretil.html, which opens): https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/6_sastra/1_gram/jvkasipu.htm
- **SC** the chronology supplement of S1: https://plato.stanford.edu/entries/language-india/chronology.html
- **S2** Malcolm Keating, "The literal–nonliteral distinction in classical Indian philosophy", *SEP* (first published 26 November 2016; substantive revision 15 January 2025): https://plato.stanford.edu/entries/literal-nonliteral-india/
- **KB** Kiparsky's own publication list (https://web.stanford.edu/~kiparsky/Pubs/bibl.pdf) and home page (https://web.stanford.edu/~kiparsky/).
- The Crossref record of the 2009 volume (10.1007/978-3-642-00155-0).

**Not opened:** Bloomfield (1933) and Chomsky (1965), lending copies only; Britannica (403); Springer's page for the 2009 volume (no text returned).

### Confirmed

- **Site (grep `docs/`):** one page names him, the India landing at l.20 and l.44, worded as the table has it; "Pāṇini Office" on the Nyāya page l.31 is a publisher; slug free, no other Pāṇini; nothing on the linguistics landing, *Language change* (the history opens on William Jones, 1786), *Formal languages*, Chomsky, Saussure or Tarski. Persons index: P heading l.326, roster l.328, Pauli first at l.331. The `bloomfield-1933` text is the one on the linguistics landing.
- **No encyclopedia entry on him:** `plato.stanford.edu/entries/panini/` and `iep.utm.edu/panini/` both return 404; an SEP search for his name returns S1 among its results.
- **G1 and G2:** 3,951 and 3,958 sūtras; G1 runs from 1.1.45 to 1.2.1 and lacks 1.1.46–75 (and 8.3.118–119); 4.4.60 reads *asti-nāsti-diṣṭaṃ matiḥ*. 113 sūtras with *chandas-* in G2 (115 in G1).
- **Sūtra texts**, by number, in one file or the other: 1.1.1, 1.1.49, 1.1.60, 1.1.66–68, 1.1.71, 1.3.2, 1.3.3, 1.3.9, 1.4.2, 1.4.23, 1.4.24, 1.4.42, 1.4.45, 1.4.49, 1.4.54, 3.1.1, 3.1.91, 6.1.77, 8.2.1, and the predecessors at 1.1.16, 1.2.25, 3.4.111, 5.4.112, 6.1.92, 6.1.123, 7.2.63, 8.3.18, 8.3.19, 8.4.67 (forms: see Corrected 3).
- **Vasu, now on the page images (VI); open check 1 is closed.** Title page: "The Ashṭádhyáyí of Páṇini. Translated into English by Śríśa Chandra Vasu, B.A. … Allahabad: Indian Press. 1891." 1.1.60 (p. 55): "The substitution of a blank (lopa) signifies disappearance." 1.1.68 (p. 61): "In this Grammar, when an operation is directed with regard to a word, the individual form of the word possessing meaning is to be understood, except with regard to a word which is a definition."; "This is a rule of interpretation."; "As when a person is called to bring a 'cow,' he brings the animal cow, and not the letters c, o, w." 1.1.71 (p. 64): "An initial letter, with a final इत् letter as a final, is the name of itself and of the intervening letters." 1.4.2 (p. 167): "When rules of equal force prohibit each other, then the last in the order herein given is to take effect." 1.4.54 (p. 191): "Whatever the speaker chooses as the independent, principal and absolute source of action is called kartâ or agent." The Introduction (p. 1) opens on *atha śabdānuśāsanam*, "Now an explanation of words", and calls it an *adhikāra* sūtra (the word in Devanagari): the trap of § 2.5 is real. It also has: "An aphorism or sûtra is of six kinds", definition, "key to interpretation" (*paribhāṣā*), general rule, restrictive rule, governing rule and extension by analogy: the tradition's six beside Kiparsky's four. From the OCR only: "are called vriddhi" (1.1.1), 1.4.23 and 1.4.49.
- **Vasu's Devanagari gives the sūtras the linked e-text lacks, in continuous form** (VI): *ṣaṣṭhī sthāneyogā* (49), *adarśanaṃ lopaḥ* (60), *tasminn iti nirdiṣṭe pūrvasya* (66), *tasmād ity uttarasya* (67), *svaṃ rūpaṃ śabdasyāśabdasaṃjñā* (68), *ādir antyena sahetā* (71); also *vipratiṣedhe paraṃ kāryam* (1.4.2) and *svatantraḥ kartā* (1.4.54).
- **KE:** every quotation in §§ 2.1–2.7 is in the text as given, in the sections named: §1 *Pāṇini's grammar*, §2 *The Indian grammatical tradition*, §3 *The method of grammatical analysis*, §4 *Morphology/Syntax*, §5 *Phonology and phonetics*, §6 *Outlook*. The case frame (genitive, nominative, ablative, locative), 6.1.77 as the worked example, the Śiva legend and Bloomfield's phrase (without a page) are there.
- **K09:** "in case of conflict, the last (rule) is to be applied"; "Each school of linguistics seems to fashion its own portrait of Pāṇini"; "seem to uncannily anticipate … in the first place)"; "anachronistic judgments"; the Whitney sentence in n. 1. **K26:** "Thanks to the practice of verbatim oral transmission, the text of the Aṣṭādhyāyī has been transmitted rather accurately" (§1); the Kielhorn sentence (§1); "My conclusion, sadly, is (1) … ill-defined, and (2) … wrong" (§3.1). **SCH** p. 1 and **CAM** as quoted; CAM also gives the traditional reading as "In the event of a conflict between two rules of equal strength, the rule that comes later in the grammar's serial order wins."
- **S1 §2:** "Pāṇini (400 bce)"; "sub-domains of a unified language, which is not restricted by any temporality"; Kātyāyana and Patañjali "(200–100 bce)"; the relation of word and meaning established (*siddha*) and, for Patañjali, eternal (*nitya*). **I1 §2:** "Pânini (7th century BCE)"; "Around 150 BCE, Patanjali wrote the Mahâbhâshya".
- **Wikipedia, "Pāṇini":** the lead sentences as quoted; Cardona (1997), von Hinüber (1989) and Falk (1993) as reported; Śalāturīya in an eighth-century inscription and Xuanzang; 3,959 and 3,996 in the one article; "Panini" is a disambiguation page; `Sris_Chandra_Basu` (1861–1918) is the translator; `Paul_Kiparsky` is the linguist; no article for Madhav Deshpande, Peter Scharf or Rishi Rajpopat.
- **Records:** Crossref, Kiparsky 2009: title, *Lecture Notes in Computer Science*, pp. 33–94; Ingerman, "“Pānini-Backus Form” suggested", *Communications of the ACM* 10(3): 137, March 1967. DataCite, Rajpopat: publication year 2021 (issued 15 July 2021, available 12 January 2022). S1's dates and author.

### Corrected

1. **"Five sūtras with *bhāṣāyām*" (§ 2.6):** seven, in both files: 3.2.108, 4.1.62, 4.3.143, 6.1.181, 6.3.20, 7.2.88, 8.2.98.
2. ***prācām* (§ 2.2):** 1.1.75, 3.1.90 and 3.4.18 are three of about twenty (G1 has sixteen more, among them 2.4.60, 4.1.17, 4.2.120; G2 writes most as *prāc-ām*, which is why a search found three). Examples, not a tally.
3. **The Sanskrit as quoted is the note's normalisation, not what the files print.** G2 is an analysed text, with sandhi undone and morphemes hyphenated (its header: "analytic hyphens have been retained"): *tasmin=iti nirdiṣṭe pūrvasya*, *svaṃ rūpaṃ śabdasya=a-śabda-saṃjñā*, *ādir antyena saha=itā*, *a-darśanaṃ lopaḥ*. G1 prints *iko yaṇaci* (6.1.77), *pūrvatra asiddham* (8.2.1) and, with a slip, *kartrur īpsitatamaṃ karma* (1.4.49); 5.4.112 names Senaka only in G2 (G1: *gireś ca*). The standard continuous forms the note gives are right: K09 prints *pūrvatrāsiddham* and KE *iko yaṇ aci*, and Vasu's Devanagari carries the rest (Confirmed). So a page quotes the gap sūtras with Vasu's print as witness, not G2; and the entry proposal of § 4 ("sūtras 1.1.46–75 from GRETIL's second e-text") should say that file is an analysed text, or name Vasu instead.
4. **Vasu on 1.1.49 is cut short.** The sentence runs: "The force of the genitive case in a sûtra is that of the phrase "in the place of" when no special rules qualify the sense of the genitive." (p. 36). Quote it whole or mark the cut.
5. **Vasu translates Pāṇini as the *Kāśikā* reads him**, and says so: "we have underta[ken] to translate Pâṇini's aphorisms, as explained in the well-known comment[ary] called the Kâśikâ … We have closely followed this commentary" (Preface, VI; the scan cuts the line ends, restored in brackets). At 1.4.2 "of equal force" is the commentary's gloss (*tulyabala-virodho vipratiṣedhaḥ*, KA), not a word of the sūtra, and Vasu's example (7.3.102 against 7.3.103, p. 168) is the reading K26 reports Buiskool rejecting. Option (a) of § 3 for 1.4.2 would therefore print the traditional general reading that § 2.3 says the page should not present. Use Kiparsky's gloss for 1.4.2 ("in case of conflict, the last (rule) is to be applied"), or quote Vasu as the tradition's reading, named.
6. **The section 1.4.2 governs.** KE has "(1.4–2.3)"; K26 has "the specific section 1.4-2.2 that it heads", and Vasu on 1.4.1 "up to the aphorism Kaḍârâḥ Karmadhâraye (II. 2. 38)" (p. 167). Give it as 1.4.1–2.2.38; KE's figure only inside the quotation. K26 also names who restricted the rule: Faddegon (1936) first, then Buiskool, Scharfe, Shefts, Cardona, Joshi and Roodbergen: "Modern scholars agree" has names.
7. **8.2.1 and "the last three quarters" are K09's, not KE's.** KE says only "a block of rules at the end of the grammar". K09 §1: "The most important group extends from 8.2.1 though [sic] the last three sections of the grammar, and is called the Tripādī 'Three Sections'" [C]. Change the key.
8. **"Zero" (§ 2.3 word test).** Not only the modern linguists' word: Vasu (1891, p. 56) already writes "this grammatical zero has all the rights and liabilities of the thing which it replaces" and "like different sorts of zeroes of a Mathematician". It is still not the sūtra's word (*adarśana*, *lopa*).
9. **Own words and the tradition's (§ 2.6).** A search of the sūtra text separates them: *saṃjñā*, *it*, *lopa*, *kāraka*, *asiddha*, *pratyaya*, *bhāṣā*, *chandas*, *vipratiṣedha* (once, 1.4.2) and *adhikāra* (once, 1.3.11) occur in the sūtras; *paribhāṣā*, *anuvṛtti*, *pratyāhāra*, *anubandha*, *vyākaraṇa* and *lāghava* do not [C, G1 and G2]: these are the tradition's. *Saṃskṛta* occurs three times (4.2.16, 4.4.3, 4.4.134), never of the language so far as the wording shows (*saṃskṛtaṃ bhakṣāḥ*); the sense rests on no translation opened [U].
10. **Rajpopat (§ 2.3, § 4).** K26 reviews the **book**, not the thesis: its §3 is headed "Rajpopat 2025" and its bibliography has "Rajpopat, Rishi. 2025. Pāṇini's Perfect Rule. Cambridge, MA and London: Harvard University Press." It names the two reviews of the dissertation, "Scharf (2022) and Bodas (2022), both of them unpublished". Scharf heads the thesis "Ph.D. dissertation, University of Cambridge, 2021"; DataCite says 2021; the university says 2022 ("published on 15th December 2022"). If the sentence is kept it needs the book's entry as well (not checked at the publisher), and "rejected by the two specialists read" should say which work each addresses. K26's venue is no longer unknown: "In *Cracow Indological Studies* 2026" [C, KB home page].
11. **`kiparsky-1994` (open check 5 closed).** "Pāṇinian Linguistics. R.E. Asher, ed., Encyclopedia of Language and Linguistics, p. 2918-2923. Oxford, New York: Pergamon Press, 1994. Reprinted in R. Asher (ed.), Concise History of the Language Sciences. Pergamon Press, 1995." [C, KB]. His home page dates the same paper "1993": conflict, recorded. Volume number still [U].
12. **`kiparsky-2009`.** Editors now [C, Crossref book record]: Gérard Huet, Amba Kulkarni, Peter Scharf; the volume's subtitle is "First and Second International Symposia … Revised Selected and Invited Papers"; the series number 5402 stays [U]. KB describes the paper as "Three lectures delivered at the Hyderabad Conference on the Architecture of Grammar, Jan. 2002".
13. **The *Kāśikā* (open checks 2 and 9 closed; Flag 1 answered).** Authors and date: SC lists "Vāmana, Jayāditya" under "Seventh century ce" [C]. The text is on GRETIL (KA), same edition and typist as G1; the note's "no Kāśikā file found" came from guessing file names. On 4.4.60 it reads: *paraloko 'sti iti yasya matiḥ sa āstikaḥ / tadviparīto nāstikaḥ* ("he whose opinion is that the other world exists is an *āstika*; the opposite, a *nāstika*": the checker's gloss, not for quotation). So the landing's "the other world" is the page's own English for *paraloka*, and the file to link for it is KA. KA has the same gap (1.1.46–75) as G1.
14. **`patanjali-1880`.** The e-text's header gives the edition [C, G3]: "Franz Kielhorn (Bombay 1880-1885), revised by K.V. Abhyankar (Poona 1972-1996)", input George Cardona. Name the revision in the entry.
15. **The date, from the SEP alone, three ways:** "400 bce" (S1 §2); "Pāṇini, Yāska" under "Fifth century bce" (SC); "ca 4th century BCE" (S2). SC also sets Kātyāyana in the third century BCE and Patañjali in the second, against "(200–100 bce)" for both in S1's text; S2 agrees with SC. The title "c. 5th–4th century BCE" is exactly what the SEP's statements span. Wikipedia's body has "between the 7th or 6th and 4th century BCE" beside the lead's "6th–5th and 4th".
16. **Predecessors (§ 2.1).** The list leaves out Cākravarmaṇa (6.1.130); Wikipedia counts "at least ten", with Yāska. Write "ten" with the missing name, or KE's "a number of earlier grammarians".
17. **Small things in KE's wording.** The sentence ends "…yet written, and continues to adopt technical ideas from it"; "(4) operational rules (vṛtti)" has a gloss the note drops; "muṇitraya" is KE's misprint for *munitraya* and should not travel to a page. The "beware" quotation is in § 2.6 of the note, not § 2.7 as § 2.2 says.
18. **`vasu-1891`.** The diacritics of the printed title are now [C, VI]. The publisher's notice is signed "Pâṇini Office, Allahabad"; the title page names the Indian Press. The linked scan lacks pp. 170–171 (it goes from p. 169, § 4–6, to p. 172, § 13) [C, VI]: sūtras 1.4.7–12, none of them cited.
19. **GRETIL (§ 9).** The index page opens and lists every file; only directory listings are refused. G2 is described there as "input under the guidance of W. P. Lehmann"; its header points to a 1987 TeX Users Group paper, converted by Stefan Baums.

### Field view or the note's selection

- **One author carries the page.** KE, K09 and K26 are all Kiparsky, who is a party to the dispute over rule order (the *siddha* principle is his and Joshi's). The note attributes carefully; the page should too, and the Vasu quotations are the only second voice, and they are the *Kāśikā*'s.
- **"The oldest that survives" (§ 2.1; the proposed sentence for the linguistics landing):** no source opened says it. KE gives only that he cites earlier grammarians "whose works have not survived", and that the method grew out of the Prātiśākhyas, which do survive. [U] until a source says "oldest surviving grammar".
- **"Treatises on Vedic recitation"** is the note's gloss of *Prātiśākhya*; KE describes them as giving "the phonological rules relating the word-by-word (padapāṭha) version of Vedic works to their connected text".
- **Persons-index summary, clause by clause.** "about 4,000 short rules", "rules about rules (*paribhāṣā*)", "markers and abbreviations", "*kāraka* roles": backed (the term *paribhāṣā* is the tradition's, see 9). "the ordering of general and special rules": KE says the special rule supersedes the general one in the shared domain; "ordering" is not its word. "modern linguists read it as a generative grammar": the sentence behind it is one generative linguist's ("Modern linguistics acknowledges it as the most complete generative grammar…"), and K09 says each school draws its own portrait; "has been read as" or "generative linguists read it as" is what the sources carry.
- **Opening link (judgement).** With no entry on him, the note's form (the Nāgārjuna model: no link on the name, the work's entry linked, S1 through a phrase) fits the model pages. S1 gives him one paragraph, so it backs the date and the "atemporal language" remark and little else. The other form on the site is a Wikipedia link on the name (as on the Schleicher page, and as the landing's entry links him now). Jules's call.
- **Title form.** The index's ancient persons carry year ranges ("Nāgārjuna (c. 150–c. 250 CE)", "Democritus (c. 460–c. 370 BCE)"); a century range would be the first of its kind there. No source gives years for him.
- **A second place on the site (§ 5).** *Mīmāṃsā and Vedānta* l.24 lists "grammar" among Mādhava's sixteen systems; Mādhava's chapter is "The Pāṇini-darśana". Not a mention of the person, but the one place the school is named; it could link to him.
- **A public-domain witness for the worked rule.** Vasu on 1.1.66 uses 6.1.77 himself: "The literal translation of the sûtra being:—'Of इक् there is यण् in अच्.'" (p. 60) [C, VI].

### Could not check

- Bloomfield, *Language* (1933), the phrase and its page; Chomsky, *Aspects* (1965), the sentence (Wikipedia has only "Chomsky himself has said that the first generative grammar in the modern sense was Pāṇini's grammar", no quotation). Lending copies: https://archive.org/details/language0000leon and https://archive.org/details/aspectsoftheoryo00chom
- Cardona (1997), von Hinüber (1989), Falk (1993) in their own words; the epithet *Śālāturīya* and Xuanzang beyond Wikipedia.
- A named source for the comparison of 1.1.68 with use and mention: none in KE, K09, K26 or Wikipedia.
- The source edition behind G2; the volume of the 1994 encyclopedia; the series number of the 2009 volume; Rajpopat's 2025 book at the publisher.
- Whitney's own text; what Ingerman's note argues.
