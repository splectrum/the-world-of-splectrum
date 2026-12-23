# Link check 2026-12-24 (run 2026-12-23)

Repo at commit 8914ed1; read-only on `docs/`. Script: `submissions/link-check-2026-12-24.py`. Fixes are proposed, not applied.

## Summary

- External link occurrences: 8623; unique URLs checked: 5674 (Wikipedia 1937, DOI 1744, other 1993).
- Broken: 30 unique URLs (31 occurrences).
- Redirected (moved or renamed target; listed for updating, none dead): 33 URLs (43 occurrences). Trivial redirects (http to https, www, diacritic or full-name Wikipedia titles for the same article) are not counted.
- DOIs: all 1744 unique DOIs are registered (1728 Crossref, 5 DataCite, 11 handle-only: 10.11501 NDL Japan and 10.14619); none broken.
- Wrong target: 1 URL (2 occurrences), a disambiguation page. The checker also raised 53 candidates (label against article title, sports/music/company descriptions on person pages, DOI and archive.org title against the entry text); all were read by hand and none is a wrong target. The 34 Wikipedia titles with no description were read from their opening sentences and are the persons meant (no namesake traps found).
- Possibly unlawful copies: no shadow-library or user-upload host of any kind (libgen, Sci-Hub, Z-Library, Anna's Archive, Scribd, Academia, ResearchGate and similar: none). 5 archive.org items are listed for a look, none of them clearly unlawful (Internet Archive's own periodical scans, a public-domain Frege text uploaded by a user, a Digital Library of India scan).
- Internal links checked: 19244; misses: 3 (anchors and pages).
- Could not be verified automatically (blocked 401/403/202/405 etc.): 119 URLs; listed at the end.

## Findings by page

Category per row: broken, redirected, wrong-target, unlawful?. Line numbers are in the Markdown source.

### `docs/_posts/2026-03-17-teaming-up-with-my-alter-ego.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 19 | `https://docs.anthropic.com/en/docs/claude-code` | redirected: -> https://code.claude.com/docs/en/overview | update to https://code.claude.com/docs/en/overview |

### `docs/_posts/2026-09-12-the-box-the-basement-and-the-factory-setting.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 27 | `https://en.wikipedia.org/wiki/Robert_C._Berwick` | broken: Wikipedia page does not exist ; suggestions: Robert C. Brickell, Robert Bewick, Robert Borwick, 1st Baron Borwick | remove link, keep text (no English article; searched) |

### `docs/_posts/2026-10-12-emergence-one-word-many-meanings.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 21 | `https://uva.theopenscholar.com/files/paul-humphreys/files/emergence_8.pdf` | broken: HTTP 404 | 404 on the host; find a current copy of Humphreys, or remove link, keep text (not searched) |

### `docs/engineering/our-software/hyperdrive-fuse/index.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 16 | `https://github.com/pear-full-square/hyperdrive-fuse` | broken: HTTP 404 | 404 (repository private, renamed or removed): Jules to confirm the current URL; our own software page |

### `docs/haicc.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 18 | `https://www.anthropic.com/claude` | redirected: -> https://claude.com/product/overview | update to https://claude.com/product/overview |
| 18 | `https://docs.anthropic.com/en/docs/claude-code` | redirected: -> https://code.claude.com/docs/en/overview | update to https://code.claude.com/docs/en/overview |

### `docs/p2p.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 18 | `https://docs.pear.holepunch.to` | broken: HTTP err ConnectionError HTTPSConnectionPool(host='docs.pear.holepunch.to', port=443): Max retries exceeded with url: / (Caus | host no longer resolves; https://docs.pears.com/ (200; already used on 50+ other lines) |

### `docs/positioning/persons/a/aristotle.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 124 | `https://www.darwinproject.ac.uk/letter/DCP-LETT-13697.xml` | redirected: -> https://www.darwinproject.ac.uk/view/letters/DCP-LETT-13697 | update to https://www.darwinproject.ac.uk/view/letters/DCP-LETT-13697 |

### `docs/positioning/persons/a/arthur.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 24 | `https://en.wikipedia.org/wiki/Santa_Fe_Artificial_Stock_Market` | broken: Wikipedia page does not exist | remove link, keep text, or link https://en.wikipedia.org/wiki/Agent-based_computational_economics (exists) |

