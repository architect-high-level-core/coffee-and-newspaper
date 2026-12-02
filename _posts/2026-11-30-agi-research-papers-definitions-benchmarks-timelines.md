---
layout: post
title: "What Science Says About AGI: Definitions, Benchmarks, Timelines and Critiques in the Key Research Papers"
date: 2026-11-30 10:00:00 +0100
slug: agi-research-papers-definitions-benchmarks-timelines
excerpt: "Everyone talks about artificial general intelligence, but what do the research papers actually say? A guide to the most cited scientific work on AGI: how Google DeepMind, Dan Hendrycks and François Chollet define it, what ARC-AGI and METR's time-horizon studies measure, what 1,580 AI researchers expect, and why some scientists say AGI should not be the goal at all."
description: "Scientific papers on AGI explained, November 2026: definitions (Google DeepMind's Levels of AGI, Hendrycks et al.'s A Definition of AGI, Chollet's On the Measure of Intelligence, the OpenAI Charter), benchmarks (ARC-AGI-1, -2 and -3, METR time horizons, OpenAI's perplexity data), expert surveys (AI Impacts ESPAI 2023 and 2024) and critiques (emergent abilities as a mirage, 'Stop treating AGI as the north-star goal'). Facts, assessments and predictions, with sources."
tags: [AI, AGI, artificial general intelligence, AI research, arXiv, Levels of AGI, Google DeepMind, ARC-AGI, ARC Prize, METR, AI benchmarks, AI timelines, expert surveys, AI Impacts, François Chollet, Dan Hendrycks]
image: /assets/img/2026-11-30-agi-research-papers-definitions-benchmarks-timelines-header.jpg
image_alt: "A bronze statue of Alan Turing holding a stack of books, standing in front of a modern building with yellow brick and grey metal walls and a fountain, under a blue sky with white clouds"
image_credit: "Photo: Colin Smith, “Alan Turing Statue” (11 September 2011), CC BY-SA 2.0, via Geograph Britain and Ireland and Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Alan_Turing_Statue_-_geograph.org.uk_-_2597296.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "CC BY-SA 2.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/2.0/"
image_description: "A 2011 photograph of a bronze statue of the mathematician Alan Turing, whose 1950 paper on whether machines can think is the starting point of many discussions of machine intelligence. The statue stands symbolically for the scientific debate about AGI; it does not show any of the researchers, companies or AI systems discussed in this post."
faq:
  - question: "Is there a scientific definition of AGI?"
    answer: "There is no single agreed definition. Google DeepMind’s ‘Levels of AGI’ paper grades systems by performance and generality; Hendrycks and colleagues define AGI as matching the cognitive versatility and proficiency of a well-educated adult across ten cognitive domains; François Chollet defines intelligence as skill-acquisition efficiency; and the OpenAI Charter speaks of highly autonomous systems that outperform humans at most economically valuable work."
  - question: "How close are current AI systems to AGI, according to the research?"
    answer: "Answers depend on the definition. In the framework by Hendrycks et al., published in October 2025, GPT-4 scored 27% and GPT-5 57%, with major gaps in long-term memory. On ARC-AGI-3, ARC Prize’s interactive benchmark, the best verified result without a provider’s own agent harness was 81.2% in late November 2026, while some systems reach close to 100% with such harnesses."
  - question: "When do AI researchers expect human-level AI?"
    answer: "In the 2024 Expert Survey on Progress in AI, published in September 2026, the aggregate forecast of 1,580 researchers gave a 50% chance of ‘high-level machine intelligence’ by 2042, down from 2047 in the 2023 survey and 2061 in 2016. Individual answers vary enormously."
  - question: "What is ARC-AGI?"
    answer: "A series of benchmarks created by François Chollet and run by the ARC Prize Foundation. ARC-AGI-1 and -2 are grid puzzles that are easy for people but require learning a new rule from a few examples. ARC-AGI-3 is interactive: agents must explore unfamiliar game-like environments and work out the goals themselves."
  - question: "Why do some scientists criticise the AGI concept?"
    answer: "A 2025 position paper argues that treating AGI as the ‘north-star goal’ of AI research creates an illusion of consensus, encourages bad science and hides value choices. Other work shows that some apparent sudden ‘emergent abilities’ may be artefacts of how results are measured."
audio: /assets/audio/agi-research-papers-definitions-benchmarks-timelines.mp3
audio_voice: Andrew
audio_duration: "12:55"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 55, title: "The short version"}
  - {t: 138, title: "Definitions"}
  - {t: 288, title: "Benchmarks"}
  - {t: 452, title: "Timelines"}
  - {t: 650, title: "FAQ"}
