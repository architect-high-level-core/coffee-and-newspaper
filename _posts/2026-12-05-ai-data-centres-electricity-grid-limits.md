---
layout: post
title: "AI's Hunger for Electricity: Why Grids, Not Chips, Are Becoming the Bottleneck for Data Centres"
date: 2026-12-05 07:00:00 +0100
slug: ai-data-centres-electricity-grid-limits
excerpt: "In one week, Sweden's grid operator paused large new grid connections, Texas approved a gas plant built for a single Meta data centre, and a European media investigation counted plans for more than 800 new data centres. Here is what the IEA's latest numbers say about AI's electricity demand, what is fact and what is projection."
description: "AI data centres and electricity in December 2026: IEA figures (485 TWh in 2025, about 950 TWh projected for 2030), Svenska kraftnät's pause on grid connections of 50 MW or more until 30 June 2027, the Texas approval of a 366 MW gas plant for Meta's El Paso data centre, and the Investigate Europe / Guardian analysis of 2,900 European data centres. Facts, projections and open questions, with sources."
tags: [AI, AI energy, data centres, electricity, power grid, IEA, Sweden, Texas, Meta, UK, Europe, climate, energy security]
image: /assets/img/2026-12-05-ai-data-centres-electricity-grid-header.jpg
image_alt: "High-voltage power lines and pylons leading to an electrical substation under an open sky"
image_credit: "Photo: Wolfy13399, “Power lines Beauceville” (2024), CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Power_lines_Beauceville.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "CC BY 4.0"
image_license_url: "https://creativecommons.org/licenses/by/4.0/"
image_description: "Power lines feeding the substation in Beauceville, Quebec, Canada. The picture stands symbolically for the electricity grids that AI data centres depend on. It does not show any facility, company or grid operator mentioned in this post."
audio: /assets/audio/ai-data-centres-electricity-grid-limits.mp3
audio_voice: Andrew
audio_duration: "11:55"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 41, title: "The short version"}
  - {t: 177, title: "The big numbers"}
  - {t: 320, title: "Sweden presses pause on large grid…"}
  - {t: 411, title: "Texas: a gas plant for one data centre"}
  - {t: 500, title: "Europe and the UK"}
  - {t: 654, title: "FAQ"}
---

Artificial intelligence runs on chips, but chips run on electricity. In the first days of December 2026, three unrelated news items from Sweden, Texas and the United Kingdom showed the same thing: the limiting factor for new AI data centres is increasingly the power grid, not the hardware.

In this post we explain the numbers behind AI's electricity demand, look at what happened this week, and separate clearly between **facts** (what a source reports), **projections** (what an institution expects) and **our assessment**.

## The short version

- **Global picture (fact and projection):** according to the International Energy Agency (IEA), electricity use by data centres grew 17% in 2025 to about 485 TWh. Use by AI-focused data centres grew 50%. The IEA projects roughly 950 TWh by 2030, around 3% of global electricity demand.
- **Sweden (fact):** on 3 December, the Swedish grid operator Svenska kraftnät paused new decisions on grid connections of 50 MW or more until 30 June 2027. Data centres make up a large share of the queue.
- **Texas (fact):** on 3 December, Texas regulators approved a 366 MW gas-fired power plant, costing about USD 500 million, to serve a Meta data centre in El Paso, with rules meant to keep other customers from paying for it.
- **UK and Europe (fact, based on an investigation):** a cross-border analysis led by Investigate Europe, published with the Guardian and other partners, counted plans for more than 800 new data centres in Europe. If all UK plans were built, the sector could use about half of the UK's total 2025 electricity consumption.

## Key terms in plain English

- **TWh (terawatt-hour):** a unit of energy. One TWh is one billion kilowatt-hours. It is used for yearly electricity consumption of countries or whole sectors.
- **MW / GW (megawatt / gigawatt):** units of power, meaning how much electricity something draws at a given moment. 1 GW = 1,000 MW.
- **Grid connection:** the physical and contractual link that lets a large consumer draw power from the transmission network. Getting one can take years.
- **Onsite generation:** a power plant built at or next to a data centre, often running on natural gas, so the site does not have to wait for the public grid.
- **Hyperscalers:** the largest cloud and AI companies, such as Amazon, Microsoft, Google and Meta, which build data centres at massive scale.