### `docs/positioning/persons/a/axelrod.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 42 | `https://en.wikipedia.org/wiki/Michael_D._Cohen` | wrong-target: disambiguation page: Michael D. Cohen | https://en.wikipedia.org/wiki/Michael_D._Cohen_(academic) (American academic studying complex systems; the unqualified title is a disambiguation page) |

### `docs/positioning/persons/b/bennett.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 12 | `https://en.wikipedia.org/wiki/David_Turnbull_(physicist)` | broken: Wikipedia page does not exist | https://en.wikipedia.org/wiki/David_Turnbull_(materials_scientist) (American materials scientist, 1915-2007; checked) |

### `docs/positioning/persons/b/berlin.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 64 | `https://en.wikipedia.org/wiki/George_Crowder` | broken: Wikipedia page does not exist ; suggestions: George Crowe, George Crocker (businessman), George Crowe (ice hockey) | remove link, keep text (no English article) |

### `docs/positioning/persons/b/bertalanffy.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 12 | `https://en.wikipedia.org/wiki/Ralph_Wendell_Gerard` | broken: Wikipedia page does not exist | remove link, keep text (no English article) |

### `docs/positioning/persons/b/bowlby.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 44 | `https://iris.who.int/handle/10665/40724` | redirected: -> https://iris.who.int/items/b46ac615-404a-40e8-8d9a-e286f515f0ca | update to https://iris.who.int/items/b46ac615-404a-40e8-8d9a-e286f515f0ca |
| 61 | `https://iris.who.int/handle/10665/37819` | redirected: -> https://iris.who.int/items/e9fec390-1306-4bf0-a6ba-2cb88287ec49 | update to https://iris.who.int/items/e9fec390-1306-4bf0-a6ba-2cb88287ec49 |

### `docs/positioning/persons/c/campbell.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 47 | `https://journals.sfu.ca/jmde/index.php/jmde_1/article/view/297` | redirected: -> https://jmde.com/index.php/jmde_1/article/view/297 | update to https://jmde.com/index.php/jmde_1/article/view/297 |

### `docs/positioning/persons/c/cassirer.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 32 | `https://en.wikipedia.org/wiki/John_Michael_Krois` | broken: Wikipedia page does not exist ; suggestions: John Michael Krebs, John Michael Crossland, John Michael Cross | remove link, keep text (no English article) |
| 32 | `https://en.wikipedia.org/wiki/Heinz_Paetzold` | broken: Wikipedia page does not exist | remove link, keep text (no English article) |

### `docs/positioning/persons/c/clark-a.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 58 | `http://hdl.handle.net/1842/1443` | redirected: -> https://era.ed.ac.uk/items/dcf55570-9c7e-4078-92de-5ccce6fec1b4 | update to https://era.ed.ac.uk/items/dcf55570-9c7e-4078-92de-5ccce6fec1b4 |

### `docs/positioning/persons/d/darwin.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 75 | `https://www.darwinproject.ac.uk/letter/DCP-LETT-729.xml` | redirected: -> https://www.darwinproject.ac.uk/view/letters/DCP-LETT-729 | update to https://www.darwinproject.ac.uk/view/letters/DCP-LETT-729 |
| 77 | `https://www.darwinproject.ac.uk/letter/DCP-LETT-1489.xml` | redirected: -> https://www.darwinproject.ac.uk/view/letters/DCP-LETT-1489 | update to https://www.darwinproject.ac.uk/view/letters/DCP-LETT-1489 |

### `docs/positioning/persons/f/fedorenko.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 55 | `https://www.evlab.mit.edu/s/Fedorenko_CVredux_Sept24_2026.pdf` | redirected: -> https://static1.squarespace.com/static/64c800a2f333f04f50bf2020/t/6ab675f9e868a879f0605178/1790342649632/Fedorenko_CVredux_Sept24_2026.pdf | update to https://static1.squarespace.com/static/64c800a2f333f04f50bf2020/t/6ab675f9e868a879f0605178/1790342649632/Fedorenko_CVredux_Sept24_2026.pdf |

### `docs/positioning/persons/f/frege.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 43 | `https://archive.org/details/frege_sinn_und_bedeutung` | unlawful?: archive.org item 'Sinn und Bedeutung' (1982), not a lending/print-disabled copy; collections ['booksbylanguage', 'booksbylanguage_german']; uploader alter.psap@pm.me | Frege 1892 is public domain; the item is a user upload of a reprint scan; acceptable if the text is the 1892 original |

