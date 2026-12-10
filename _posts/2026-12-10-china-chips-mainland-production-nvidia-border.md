---
layout: post
title: "Mainland China's Chip Drive in December 2026: SMIC, Huawei Ascend, Domestic GPUs – and Why Nvidia Chips Were Held at the Border"
date: 2026-12-10 13:56:00 +0100
slug: china-chips-mainland-production-nvidia-border
excerpt: "How far has mainland China's chip industry come by December 2026 – from SMIC process nodes and Huawei Ascend to CXMT HBM, YMTC NAND and domestic GPUs – and what actually happened when Nvidia AI chips were held back at Chinese ports and in Hong Kong? A sourced briefing with Chinese and third-country reporting."
description: "A long, sourced explainer of mainland China's semiconductor production and AI-chip development as of December 2026: SMIC and Hua Hong foundries, Huawei Ascend, Cambricon, Moore Threads, MetaX and Biren, CXMT and YMTC memory, SMEE and domestic lithography, US export controls and Beijing's self-reliance policy, plus verified reporting on Chinese customs crackdowns on Nvidia H20, RTX Pro 6000D and H200 shipments and the Hong Kong stockpile."
tags: [China, semiconductors, chips, SMIC, Huawei Ascend, Nvidia, H200, H20, export controls, CXMT, YMTC, Cambricon, Moore Threads, MetaX, Biren, lithography, SMEE, AI chips, self-reliance]
image: /assets/img/2026-12-10-china-chips-header.jpg
image_alt: "Exterior of a large multi-storey Semiconductor Manufacturing International Corporation (SMIC) factory building in Shenzhen"
image_credit: "Photo: Lhzss8, “SMIC, Shenzhen Factory”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:SMIC%EF%BC%8CShenzhen_Factory.jpg (scaled to 1,920 px width and re-encoded as JPEG)"
image_license: "CC BY-SA 4.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
image_description: "The exterior of SMIC's Shenzhen factory. SMIC is mainland China's largest contract chipmaker (foundry). The photo shows only the building and is used as a symbol of China's chip manufacturing base; it is not from any company press pack for the products discussed in this post."
faq:
  - question: "How advanced is mainland China's chip production in December 2026?"
    answer: "SMIC mass-produces 7-nanometre-class chips with older deep-ultraviolet (DUV) tools and multi-patterning, and has a 5-nanometre-class node (often called N+3) used for some Huawei phone and AI chips. It still lacks commercial extreme-ultraviolet (EUV) lithography. Hua Hong is preparing a small 7-nanometre-class line. Memory makers CXMT and YMTC have climbed in DRAM and NAND, and CXMT has started HBM3E production at lower yields than the Korean leaders. Domestic AI chips from Huawei, Cambricon and others are shipping in volume, but manufacturing capacity, yield and packaging remain the main bottlenecks."
  - question: "Were Nvidia chips really stopped at the Chinese border?"
    answer: "Yes, according to multiple news reports. From September–October 2025, Chinese regulators and customs targeted Nvidia's China-compliant H20 and RTX Pro 6000D and later broader advanced semiconductors. In January 2026, Reuters reported that customs agents were told Nvidia's H200 was not permitted to enter. By early November 2026, Reuters reported that about 600,000 H200 chips were stored in Hong Kong awaiting mainland import approval. Nvidia said on 17 November 2026 that it was no longer shipping licensed Hopper data-centre products to China."
  - question: "Why did Beijing restrict Nvidia chips that Washington had allowed?"
    answer: "Public explanations are incomplete. Analysts and reporting point to a mix of motives: accelerating demand for domestic chips such as Huawei Ascend; reducing long-term dependence on US technology; enforcing earlier guidance that discouraged H20 purchases; fighting smuggling of restricted chips into data centres; and possible bargaining leverage with Washington. Chinese state media frame the shift as a long-planned self-reliance drive, not a sudden crisis. Beijing has allowed limited H200 entries for some large firms while withholding large-scale approval."
  - question: "Can Chinese AI chips replace Nvidia today?"
    answer: "For many domestic inference and mid-scale training jobs, Chinese chips are already in commercial use, and software ecosystems such as Huawei's Ascend stack and DeepSeek's DeepInfer are maturing. On single-chip peak performance, high-bandwidth memory and the CUDA software ecosystem, Nvidia still leads. Industry analysts such as Counterpoint Research expect the advanced manufacturing supply gap to last into late 2028. Chinese firms often compensate by clustering many chips and redesigning models around local hardware limits."
  - question: "What is the US policy context in late 2026?"
    answer: "Since 2022 the US has restricted advanced AI chips and chipmaking tools to China. In January 2026 the Trump administration allowed licensed H200 sales to approved Chinese customers under conditions, while Blackwell and newer chips remained barred. On 16 November 2026 the Bureau of Industry and Security issued an interim final rule that also restricts remote access to advanced compute for Chinese end users and tightens diversion controls. China called the remote-access rule an abuse of export controls and threatened countermeasures."