## 1. The big numbers: what the IEA says

The IEA is an intergovernmental energy agency and one of the most cited sources on this question. In its latest report, [Key Questions on Energy and AI](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary), it reports the following **facts**:

- Global data centre electricity demand grew by 17% in 2025; demand from AI-focused data centres grew by 50%.
- Capital expenditure of the largest technology companies exceeded USD 400 billion in 2025 and is expected to rise by another 75% in 2026.
- Energy use per AI task has dropped "by at least an order of magnitude annually in recent years". A simple text query now typically uses less electricity than running a television for the same length of time.

And these **projections**:

- Data centre electricity use roughly doubles from 485 TWh in 2025 to about 950 TWh in 2030, around 3% of global demand. Consumption by AI-focused data centres triples in the same period.
- Around 20–25 GW of battery storage could be installed in data centres worldwide by 2030.
- Around 15–27 GW of onsite natural gas generation may power data centres by 2030, mostly in the United States.

The IEA also explains a paradox: single queries are becoming far more efficient, but new uses such as video generation, reasoning models and AI agents "can consume hundreds or thousands of times more energy per query than simple text generation". Total demand therefore depends on three uncertain trends at once: efficiency gains, how fast people adopt AI, and which new, more power-hungry uses appear.

For context, the IEA's earlier [Energy and AI report](https://www.iea.org/reports/energy-and-ai/executive-summary) from April 2025 put data centres at around 1.5% of world electricity consumption in 2024, with the United States (45%), China (25%) and Europe (15%) as the largest users. The agency stresses that the local impact is much larger than the global share, because data centres cluster in a few regions.

## 2. Sweden presses pause on large grid connections