### `docs/positioning/persons/g/grothendieck.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 12 | `https://en.wikipedia.org/wiki/Camp_de_Rieucros` | broken: Wikipedia page does not exist | https://en.wikipedia.org/wiki/Rieucros_Camp (French internment camp; checked) |

### `docs/positioning/persons/h/haraway.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 48 | `https://egs.edu/biography/donna-haraway/` | redirected: -> https://pact.egs.edu/biography/donna-haraway/ (host moved; the first run's connection error was the old host dropping the request) | https://pact.egs.edu/biography/donna-haraway/ (200) |

### `docs/positioning/persons/h/holland.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 24 | `https://en.wikipedia.org/wiki/Michael_D._Cohen` | wrong-target: disambiguation page: Michael D. Cohen | https://en.wikipedia.org/wiki/Michael_D._Cohen_(academic) (American academic studying complex systems; the unqualified title is a disambiguation page) |

### `docs/positioning/persons/h/huxley.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 62 | `https://www.darwinproject.ac.uk/letter/DCP-LETT-2544.xml` | redirected: -> https://www.darwinproject.ac.uk/view/letters/DCP-LETT-2544 | update to https://www.darwinproject.ac.uk/view/letters/DCP-LETT-2544 |

### `docs/positioning/persons/k/kitcher.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 22 | `https://en.wikipedia.org/wiki/Barry_Barnes_(sociologist)` | broken: Wikipedia page does not exist | https://en.wikipedia.org/wiki/S._Barry_Barnes (British sociologist; 'Barry Barnes' is a disambiguation page) |

### `docs/positioning/persons/k/kleppmann.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 12 | `https://www.cst.cam.ac.uk/people/mk428` | redirected: -> https://martin.kleppmann.com/ | update to https://martin.kleppmann.com/ |

### `docs/positioning/persons/k/kolmogorov.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 66 | `https://www.mathnet.ru/eng/ppi68` | redirected: -> https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=ppi&paperid=68&option_lang=eng | update to https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=ppi&paperid=68&option_lang=eng |

### `docs/positioning/persons/l/lamarck.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 53 | `https://www.darwinproject.ac.uk/letter/DCP-LETT-729.xml` | redirected: -> https://www.darwinproject.ac.uk/view/letters/DCP-LETT-729 | update to https://www.darwinproject.ac.uk/view/letters/DCP-LETT-729 |

### `docs/positioning/persons/l/lambek.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 53 | `https://archive.org/details/sim_american-mathematical-monthly_1958-03_65_3` | unlawful?: archive.org item 'The American Mathematical Monthly  1958-03: Vol 65 Iss 3' (1958), not a lending/print-disabled copy; collections ['periodicals', 'pub_american-mathematical-monthly', 'sim_microfilm'] | no change expected: Internet Archive's own periodical-microfilm scan (pre-1964 issue, outside renewal); Jules to confirm |

### `docs/positioning/persons/l/langton.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 20 | `https://en.wikipedia.org/wiki/Kristian_Lindgren` | broken: Wikipedia page does not exist | remove link, keep text (no English article) |

### `docs/positioning/persons/l/lewontin.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 79 | `https://en.wikipedia.org/wiki/Kevin_Laland` | redirected: Kevin Laland -> Kevin Lala [British evolutionary biologist] | works via redirect, but the article currently sits under the title 'Kevin Lala' (a recent bad move on Wikipedia, touched 2026-12-21); keep the link, re-check later |

### `docs/positioning/persons/l/lyell.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 46 | `https://www.darwinproject.ac.uk/letter/DCP-LETT-771.xml` | redirected: -> https://www.darwinproject.ac.uk/view/letters/DCP-LETT-771 | update to https://www.darwinproject.ac.uk/view/letters/DCP-LETT-771 |

### `docs/positioning/persons/m/maynard-smith.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 40 | `https://en.wikipedia.org/wiki/Richard_Michod` | broken: Wikipedia page does not exist ; suggestions: Richard Michelson, Richard Michaels, Richard Michael Levey | remove link, keep text (no English article under Richard Michod or Richard E. Michod) |

### `docs/positioning/persons/m/mccarthy-j.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 47 | `http://hdl.handle.net/10427/56704` | redirected: -> https://dl.tufts.edu/concern/pdfs/7d279568g | update to https://dl.tufts.edu/concern/pdfs/7d279568g |