audio: /assets/audio/china-chips-mainland-production-nvidia-border.mp3
audio_voice: Andrew
audio_duration: "35:03"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 69, title: "The short version"}
  - {t: 273, title: "Key terms in plain English"}
  - {t: 365, title: "How advanced is mainland production now?"}
  - {t: 1052, title: "What happened to Nvidia chips at the…"}
  - {t: 1410, title: "Why did Beijing hold the chips back?"}
  - {t: 1643, title: "Policy context"}
  - {t: 1862, title: "What we could not verify"}
  - {t: 1968, title: "FAQ"}
audio_de: /assets/audio/china-chips-mainland-production-nvidia-border-de.mp3
audio_de_voice: Conrad
audio_de_duration: "39:45"
audio_de_chapters:
  - {t: 0, title: "Einleitung"}
  - {t: 89, title: "Das Wichtigste in Kürze"}
  - {t: 333, title: "Wichtige Begriffe einfach erklärt"}
  - {t: 436, title: "Wie weit ist die Fertigung auf dem…"}
  - {t: 1215, title: "Was ist mit Nvidia-Chips an der…"}
  - {t: 1602, title: "Warum hat Peking die Chips…"}
  - {t: 1862, title: "Politischer Rahmen"}
  - {t: 2045, title: "Was das in der Praxis bedeutet…"}
  - {t: 2107, title: "Was wir nicht verifizieren konnten"}
  - {t: 2223, title: "FAQ"}
---

Mainland China wants to design, manufacture and package the chips that power artificial intelligence at home. By December 2026 that ambition is no longer only a slogan. Chinese foundries, memory makers and AI-chip designers are shipping more product than a few years ago. At the same time, Chinese customs and regulators have repeatedly held back or discouraged Nvidia processors that the United States had, at times, allowed China to buy.

This post answers four questions with sourced reporting: how advanced mainland China's chip production is now; what actually happened when Nvidia chips were stopped at Chinese ports or left waiting in Hong Kong; why Beijing acted that way according to analysts and newspapers; and what the US–China policy context looks like. Chinese sources are included and labelled. Key claims are corroborated where possible. Predictions are marked as such.

## The short version

- **Foundries:** SMIC, mainland China's largest contract chipmaker, reported third-quarter 2026 revenue of **US$3.19 billion**, utilisation of **97.3%**, and monthly capacity of about **1.12 million** 8-inch-equivalent wafers. It mass-produces **7-nanometre-class** chips with deep-ultraviolet (DUV) multi-patterning and has a **5-nanometre-class** node (often called N+3) used for some Huawei products – still without commercial extreme-ultraviolet (EUV) tools.
- **Hua Hong:** China's number-two foundry group posted third-quarter revenue of **US$987.1 million** (including Huali Microelectronics) at **102.9%** utilisation. Reporting says a 7-nanometre-class line at Huali's Shanghai Fab 6 is aiming for only a few thousand wafers a month by end-2026.
- **AI chips:** Huawei's Ascend line is the domestic volume leader; Cambricon, Moore Threads, MetaX, Biren, Alibaba's T-Head and others are growing fast on paper. Single-chip performance and high-bandwidth memory (HBM) still lag Nvidia; Chinese firms compensate with large clusters and software co-design.
- **Memory:** CXMT listed on Shanghai's STAR Market in July 2026 and began **HBM3E** mass production around November, with yield estimates of roughly **25–40%** versus about **70%** for SK hynix. YMTC ranks about **third** globally in NAND flash by shipment volume and has filed for its own STAR IPO.
- **Lithography:** A state-backed firm, Shanghai Aishengna (absorbing SMEE and other teams), was reported in July 2026 to start low-volume immersion **DUV** production – about **five** machines in 2026 and about **20** in 2027, against ASML's capacity of roughly **130** immersion systems a year. An **EUV** prototype in Shenzhen can generate light but has not produced commercial chips.
- **Nvidia at the border:** From September–October **2025**, Chinese authorities cracked down on Nvidia **H20** and **RTX Pro 6000D** imports and inspected ports for smuggling. In January **2026**, after Washington licensed **H200** sales, Chinese customs were told the chips were not permitted. By early November 2026 about **600,000** H200s were reported sitting in **Hong Kong**. On **17 November 2026** Nvidia said it was no longer shipping licensed Hopper data-centre products to China.
- **Policy:** The US has restricted advanced chips and tools since 2022 and, on **16 November 2026**, added remote-access controls. Beijing's 15th Five-Year Plan calls for breakthroughs in integrated circuits. Chinese state media present the move away from Nvidia as a long-planned self-reliance schedule; Western and independent analysts stress capacity, yield and packaging limits through at least **late 2028**.

## Key terms in plain English

- **Nanometre (nm) node:** A marketing name for how finely a factory can print transistor features. Smaller numbers usually mean more transistors in the same area and higher performance – but "7 nm-class" made with older tools is not identical to TSMC's 7 nm.
- **Foundry:** A factory that manufactures chips designed by other companies (SMIC and Hua Hong are foundries; Huawei and Cambricon are mainly designers).
- **DUV and EUV:** Deep-ultraviolet and extreme-ultraviolet lithography – the light sources used to print circuit patterns. **EUV** (sold commercially only by ASML of the Netherlands) is needed for the most advanced nodes at high yield. China is blocked from buying new EUV tools.
- **Multi-patterning:** Printing the same layer several times with DUV tools to approximate finer features. It works, but raises cost, cycle time and defect risk.
- **HBM (high-bandwidth memory):** Stacked DRAM that sits next to an AI chip and feeds it data at very high speed. Without enough HBM, even a powerful AI processor cannot run at full speed.
- **GPU / NPU / AI accelerator:** Chips specialised for the matrix maths used in AI. Nvidia's data-centre GPUs dominate globally; Huawei calls its Ascend products neural processing units (NPUs).

