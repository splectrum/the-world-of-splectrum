# Edward Lorenz: research note for the rebuild of `docs/positioning/persons/l/lorenz.md`

**Marks.** [C] checked in an opened source, named. "Via" = quoted as that source gives it. [U] not verified. [S] my suggestion.

**Sources opened**
- **L1** Emanuel, NAS *Biographical Memoir* (2011).
- **L2** MIT News obituary, 16 April 2008.
- **L3** Lorenz, "A scientist by choice", Kyoto Prize lecture, 1991.
- **L4** Lorenz, "Deterministic nonperiodic flow", 1963.
- **L5** Lorenz, "The predictability of hydrodynamic flow", 1963.
- **L6** Lorenz, "The predictability of a flow which possesses many scales of motion", 1969 (proof copy).
- **L7** Lorenz, typescript of the 1972 talk.
- **L8** Bishop, "Chaos", *Stanford Encyclopedia of Philosophy* (rev. 2024).
- **L9** Palmer, Döring and Seregin, "The real butterfly effect", 2014 (abstract only).
- **L10** Palmer, "The real butterfly effect and maggoty apples", 2024.
- **L11** Orrell and others, "Model error in weather forecasting", 2001.
- **L12** Barry Popik's page on the butterfly title, quoting *The Essence of Chaos*, pp. 14–15: https://barrypopik.com/blog/does_the_flap_of_a_butterflys_wings_in_brazil_set_off_a_tornado_in_texas
- **L13** MacTutor, "Edward Lorenz" (dates).

Addresses of L1–L11 are in section 6.

## 1. Findings: status

| Finding | State |
|---|---|
| N12, l.16: rounding episode told of the three convection equations "with twelve terms" | Wrong. It happened in 1961 with an earlier weather model of twelve equations (idea 1). |
| N12: Saltzman unnamed | He supplied the convection model (idea 2). |
| N12, l.20: title of the 1972 talk | Supplied by the session's convener, Philip Merilees. [C, via L12] |
| N12, l.32: "roughly 10–14 days" | No source for that range. Use ideas 5 and 6. |
| N12, l.18, 36: "became known as chaos"; Ruelle and Takens | "Strange attractor" is Ruelle and Takens's (1971); "chaos" spread from Li and Yorke (1975). [C, L8] |
| N34, N35, l.36–38: reception; chaos against complex adaptive systems | Belongs on the CAS page. Cut, with a pointer. |
| N41: no external link on the name | Use MacTutor (L13): https://mathshistory.st-andrews.ac.uk/Biographies/Lorenz_Edward/ |
| l.12: "on faculty from 1948" | Wrong. Staff from 1948, faculty from 1955. [C, L1, L2] |
| l.36: paper unnoticed for over a decade | No source opened. Cut. |

## 2. Life

- Born 23 May 1917, West Hartford, Connecticut. [C, L1, L13] "As a boy I was always interested in doing things with numbers, and was also fascinated by changes in the weather." [C, L2]
- Mathematics at Dartmouth (AB 1938) and Harvard (AM 1940). [C, L2]
- Weather forecaster for the US Army Air Corps in the Second World War; this took him to meteorology. MIT: SM 1943, ScD 1948. [C, L2]
- MIT staff from 1948, assistant professor 1955, professor 1962, head of department 1977–81, emeritus 1987. [C, L2]
- Crafoord Prize 1983, with Henry Stommel; Kyoto Prize 1991. [C, L2]
- Died 16 April 2008, Cambridge, Massachusetts. [C, L2]

## 3. Key ideas

**1. The rounded numbers (1961).**
- The question: could forecasts drawn from past statistics do as well as forecasts from the equations of motion? To test it he needed equations whose solutions never repeat. [C, L1, L3]
- He used a small weather model of twelve equations. Its variables were gross features of the weather, such as the speed of the westerly winds. The computer moved the weather on in six-hour steps. [C, L3]
- To look at one stretch again: "I stopped the computer and typed in the twelve numbers from a row that the computer had printed earlier. I started the computer again, and went out for a cup of coffee." An hour later, after about two months of simulated weather, "I found that the new solution did not agree with the original one." [C, L3, p. 131]
- The computer worked with about six decimals and printed three. The tiny difference doubled "in about four simulated days, until, after sixty days, the solutions were unrecognizably different". [C, L3, p. 131]
- "I realized that if the real atmosphere behaved in the same manner as the model, long-range weather prediction would be impossible". [C, L3, p. 131]

