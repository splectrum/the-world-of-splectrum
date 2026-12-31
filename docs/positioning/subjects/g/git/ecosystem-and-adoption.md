---
layout: default
lastmod: 2026-12-31
title: "Git Hosting and Use"
description: "Git hosting and use: how widely Git is used and for what, hosting sites and dependence on them, federation, and newer systems such as Jujutsu."
---

[Home](/) > [Positioning](/positioning/) > [Subjects](/positioning/subjects/) > [Git](/positioning/subjects/g/git/) > Git hosting and use

# Git Hosting and Use

In 2005 Git was one of several new systems, written for a single project. In a survey of 2026 nine out of ten developers used it. Around it there have grown sites on which projects are kept and discussed. They have brought back a centre that Git itself does without. There are also newer tools, which keep its store or go another way.

---

## How widely it is used

**Among developers.** In a survey by JetBrains ([2026](#jetbrains-2026)) about 91 per cent of the developers asked used Git regularly, and about 6 per cent used Subversion, the best known of the centralised systems. Mercurial, begun in the same month as Git and similar to it, had little more than 1 per cent.

**Where it is not the rule.** Makers of large computer games often use Perforce, which is centralised ([JetBrains](#jetbrains-2025), 2025). Their projects are full of pictures, sounds and models. Two people cannot merge their changes to a picture, and so it helps if one of them can lock it.

**Beyond program code.** Whatever is kept as text can be kept in Git. [BundesGit](https://github.com/bundestag/gesetze), a project of volunteers, put the federal laws of Germany in it, so that one can see what an amendment changed. It was last brought up to date in 2022. Scientists can keep their data, calculations and manuscripts in it, so that others can repeat how a result came about, proposed [Karthik Ram](#ram-2013) (2013). Those who run servers keep the description of how these should be set up in Git, and let a program carry out each change (*GitOps*).

---

## Hosting sites

**What they add.** Git moves saved states (*commits*) from one copy to another. It has no place for discussing them. Sites such as GitHub, GitLab and Codeberg add this: a page for each project, a list of faults and wishes (*issues*), and *pull requests*, in which a change is offered, discussed and tested before it is taken in ([Git as a distributed system](/positioning/subjects/g/git/the-distributed-model/#the-central-copy-as-a-convention)).

**Dependence on one site.** Git needs no centre, but a great many projects meet on GitHub, the site of one company. The [Software Freedom Conservancy](#sfconservancy-2022) (2022) called this an irony, and advised free projects to leave GitHub, since the site is not itself free software and ties them to it. The history of a project can be moved with one command. Its discussions and its users cannot. That so much code lies in one place has also made it the material for programs that write code, note [Madiha Choksi and others](#choksi-2024) (2024).

**Federation.** Could one take part in a project on another site without an account there, as one writes e-mail to users of other providers? [ForgeFed](#forgefed) is a proposed common language for such sites. Forgejo, the software on which Codeberg runs, is building it in, and still calls it experimental.

---

## Other tools and newer systems

**Libraries.** Git itself is a set of commands. A program that wants to show or change a repository can call these, or use a library that reads the same files, such as [libgit2](https://libgit2.org/) for many languages or [JGit](https://projects.eclipse.org/projects/technology.jgit) for Java.

**Jujutsu and Sapling.** [Jujutsu](#jujutsu-docs) works on Git repositories, but changes how one uses them. It saves the state of the files without being asked, has no [staging area](/positioning/subjects/g/git/the-object-model/#storing-and-saving), and lets a conflict be saved and solved later. [Sapling](#sapling-docs), made at Meta for very large projects, can also work with Git repositories.

**Changes instead of states.** [Pijul](#pijul-manual) stores changes, not states of the whole project. Two changes that have nothing to do with each other then give the same result in whatever order they are taken in.

---

## References

- <span id="choksi-2024"></span>**Choksi, Madiha Zahrah**, Ilan Mandel, David Widder and Yan Shvartzshnaider (2024). [The emerging artifacts of centralized open-code](https://doi.org/10.1145/3630106.3659019). In *FAccT 2024*, 1971–1983. [Open copy](https://facctconference.org/static/papers24/facct24-134.pdf).
- <span id="forgefed"></span>**ForgeFed** (n.d.). [ForgeFed](https://forgefed.org/). See also Forgejo's [answers on federation](https://forgejo.org/faq/).
- <span id="jetbrains-2025"></span>**JetBrains** (2025). [The state of game development 2025](https://lp.jetbrains.com/the-state-of-gamedev-2025/).
- <span id="jetbrains-2026"></span>**JetBrains** (2026). [Top version control tools: what the data shows](https://blog.jetbrains.com/teamcity/2026/11/top-version-control-tools/). November 2026.
- <span id="jujutsu-docs"></span>**Jujutsu project** (n.d.). [Comparison with Git](https://docs.jj-vcs.dev/latest/git-comparison/). Jujutsu documentation.
- <span id="pijul-manual"></span>**Pijul project** (n.d.). [Why Pijul?](https://pijul.org/manual/why_pijul.html). Pijul manual.
- <span id="ram-2013"></span>**Ram, Karthik** (2013). [Git can facilitate greater reproducibility and increased transparency in science](https://doi.org/10.1186/1751-0473-8-7). *Source Code for Biology and Medicine* 8(1): 7.
- <span id="sapling-docs"></span>**Sapling project** (n.d.). [Introduction](https://sapling-scm.com/docs/introduction/). Sapling documentation.
- <span id="sfconservancy-2022"></span>**[Software Freedom Conservancy](https://en.wikipedia.org/wiki/Software_Freedom_Conservancy)** (2022). [Give up GitHub](https://sfconservancy.org/GiveUpGitHub/). Launched 30 June 2022.
