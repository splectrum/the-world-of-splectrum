---
layout: post
title: "The Cathedral Cavern"
description: "How a mathematician's blog and one idea, meaning as the next step in a text, opened a door onto a chamber far bigger than expected."
date: 2026-12-20
lastmod: 2026-12-18
labels: [formalisation, philosophy]
status: draft
words: 665
---
<img src="https://images.unsplash.com/photo-1464809142576-df63ca4ed7f0?q=80&w=700&h=460&auto=format&fit=crop&crop=focalpoint&fp-y=0.36" alt="The Cathedral Cavern" />

When I started with the seed principles about a year ago, I was tentatively exploring how language can be the glue between us and reality, how it can be a "universal medium of expression". Here I mean language in the broader sense of language games. As part of this exercise of understanding different viewpoints in philosophy, physics and biology, I also made a short journey into [category theory](/positioning/subjects/c/ct/). There the Yoneda lemma stood out as a beacon: an object is known completely through its relations to all the others. It is a mathematical echo of first seed principle [P0](/seed/original/), "Being implies language". At the time I let it rest, and continued my exploration.

Recently my focus returned to category theory. I was travelling a path touching on cognition, [assembly theory](/positioning/subjects/a/assembly-theory/), [Rovelli](/positioning/persons/r/rovelli/)'s *On the Equality of All Things* and AI, and I stumbled across Tai-Danae Bradley.

Apart from her work, she is an interesting person in her own right, an effective communicator, as her long-running blog [Math3ma](https://www.math3ma.com/) shows. She started the blog in 2015 as a graduate student "fighting through the fog" of mathematical jargon. It has grown to well over a hundred posts, illustrated with drawings she makes "by hand with pen and paper". What it deals with is a mix: topology and measure theory, category theory, entropy, linear algebra for machine learning and, more recently, language. She brings these together, and explains them as she goes: a long, patient effort to make hard subjects walkable.

Her own path is a mix too. She came to City College of New York to play basketball, until a Calculus III teacher turned her towards mathematics, and she left with a degree in mathematics and physics. The same mix runs through her work: a PhD under John Terilla at the CUNY Graduate Center called *At the Interface of Algebra and Statistics*, sequences modelled as quantum states with the physicist Miles Stoudenmire, and mathematics turned on the language models everyone is talking about.

But it is a paper she wrote with Terilla and Yiannis Vlassopoulos, ["An Enriched Category Theory of Language"](https://arxiv.org/abs/2106.07890), that was the real excitement for me. Take texts as the objects. Draw an arrow from one text to another when the second continues the first, "red" to "red firetruck", and give the arrow a number: how likely that continuation is. 

The numbers chain the way arrows compose. The meaning of a text is the whole weighted profile of where it can go. And the numbers come from large language models, which do one thing: given a text, they set a probability for every possible next word. Her own account is plain: "we just looked at what LLMs have access to — namely, loads of strings of text — and started identifying some mathematical structure that's there." She calls the work a conversation starter. And the conversation has carried on: with the philosopher Juan Luis Gastaldi, she and Terilla have since shown how concepts can be read out of plain counts of which words appear in which contexts, with reading them out of the model's own probabilities as the next step.

That was the door. It is the Yoneda lemma again, a thing known by its relations. But now the relations move, and tangibly: the step to the next token, taken again and again, each step weighted by what could come next. Simple enough to hold, concrete enough to compute, and like the move a subject makes in continuing a thought, or like the way a shared language carries a conversation on. Suddenly category theory sits inside the dynamic of experience, the creation of reality. It touches the third seed principle, [P2](/seed/original/), "Language is the medium through which a subject experiences reality".

This positioning phase has been like exploring a maze of caves in an underground system. In some I found gems; others impressed me by their sheer beauty. But this one is different. To me, it looks like a cathedral and I can't wait to step inside.

<small>This post is part of the [formalisation series](/blog/label/formalisation/).</small>

---
<small>Photo: <a href="https://unsplash.com/@dburka">Daniel Burka</a> / Unsplash</small>
