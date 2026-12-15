---
layout: default
lastmod: 2026-12-15
title: "HAICC Platform Glossary"
description: "The terms of SPLectrum's engineering: the HAICC platform, its planes, Mycelium, mrepos and protocols, and the bridge from the seed's terms to data."
---

[Home](/) > [Vocabulary](/vocabulary/) > HAICC Platform Glossary

# HAICC Platform Glossary

The terms of SPLectrum's [engineering](/engineering/): the HAICC platform and what it is built from. Where an engineering term translates a term of the seed, the entry links to it in the [SPLectrum Glossary](/vocabulary/splectrum/).

## The platform

<span id="barified">**Barified**</span> — Changed to run on the [Bare](/engineering/third-party-software/bare/) runtime. Outside code brought to Bare, where much of the JavaScript world assumes Node.js. See [bare-for-pear](/engineering/our-software/bare-for-pear/).

<span id="base">**Base**</span> — The first concept build: a family of [self-contained](#self-contained) [packages](#package), partway through a move to strict schema contracts, one package at a time.

<span id="boot-mrepo">**Boot mrepo**</span> — The [mrepo](#mrepo) an [install](#install) starts from. It puts the [schema registry](#schema-registry) in place, with the documentation deployed beside it.

<span id="commissioning">**Commissioning**</span> — Bringing an [mrepo](#mrepo) into operation. It cascades: an mrepo's commission deploys its [components](#component), and each of those commissions itself in turn. This is how [HAICC](#haicc-platform) brings the other [planes](#plane) to life.

<span id="component">**Component**</span> — A set of [packages](#package) deployed together as an [mrepo](#mrepo) of its own.

<span id="haicc-platform">**HAICC Platform**</span> — The master [plane](#plane): it looks after management and, through its deployments, brings the other planes to life. It is also where humans and AI meet, built for AI as its principal user, with humans coming in where collaboration is needed, on equal standing. See [HAICC Platform](/engineering/haicc/).

<span id="install">**Install**</span> — One platform installation. On a machine, one command reaches a whole install, and each [mrepo](#mrepo) in it answers about itself. An install deploys only from its own sources.

<span id="lifecycle">**Lifecycle**</span> — The course every [mrepo](#mrepo) follows, from its deploy to its teardown. The same at every level.

<span id="mrepo">**Mrepo**</span> — A repository that runs: its data state in [layers](#layer), and a runtime executing the [requests](#request) posted to it.

<span id="package">**Package**</span> — The building unit the [mrepos](#mrepo) are made of. Each is [self-contained](#self-contained).

<span id="persona">**Persona**</span> — A structured set of behaviours covering an area of work, run as data transformations over the data structure of its repository. See [Personas](/engineering/personas/).

<span id="plane">**Plane**</span> — One of the four areas the work is organised in: management ([HAICC](#haicc-platform)), the data repository and processing (both built on [Mycelium](#mycelium)), and interaction ([SPLectral](#splectral)).

<span id="protocol">**Protocol**</span> — Our way of doing APIs: actions bundled under a single concern. An [mrepo](#mrepo) offers a protocol once the protocol is activated in it, and the protocol gives the generic names of its actions their meaning, so `get` in one protocol is not `get` in another. In the seed's terms, the engineering form of a [language game](/vocabulary/splectrum/#language-game).

<span id="request">**Request**</span> — The unit of change. Only a request posted to a repository changes it; each request is kept as its own record, and together those records are the log of what was asked of it.

<span id="schema-registry">**Schema registry**</span> — Where an [install](#install)'s schemas are kept, put in place by its [boot mrepo](#boot-mrepo).

<span id="self-contained">**Self-contained**</span> — A [package](#package) carries its own code, tests, documentation and types, in the image of a cell. It is built, tested and released on its own, and shares nothing with other packages at run time. See [Engineering Principles](/engineering/engineering-principles/).

<span id="solution">**Solution**</span> — What a whole [install](#install) is made of, such as the workbench for development and testing.

<span id="splectral">**SPLectral**</span> — The interaction [plane](#plane): the boundary with people, agents and other systems. Its first components, a help viewer and a log viewer, run in the browser.

<span id="splectrum-language-layer">**SPLectrum (the language layer)**</span> — The layer still to come: what languages are available and how they relate. See [Vision](/engineering/vision/).

## Mycelium

<span id="mycelium">**Mycelium**</span> — The data repository concept, the data fabric: the data structure that an [mrepo](#mrepo) implements. It starts from data in motion, streams of change records, and keeps the logical apart from the physical. Built on five languages: [Kafka](/engineering/mycelium/kafka/), [Git](/engineering/mycelium/git/), [AVRO](/engineering/mycelium/avro/), [URI](/engineering/mycelium/uri/) and [XPath](/engineering/mycelium/xpath/). See [Mycelium](/engineering/mycelium/).

<span id="layer">**Layer**</span> — State kept through time, in Git: each layer a branch, each change a commit. From outside, a repository has no layers; what it shows is `main`, its data, and the other layers hold its metadata.

<span id="link">**Link**</span> — A node whose data comes from another repository. A command that reaches a link is sent on, with what is left of its URI, to the repository the link leads to.

<span id="logical-over-physical">**Logical over physical**</span> — A query moves through the data structure, irrespective of the storage structure beneath it. Translating the logical query into reads of the storage happens underneath, so readers do not change when the storage does.

## From the seed to data

The [applied seed](/seed/engineering/) translates the seed's terms into engineering.

<span id="data-entity">**Data entity**</span> — The engineering term for [being](/vocabulary/splectrum/#being). A data unit with object structure: data alongside associated functionality.

<span id="data-fabric">**Data fabric**</span> — The medium that propagates data state across owners.

<span id="data-owner">**Data owner**</span> — The engineering term for [subject](/vocabulary/splectrum/#subject). Borrowed from microservices: the holder of a set of data entities.

<span id="data-repository">**Data repository**</span> — Where an owner's data state lives (a git repository).

<span id="data-state">**Data state**</span> — The engineering term for [reality](/vocabulary/splectrum/#reality).

<span id="data-world">**Data world**</span> — The totality of data state across the data fabric.

<span id="data-world-subview">**Data world subview**</span> — A partial view of the data world made available to an owner.

<span id="shared-data-state">**Shared data state**</span> — The engineering term for [shared reality](/vocabulary/splectrum/#shared-reality). Visibility is sharing.
