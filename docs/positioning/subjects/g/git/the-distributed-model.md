---
layout: default
lastmod: 2026-12-23
title: "The distributed model"
description: "Everyone has a copy of everything: working on a train, John and Jessica, who decides what counts, and what it costs to have no centre."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Git](/positioning/subjects/g/git/) > The distributed model

# The distributed model

Whoever wants to keep the old versions of a text copies it into a new folder and writes the date on it. This works until one forgets it once. And if two people work on the same text, whose copy counts?

## Folders and servers

At first one put everything on one server. It keeps all versions, and whoever wants to work on something fetches it from there. So everyone knows what the others are doing. But if the server fails for an hour, nobody can save anything in that hour. If its disk is broken and there is no copy, everything is gone ([Scott Chacon and Ben Straub](#chacon-2014)).

In Git everyone has a copy of everything, with the whole history. If the server breaks, one can restore it from any of the copies. This is called a *distributed* system.

## On the train

You sit on the train and have no network. You can still work, save each step, look at what a file was like last month, and compare. All this is on your own machine. When you are back you send your steps to the others.

- **Clone**: make a copy of a whole repository, with its history.
- **Fetch**: get what is new in another copy, without changing one's own work.
- **Pull**: fetch, and join it to one's own work at once.
- **Push**: send one's own steps to another copy.
- **Remote**: the name under which one's own copy knows another one.

## John and Jessica

John and Jessica have both cloned the same project, and both change something. Jessica is ready first and pushes. Then John wants to push too, and is refused, for in the meantime the shared copy has moved on. He must first fetch what Jessica has done, and join it to his own work. Then he can send both. How two lines of work are joined is told under [refs and history](/positioning/subjects/g/git/refs-and-history/).

## Who decides?

There is still a shared copy, then. But for Git it is no different from the others. It is just a clone every participant agrees to treat as the meeting point. People can arrange this differently. In a small group everyone may push there. In other projects one person looks at what the others offer and takes it in, or does not. With the Linux kernel, for which Git was made, there are several levels. Many developers send their work to those who look after a part, and these ask [Linus Torvalds](/positioning/persons/t/torvalds/) to take it in. What he takes in is the official kernel ([Linux kernel documentation](#kernel-process)).

With everyone having a copy one need not quarrel over who may write, said Torvalds in a [talk](#torvalds-2007) (2007). It is your copy. He takes work from a few whom he trusts, and these trust others. Has one then only moved the politics, asked somebody in the audience? For somebody still has to decide what is taken in. Absolutely, answered Torvalds. But in practice one looks only at a few main copies, and whom one takes work from rests on trust.

## Did I receive the right thing?

If one gets the project from just anyone, how does one know that nothing has been changed? Git works out a long number from the content of each thing it stores, and uses it as its name. If a single letter is changed, the number is another. So one needs only the number of the latest state from somebody one trusts. The rest one can then take from anyone. This is told under [the object model](/positioning/subjects/g/git/the-object-model/).

## What it costs

**It is hard to learn.** Even experienced developers are puzzled by Git, find [Santiago Perez De Rosso and Daniel Jackson](#perez-de-rosso-2013) (2013). Some of its concepts, they argue, could be merged or left out. They built a simpler version as a trial.

**Some things are too big.** With very large projects it can take hours to copy everything. So one can now fetch only the latest part of the history, or [leave out](#git-partial-clone) large files and get them when one needs them. Then one needs the server again.

---

## References

- <span id="chacon-2014"></span>**Chacon, Scott** and Ben Straub (2014). [*Pro Git*](https://git-scm.com/book/en/v2), 2nd edition. Apress.
- <span id="git-partial-clone"></span>**Git project** (n.d.). [Partial clone](https://git-scm.com/docs/partial-clone). Git documentation.
- <span id="kernel-process"></span>**Linux kernel project** (n.d.). [How the development process works](https://docs.kernel.org/process/2.Process.html). The Linux Kernel documentation.
- <span id="perez-de-rosso-2013"></span>**Perez De Rosso, Santiago** and Daniel Jackson (2013). [What's wrong with Git? A conceptual design analysis](https://doi.org/10.1145/2509578.2509584). In *Onward! 2013*, 37–52. [Open copy](https://spderosso.github.io/onward13.pdf).
- <span id="torvalds-2007"></span>**[Torvalds, Linus](/positioning/persons/t/torvalds/)** (2007). [Talk on Git at Google](https://archive.kernel.org/oldwiki/git.wiki.kernel.org/index.php/LinusTalk200705Transcript.html), May 2007. Transcript.