### `docs/positioning/persons/s/sankara.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 14 | `https://en.wikipedia.org/wiki/Puri_Govardhan_Math` | broken: Wikipedia page does not exist | https://en.wikipedia.org/wiki/Govardhan_Math (religious institution; checked) |
| 20 | `https://en.wikipedia.org/wiki/Badarayana` | redirected: Badarayana -> Brahma Sutras [Foundational text of the Vedānta school of Hindu philosophy] | redirects to Brahma Sutras (the author has no article of his own); acceptable if the text means the work, else link https://en.wikipedia.org/wiki/Brahma_Sutras |

### `docs/positioning/persons/s/sperber.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 40 | `https://en.wikipedia.org/wiki/Olivier_Morin_(cognitive_scientist)` | broken: Wikipedia page does not exist | remove link, keep text (no English article) |

### `docs/positioning/persons/t/tomasello.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 50 | `https://en.wikipedia.org/wiki/Daniel_Povinelli` | broken: Wikipedia page does not exist | remove link, keep text (no English article under Daniel Povinelli or Daniel J. Povinelli) |

### `docs/positioning/persons/t/tooby.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 32 | `https://en.wikipedia.org/wiki/David_Buller_(philosopher)` | broken: Wikipedia page does not exist ; suggestions: David Miller (philosopher) | https://en.wikipedia.org/wiki/David_Buller (American philosopher of science; checked) |

### `docs/positioning/persons/t/torvalds.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 14 | `https://en.wikipedia.org/wiki/Junio_Hamano` | redirected: Junio Hamano -> Git [Distributed version control software system] | no article (redirects to Git); remove link, keep text, or link https://en.wikipedia.org/wiki/Git |

### `docs/positioning/persons/w/whorf.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 52 | `https://archive.org/details/sim_technology-review_1940-04_42_6` | unlawful?: archive.org item 'Technology Review  1940-04: Vol 42 Iss 6' (1940), not a lending/print-disabled copy; collections ['periodicals', 'pub_technology-review', 'sim_microfilm']; uploader arthur+microfilm0 | no change expected: Internet Archive's own periodical-microfilm scan (pre-1964 issue, outside renewal); Jules to confirm |
| 53 | `https://archive.org/details/sim_technology-review_1940-12_43_2` | unlawful?: archive.org item 'Technology Review  1940-12: Vol 43 Iss 2' (1940), not a lending/print-disabled copy; collections ['periodicals', 'pub_technology-review', 'sim_microfilm']; uploader arthur+microfilm0 | no change expected: Internet Archive's own periodical-microfilm scan (pre-1964 issue, outside renewal); Jules to confirm |

### `docs/positioning/persons/w/wiener.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 12 | `https://en.wikipedia.org/wiki/Karl_Schmidt_(mathematician)` | broken: Wikipedia page does not exist | remove link, keep text (no article for Wiener's Harvard supervisor; 'Carl Schmidt' is a disambiguation page, not him) |

### `docs/positioning/persons/w/williamson.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 78 | `https://philosophy.web.ox.ac.uk/files/kail20paperpdf-0` | redirected: -> https://philosophy.site.ox.ac.uk/sites/g/files/vzsiac2486/files/philosophy/documents/media/kail20paper_0.pdf | update to https://philosophy.site.ox.ac.uk/sites/g/files/vzsiac2486/files/philosophy/documents/media/kail20paper_0.pdf |

### `docs/positioning/persons/w/wilson-ds.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 40 | `https://en.wikipedia.org/wiki/Paul_W._B._Atkins` | broken: Wikipedia page does not exist ; suggestions: Paul Watkins (Manson Family), Paul S. Atkins, Paul Atkinson (guitarist) | remove link, keep text (no English article) |

### `docs/positioning/persons/z/zurek.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 67 | `https://dzieje.pl/node/132186` | redirected: -> https://dzieje.pl/edukacja/fizyk-prof-wojciech-zurek-doktorem-honoris-causa-krakowskiej-agh | update to https://dzieje.pl/edukacja/fizyk-prof-wojciech-zurek-doktorem-honoris-causa-krakowskiej-agh |

### `docs/positioning/subjects/a/assembly-theory/development.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 65 | `https://longnow.org/seminars/02025/apr/01/informational-theory-life/` | redirected: -> https://longnow.org/talks/02025-walker/ | update to https://longnow.org/talks/02025-walker/ |