**2. Three equations ("Deterministic nonperiodic flow", 1963).**
- Barry Saltzman showed him a convection model in which all but three of seven variables died away. Lorenz kept the three. [C, L1, L4]
- The picture: a layer of fluid heated from below and cooled from above. One variable is the strength of the overturning, one the temperature difference between rising and sinking fluid, one how far the vertical temperature profile departs from a straight line. [C, L4, p. 135]
- Nothing in the equations is random, yet the motion never settles or repeats, and "slightly differing initial states can evolve into considerably different states". [C, L4, abstract]
- For the weather: "prediction of the sufficiently distant future is impossible by any method, unless the present conditions are known exactly. In view of the inevitable inaccuracy and incompleteness of weather observations, precise very-long-range forecasting would seem to be non-existent." [C, L4, p. 141]
- He kept the model and the atmosphere apart: "Our results do not give the answer for the atmosphere; conceivably it could be a few days or a few centuries." [C, L4, p. 141]

**3. The shape of the motion: the attractor (1963).**
- Draw the three variables as a point moving in space. It spirals around one centre, then "crosses from one spiral to the other at irregular intervals". [C, L4, p. 137]
- The two spirals seem to merge into one sheet. They cannot, since separate paths of a deterministic system never join. So "there is an infinite complex of surfaces, each extremely close to one or the other of two merging surfaces". [C, L4, p. 140]
- The conclusions rest on a computed stretch: "They cannot be regarded as mathematically proven, even though the evidence for them is strong." [C, L4, p. 140]
- **Word test:** "strange attractor", "chaos" and "fractal" are later words, not in this account. [C, L1, L8]

**4. From sea gull to butterfly (1963, 1972).**
- "One meteorologist remarked that if the theory were correct, one flap of a sea gull's wings would be enough to alter the course of the weather forever. The controversy has not yet been settled, but the most recent evidence seems to favor the sea gulls." [C, L5, p. 431]
- The 1972 talk opens by guarding its own title. If one flap can help to cause a tornado, so can all the others, and those of "millions of other butterflies". And: "If the flap of a butterfly's wings can be instrumental in generating a tornado, it can equally well be instrumental in preventing a tornado." [C, L7]
- Small disturbances "neither increase nor decrease the frequency of occurrence of various weather events such as tornados; the most that they may do is to modify the sequence in which these events occur". [C, L7]
- The question in the title stays open: "We must therefore leave our original question unanswered for a few more years, even while affirming our faith in the instability of the atmosphere." [C, L7]
- So the butterfly is about what can be foreseen, not one small cause making a storm. [S]

**5. A limit that better measurement does not move (1969, 1972).**
- In the 1963 model, a smaller error buys a longer forecast, as long as one likes. In 1969 he asked about a flow with whirls of every size. [C, L6, L10]
- Some such systems "are observationally indistinguishable from indeterministic systems": two nearly equal states become as different as two picked at random "within a finite time interval, which cannot be lengthened by reducing the amplitude of the initial error". [C, L6, abstract]
- Why: errors in small features grow fast and spread to larger ones. In his estimate cloud-sized motions can be foreseen for about an hour, weather systems for a few days, the largest for a few weeks. [C, L6]
- The 1972 example: errors in the coarse pattern double in about three days, errors in single clouds in hours or less. Halving the fine errors therefore lengthens the forecast "only by hours or less". "The hopes for predicting two weeks or more in advance are thus greatly diminished." [C, L7]

**6. The best forecasts the atmosphere allows.**
- In 1964 he suggested running many forecasts from slightly different starting states, all equally likely. The set shows how uncertain the forecast is, and its mean is likely to be better than any single run. This is now called ensemble forecasting, and all the leading weather centres do it. [C, L1]
- The aim: "making not exact forecasts but the best forecasts which the atmosphere is willing to have us make". [C, L7]

## 4. Critics and replies

**Tim Palmer, with Döring and Seregin (2014) and alone (2024): the popular butterfly is the wrong one.** What Lorenz meant "is not at all captured by the notion of sensitive dependence on initial conditions in low-order chaos". [C, L9] The three equations allow a forecast as long as one likes if the error is made small enough. The 1969 paper sets a finite horizon that no accuracy moves. Whether the true equations of fluids have this property is an open mathematical question. [C, L9, L10] **The best one for the page: it separates ideas 2 and 5.**

