# Tone-of-voice review of the whole site

Jules, 2026-12-24. Every section is reviewed for tone of voice and form only, one section at a time, and every page that fails is rebuilt where possible. Why: in the rebuild rounds of 2026-12-23 source checks took the place of the tone-of-voice review and the pages drifted from the template. Results and recommendations: `report.md` beside this file. Finished steps leave this file.

**Now:** persons. The two model pages, Woese (scientist) and Saussure (thinker), are reworked and source-checked; the voice files and the reviewer agent are in line. The 160 rebuilt person pages are reviewed: 118 rewrite, 41 light (`report.md`, reports in `persons/`). Each reworked page opens with a summary of the contribution (at most 100 words, target 50), stored in the front matter and shown on the persons page too; all 378 entries have moved into the person files, and the summary shows on a page when it is reworked. Next step: the rework, in batches, the pages with broken pointers first.

**Batches.** Commit and push after each finished batch (Jules, 2026-12-24); no deploy. Done, all of the 160: the models Woese and Saussure; batch 1: Frege, D. S. Wilson, Lovelock, Pinker, Skinner, Mayr, Bakhtin, Leibniz, von Neumann, Carnap; batch 2: Nishida, Kelly, Tomasello, Nāgārjuna, Carroll, Fichte, Wong, B. Williams, Planck, Prigogine, Taylor, Kauffman. batch 3: Darwin, Dawkins, Gould (an older page, not one of the 160), Haldane, Russell, Putnam, Chomsky, Hume, Aristotle, G. Bateson, Vygotsky, Ostrom; batch 4: Plato, Locke, Dewey, Popper, Einstein, Boltzmann, Maxwell, Walker, Derrida, Sartre, Varela, Maturana; batch 5: Dennett, Searle, Fodor, Nietzsche, Spencer, Lewontin, Mendel, Holland, Cronin, Lawvere, Bohr, Broad; batch 6: Jakobson, Deleuze, Piaget, Hull, Richerson, Chalmers, Goodman, Goethe, Penrose, Pauli, Ricoeur, Wiener; batch 7: Levinas, Dilthey, Berlin, Sebeok, Lyell, Eldredge, J. Huxley, G. C. Williams, Wheeler, Heisenberg, Bedau, Arthur. Batch 8: Renouvier, Sellars, MacIntyre, Brandom, Fisher, Langton, Henrich, Crick, Hayek, Lévi-Strauss, Śaṅkara, Eilenberg. Batch 9: William Bateson, Jessica Wilson, Kimura, Bohm, von Foerster, Melanie Mitchell, Garfield, Gell-Mann, Schiller, Adam Smith, Heraclitus, Sandel. Batch 10: Cosmides, Sen, Hobbes, Luhmann, Marcuse, Durkheim, Zermelo, Proudhon, De Man, John Bell, Schumpeter, Veblen. Batch 11: Michael Polanyi, Philip Anderson, Loschmidt, Eddington, MacArthur, Ashby, Bradley, Axelrod, Edelman, Kropotkin, Connolly, Jonas. Batch 12: T. H. Morgan, Baars, Zenil, Bak, Rancière, Lyotard, Murdoch, Nussbaum, Wynne-Edwards, Galton, Castoriadis, Oakeshott. Batch 13: Jung, Moffett, Lorenz, Pearson, Hutcheson, Barabási, Bartlett, Thomas Schelling, Bertalanffy, Holling, Kierkegaard, Sumner. Batch 14, the last six: Laski, Wolfram, Ohta, Hermann Cohen, Malthus, Sapolsky. **The older person pages** (216, not part of the rebuild; their facts were not checked before, so every statement kept is checked at a source first), most linked first. Under way, batch 15: Kant, Hegel, Descartes, Heidegger, Husserl, Merleau-Ponty, Wittgenstein, Rorty, Habermas, Whitehead, James, Peirce. After each batch the inbound points are checked again on the finished pages: every place on the site that says "told under" or "told on" one of them, every point a linking page gives as this person's, and that a person link goes to the right person.

## Order

1. **Persons** (377 files): first the 160 rebuilt on 2026-12-23, then the others. Two groups: thinkers (they argued) and scientists (they found).
2. **Subjects** (277): standalone subjects, pages within a subject, technical pages, landing pages last. Model pages to be chosen per kind.
3. **Rings** (about 32).
4. **Seed** (12), then **Reality** (10).
5. **Language, Vocabulary, Tools** (about 25).
6. **Real life** (15). First its guidance: `tone-of-voice/real-life-section.md` is out of date.
7. **Engineering** (57).
8. **Blog** (78 posts): report only.

## How a section goes

1. Check that the guidance is current; settle what is not.
2. Agree one model page per kind.
3. Review by the reviewer agent, about eight pages each, voice and form only, compared with the model page and with the older version of the page (for the rebuilt pages, `git show 1f16c096:<path>`). Per page: keep, light or rewrite; the reasons with a quotation; ideas and terms lost. Verdicts go into the report.
4. Compare with the findings of `submissions/site-review-2026-12-24.md` on the same pages; nothing is put to Jules twice.
5. Before a page is reworked: read every passage that links to it, in full, and list what each expects to find; check the list again afterwards.
6. Rework one page as a sample for Jules. Then the rest, always against the model page, never against the batch before. The checked facts, references and critics stay. Research notes: in `submissions/`, the removed ones in git at f8b77218.
7. Second review by the reviewer agent; a source check, separately, of every statement that is new or came back from the older version.
8. Apply the findings, then check what was added or changed in doing so, in the same two ways (`process/page-done.md` step 4b). Only then is the page shown to Jules.
9. Commit on Jules's word.

Persons and subjects: Claude reworks. Rings, seed, reality: wording that interprets goes to Jules one point at a time. Blog: Jules's voice, reported only.

**Afterwards, a job of its own (Jules, 2026-12-24):** compact the person summaries, all together, from the limit of 100 words towards the target of 50.

**Deploy:** the pages rebuilt on 2026-12-23 are on `main` and not live. No deploy from `main` before their rework is done, unless Jules decides otherwise.