<figure class="header">
  <img class="header" src="/assets/img/2026-12-10-china-chips-wafer.jpg" alt="A silicon wafer being lifted from semiconductor processing equipment" loading="lazy" decoding="async">
  <figcaption>A silicon wafer coming out of processing equipment – the starting point for every chip discussed below. Photo: Wikideas1 (source: Purdue Engineering / YouTube), CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:A_semiconductor_wafer_being_removed_from_processing_equipment.jpg (re-encoded as JPEG).</figcaption>
</figure>

## How advanced is mainland production now?

### SMIC – the main advanced foundry

**Semiconductor Manufacturing International Corporation (SMIC)** is mainland China's largest pure-play foundry. In its unaudited third-quarter 2026 results (ended 30 September), SMIC reported:

- revenue **US$3,190 million** (up 6.1% quarter-on-quarter and 33.9% year-on-year);
- gross margin **29.9%**;
- wafer shipments **3.03 million** 8-inch-equivalent wafers;
- utilisation **97.3%**;
- monthly capacity **1,116,750** 8-inch-equivalent wafers.

Those figures show a busy factory base. They do **not** by themselves prove that China has closed the technology gap with Taiwan Semiconductor Manufacturing Company (TSMC) or Samsung.

On process technology, multiple industry reports in 2025–2026 describe the same pattern:

- SMIC mass-produces **7-nanometre-class** logic using imported **DUV** immersion scanners and multi-patterning, without EUV.
- Its **N+3** process is described as a **5-nanometre-class** node and has been linked by Nikkei Asia, Businesskorea and TechInsights-style teardowns to Huawei's Kirin phone chips and some Ascend AI dies.
- Yields and cost per good die remain worse than at TSMC for comparable density. Cycle times from wafer start to packaged Ascend processors have been estimated by banks such as JPMorgan at many months longer than at leading foundries.
- Secondary estimates (SemiAnalysis, Epoch AI summaries) put SMIC's advanced capacity in a band rising toward roughly **60,000** wafers per month in 2026, with longer-term Chinese plans talking about much larger figures by 2030. Those capacity targets are **plans and estimates**, not audited SMIC line items.