### `docs/positioning/subjects/a/avro/schemas-and-encoding.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 51 | `https://en.wikipedia.org/wiki/Variable-length_quantity` | redirected: Variable-length quantity -> Variable-length integer#Variable-length quantity [Encoding method for variable-length integers] | redirects to a section of Variable-length integer; fine, no change |

### `docs/positioning/subjects/c/complex-adaptive-systems/applications.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 18 | `https://en.wikipedia.org/wiki/Santa_Fe_Artificial_Stock_Market` | broken: Wikipedia page does not exist | remove link, keep text, or link https://en.wikipedia.org/wiki/Agent-based_computational_economics (exists) |

### `docs/positioning/subjects/c/complex-adaptive-systems/methodologies.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 22 | `https://en.wikipedia.org/wiki/Mesa_(agent-based_modeling)` | broken: Wikipedia page does not exist | link the project instead: https://github.com/projectmesa/mesa, or remove link, keep text |

### `docs/positioning/subjects/c/ct/category-theory-of-language.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 67 | `https://archive.org/details/sim_american-mathematical-monthly_1958-03_65_3` | unlawful?: archive.org item 'The American Mathematical Monthly  1958-03: Vol 65 Iss 3' (1958), not a lending/print-disabled copy; collections ['periodicals', 'pub_american-mathematical-monthly', 'sim_microfilm'] | no change expected: Internet Archive's own periodical-microfilm scan (pre-1964 issue, outside renewal); Jules to confirm |

### `docs/positioning/subjects/c/ct/index.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 66 | `https://hackage.haskell.org/package/base/docs/Control-Monad.html` | redirected: -> https://hackage-content.haskell.org/package/base-4.22.1.0/docs/Control-Monad.html | update to https://hackage-content.haskell.org/package/base-4.22.1.0/docs/Control-Monad.html |

### `docs/positioning/subjects/d/darwinism/after-the-synthesis.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 76 | `https://en.wikipedia.org/wiki/Kevin_Laland` | redirected: Kevin Laland -> Kevin Lala [British evolutionary biologist] | works via redirect, but the article currently sits under the title 'Kevin Lala' (a recent bad move on Wikipedia, touched 2026-12-21); keep the link, re-check later |
| 94 | `https://en.wikipedia.org/wiki/Kevin_Laland` | redirected: Kevin Laland -> Kevin Lala [British evolutionary biologist] | works via redirect, but the article currently sits under the title 'Kevin Lala' (a recent bad move on Wikipedia, touched 2026-12-21); keep the link, re-check later |
| 97 | `https://en.wikipedia.org/wiki/Kevin_Laland` | redirected: Kevin Laland -> Kevin Lala [British evolutionary biologist] | works via redirect, but the article currently sits under the title 'Kevin Lala' (a recent bad move on Wikipedia, touched 2026-12-21); keep the link, re-check later |

### `docs/positioning/subjects/d/domain-specific-languages/design-considerations.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 82 | `http://dslbook.org/` | redirected: -> http://voelter.de/books.html | update to http://voelter.de/books.html |

### `docs/positioning/subjects/d/domain-specific-languages/external-dsls.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 36 | `https://pegjs.org/` | broken: HTTP err SSLError HTTPSConnectionPool(host='pegjs.org', port=443): Max retries exceeded with url: / (Caused by SSLErro | TLS certificate not trusted; successor project https://peggyjs.org/ (200) |

### `docs/positioning/subjects/d/domain-specific-languages/history.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 86 | `http://dslbook.org/` | redirected: -> http://voelter.de/books.html | update to http://voelter.de/books.html |

### `docs/positioning/subjects/e/evolution/progress-and-direction.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 51 | `https://www.darwinproject.ac.uk/letter/DCP-LETT-8658.xml` | redirected: -> https://www.darwinproject.ac.uk/view/letters/DCP-LETT-8658 | update to https://www.darwinproject.ac.uk/view/letters/DCP-LETT-8658 |

### `docs/positioning/subjects/g/git/ecosystem-and-adoption.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 20 | `https://en.wikipedia.org/wiki/Junio_Hamano` | redirected: Junio Hamano -> Git [Distributed version control software system] | no article (redirects to Git); remove link, keep text, or link https://en.wikipedia.org/wiki/Git |
| 20 | `https://www.eclipse.org/jgit/` | broken: redirects to an error page: https://www.eclipse.org/errors/404.html | redirects to the Eclipse 404 page; https://projects.eclipse.org/projects/technology.jgit |

