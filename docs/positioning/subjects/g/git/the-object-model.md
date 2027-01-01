---
layout: default
lastmod: 2026-12-31
title: "The Git Object Model"
description: "The Git object model: naming by content, blobs, trees, commits and tags, what a hash vouches for, SHA-1 and SHA-256, the staging area and packing."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Git](/positioning/subjects/g/git/) > The Git object model

# The Git Object Model

Git has to keep every state that a project has ever been in. It should not store the same thing twice, and if something is damaged, this should show. It does all this with one idea: each thing it stores is named by a number computed from its content.

---

## Naming by content

**The hash.** A *hash function* turns any text into a number of fixed length, which looks as if it were drawn by lot. The same text always gives the same number, and if one letter changes, the number is quite different. Git uses this *hash* as the name under which it keeps a piece of content (*content addressing*). Each thing stored in this way is called an *object*. The function that Git has used from the start is SHA-1.

**Storage and damage.** Two files with the same content have the same name and are stored once. And nothing that has been stored can be altered: with other content it would have another name and be another object. So damage shows too: what has changed on the disk no longer fits its name.

---

## The four kinds of object

**Blob.** A *blob* is the content of one file, without its name. If a file is renamed, the blob stays the same.

**Tree.** A *tree* is a folder: a list of names, each with the hash of a blob or of another tree. So one tree stands for all the files of a project at one moment.

**Commit.** A *commit* is a saved state of the whole project. It holds the hash of a tree, the hash of the commit or commits before it (its *parents*), who made it and when, and a message that says why.

**Tag.** A *tag* is a name given to one commit, for instance *version 2.0*, with a message and, if one wants, a digital signature. A simple tag without these is only a pointer and no object ([branches and history](/positioning/subjects/g/git/refs-and-history/)).

---

## A hash that vouches for the whole

**The chain of commits.** A commit contains the hash of its tree and of its parents, and these contain the hashes of what lies below and before them. So the name of the latest commit depends on every file and every earlier state. If somebody changes an old file, all later names change. Such a structure is a form of *Merkle tree*, after Ralph Merkle, who proposed it for digital signatures ([1988](#merkle-1988)).

**Accident and attack.** Is this a protection against damage or against deceit? "SHA-1 as far as git is concerned, isn't even a security feature. It's purely a consistency check", said [Linus Torvalds](/positioning/persons/t/torvalds/) in [2007](#torvalds-2007). In the same talk he promised that with the hash in hand one can take a copy from a source one does not trust. This holds only as long as nobody can make two different contents with the same hash.

**From SHA-1 to SHA-256.** In 2017 researchers did make two different files with the same hash by SHA-1 ([Marc Stevens and others](#stevens-2017), 2017). Git now recognises files made in this way and refuses them ([Git project](#git-hash-transition)). It can also use a stronger function, SHA-256. Version 3.0, which had not appeared at the end of 2026, is to make this the default for new projects. SHA-1 will still be supported, and projects stored in the two ways cannot yet exchange work ([Git project](#git-breaking-changes), 2026).

---

## Storing and saving

**The staging area.** How does a new commit come about? It need not take in all that one has changed in one's folder. With `git add` one puts changes into the *staging area*, also called the *index*, and with `git commit` one saves what is there. So one can correct a mistake and begin something new at the same time, and still save them as two steps.

**Packing.** A state of the whole project for every small change: does this not take a great deal of room? From time to time Git packs its objects together (*packfile*). It then keeps one version of a file whole, and of similar ones only the differences. In an example of [Scott Chacon and Ben Straub](#chacon-2014) (2014) a file takes 22,000 bytes and its older version nine bytes. This is only a way of storing. A commit still stands for the whole project.

---

## References

- <span id="chacon-2014"></span>**Chacon, Scott** and Ben Straub (2014). [*Pro Git*](https://git-scm.com/book/en/v2), 2nd edition. Apress.
- <span id="git-breaking-changes"></span>**Git project** (2026). [Upcoming breaking changes](https://git-scm.com/docs/BreakingChanges). Git documentation.
- <span id="git-hash-transition"></span>**Git project** (n.d.). [Hash function transition](https://git-scm.com/docs/hash-function-transition). Git documentation.
- <span id="merkle-1988"></span>**[Merkle, Ralph C.](https://en.wikipedia.org/wiki/Ralph_Merkle)** (1988). [A digital signature based on a conventional encryption function](https://doi.org/10.1007/3-540-48184-2_32). In *Advances in Cryptology – CRYPTO '87*, Lecture Notes in Computer Science 293, 369–378.
- <span id="stevens-2017"></span>**Stevens, Marc**, Elie Bursztein, Pierre Karpman, Ange Albertini and Yarik Markov (2017). [The first collision for full SHA-1](https://doi.org/10.1007/978-3-319-63688-7_19). In *Advances in Cryptology – CRYPTO 2017*, Lecture Notes in Computer Science, 570–596. Cham: Springer.
- <span id="torvalds-2007"></span>**[Torvalds, Linus](/positioning/persons/t/torvalds/)** (2007). [Talk on Git at Google](https://archive.kernel.org/oldwiki/git.wiki.kernel.org/index.php/LinusTalk200705Transcript.html), May 2007. Transcript.