**Facts:** according to [DataCenterSweden](https://datacentersweden.se/news/svk-pauses-large-connection-decisions-2026-12/), which summarises the announcement by the state grid operator Svenska kraftnät, the authority will issue no new preliminary decisions, connection decisions or significant changes to offered agreements for withdrawals of 50 MW or more anywhere in Sweden until 30 June 2027. It announced the decision on 3 December 2026.

- About 2,750 MW is directly affected; a further 6,900 MW or so may be affected.
- Signed agreements, reserved capacity and places in the queue are not affected.
- There is an exception for consumers that create new generation matching their own consumption in the same area. Details have not yet been published.
- In the queue as of 1 November, data centres accounted for 8,200 MW of the 26,700 MW requested for consumption, just under a third. Sweden's current peak demand is about 25,000 MW, so the total requests are larger than the whole country's peak today.

**Our assessment:** Sweden has long been attractive for data centres because of its cool climate and low-carbon electricity. That a grid operator in such a country now needs a pause shows how quickly AI demand can outgrow grid planning. Original article: [DataCenterSweden](https://datacentersweden.se/news/svk-pauses-large-connection-decisions-2026-12/).

![A cooling unit on the roof of a data centre building](/assets/img/2026-12-05-ai-data-centres-electricity-grid-cooling.jpg)

*Cooling equipment on top of a data centre in Mesa, Arizona, USA. Cooling is one of the main electricity uses in a data centre besides the servers themselves. Photo: Rsparks3, “Data center cooling tower” (2025), CC0 1.0 (public domain dedication), via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Data_center_cooling_tower.jpg. The picture does not show any facility mentioned in this post.*

## 3. Texas: a gas plant for one data centre

**Facts:** as [Utility Dive](https://www.utilitydive.com/news/texas-puc-approves-el-paso-electrics-500m-gas-plant-to-serve-meta-data-ce/876401/) reports, the Public Utility Commission of Texas on 3 December 2026 authorised the utility El Paso Electric to build the McCloud Generation Facility, a 366 MW gas-fired plant costing about USD 500 million, to serve a Meta data centre in north-east El Paso.

- The plant is to start in 2027 as an "islanded" resource, meaning it runs separately from the grid, for a bridge period of up to five years while transmission lines are built.
- A "hold-harmless" provision is meant to stop the utility from passing the costs on to other customers. Commission chairman Thomas Gleeson wrote that other customers, "particularly its Texas residential customers, must not see their rates increase because of this project".
- Meta's campus there is planned at about USD 10 billion and, according to Meta, will eventually draw 1 GW at peak. The developer is a joint venture of BlackRock and Meta.
- Intervenors, including the city of El Paso, criticised that the utility did not adequately consider alternatives.

**Our assessment:** this is a concrete example of the trend the IEA describes: when the grid is too slow, data centres turn to onsite gas. The fight over who pays is likely to repeat in other places.

## 4. Europe and the UK: hundreds of planned data centres

**Facts:** according to the [Guardian](https://www.theguardian.com/uk-news/2026/dec/04/rush-build-140-uk-datacentres-derail-net-zero-goals), an analysis led by Investigate Europe with a dozen media partners examined documents on 2,900 active and planned facilities across Europe:

- Developers plan more than 800 new data centres in Europe. If all plans were realised, electricity use by European data centres could rise almost tenfold.
- The extra emissions could reach an estimated 116 million tonnes of greenhouse gases per year, comparable to Belgium's annual emissions.
- The UK has the largest pipeline: about 140 planned data centres that could use 153 TWh a year. Together with existing sites, that would be 165 TWh, equal to 51% of the UK's total electricity use in 2025.
- The UK and Germany account for 37% of emissions from existing facilities.

The Guardian stresses that many projects are at early stages and "may never be built". These figures are therefore an upper-end scenario, not a forecast. The paper also reports protests against data centres in 15 European countries in November. Original article: [The Guardian](https://www.theguardian.com/uk-news/2026/dec/04/rush-build-140-uk-datacentres-derail-net-zero-goals).

## What connects these stories

1. **Grids are the new bottleneck.** The IEA writes that the speed of AI is "increasingly contrasting with the speed of the physical, social and economic systems that underpin it". Sweden's pause is a direct example.
2. **Fossil gas fills the gap, at least for now.** Texas shows the onsite gas route; the European investigation shows the climate cost if it spreads.
3. **Who pays is becoming political.** Texas regulators built in protection for household customers, and UK campaigners argue about bills and climate targets.
4. **Efficiency is not enough on its own.** Each AI answer is becoming cheaper in energy, but agents, reasoning models and video generation push total demand up.

## What we could not verify

- The European pipeline figures come from a media analysis of planning documents. We did not check individual projects, and many may never be built.
- The details of Sweden's exception for consumers with their own generation have not yet been published.
- The IEA's 2030 figures are projections. The agency itself says they depend on investment, market sentiment and supply bottlenecks.

## FAQ

**How much electricity does AI use?**
There is no exact global figure for AI alone. The IEA estimates that all data centres used about 485 TWh in 2025, and that AI-focused data centres are the fastest-growing part.

**Is one AI query bad for the climate?**
According to the IEA, a simple text query typically uses less electricity than running a television for the same time. Much more energy-intensive are video generation, reasoning and agent tasks.

**Why can't data centres just connect to the grid?**
Grid connections need transmission lines, transformers and spare capacity. When requests exceed what operators can supply, as in Sweden, connections are delayed or paused.

**Will data centres raise household electricity bills?**
It depends on the rules. In the Texas case, regulators required that other customers do not pay for the new plant. Elsewhere the question is still open.

## Sources

- IEA: [Key Questions on Energy and AI – Executive summary](https://www.iea.org/reports/key-questions-on-energy-and-ai/executive-summary)
- IEA: [Energy and AI – Executive summary (April 2025)](https://www.iea.org/reports/energy-and-ai/executive-summary)
- DataCenterSweden: [Svenska kraftnät pauses decisions on grid connections of 50 MW or more until mid-2027](https://datacentersweden.se/news/svk-pauses-large-connection-decisions-2026-12/) (3 December 2026)
- Utility Dive: [Texas PUC approves El Paso Electric's \$500M gas plant to serve Meta data center](https://www.utilitydive.com/news/texas-puc-approves-el-paso-electrics-500m-gas-plant-to-serve-meta-data-ce/876401/) (4 December 2026)
- The Guardian: [Plans for 140 datacentres in UK could see sector consume half country's 2025 electricity use](https://www.theguardian.com/uk-news/2026/dec/04/rush-build-140-uk-datacentres-derail-net-zero-goals) (4 December 2026)
- Forward Future: [The Hidden AI Boom: Data Centers Are Reshaping the Global Economy](https://forwardfuture.com/newsletter/originals/the-hidden-ai-boom-how-data-centers-are-reshaping-the-global-economy) (background)