### `docs/positioning/subjects/g/git/index.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 27 | `https://en.wikipedia.org/wiki/Junio_Hamano` | redirected: Junio Hamano -> Git [Distributed version control software system] | no article (redirects to Git); remove link, keep text, or link https://en.wikipedia.org/wiki/Git |

### `docs/positioning/subjects/l/language/language-and-thought.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 72 | `https://archive.org/details/sim_technology-review_1940-04_42_6` | unlawful?: archive.org item 'Technology Review  1940-04: Vol 42 Iss 6' (1940), not a lending/print-disabled copy; collections ['periodicals', 'pub_technology-review', 'sim_microfilm']; uploader arthur+microfilm0 | no change expected: Internet Archive's own periodical-microfilm scan (pre-1964 issue, outside renewal); Jules to confirm |

### `docs/positioning/subjects/l/language/philosophy-of-language/how-words-mean.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 70 | `https://archive.org/details/frege_sinn_und_bedeutung` | unlawful?: archive.org item 'Sinn und Bedeutung' (1982), not a lending/print-disabled copy; collections ['booksbylanguage', 'booksbylanguage_german']; uploader alter.psap@pm.me | Frege 1892 is public domain; the item is a user upload of a reprint scan; acceptable if the text is the 1892 original |

### `docs/positioning/subjects/l/life/definitions.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 113 | `https://ntrs.nasa.gov/api/citations/19660025926/downloads/19660025926.pdf` | redirected: -> https://sti-public.s3.us-gov-west-1.amazonaws.com/19660025926/19660025926.pdf?AWSAccessKeyId=AKIASEVSKC455OUWOA4Z&Expires=1798003777&Signature=OjTngFn1pJcMAWmyAco8LQGYJT4%3D | no change (signed storage URL behind the redirect) |

### `docs/positioning/subjects/m/metaphilosophy/africa/after-the-debate.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 24 | `https://publication.codesria.org/index.php/pub/catalog/book/40` | redirected: -> https://books.codesria.org/index.php/pub/en/catalog/book/40 | update to https://books.codesria.org/index.php/pub/en/catalog/book/40 |

### `docs/positioning/subjects/m/metaphilosophy/africa/oral-wisdom.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 27 | `https://publication.codesria.org/index.php/pub/catalog/book/40` | redirected: -> https://books.codesria.org/index.php/pub/en/catalog/book/40 | update to https://books.codesria.org/index.php/pub/en/catalog/book/40 |

### `docs/positioning/subjects/m/metaphilosophy/africa/sahel.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 24 | `https://publication.codesria.org/index.php/pub/catalog/book/40` | redirected: -> https://books.codesria.org/index.php/pub/en/catalog/book/40 | update to https://books.codesria.org/index.php/pub/en/catalog/book/40 |

### `docs/positioning/subjects/m/metaphilosophy/indigenous-north-america/index.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 39 | `https://scholarsbank.uoregon.edu/handle/1794/19344` | redirected: -> https://scholarsbank.uoregon.edu/items/fe0f2bb4-98fb-43ac-b3cf-9926ff39da34 | update to https://scholarsbank.uoregon.edu/items/fe0f2bb4-98fb-43ac-b3cf-9926ff39da34 |

### `docs/positioning/subjects/m/metaphilosophy/islamic-world/modern.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 29 | `https://archive.org/details/in.ernet.dli.2015.463751` | unlawful?: archive.org item 'The Reconstruction Of Religious Thought In Islam' (1944), not a lending/print-disabled copy; collections ['JaiGyan', 'digitallibraryindia']; uploader carl@media.org | Digital Library of India scan (Iqbal, 1930/34 text, public domain in life+70 jurisdictions; US status of the 1944 reprint unclear); Jules to confirm or use a lending copy |

### `docs/positioning/subjects/m/metaphilosophy/latin-america/after.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 22 | `http://www.scielo.org.co/pdf/tara/n9/n9a06.pdf` | broken: HTTP err ConnectionError HTTPConnectionPool(host='www.scielo.org.co', port=80): Max retries exceeded with url: /pdf/tara/n9/n | host does not resolve; https://doi.org/10.25058/20112742.340 (Crossref: Lugones, 'Colonialidad y genero', Tabula Rasa, 2008) |