**David Orrell, with Smith, Barkmeijer and Palmer (2001): the model can be wrong too.** Forecast errors come from the starting state and from the model. "Interest in chaos has fuelled much work on the first of these two issues". In their study model error was a major source of error out to three days. The effects of chaos "may happen only over long time scales". [C, L11] Lorenz had himself named incomplete knowledge of the physical principles as a source of error in 1972. [C, L7]

## 5. What other pages attribute

- CAS *Formation and roots*, l.30, "indistinguishable from randomness": roughly backed. Lorenz writes of irregular, nonperiodic motion in 1963; "indistinguishable from indeterministic" is 1969 and about another kind of system.
- *Science and knowledge* names Konrad Lorenz, a different person.
- No seed, ring or glossary page attributes anything to him.

## 6. References ready to paste

Existing entries, unchanged on the page: `lorenz-1963`, `lorenz-1993`, `ruelle-1971`; `lorenz-1972` (text unchanged; [S] add the link https://web.archive.org/web/20130612164541/http://eaps4.mit.edu/research/Lorenz/Butterfly_1972.pdf). Open copy of `lorenz-1963`: https://web.archive.org/web/20130728094135/http://eaps4.mit.edu/research/Lorenz/Deterministic_63.pdf. New:

- <span id="bishop-2024"></span>**Bishop, Robert** (2024). [Chaos](https://plato.stanford.edu/entries/chaos/). *Stanford Encyclopedia of Philosophy*. First published 2008.
- <span id="emanuel-2011"></span>**[Emanuel, Kerry](https://en.wikipedia.org/wiki/Kerry_Emanuel)** (2011). [Edward Norton Lorenz, 1917–2008](https://texmex.mit.edu/pub/emanuel/PAPERS/lorenz-edward.pdf). *Biographical Memoirs*. Washington, DC: National Academy of Sciences.
- <span id="lorenz-1963b"></span>**Lorenz, Edward N.** (1963). [The predictability of hydrodynamic flow](https://web.archive.org/web/20140330054636/http://eaps4.mit.edu/research/Lorenz/Predictability_hydrodynamic_flow_1963.pdf). *Transactions of the New York Academy of Sciences* 25(4): 409–432.
- <span id="lorenz-1969"></span>**Lorenz, Edward N.** (1969). [The predictability of a flow which possesses many scales of motion](https://web.archive.org/web/20140330060952/http://eaps4.mit.edu/research/Lorenz/Predictability_Flow_Which_Possesses_1969.pdf). *Tellus* 21(3): 289–307.
- <span id="lorenz-1991"></span>**Lorenz, Edward N.** (1991). [A scientist by choice](https://www.kyotoprize.org/wp-content/uploads/2019/07/1991_B.pdf). Kyoto Prize commemorative lecture.
- <span id="mit-2008"></span>**MIT News** (2008). [Edward Lorenz, father of chaos theory and butterfly effect, dies at 90](https://news.mit.edu/2008/obit-lorenz-0416). 16 April 2008.
- <span id="orrell-2001"></span>**Orrell, David**, Leonard Smith, Jan Barkmeijer and [Tim Palmer](https://en.wikipedia.org/wiki/Tim_Palmer_%28physicist%29) (2001). [Model error in weather forecasting](https://npg.copernicus.org/articles/8/357/2001/npg-8-357-2001.pdf). *Nonlinear Processes in Geophysics* 8(6): 357–371.
- <span id="palmer-2014"></span>**[Palmer, Tim](https://en.wikipedia.org/wiki/Tim_Palmer_%28physicist%29)**, Andreas Döring and Gregory Seregin (2014). [The real butterfly effect](https://doi.org/10.1088/0951-7715/27/9/R123). *Nonlinearity* 27(9): R123–R141.
- <span id="palmer-2024"></span>**[Palmer, Tim](https://en.wikipedia.org/wiki/Tim_Palmer_%28physicist%29)** (2024). [The real butterfly effect and maggoty apples](https://doi.org/10.1063/pt.eike.hsbz). *Physics Today* 77(5): 30–35.

## 7. Open checks and blocked

- *The Essence of Chaos* was not opened; the Merilees detail is via L12.
- L9: abstract only. L6: proof copy, so page numbers of quotations are not given.
- Publisher page of the 1963 paper and the NAS and Royal Society sites refused access; MIT's own copies were used.

## 8. Placement and discard

**Placement options [S]**
- See also: CAS. *Poincaré* in the body.
- Order as here, with Palmer beside 5. Idea 3 can be short.

**Discard:** the reception, with the entries for Feigenbaum, Gleick and May; climate intransitivity (1968); Werndl (2009) on what is new about chaos.