---

"Artificial general intelligence" is the stated goal of several of the world's largest AI companies, and the word appears in policy papers, earnings calls and court filings. Yet there is no agreed definition, and scientists disagree about whether it can be measured at all. This post walks through the research papers that shape the debate: definitions, benchmarks, forecasts and critiques.

We focus on arXiv preprints and peer-reviewed work and say which is which. As always, we separate clearly between **facts** (what a source reports), **assessments** (our reading) and **predictions**.

*Editor's note: this post was written on 2 December 2026 as part of a five-part series and uses sources published up to that day.*

## The short version

- **No single definition (fact):** the leading frameworks define AGI by performance across many tasks (Google DeepMind), by human cognitive domains (Hendrycks et al.), by learning efficiency (Chollet) or by economic value (OpenAI Charter).
- **Measured progress is jagged (fact):** in the Hendrycks framework GPT-4 scored 27% and GPT-5 57%; long-term memory was a key gap.
- **Benchmarks keep moving (fact):** on ARC-AGI-3, ARC Prize's interactive test, the best verified score without a provider's own harness was 81.2% in late November 2026.
- **Timelines are shortening (fact):** in AI Impacts' 2024 survey, the aggregate forecast of 1,580 researchers gave a 50% chance of "high-level machine intelligence" by 2042, five years earlier than in 2023.
- **Critiques are serious (fact):** papers argue that AGI is a poor research goal and that some "emergent" leaps are measurement artefacts.
- **Assessment:** "Is it AGI yet?" has no scientific yes-or-no answer. The useful questions are which capabilities a system has, how reliably, and with how much autonomy.

## Definitions: four ways to say "general"

### Google DeepMind: Levels of AGI

