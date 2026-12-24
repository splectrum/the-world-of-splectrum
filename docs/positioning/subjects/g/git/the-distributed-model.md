---
layout: default
lastmod: 2026-12-24
title: "The distributed model"
description: "Git's distributed model: every clone holds the full history, repositories exchange by fetch and push, and a central server is a convention."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Git](/positioning/subjects/g/git/) > The distributed model

# The distributed model

[Git](/positioning/subjects/g/git/) is a **distributed** version-control system: by default every copy of a project holds all of it, with its whole history, and no copy is central by design.

---

## Centralised and distributed version control

In **centralised** version control, as in CVS or Subversion, one server keeps the history, and users fetch from it the files they work on. If the server is down nobody can save a new version, and if its disk is lost without a backup the history is lost. In Git each user has a whole **repository**, the files with their history, and a lost server can be restored from any of them ([Scott Chacon and Ben Straub](#chacon-2014)).

So most work needs no network: one can **commit** (save a state of the files), branch, compare and read old versions on one's own machine.

---

## Exchange between repositories

- **Clone**: make a copy of a whole repository, with its history.
- **Remote**: the name under which one repository knows another.
- **Fetch**: get what is new in another repository, without changing one's own work.
- **Pull**: fetch, and **merge** the new work into one's own.
- **Push**: send one's own commits to another repository.

A push is refused if the other copy has meanwhile moved on: one must first fetch what others have done and join it to one's own work. How two lines of work are joined is told under [refs and history](/positioning/subjects/g/git/refs-and-history/).

---

## The central server as convention

Most projects still have a shared copy, often on a service such as GitHub or GitLab. For Git it is a repository like any other, which the participants agree to treat as the meeting point. They can arrange this in several ways ([Chacon and Straub](#chacon-2014)):

- **Shared repository** (the *centralised workflow*): everyone in a group pushes to one place.
- **Integration manager**: one person looks at what others offer and takes it in, or does not; the offer is often called a **pull request**.
- **Dictator and lieutenants**: in very large projects, people who look after a part collect the work and pass it on. In the Linux kernel, for which Git was made, what [Linus Torvalds](/positioning/persons/t/torvalds/) takes in is the official kernel ([Linux kernel documentation](#kernel-process)).

[Torvalds](#torvalds-2007) argued in 2007 that where everyone has a copy, nobody need quarrel over who may write. Asked whether this only moves the politics to who decides what is taken in, he agreed, and said that in practice it rests on trust in a few people.

---

## Integrity

Git names everything it stores by a **hash**, a number computed from its content (**content addressing**), so that a changed letter gives another name. Someone who has the hash of the latest commit from a trusted source can therefore check a copy obtained from anyone. Torvalds meant this against accidents more than against attackers ([2007](#torvalds-2007)). In 2017 two different files with the same SHA-1, the hash Git uses by default, were made on purpose; Git has since added protection against such attacks ([Chacon and Straub](#chacon-2014)); see [the object model](/positioning/subjects/g/git/the-object-model/).

---

## Costs

**Learning.** [Santiago Perez De Rosso and Daniel Jackson](#perez-de-rosso-2013) (2013) argue that even experienced developers are puzzled by Git because of the design of its concepts, some of which could be merged or left out, and built a simpler version as a trial.

**Size.** Copying the whole of a very large project can take hours. A **shallow clone** fetches only the latest part of the history, and a [**partial clone**](#git-partial-clone) leaves large files out until they are needed, and then depends on a server again.

---

## References

- <span id="chacon-2014"></span>**Chacon, Scott** and Ben Straub (2014). [*Pro Git*](https://git-scm.com/book/en/v2), 2nd edition. Apress.
- <span id="git-partial-clone"></span>**Git project** (n.d.). [Partial clone](https://git-scm.com/docs/partial-clone). Git documentation.
- <span id="kernel-process"></span>**Linux kernel project** (n.d.). [How the development process works](https://docs.kernel.org/process/2.Process.html). The Linux Kernel documentation.
- <span id="perez-de-rosso-2013"></span>**Perez De Rosso, Santiago** and Daniel Jackson (2013). [What's wrong with Git? A conceptual design analysis](https://doi.org/10.1145/2509578.2509584). In *Onward! 2013*, 37–52. [Open copy](https://spderosso.github.io/onward13.pdf).
- <span id="torvalds-2007"></span>**[Torvalds, Linus](/positioning/persons/t/torvalds/)** (2007). [Talk on Git at Google](https://archive.kernel.org/oldwiki/git.wiki.kernel.org/index.php/LinusTalk200705Transcript.html), May 2007. Transcript.
