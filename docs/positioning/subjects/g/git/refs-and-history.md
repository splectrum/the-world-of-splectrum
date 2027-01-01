---
layout: default
lastmod: 2026-12-31
title: "Branches and History in Git"
description: "Branches and history in Git: names for commits, the commit graph, three-way merge and conflicts, rebase or merge, and finding lost commits."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Git](/positioning/subjects/g/git/) > Branches and history in Git

# Branches and History in Git

Git knows a saved state, a *commit*, by its *hash*, a long number that nobody can remember. People want to speak of *the latest version* or of *my attempt at the new search*. So Git keeps names that point to commits. With these pointers it can let several lines of work run side by side and join them again.

---

## Names for commits

**Refs.** A *ref* is a name with the hash of a commit behind it. How commits are made and where the hash comes from is told under [the Git object model](/positioning/subjects/g/git/the-object-model/).

**Branch.** A *branch* is a ref that moves on with every new commit. To begin a branch costs next to nothing, since only a name is written down. So one can open one for every small task and drop it again.

**HEAD** is the name of the place where one is working. Normally it points to a branch, and a new commit is added there.

**Checkout.** The files in one's folder are a copy of one stored state, laid out to be worked on (the *working tree*). Laying it out is called a *checkout*. To go to another branch, one calls `git switch`. Git then moves HEAD and changes the files in the folder to that state. One can go to an old commit in the same way (*detached HEAD*). What one saves there belongs to no branch and is easily lost sight of.

**Tag.** A *tag* is a ref that stays where it is, for instance at the version that was given to users. If it has a message or a signature, it is also stored as an object of its own.

**Remote-tracking branch.** The repository from which one took one's copy is usually called *origin*, and the chief branch *main*. `origin/main` is then a note of where that branch stood when one last looked. How copies exchange their work is told under [Git as a distributed system](/positioning/subjects/g/git/the-distributed-model/).

---

## Lines of work

**The commit graph.** Every commit names the one it was built on. If two people build on the same commit, the history forks, and when their work is joined, it comes together again. So it is a network and no single line. Nothing in it can come before itself, and therefore it is called a *directed acyclic graph*.

**Fast-forward.** To join two branches is to *merge* them. If nothing has happened on one since the other left it, this is easy: Git only moves the pointer on (a *fast-forward*).

**Three-way merge.** If work was done on both, Git looks for the last commit that they have in common and compares both with it, so that it looks at three states. What was changed on one side only is taken over. The result is a *merge commit* with two parents.

**Conflict.** If both sides changed the same lines, Git cannot know which is meant. It marks the place, and a person decides.

---

## Rewriting history

**Rebase.** Instead of joining two lines one can take the commits of the one and make them anew on top of the other. The history is then a single line and easy to read. But the commits made in this way have other hashes than the old ones, since a hash also depends on what came before. If others have already built on the old ones, they now have a different history, and the same work turns up twice. So one should not rebase what one has already shared, advise [Scott Chacon and Ben Straub](#chacon-2014) (2014).

**Rebase or merge?** It depends on what history is for, they write. If it is a record of what really happened, it should not be changed, with all its detours. If it is the story of how a project was made, one may tidy it up before it is told, as one does with a book.

**Taking something back.** `git commit --amend` replaces the last commit by a corrected one, and this too is only for what has not been shared. For what has been shared there is `git revert`. It leaves the old commit where it is and adds a new one that undoes it.

---

## Finding things again

**Asking the history.** One can ask which commits touched a file, who last changed each of its lines (`git blame`), or when a certain word came in. If a fault has crept in somewhere, `git bisect` finds the commit: it halves the stretch between a good and a bad state again and again, and each time asks whether the state in the middle is good or bad.

**The reflog.** What if one has thrown away the wrong branch? Git also notes privately, in each copy, where HEAD and every branch have pointed. With this *reflog* one can find commits again to which no name leads any more. By default these notes are kept for thirty days for such commits and ninety for others ([Git project](#git-gc)). After that Git may clear such commits away.

---

## References

- <span id="chacon-2014"></span>**Chacon, Scott** and Ben Straub (2014). [*Pro Git*](https://git-scm.com/book/en/v2), 2nd edition. Apress.
- <span id="git-gc"></span>**Git project** (n.d.). [git-gc(1) manual page](https://git-scm.com/docs/git-gc). Git documentation.