### `docs/positioning/subjects/m/mutualism/social-and-economic-thought.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 26 | `https://en.wikipedia.org/wiki/New_England_Labor_Reform_League` | broken: Wikipedia page does not exist | remove link, keep text, or point to https://en.wikipedia.org/wiki/William_Batchelder_Greene |
| 32 | `https://en.wikipedia.org/wiki/Center_for_a_Stateless_Society` | redirected: Center for a Stateless Society -> Market anarchism [Branch of anarchism] | redirects to Market anarchism (no article for the centre); re-point to https://en.wikipedia.org/wiki/Market_anarchism or remove link, keep text |
| 58 | `https://en.wikipedia.org/wiki/P2P_Foundation` | redirected: P2P Foundation -> Michel Bauwens [Belgian activist (born 1958)] | redirects to Michel Bauwens (no article for the foundation); re-point the link to https://en.wikipedia.org/wiki/Michel_Bauwens or remove it, keep text |
| 59 | `https://en.wikipedia.org/wiki/Trebor_Scholz` | broken: Wikipedia page does not exist | remove link, keep text, or point to https://en.wikipedia.org/wiki/Platform_cooperative |

### `docs/positioning/subjects/p/pluralism/the-disputes.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 28 | `https://en.wikipedia.org/wiki/Eli_Hirsch_(philosopher)` | broken: Wikipedia page does not exist | https://en.wikipedia.org/wiki/Eli_Hirsch (American philosopher, born 1938; checked) |
| 28 | `https://en.wikipedia.org/wiki/Ontological_pluralism` | redirected: Ontological pluralism -> Philosophical pluralism#Ontological pluralism [Doctrine of multiplicity in contrast with monism] | redirects to a section of Philosophical pluralism; fine if the section is meant, else no change |

### `docs/positioning/subjects/r/rasa.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 65 | `https://en.wikipedia.org/wiki/Vishwanatha_Kaviraja` | broken: Wikipedia page does not exist ; suggestions: Viswanatha Kaviraja | https://en.wikipedia.org/wiki/Viswanatha_Kaviraja (Indian poet; checked) |

### `docs/positioning/subjects/u/ubuntu.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 51 | `https://www.scielo.org.za/scielo.php?script=sci_arttext&pid=S1996-20962011000200011` | redirected: -> https://www.scielo.org.za/j/ahrlj/a/zR3yDrPFqgrbKPqfSXpgyFw/?lang=en | update to https://www.scielo.org.za/j/ahrlj/a/zR3yDrPFqgrbKPqfSXpgyFw/?lang=en |

### `docs/positioning/subjects/u/uri/index.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 19 | `https://example.org/page` | broken: HTTP 404 | intentional placeholder in a URI example; no change |

### `docs/vocabulary/splectrum/index.md`

| Line | Link | Issue | Proposed fix |
|---|---|---|---|
| 154 | `https://plato.stanford.edu/entries/saussure/` | broken: HTTP 404 | 404: the Stanford Encyclopedia has no Saussure entry; https://en.wikipedia.org/wiki/Ferdinand_de_Saussure (200; IEP has no Saussure entry either) |

## Internal links and anchors

| File | Line | Link | Issue | Proposed fix |
|---|---|---|---|---|
| `docs/_posts/2026-05-04-blog-as-public-conscious-persona.md` | 31 | `/engineering/splectrum/haicc/personas/public-conscious-persona/` | no target page | /engineering/personas/public-conscious-persona/ |
| `docs/_posts/2026-05-04-blog-as-public-conscious-persona.md` | 35 | `/engineering/splectrum/haicc/personas/` | no target page | /engineering/personas/ |
| `docs/_posts/2030-01-02-the-wrapper.md` | 19 | `/blog/2026/06/the-seed-and-category-theory/` | no target page | the target post is dated 2030-01-01 (unpublished placeholder), so it is not built; the link resolves on publication under its final date; Jules's call |

## Not verifiable automatically

Hosts that refuse automated clients (401/403/202/405/429) or were unreachable from the checking machine; DOIs among them are settled by Crossref and are not listed. These need a browser look or are accepted as-is.