The paper ["Levels of AGI for Operationalizing Progress on the Path to AGI"](https://arxiv.org/abs/2311.02462) by Meredith Ringel Morris and colleagues at Google DeepMind (first posted November 2023, presented as a position paper at ICML 2024) proposes a matrix rather than a finish line. Systems are rated by **performance** (from "emerging" through "competent", "expert" and "virtuoso" to "superhuman", measured against skilled adults) and by **generality** (narrow versus general). The authors treat **autonomy** as a separate question that matters for risk. The paper derives six principles for a useful definition, among them focusing on capabilities rather than processes and on potential rather than deployment.

### Hendrycks et al.: AGI as a well-educated adult

["A Definition of AGI"](https://arxiv.org/abs/2510.18212) (October 2025) defines AGI as "matching the cognitive versatility and proficiency of a well-educated adult". It borrows the Cattell-Horn-Carroll theory from psychology, splits general intelligence into ten domains such as reasoning, memory and perception, and adapts human test batteries. The result is a "jagged" profile: strong on knowledge, weak on "foundational cognitive machinery, particularly long-term memory storage". The paper reports scores of 27% for GPT-4 and 57% for GPT-5.

### Chollet: intelligence as learning efficiency

François Chollet's ["On the Measure of Intelligence"](https://arxiv.org/abs/1911.01547) (2019) argues that skill at any fixed task "falls short of measuring intelligence", because unlimited training data can "buy" skill. He defines intelligence as **skill-acquisition efficiency**: how quickly a system learns new tasks from little experience and few built-in assumptions. This idea underlies the ARC-AGI benchmarks.

### OpenAI: economic value

The [OpenAI Charter](https://openai.com/charter/) defines AGI as "highly autonomous systems that outperform humans at most economically valuable work". **Assessment:** this definition matters for contracts and policy, but it is the hardest to test scientifically, because "economically valuable work" changes as AI changes the economy.

![Two people program the ENIAC computer in the 1940s; one stands in the background, the other in the foreground in front of tall panels of switches and cables](/assets/img/2026-11-30-agi-research-papers-definitions-benchmarks-timelines-eniac.jpg)

*Photo: U.S. Army, “Glen Beck and Betty Snyder program the ENIAC in building 328 at the Ballistic Research Laboratory” (about 1947 to 1955), public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Glen_Beck_and_Betty_Snyder_program_the_ENIAC_in_building_328_at_the_Ballistic_Research_Laboratory.jpg). Unchanged. ENIAC was one of the first general-purpose electronic computers; "general-purpose" then meant programmable, a much narrower idea than "general intelligence" today.*

## Benchmarks: how researchers try to measure generality

### ARC-AGI-1, -2 and -3

ARC-AGI tasks are designed to be easy for people and hard to solve by memorisation. The [ARC Prize 2024 technical report](https://arxiv.org/abs/2412.04604) documented the jump in scores on the original benchmark, and the [ARC-AGI-2 paper](https://arxiv.org/abs/2505.11831) (May 2025) introduced harder puzzles with extensive human testing. [ARC-AGI-3](https://arcprize.org/arc-agi/3/) goes further: it is interactive, and agents must "explore novel environments, acquire goals on the fly" and learn from experience inside each game. ARC Prize states: "As long as there is a gap between AI and human learning, we do not have AGI."

The [ARC Prize leaderboard](https://arcprize.org/leaderboard) showed in late November 2026 that top models score above 90% on ARC-AGI-2. On ARC-AGI-3 with the standard harness, the best verified results were 81.2% for Anthropic's Claude Fable 5.2, 70.3% for OpenAI's GPT-6.2 Astra and 65.1% for Google's Gemini 4 Carbon. With the providers' own agent harnesses ("provider adapter"), several systems reached between 97% and 100%. **Assessment:** the gap between the two harnesses shows how much a model's performance depends on the scaffolding around it, which complicates any claim that "the model" is general.

### Time horizons: how long a task AI can finish

METR's paper ["Measuring AI Ability to Complete Long Software Tasks"](https://arxiv.org/abs/2503.14499) (March 2025) introduced the **50% time horizon**: the length of task, measured in how long it takes skilled humans, that a model completes with 50% success. The authors found this horizon had doubled roughly every seven months since 2019. They caution that external validity is limited: the tasks are mostly software tasks.

### Perplexity: a new candidate yardstick

In November 2026 OpenAI published the [log-perplexity](https://openai.com/index/perplexity-and-intelligence/) of its base models over time and proposed it as a shared measure of progress. [METR's analysis](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/) found that loss has been falling several times faster since early 2026, but that this has not been matched by a comparable acceleration in benchmark scores such as [Epoch AI's Capabilities Index](https://epoch.ai/benchmarks/eci). **Assessment:** it is still open whether perplexity tracks general capability better than benchmarks do, or just a different thing.

![The black cabinet of IBM's Deep Blue chess computer on display in a museum, next to an information panel](/assets/img/2026-11-30-agi-research-papers-definitions-benchmarks-timelines-deep-blue.jpg)

*Photo: Anton Chiang, “IBM Deep Blue at Computer History Museum” (7 May 2011), CC BY 2.0 ([licence](https://creativecommons.org/licenses/by/2.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:IBM_Deep_Blue_at_Computer_History_Museum_%289361685537%29.jpg). Unchanged. Deep Blue beat the world chess champion in 1997 but could do nothing else: the textbook example of narrow, not general, intelligence.*

## Timelines: what researchers expect

The largest source is the Expert Survey on Progress in AI (ESPAI) by AI Impacts. The 2023 round, published as ["Thousands of AI Authors on the Future of AI"](https://arxiv.org/abs/2401.02843), surveyed 2,778 researchers. The [2024 round](https://aiimpacts.org/wp-content/uploads/2026/09/ESPAI2024.pdf), fielded in December 2024 and published in September 2026, reached 1,580 researchers who had published at six leading venues, a 10% response rate.

Key findings of the 2024 round (facts):

- The mean aggregate forecast gives a 50% chance of "high-level machine intelligence" by **2042**, compared with 2047 in 2023, 2059 in 2022 and 2061 in 2016. The authors note that the horizon shrank by about 3.4 years for each year that passed.
- The median respondent put a 10% chance on human extinction or "similarly permanent and severe disempowerment" from AI; the mean was 18%.
- 72% favoured more priority for research on minimising AI risks.

**Assessment:** surveys measure opinion, not evidence. Response rates are low, answers depend heavily on question wording, and the same people give very different dates for "high-level machine intelligence" and "full automation of labour". They are best read as a measure of how the field's expectations shift.

## Critiques: is AGI even the right target?

- **Early claims.** Microsoft researchers' ["Sparks of Artificial General Intelligence"](https://arxiv.org/abs/2303.12712) (2023) argued that GPT-4 showed early signs of AGI. It is widely cited and widely criticised for relying on qualitative examples rather than controlled tests.
- **Emergence as a mirage.** ["Emergent Abilities of Large Language Models"](https://arxiv.org/abs/2206.07682) (2022) described abilities that appear suddenly at scale. ["Are Emergent Abilities of Large Language Models a Mirage?"](https://arxiv.org/abs/2304.15004) (NeurIPS 2023) showed that some of these jumps disappear when smoother metrics are used.
- **Stop treating AGI as the north star.** A 2025 [position paper](https://arxiv.org/abs/2502.03689) by Borhane Blili-Hamelin and colleagues names six "traps" of AGI discourse, including the "Illusion of Consensus" and "Supercharging Bad Science", and calls for specific engineering and societal goals instead.

## Facts versus predictions

- **Facts:** the definitions and results reported in the cited papers; the ARC Prize leaderboard values as of late November 2026; the ESPAI survey figures.
- **Assessments:** AGI is not a single threshold; harnesses and scaffolding make "model" results hard to compare; surveys track expectations rather than capability.
- **Predictions (our opinion):** new benchmarks will keep replacing saturated ones, and the definitional fight will increasingly be settled in contracts and regulation rather than in science. Claims that AGI has "arrived" are likely in 2027, and they will depend on which definition the claimant chooses.

## FAQ

**Is there a scientific definition of AGI?**
No single one. The main candidates are DeepMind's Levels of AGI, Hendrycks et al.'s ten-domain definition, Chollet's skill-acquisition efficiency and the OpenAI Charter's economic definition.

**How close are current systems?**
It depends on the yardstick: GPT-5 scored 57% in the Hendrycks framework; the best ARC-AGI-3 standard score was 81.2% in late November 2026.

**When do researchers expect human-level AI?**
The 2024 ESPAI aggregate gives a 50% chance by 2042, with very wide disagreement.

**What is ARC-AGI?**
A family of benchmarks that test learning new rules or environments from little experience; ARC-AGI-3 is interactive.

**Why do some scientists criticise the AGI concept?**
Because it hides disagreements, encourages hype and value-laden goals, and some apparent leaps are measurement artefacts.

## What we could not verify

- **Model scores on the ARC Prize leaderboard** are as published by ARC Prize; we did not rerun any evaluation. The leaderboard changes frequently.
- **Peer review status.** Several papers here are arXiv preprints. We noted publication venues where we could confirm them (ICML 2024 for Levels of AGI, NeurIPS 2023 for the "mirage" paper); others may have been published since.
- **The Hendrycks scores** for GPT-4 and GPT-5 are from the paper's abstract; we did not check the underlying test batteries.
- **ESPAI's 2023 sample size** (2,778) is taken from the 2023 paper; the 2024 figures are from the 2024 report PDF.
- **OpenAI's perplexity data** cannot be checked by outsiders, as METR notes.

## Sources

- arXiv: [Levels of AGI for Operationalizing Progress on the Path to AGI](https://arxiv.org/abs/2311.02462)
- arXiv: [A Definition of AGI](https://arxiv.org/abs/2510.18212)
- arXiv: [On the Measure of Intelligence](https://arxiv.org/abs/1911.01547)
- OpenAI: [OpenAI Charter](https://openai.com/charter/), [Perplexity and Intelligence](https://openai.com/index/perplexity-and-intelligence/)
- arXiv: [ARC Prize 2024: Technical Report](https://arxiv.org/abs/2412.04604), [ARC-AGI-2: A New Challenge for Frontier AI Reasoning Systems](https://arxiv.org/abs/2505.11831)
- ARC Prize: [ARC-AGI-3](https://arcprize.org/arc-agi/3/), [Leaderboard](https://arcprize.org/leaderboard)
- arXiv: [Measuring AI Ability to Complete Long Software Tasks](https://arxiv.org/abs/2503.14499)
- METR: [Interpreting a recent acceleration in pretraining loss](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/)
- Epoch AI: [Epoch Capabilities Index](https://epoch.ai/benchmarks/eci)
- arXiv: [Thousands of AI Authors on the Future of AI](https://arxiv.org/abs/2401.02843)
- AI Impacts: [Advanced AI according to 1,580 researchers (ESPAI 2024, PDF)](https://aiimpacts.org/wp-content/uploads/2026/09/ESPAI2024.pdf)
- arXiv: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](https://arxiv.org/abs/2303.12712)
- arXiv: [Emergent Abilities of Large Language Models](https://arxiv.org/abs/2206.07682), [Are Emergent Abilities of Large Language Models a Mirage?](https://arxiv.org/abs/2304.15004)
- arXiv: [Stop treating 'AGI' as the north-star goal of AI research](https://arxiv.org/abs/2502.03689)
