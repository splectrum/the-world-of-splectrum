---
layout: default
lastmod: 2026-12-31
title: "Git"
description: "Git, a version-control system: snapshots, distributed copies, naming by content, the limits of the design, and how it works."
index_name: "Git"
field: "version control, software engineering"
summary: "Git is a version-control system: a tool that keeps every state of a set of files, and helps many people to work on them together."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > Git

# Git

{% include subject-summary.html %}

Several people write one program. Each changes something, now and then a change turns out to be a mistake, and somebody wants to know who altered a line and why. A *version-control system* keeps every state of the files, tells who made it, and helps to join the work of several people. Git is such a system. It is made for source code, and can be used for any text.

[Linus Torvalds](/positioning/persons/t/torvalds/) wrote it in 2005 for the Linux kernel, when the licence under which the kernel had used another system, BitKeeper, was withdrawn ([Robert McMillan](#mcmillan-2005), 2005). He wanted it distributed, fast, and sure to give back exactly what was put in ([2007](#torvalds-2007)). A few months later he [handed it](#torvalds-2005b) to Junio Hamano, who has looked after it since. The current release is 2.98 (December 2026), and the [reference manual](#git-manual) is the authority on how it works.

---

## The design and its use

**Snapshots.** Older systems such as RCS and CVS kept a separate history for each file. Git saves the state of the whole project each time. Such a saved state is a *commit*. Files that have not changed are not stored again.

**[Content addressing](/positioning/subjects/g/git/the-object-model/).** Everything that Git stores is named by a *hash*, a number computed from its content. If a single letter changes, so does the name. A commit also contains the name of the one before it. So its name stands for the whole history behind it, and damage shows.

**[Branches and merging](/positioning/subjects/g/git/refs-and-history/).** Several lines of work can run side by side as *branches* and be joined again. Git does most of the joining by itself, and asks a person where two people changed the same lines. A line of work can also be rewritten afterwards, so that the history is easier to read, and what seems lost can mostly be found again.

**[Distributed version control](/positioning/subjects/g/git/the-distributed-model/).** With most older systems the history is on one server. With Git everyone has all of it on their own machine, in a *repository*, and can work there without a network. No copy is central by design, and people agree on one where they meet.

**[Hosting and use](/positioning/subjects/g/git/ecosystem-and-adoption/).** Most developers use Git, and laws and scientific papers have been kept in it too. Many projects are kept on sites such as GitHub, which add a place for discussion. There are also newer systems that work on the same store or go another way.

**Predecessors.** BitKeeper was already distributed, and [Monotone](#monotone-docs) already named files and states by their hash. In the days when he began to write Git, Torvalds told the developers of the kernel to look at Monotone ([2005](#torvalds-2005a)).

---

## Limits of the design

**Large files.** Git was made for text. Pictures, films and other large files that change often make every copy of the history grow. For this there are additions such as [Git LFS](https://git-lfs.com/), which keeps a short note in Git and the file somewhere else. What is done about very large projects is told under [Git as a distributed system](/positioning/subjects/g/git/the-distributed-model/#very-large-projects).

**Learning.** Git "puzzles even experienced developers", found [Santiago Perez De Rosso and Daniel Jackson](#perez-de-rosso-2013) (2013). They blame not its power but its concepts, some of which could be merged or left out. In a simpler version of their own there is no staging area, a place where changes are gathered before they are saved ([2016](#perez-de-rosso-2016)). It is needed when two changes collide, answered [Jakub Narębski](#narebski-2016) (2016), who works on Git, and what is seldom needed is not therefore unimportant.

---

## References

- <span id="git-manual"></span>**Git project** (n.d.). [Git reference](https://git-scm.com/docs). Git documentation.
- <span id="mcmillan-2005"></span>**McMillan, Robert** (2005). [After controversy, Torvalds begins work on "git"](https://www.computerworld.com/article/1457456/after-controversy-torvalds-begins-work-on-git.html). *Computerworld*, 20 April 2005.
- <span id="monotone-docs"></span>**Monotone project** (n.d.). [Historical records](https://www.monotone.ca/docs/Historical-records.html). Monotone manual.
- <span id="narebski-2016"></span>**Narębski, Jakub** (2016). [Reply on "Purposes, concepts, misfits, and a redesign of Git"](https://lore.kernel.org/git/481910fd-5a5f-ffc6-b98c-61d48b4a2e49@gmail.com/). Git mailing list, 30 September 2016.
- <span id="perez-de-rosso-2013"></span>**Perez De Rosso, Santiago** and Daniel Jackson (2013). [What's wrong with Git? A conceptual design analysis](https://doi.org/10.1145/2509578.2509584). In *Onward! 2013*, 37–52. [Open copy](https://spderosso.github.io/onward13.pdf).
- <span id="perez-de-rosso-2016"></span>**Perez De Rosso, Santiago** and Daniel Jackson (2016). [Purposes, concepts, misfits, and a redesign of Git](https://doi.org/10.1145/2983990.2984018). In *OOPSLA 2016*, 292–310. [Open copy](https://spderosso.github.io/oopsla16.pdf).
- <span id="torvalds-2005a"></span>**[Torvalds, Linus](/positioning/persons/t/torvalds/)** (2005). [Kernel SCM saga..](https://lore.kernel.org/lkml/Pine.LNX.4.58.0504060800280.2215@ppc970.osdl.org/). Linux kernel mailing list, 6 April 2005.
- <span id="torvalds-2005b"></span>**[Torvalds, Linus](/positioning/persons/t/torvalds/)** (2005). [Meet the new maintainer..](https://lore.kernel.org/git/Pine.LNX.4.58.0507262004320.3227@g5.osdl.org/). Git mailing list, 27 July 2005.
- <span id="torvalds-2007"></span>**[Torvalds, Linus](/positioning/persons/t/torvalds/)** (2007). [Talk on Git at Google](https://archive.kernel.org/oldwiki/git.wiki.kernel.org/index.php/LinusTalk200705Transcript.html), May 2007. Transcript.