| Host | URLs | Status | Example (file:line) |
|---|---|---|---|
| unsplash.com | 83 | HTTP 401 | `docs/_posts/2026-03-07-splectrum-is-born.md:50` https://unsplash.com/@landonparenteau |
| hdl.handle.net | 4 | HTTP 403 | `docs/positioning/persons/b/bateson.md:40` https://hdl.handle.net/11858/00-001M-0000-0024-56A3-8 |
| id.loc.gov | 4 | HTTP 403 | `docs/positioning/persons/f/fuchs.md:59` https://id.loc.gov/authorities/names/nr2007005992 |
| amturing.acm.org | 3 | HTTP 403 | `docs/positioning/persons/b/berners-lee.md:14` https://amturing.acm.org/award_winners/berners-lee_8087960.cfm |
| www.npmjs.com | 2 | HTTP 403 | `docs/engineering/third-party-software/pear/pear-runtime/index.md:36` https://www.npmjs.com/package/pear-runtime-updater |
| escholarship.org | 2 | HTTP 202 | `docs/positioning/persons/h/haraway.md:60` https://escholarship.org/uc/item/9h09r84h |
| www.nasonline.org | 2 | HTTP 403 | `docs/positioning/persons/h/harris.md:66` https://www.nasonline.org/wp-content/uploads/2024/06/harris-zellig.pdf |
| www.britannica.com | 2 | HTTP 403 | `docs/positioning/persons/s/skinner.md:12` https://www.britannica.com/biography/B-F-Skinner |
| journals.aps.org | 1 | HTTP 403 | `docs/_posts/2026-11-24-thermodynamics-and-the-geodesic-principle.md:20` https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.51.1127 |
| midnight.network | 1 | 429 to bots | `docs/p2p.md:22` https://midnight.network |
| dspace.mit.edu | 1 | HTTP 405 | `docs/positioning/persons/c/carnap.md:78` https://dspace.mit.edu/handle/1721.1/4821 |
| www.thebritishacademy.ac.uk | 1 | HTTP 403 | `docs/positioning/persons/c/clark-a.md:12` https://www.thebritishacademy.ac.uk/fellows/andy-clark-FBA/ |
| openlibrary.org | 1 | host unreachable from the checking machine | `docs/positioning/persons/c/clark-a.md:66` https://openlibrary.org/authors/OL530662A |
| www.feynmanlectures.caltech.edu | 1 | HTTP 403 | `docs/positioning/persons/f/feynman.md:62` https://www.feynmanlectures.caltech.edu/ |
| www.nytimes.com | 1 | HTTP 403 | `docs/positioning/persons/g/garfield.md:60` https://www.nytimes.com/2016/05/11/opinion/if-philosophy-wont-diversify-lets-call-it-what- |
| www.theatlantic.com | 1 | HTTP 403 | `docs/positioning/persons/h/hawking.md:62` https://www.theatlantic.com/technology/archive/2012/01/what-happened-before-the-big-bang-t |
| digitallibrary.amnh.org | 1 | HTTP 403 | `docs/positioning/persons/h/hutchinson.md:57` https://digitallibrary.amnh.org/handle/2246/918 |
| www.oreilly.com | 1 | HTTP 403 | `docs/positioning/persons/k/kleppmann.md:42` https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/ |
| aesthetics-online.org | 1 | HTTP 403 | `docs/positioning/subjects/a/aesthetics-in-philosophy/the-subordination-arc.md:78` https://aesthetics-online.org/page/DevereauxStatus |
| otani.repo.nii.ac.jp | 1 | HTTP 400 | `docs/positioning/subjects/m/metaphilosophy/japan/kyoto-school.md:26` https://otani.repo.nii.ac.jp/record/8924/files/EB17-1-03.pdf |
| repository.dl.itc.u-tokyo.ac.jp | 1 | HTTP 400 | `docs/positioning/subjects/m/metaphilosophy/japan/kyoto-school.md:28` https://repository.dl.itc.u-tokyo.ac.jp/record/41628/files/da013005.pdf |
| ushimane.repo.nii.ac.jp | 1 | HTTP 400 | `docs/positioning/subjects/m/metaphilosophy/japan/meiji.md:22` https://ushimane.repo.nii.ac.jp/record/1320/files/KJ00004750010.pdf |
| aichiu.repo.nii.ac.jp | 1 | HTTP 400 | `docs/positioning/subjects/m/metaphilosophy/japan/meiji.md:24` https://aichiu.repo.nii.ac.jp/records/10724 |
| carnegiescience.edu | 1 | HTTP 307 | `docs/positioning/subjects/m/mineral-evolution/index.md:39` https://carnegiescience.edu |
| mises.org | 1 | HTTP 403 | `docs/positioning/subjects/m/mutualism/social-and-economic-thought.md:80` https://mises.org/journal-libertarian-studies/spooner-tucker-doctrine-economists-view |