**Fact:** SMIC can make advanced-class AI and phone chips without EUV. **Fact:** it still depends heavily on previously imported DUV tools and faces US restrictions on new advanced equipment. **Prediction (others'):** China stays roughly at 5–7 nm-class logic through the end of the decade unless domestic EUV becomes real.

### Hua Hong – specialty foundry moving up

**Hua Hong Semiconductor** (now reporting with **Shanghai Huali Microelectronics**) is the second large mainland foundry. Third-quarter 2026 highlights from its Hong Kong filing:

- revenue **US$987.1 million** (19.9% up year-on-year on a restated basis including Huali);
- utilisation **102.9%**;
- monthly capacity about **636,000** 8-inch-equivalent wafers at quarter-end;
- heavy mix of 12-inch specialty processes (power, embedded non-volatile memory, and similar), not cutting-edge smartphone logic.

Separate Reuters-sourced reports in 2026 said Huali's **Fab 6** in Shanghai was preparing a **7-nanometre-class** process with Huawei collaboration, targeting only **a few thousand wafers per month** by the end of 2026, with Biren among early customers for tape-out tests. That is a real step up the ladder, but the absolute volume is small next to global AI demand.

### Huawei Ascend – the national AI-chip champion

Huawei cannot freely buy the most advanced Nvidia GPUs. It has instead built the **Ascend** family and a full stack (chips, servers, interconnect, MindSpore software).

What is on the public record for 2026:

- Huawei has kept a roughly yearly cadence: Ascend **910C** (2025), **950PR** (mass production from about April 2026), training-oriented **950DT** (targeted for late 2026), and **960DT** pulled forward toward early **2027**, with **970/980** sketched for later years (company statements at Huawei Connect; corroborated in Reuters and industry notes).
- Rotating chairman **Eric Xu** said in September 2026 that Huawei cannot meet Chinese demand, is limiting overseas sales, and that – on the data Huawei can count – Ascend's China market share "should be bigger than Nvidia's". That is a **company claim**, not an audited market study.
- IDC figures cited by Chinese tech outlet **36Kr** put first-half 2026 China shipments at about **678,000** Nvidia units (down 44% year-on-year) versus about **572,000** Huawei units – close, with Alibaba's **T-Head**, Cambricon, Baidu Kunlunxin and Moore Threads in the next tier.
- Hardware limits remain large. Public comparisons put Ascend 950-class peak compute well below Nvidia's latest Blackwell parts on a per-chip basis. Huawei's answer is **system scale**: supernodes with thousands of cards, UnifiedBus / Peerium interconnect, and model co-design.
- In December 2026, Chinese AI firm **DeepSeek** open-sourced **DeepInfer**, an inference framework tuned for Ascend 950, with live-traffic latency figures it published itself. **Global Times** (Chinese state media) presented this as proof that domestic hardware can carry production traffic. Independent benchmarks of the same numbers are still thin.
- MiniMax claimed that its M4 model on Ascend 950DT matched some Nvidia GB300 decode speeds by offloading most of the conversation cache to SSDs – an engineering workaround for scarce HBM. Tom's Hardware and others noted that the comparison mixes MiniMax's own figures with third-party Nvidia benchmarks and needs open weights for independent checks.

### Cambricon, Moore Threads, MetaX, Biren and peers

Public company filings and Chinese financial media give a clearer picture of the **listed** designers:

| Company | What it is | Recent disclosed scale (2026) | Notes |
|---|---|---|---|
| **Cambricon** (688256.SH) | Cloud AI accelerators (MLU) | H1 revenue about **RMB 6.0 billion**; nine-month revenue about **RMB 9.5 billion**; strongly profitable | Caixin reported ByteDance preorders on the order of **200,000** chips; growth later slowed on capacity and yield limits |
| **Moore Threads** (688795.SH) | Full-featured GPU (AI + graphics) | Q3 revenue **RMB 1.55 billion**; first single-quarter profit excluding non-recurring items; nine-month revenue **RMB 3.29 billion** | The Paper reported heavy inventory and prepaid capacity locks; MTT S5000 aimed at 10,000-card clusters; "Huagang" architecture full-function GPU planned within 2026 |
| **MetaX** (Muxi, 688802.SH) | Data-centre GPU | H1 revenue about **RMB 1.3 billion**; nine-month attributable profit positive, with a solid adjusted profit in Q3 | Competing for operator and intelligent-computing-centre orders |
| **Biren** (HK-listed) | Training/inference GPU | H1 revenue about **RMB 1.24 billion**; still loss-making | Company sources told Global Times its BR20X was in customer testing at "H200-level" performance – a **vendor claim**, not an independent benchmark |
| **Others** | T-Head (Alibaba), Kunlunxin (Baidu), Enflame (Tencent-backed), Iluvatar CoreX, Hygon | Growing shipments and listing plans | Important for domestic volume; fewer standardised public datasheets |

**36Kr** and **Caixin** both describe a **sellers' market**: demand for domestic AI compute has grown much faster than supply. Caixin cited the China Academy of Information and Communications Technology for first-quarter demand growth of **417%** versus supply growth of **128%**, which forced some model vendors to limit consumer subscriptions earlier in 2026. Reuters reported in September 2026 that Chinese AI-chip makers were raising prices amid an **HBM shortage**.

### Memory: CXMT and YMTC

AI accelerators are useless without fast memory.

- **CXMT (ChangXin Memory Technologies)** listed on the STAR Market in July 2026. Market trackers put its global **DRAM** revenue share around **9–10%** in 2026, up from about 5%. In early December 2026, Businesskorea summarised bank research saying CXMT had begun **HBM3E** mass production in November, with Morgan Stanley estimating ~**40%** initial yield and Nomura ~**25%**, versus ~**70%** estimated for SK hynix. Product quality is still often described as closer to prior-generation HBM3. Alibaba's T-Head and Cambricon have been named as qualification customers in secondary reports.
- **YMTC (Yangtze Memory)** is China's volume NAND flash maker. Counterpoint Research reported in October 2026 that YMTC had filed for a STAR IPO, ranked **No. 3** globally by NAND shipment volume in Q2 2026, and raised its NAND **revenue** share from about **9%** to **14%** between Q1 2025 and Q1 2026. Its **Xtacking** wafer-bonding method helps it add layers without the most advanced lithography. Enterprise SSDs for AI data centres are a growing share of its roadmap; DRAM remains mostly R&D.

### Lithography and tools – the deepest bottleneck

Chip factories are only as good as their tools.

- **ASML** still dominates immersion DUV and owns commercial EUV. US–Dutch–Japanese controls block new EUV sales to Chinese advanced fabs and limit some DUV.
- In July 2026, **The Information** and **Reuters** reported that **Shanghai Aishengna Electronic Technology** – a state-owned vehicle that absorbed teams from SMEE and Huawei-linked Yuliangsheng – had begun producing domestic immersion **DUV** scanners, with about **five** units planned for 2026 and about **20** for 2027, aimed first at SMIC, Hua Hong and CXMT for validation. CNBC, citing SemiAnalysis and other analysts, stressed that **yield, reliability and scaling** are the hard parts; ASML still plans on the order of **130** immersion shipments a year.
- **SMEE**'s confirmed shipping products remain largely trailing-edge (for example 90-nanometre-class dry scanners). Ambitious 28 nm immersion claims have a history of over-announcement.
- A Reuters investigation in late 2025 described a Shenzhen **EUV prototype** that generates EUV light but has not exposed production wafers. Realistic timelines discussed in open reporting cluster around **chip output late in the decade (around 2028–2030)**, not 2026.
- Elsewhere in the tool chain – etch, deposition, cleaning – Chinese firms such as Naura and AMEC have gained share. Lithography localisation rates remain the weak link (industry association figures cited by Tom's Hardware put lithography localisation far below etch/deposition).

<figure class="header">
  <img class="header" src="/assets/img/2026-12-10-china-chips-cleanroom.jpg" alt="Technicians in cleanroom suits handling wafers at processing tools" loading="lazy" decoding="async">
  <figcaption>Wafer processing in a cleanroom. Advanced Chinese fabs still rely heavily on previously imported lithography tools while domestic scanners ramp in low volume. Image: ResearchFrontier, “Precision Wafer Processing in a Cleanroom”, CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Precision_Wafer_Processing_in_a_Cleanroom.png (re-encoded as JPEG).</figcaption>
</figure>

## What happened to Nvidia chips at the Chinese border?

The phrase "Nvidia chips held at the Chinese border" compresses several different episodes. They are related but not identical.

### Autumn 2025 – H20, RTX Pro 6000D and port inspections

In mid-September 2025, the **Financial Times** reported (picked up by Bloomberg, Tom's Hardware, Benzinga and others) that China's **Cyberspace Administration (CAC)** had told major tech firms, including **ByteDance** and **Alibaba**, to halt testing and further orders of Nvidia's China-specific AI products – notably the **H20** and **RTX Pro 6000D**, chips designed to comply with then-current US export rules.

In early October 2025, the FT reported that **customs enforcement teams** had been deployed at major ports to inspect data-centre hardware, starting with those Nvidia parts and widening to "all advanced semiconductor products", with a focus on **smuggling** and false declarations. Nvidia declined to comment in contemporaneous coverage.

Around the same time, China's **State Administration for Market Regulation (SAMR)** announced on **15 September 2025** that a preliminary investigation found Nvidia had violated the Anti-Monopoly Law and conditions attached to its **Mellanox** acquisition, and ordered a **further investigation**. That is an official Chinese government notice, separate from the customs story but part of the same hard turn against Nvidia's China business.

Also in November 2025, Reuters reported guidance that **new state-funded data-centre projects** should use **only domestic AI chips**, with incomplete foreign-chip installations to be ripped out or cancelled in early-stage projects.

### Early 2026 – the H200 twist

Washington's policy then moved in the opposite direction from Beijing's. After US–China contacts, the Trump administration **licensed Nvidia H200** sales to approved Chinese customers in January 2026, with conditions (reporting at the time mentioned caps relative to US volumes and security reviews). The H200 is far more capable than the H20 – on the order of **six times** the performance in contemporary comparisons.

Beijing did not open the gate. On **14 January 2026**, Reuters reported that Chinese customs authorities had told agents that **H200 chips were not permitted to enter**, and that officials had summoned tech firms and told them not to buy the chips "unless necessary". One source called the wording "basically a ban for now". The Information reported that approvals might be limited to special cases such as university R&D. Chinese ministries did not publicly confirm a formal ban when asked.

### Through 2026 – trickle in, stockpile in Hong Kong

The practical pattern that emerged:

- Some large Chinese internet firms received **limited** H200 allocations. MERICS noted early approvals on the order of hundreds of thousands of chips for Alibaba, ByteDance and Tencent as a first batch; Reuters later said several majors had each obtained about **10,000** H200s in recent months by early November 2026.
- **Large-volume** mainland import approval stayed withheld.
- On **5 November 2026**, Reuters reported exclusively that about **600,000** H200 chips were stored in **Hong Kong** awaiting shipment to the mainland. Grey-market prices for multi-GPU servers inside China were described as several times higher than a year earlier.
- On **17 November 2026**, Nvidia interim CEO **Colette Kress** told investors that third-quarter sales of licensed Hopper data-centre products to China were **US$2.4 billion**, but that guidance included **no** further licensed Hopper products and that Nvidia was **"no longer shipping"** them to China. She did not give a detailed public reason on the call.
- US Treasury Secretary **Scott Bessent** said after the **19 November** Trump–Xi meeting in Shenzhen that US policy still treated the H200 as the threshold chip that could be sold to China – underlining that the blockage was not a new Washington ban.
- On **1–2 December 2026**, Reuters reported that **Tencent, Alibaba and ByteDance** were redirecting part of their **2027** Nvidia and overseas-compute budgets toward domestic suppliers (Huawei, Enflame, T-Head, Cambricon and in-house designs), after the new US remote-access rules hit the Southeast Asian rental workaround.

### Smuggling – the other border story

Separately from Beijing's own import curbs, the **United States** has prosecuted alleged diversion of Nvidia-class servers into China through third countries. On **8 December 2026**, the US Justice Department unsealed a superseding indictment charging Shuwei "Sam" Shao together with previously charged defendants in a scheme alleged to have diverted over about **US$2.5 billion** of servers with Nvidia GPUs to China, including on behalf of Singapore-based **Megaspeed** and customers with alleged Chinese military ties. The indictment describes dummy replica servers used to pass inspections. These are **allegations**; defendants are presumed innocent unless convicted.

Chinese port inspections aimed at smuggling and US criminal cases aimed at diversion are two sides of the same grey market. They help explain why "chips at the border" became a political phrase in both capitals.

<figure class="header">
  <img class="header" src="/assets/img/2026-12-10-china-chips-yangshan-port.jpg" alt="Container stacks at Shanghai's Yangshan deep-water port" loading="lazy" decoding="async">
  <figcaption>Shanghai's Yangshan port, one of the gateways through which electronics enter mainland China. Reporting on Nvidia hold-ups has focused on major Chinese ports and on stockpiles in Hong Kong rather than on any single terminal. Photo: 神风, “Shanghai-Yangshan-Port-Containers2013-01”, CC BY-SA 3.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Shanghai-Yangshan-Port-Containers2013-01.JPG (scaled and re-encoded as JPEG).</figcaption>
</figure>

## Why did Beijing hold the chips back?

No Chinese ministry has published a full white paper that says "we blocked H200 because X". The motives below are those that appear repeatedly in think-tank and newspaper analysis. They can overlap.

### 1. Force the domestic market toward Chinese silicon

If large cloud companies can freely buy Nvidia, Huawei, Cambricon and peers lose volume, software feedback and political urgency. CSIS work on China's localisation drive has long argued that allied export controls **accelerated** Beijing's substitution push; Beijing's own purchase guidance and customs checks go further by **shaping demand**. Former White House AI official David Sacks summarised the Hong Kong stockpile in early December 2026 as China wanting to "prop up Huawei as its national champion" – a blunt version of the same idea.

### 2. Self-reliance as long-term security policy

China's industrial policy – including the **15th Five-Year Plan** proposals around late 2025 / early 2026 – elevates integrated circuits and calls for decisive breakthroughs with extraordinary measures. Dependence on a US supplier that can be cut off by Washington is treated as a strategic vulnerability. SemiAnalysis has argued for years that Beijing wants sovereignty from silicon to tokens, and that selling Nvidia chips into China only **buys time** until domestic HBM and foundry capacity catch up.

### 3. The H20 experience soured trust in "China-only" Nvidia parts

The H20 was marketed as the compliant answer after earlier bans. Then US rules tightened again, Chinese regulators discouraged H20 purchases, and Nvidia's China share collapsed. That sequence made another special Nvidia SKU – even a stronger H200 – politically harder to embrace.

### 4. Anti-smuggling and control of data-centre hardware

FT reporting on the October 2025 port campaign emphasised inspections against smuggled advanced chips. Grey-market Hopper and Blackwell systems undermine both US controls and Chinese industrial planning. Customs theatre serves multiple masters.

### 5. Bargaining chip with Washington

Reuters' January 2026 sources said motives were unclear and could include leverage in talks. The November Shenzhen summit produced AI safety language about keeping humans in military decisions, but – per Bessent – no public change to the H200 threshold. Beijing can tighten or loosen import approvals without rewriting a statute.

### 6. How Chinese state media frame it

**Global Times** (Party-linked state media) argued in December 2026 that Western headlines about "de-Nvidia-isation" miss a decade-long self-reliance schedule: DeepSeek's Ascend-tuned code and domestic chips clearing demanding workloads are presented as the harvest of earlier planting, with US controls merely pressing fast-forward. The same outlet highlights company claims (for example Biren's BR20X at "H200-level") that independent labs have not yet fully verified. Readers should treat Global Times as **advocacy journalism for the official line**, useful for knowing the narrative, not as a neutral scorekeeper on benchmarks.

**MERICS** offered a more measured reading in March 2026: Beijing allows a few frontier-model builders limited H200 access as a reality check, while pushing everyone else toward domestic chips – a balancing act between AI ambition and substitution.

## Policy context: US controls meet Chinese substitution

### United States

- **October 2022 onward:** export controls on advanced AI chips and later on manufacturing equipment, widened in 2023–2025.
- **January 2026:** licensed H200 path for approved Chinese customers; Blackwell and newer architectures remain barred for China.
- **16 November 2026:** BIS **interim final rule** on remote access to advanced semiconductors – requiring licences when overseas data centres provide more than a low compute threshold to China-headquartered users – and extending diversion-focused licensing to additional countries. CSIS analysts Kate Koren and Kevin Kurland describe it as closing the cloud-rental loophole and raising compliance burdens, while noting possible carve-outs and political flexibility.
- **Enforcement:** criminal cases such as the December 2026 Megaspeed-related indictment sit beside the administrative rules.

### China

- Guidance against certain Nvidia purchases (H20 / RTX Pro 6000D), customs inspections, state-funded data-centre domestic-chip rules, and de facto H200 import rationing.
- Industrial policy money (Big Fund and local funds), procurement preference, and listing support for CXMT, Cambricon, Moore Threads, MetaX and others.
- Official reaction to the US remote-access rule: on **17 November 2026**, a Ministry of Commerce spokesperson, carried by **Xinhua**, said the US had generalised national security, abused export controls and harmed supply chains; China "strongly opposes" the move and will take **countermeasures** if the US persists.

### The bind for Chinese AI labs

Reuters reporting in late 2026 captured the squeeze: overseas rented compute is harder; smuggling is riskier; domestic wafers, HBM and packaging cannot absorb every cancelled Nvidia order at equal performance. Moonshot AI and others have warned that major release cycles could stretch if foreign compute disappears. Counterpoint Research argued on **10 December 2026** that manufacturing capacity, yield and advanced packaging – not chip design talent – are the binding constraints, and that the advanced semiconductor shortage likely lasts through **late 2028**. The same note says system-level clustering plus cheaper power and engineering could still narrow **cost per inference token** even if single-chip parity remains distant.

## What this means in practice (assessment)

**Facts above; assessment here.**

Mainland China in December 2026 is **past the stage of "can we design an AI chip?"** and deep into **"can we make enough good ones?"** Huawei and a growing listed peer group can train and serve large models on domestic silicon. Memory self-sufficiency is improving but HBM yields trail the leaders. Lithography sovereignty is still mostly a pilot.

For the rest of the world, the story is not that Nvidia vanished from China overnight – limited H200s and grey-market boxes still appear – but that **both** Washington and Beijing now treat large uncontrolled Nvidia fleets on the mainland as unacceptable, for opposite reasons. That double door is what left hundreds of thousands of H200s sitting in Hong Kong.

## What we could not verify

- A **formal, published** Chinese customs regulation that permanently bans all H200 imports by name. Reporting rests on unnamed officials and company sources; ministries often did not comment.
- Exact **yield percentages** for SMIC N+3 or for CXMT HBM3E – bank estimates disagree (for example 25% vs 40%).
- Huawei's claim that Ascend **already exceeds** Nvidia's China share on a like-for-like installed-base basis; IDC shipment snapshots and company rhetoric are not the same metric as usable training FLOPs.
- Biren's **"H200-level"** BR20X performance and MiniMax's Ascend-vs-GB300 charts – both need independent reproduction.
- The precise ownership and tool specs of every **"Mount Everest" / Aishengna** scanner in a Chinese fab; no public throughput or overlay numbers matching ASML's.
- How many of the **600,000** Hong Kong H200s still remain as of 10 December 2026, and under which contracts.
- Full text of every CAC or NDRC internal notice on state-funded data centres; Reuters' November 2025 exclusive remains the main English source.
- FT's underlying October 2025 customs article behind the paywall; we used multiple secondary reports that cite it.
- Direct pages on reuters.com for some exclusives returned fetch errors in our toolchain; we relied on reputable republications (Investing.com, Yahoo Finance, Tom's Hardware, CNBC) plus primary filings where available.

## FAQ

**Is China "at 5 nm" like TSMC?**
Not in the full sense. SMIC has a 5-nanometre-class process built with DUV multi-patterning and lower yields, without EUV. Naming a node "5 nm-class" is not the same as matching TSMC's 5 nm economics or density.

**Did China ban all Nvidia chips?**
No single public statute says so. In practice, regulators discouraged H20/RTX Pro 6000D purchases, customs tightened inspections, state-funded centres were steered to domestic chips, and H200 mainland entry was tightly rationed. Nvidia itself stopped shipping licensed Hopper data-centre products to China in November 2026.

**Why buy any H200s at all if the goal is substitution?**
Frontier model training still favours Nvidia-class efficiency. MERICS and Reuters describe a two-tier approach: limited foreign chips for top labs, domestic chips for broader inference and government-linked capacity.

**Is domestic HBM solved?**
No. CXMT's HBM3E start is significant, but yield and capacity estimates remain well behind SK hynix and Samsung. HBM is repeatedly named as a top bottleneck for Ascend and peers.

**Will domestic EUV arrive soon?**
Open reporting describes a prototype light source, not a production scanner printing customer wafers. Timelines discussed publicly point to late-decade, not immediate, chip output.

## Outlook (prediction, not fact)

If current policies hold, 2027 looks like a year of **more Chinese AI chips shipping**, **still-tight HBM**, **slow DUV tool localisation**, and **continued dual pressure** from US diversion/remote-access rules and Chinese import rationing. Whether that combination narrows or widens the frontier-model gap with US labs depends less on any one product launch than on wafer starts, yields and packaging – the unglamorous metrics Counterpoint highlighted on the day this post is dated.

## Sources

- SMIC: [Third-quarter 2026 results announcement (HKEX filing, 12 November 2026)](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1112/2026111200682.pdf)
- Hua Hong Grace Semiconductor: [Third-quarter 2026 results (HKEX filing, 5 November 2026)](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/1105/2026110500668.pdf)
- SAMR (China): [Further antitrust investigation of Nvidia (15 September 2025, Chinese)](https://www.samr.gov.cn/xw/zj/art/2025/art_66b8363c3a194ba0a394a843d6cf3fd1.html)
- Xinhua / MOFCOM: [Spokesperson on US remote-access semiconductor measures (17 November 2026, Chinese)](http://www.xinhuanet.com/world/20261117/a8f19b139acd446682ccf5104082d524/c.html)
- Global Times (state media): [DeepSeek open-sources DeepInfer for Ascend (2 December 2026)](https://www.globaltimes.cn/page/202612/1375512.shtml)
- Global Times (state media): [Commentary on “de-Nvidia-isation” (3 December 2026)](https://www.globaltimes.cn/page/202612/1375588.shtml)
- Global Times (state media): [Software–hardware co-design and domestic training (6 December 2026)](https://www.globaltimes.cn/page/202612/1375725.shtml)
- Global Times: [MOFCOM opposition to US remote-access rules (17 November 2026)](https://www.globaltimes.cn/page/202611/1374476.shtml)
- The Paper (澎湃新闻): [Moore Threads investor meeting – Huagang GPU, orders, inventory (1 December 2026)](https://www.thepaper.cn/newsDetail_forward_34600778)
- 36Kr: [Domestic GPUs, prices and IDC shipment snapshot (18 November 2026)](https://eu.36kr.com/en/p/4074716514554753)
- Caixin Global: [Cover story on China's AI chip boom (31 August 2026)](https://www.caixinglobal.com/2026-08-31/cover-story-how-us-tech-blockade-sparked-chinas-ai-chip-boom-102480136.html)
- Caixin Global: [Cambricon growth slows (10 August 2026)](https://www.caixinglobal.com/2026-08-10/chinese-ai-chipmaker-cambricons-breakneck-growth-starts-to-slow-102472846.html)
- Reuters via Investing.com / Yahoo: [Customs told H200 not permitted (14 January 2026)](https://finance.yahoo.com/news/chinas-customs-agents-told-nvidias-065002620.html)
- Reuters via CNA / Street Insider: [~600,000 H200s in Hong Kong (5 November 2026)](https://www.channelnewsasia.com/east-asia/nvidia-chips-pile-up-hong-kong-china-withhold-import-approval-6527371)
- Reuters via Investing.com: [Nvidia stops shipping licensed Hopper to China (18 November 2026)](https://www.investing.com/news/stock-market-news/nvidia-stops-shipping-usapproved-ai-chips-to-china-5035204)
- Reuters via Investing.com: [Tencent, Alibaba, ByteDance shift 2027 budgets (2 December 2026)](https://www.investing.com/news/stock-market-news/exclusivetencent-alibaba-and-bytedance-shift-nvidia-budgets-to-domestic-chips-after-us-curbs-sources-say-5060309)
- Reuters via Investing.com: [Huawei Ascend demand outstrips supply (17 September 2026)](https://www.investing.com/news/stock-market-news/chinas-huawei-sets-2027-launch-for-new-ai-chips-as-it-targets-nvidia-4904787)
- Reuters: [Domestic immersion DUV production (28 July 2026)](https://www.reuters.com/world/china/china-starts-production-home-grown-immersion-duv-chipmaking-tools-source-2026-07-28/)
- CNBC: [Caveats on China's DUV tools vs ASML (28 July 2026)](https://www.cnbc.com/2026/07/28/china-chipmaking-duv-tool-asml-explained.html)
- CNBC: [Bessent on unchanged H200 policy after Shenzhen talks (20 November 2026)](https://www.cnbc.com/2026/11/20/treasury-secretary-scott-bessent.html)
- Tom's Hardware: [China port crackdown on Nvidia chips (10 October 2025)](https://www.tomshardware.com/pc-components/gpus/china-launches-port-crackdown-on-nvidia-chips)
- Tom's Hardware: [Chinese lithography roadmap – Aishengna, SMEE, EUV prototype (4 August 2026)](https://www.tomshardware.com/tech-industry/semiconductors/chinese-chipmaking-tool-roadmap-examined)
- Tom's Hardware: [MiniMax M4 on Ascend 950DT claims (7 December 2026)](https://www.tomshardware.com/tech-industry/artificial-intelligence/huaweis-ascend-950dt-reportedly-matches-nvidia-gb300-decode-speeds-on-minimax-m4-new-chinese-ai-model-offloads-kv-cache-to-ssds-to-overcome-hbm-limits)
- Businesskorea: [CXMT HBM3E yields diverge (8 December 2026)](https://www.businesskorea.co.kr/news/articleView.html?idxno=283150)
- Businesskorea: [Counterpoint – manufacturing wall through late 2028 (10 December 2026)](https://www.businesskorea.co.kr/news/articleView.html?idxno=283410)
- Nikkei Asia / Businesskorea: [SMIC N+3 and five-fold advanced output aims (February 2026)](https://www.businesskorea.co.kr/news/articleView.html?idxno=263841)
- Counterpoint Research: [YMTC STAR IPO filing and NAND share (13 October 2026)](https://counterpointresearch.com/en/insights/ymtc-files-for-landmark-ipo-after-climbing-to-no-3-in-global-nand-race-with-dram-next)
- MERICS: [Beijing balances H200 imports and self-reliance (4 March 2026)](https://merics.org/en/comment/taking-h200-chips-beijing-balances-self-reliance-goals-ai-growth)
- CSIS: [New export controls on remote access (18 November 2026)](https://www.csis.org/analysis/new-export-controls-remote-access-implications-industry-and-competition-china)
- US Federal Register / BIS: [Addressing Remote Access to Advanced Semiconductors (19 November 2026)](https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors)
- US Department of Justice: [Superseding indictment – diversion of Nvidia technology to China / Megaspeed (8 December 2026)](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china)
- Motley Fool transcript: [Nvidia Q3 FY2027 earnings call – Kress on China Hopper shipments (17 November 2026)](https://www.fool.com/earnings/call-transcripts/2026/11/18/nvidia-nvda-q3-2027-earnings-call-transcript/)
- The Verge: [Nvidia no longer selling licensed Hopper AI chips to China (18 November 2026)](https://www.theverge.com/tech/1036445/nvidia-h200-ai-chips-china-stop-selling)
