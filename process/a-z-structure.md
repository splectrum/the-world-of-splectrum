# A-Z structure — guidelines

Structural conventions for entries in the A-Z sections (Language, Vocabulary, Tools).

## Flat lookup, hierarchical groups

The A-Z is a flat alphabetical lookup. Every entry lives at its letter: `a-z/{letter}/{slug}/`.

Some entries are **hierarchical groups** — a group page with internal structure (sections, sub-entries). Members of a group appear in the flat A-Z at their own letter, pointing back to their position in the group hierarchy.

Example: a group entry holds its members as sections within the group page. If a member warranted its own entry (e.g. a standalone vocabulary), it would appear at its own letter in the A-Z with a pointer back into the group.

## The Language section has no A-Z for now

The Language A-Z held no entries and was removed on 2026-12-15. It comes back when there are entries to put in it.

## The Vocabulary section has no A-Z for now

Since 2026-12-15 the Vocabulary section carries a glossary instead of an A-Z (`tone-of-voice/bottom-row-section.md`): SPLectrum's own terms live in the SPLectrum Glossary, `/vocabulary/splectrum/`, each marked with where it is mainly at home (seed, language, positioning), with a section of borrowed terms in the sense SPLectrum uses them. The engineering terms live in the HAICC Platform Glossary, `/vocabulary/haicc-platform/`. All glossaries live in the Vocabulary section, and other sections point to them there rather than holding glossaries of their own; where an engineering term translates a seed term (protocol for language game, data owner for subject), it links across. HAICC itself stays out of the SPLectrum Glossary for now; the HAICC narrative is to be reworked with the engineering update. The two glossaries replaced the separate SPL Seed, SPL Engineering, SPL Positioning, HAICC and Wittgenstein entries, which had let the same term drift between pages. The A-Z returns when vocabularies and the language games within them become worthwhile.

## Internal structure is not public

Don't explain the A-Z's structural conventions (hierarchical groups, member pointers, etc.) on the public pages. The structure should be self-evident from the entries themselves. These guidelines are for authors, not readers.
