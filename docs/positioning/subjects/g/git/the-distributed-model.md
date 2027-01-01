---
layout: default
lastmod: 2026-12-31
title: "Git as a Distributed System"
description: "Git as a distributed system: every copy holds the whole history, how copies exchange work, the central copy as a convention, and very large projects."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Git](/positioning/subjects/g/git/) > Git as a distributed system

# Git as a Distributed System

With Git every copy of a project holds all of it, with its whole history, and no copy is central by design. How do many people then work on one thing, and who has the valid version?

---

## Centralised and distributed version control

In **centralised** version control, as in CVS or Subversion, one server keeps the history, and users fetch from it the files they work on. If the server is down nobody can save a new version. If its disk is lost without a backup, so is the history. In Git each user has a whole **repository**, the files with their history. Such a repository is what is meant here by a *copy* of the project, and a lost server can be restored from any of them ([Scott Chacon and Ben Straub](#chacon-2014), 2014).

So most work needs no network. One can save a state of the files (a **commit**), open a line of work of one's own (a **branch**), compare and read old versions on one's own machine.

---

## Exchange between repositories

**Clone.** One begins with a *clone*, a copy of a whole repository with its history. The clone knows the one it came from under a name, and such a known repository is called a *remote*.

**Fetch and pull.** To *fetch* is to get what is new in the other repository, without touching one's own work. To *pull* is to fetch it and join it to one's own work at once (*merge*).

**Push.** To *push* is to send one's own commits to the other repository. A push is refused if the other copy has meanwhile moved on. One must first fetch what others have done and join it to one's own work. How two lines of work are joined is told under [branches and history in Git](/positioning/subjects/g/git/refs-and-history/).

**A copy from a stranger.** Can one trust a copy, if anyone may have one? The name of a commit is computed from its content and from all that came before it. Someone who has the name of the latest commit from a trusted source can check a copy that comes from anywhere. How far this protects is told under [the Git object model](/positioning/subjects/g/git/the-object-model/#a-hash-that-vouches-for-the-whole).

---

## The central copy as a convention

Most projects still have a shared copy, often on a [hosting site](/positioning/subjects/g/git/ecosystem-and-adoption/) such as GitHub. For Git it is a repository like any other, which the participants agree to treat as the meeting point. They can arrange this in several ways ([Chacon and Straub](#chacon-2014)):

- **Centralised workflow**: everyone in a group pushes to one place.
- **Integration manager**: others offer their work, and one person takes it in or does not. The offer is often called a **pull request**.
- **Dictator and lieutenants**: in very large projects, people who look after a part collect the work and pass it on. In the Linux kernel, for which Git was made, what [Linus Torvalds](/positioning/persons/t/torvalds/) takes in is the official kernel ([Linux kernel documentation](#kernel-process)).

**Who may write?** Where there is one central store, somebody has to decide who may write to it, and people quarrel over this. Where everyone has a copy, nobody need ask, argued [Torvalds](#torvalds-2007) in 2007. Asked whether this only moves the politics to the question whose work is taken in, he agreed. In practice it rests on trust in a few people, he said.

---

## Very large projects

Copying the whole of a very large project can take hours, and most of its history is never looked at. A **shallow clone** fetches only the latest part of the history. A [**partial clone**](#git-partial-clone) leaves out the contents of files, or only of large ones, until they are needed, and a **sparse checkout** writes to the disk only the folders one works on. The price is that what was left out has to be fetched when it is needed, and so one depends on a server again.

**An example.** Microsoft keeps Windows in one repository of some 300 gigabytes, and at first had to write a file system of its own for this ([Brian Harry](#harry-2017), 2017). Later such means were built into Git itself ([Derrick Stolee and Victoria Dye](#stolee-2022), 2022).

---

## References

- <span id="chacon-2014"></span>**Chacon, Scott** and Ben Straub (2014). [*Pro Git*](https://git-scm.com/book/en/v2), 2nd edition. Apress.
- <span id="git-partial-clone"></span>**Git project** (n.d.). [Partial clone](https://git-scm.com/docs/partial-clone). Git documentation.
- <span id="harry-2017"></span>**Harry, Brian** (2017). [The largest Git repo on the planet](https://devblogs.microsoft.com/bharry/the-largest-git-repo-on-the-planet/). Microsoft, 24 May 2017.
- <span id="kernel-process"></span>**Linux kernel project** (n.d.). [How the development process works](https://docs.kernel.org/process/2.Process.html). The Linux Kernel documentation.
- <span id="stolee-2022"></span>**Stolee, Derrick** and Victoria Dye (2022). [The story of Scalar](https://github.blog/open-source/git/the-story-of-scalar/). *GitHub Blog*, 13 October 2022.
- <span id="torvalds-2007"></span>**[Torvalds, Linus](/positioning/persons/t/torvalds/)** (2007). [Talk on Git at Google](https://archive.kernel.org/oldwiki/git.wiki.kernel.org/index.php/LinusTalk200705Transcript.html), May 2007. Transcript.
