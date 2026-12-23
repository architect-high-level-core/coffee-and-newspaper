---
layout: post
title: "China's AI Labs Rewire for a Post-Nvidia 2027: Kimi K3.2 Flash, Domestic Chips, and Intel's Crescent Island Opening"
date: 2026-12-23 17:39:00 +0100
slug: china-ai-labs-pivot-from-nvidia-kimi-k3-2-huawei-intel-crescent-island
excerpt: "As Nvidia's China shipments stall and Washington advances stricter chip rules, Chinese AI labs and cloud giants are splitting their 2027 hardware bets two ways: optimizing flagship models for Huawei and Alibaba silicon, and reportedly pledging for over two million Intel Crescent Island inference chips."
description: "A deep, sourced analysis of China's late-December 2026 pivot away from Nvidia: Moonshot AI's Kimi K3.2 Flash built for Huawei Ascend 950DT and Alibaba T-Head Zhenwu chips, MiniMax M4's SSD KV-cache offloading, Alibaba and Tencent's 2027 budget shift, DeepSeek's chip-design hiring drive, and Reuters reporting on non-binding Chinese commitments for more than two million Intel Crescent Island GPUs."
tags: [China, AI chips, Nvidia, Intel, Crescent Island, Huawei Ascend, Alibaba T-Head, Zhenwu, Moonshot AI, Kimi K3.2 Flash, MiniMax, DeepSeek, Tencent, ByteDance, export controls, semiconductors, HBM, SSD offloading]
image: /assets/img/2026-12-23-china-nvidia-pivot-header.jpg
image_alt: "Exterior view of Alibaba's Xixi Campus in Hangzhou, China, surrounded by green parkland and modern low-rise office buildings"
image_credit: "Photo: Danielinblue, “TaobaoCity Alibaba Xixi Park”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:TaobaoCity_Alibaba_Xixi_Park.jpg (scaled to 1,920 px width)"
image_license: "CC BY-SA 4.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
image_description: "Alibaba's Xixi Campus in Hangzhou, China. Alibaba's semiconductor arm T-Head is central to China's 2027 shift toward domestic AI chips, alongside Hangzhou-based AI lab DeepSeek and Shenzhen-based Huawei."
faq:
  - question: "What is Moonshot AI's Kimi K3.2 Flash and why does its hardware support matter?"
    answer: "Launched on 22 December 2026, Kimi K3.2 Flash is Moonshot AI's first smaller, high-efficiency Flash-series model, offering a 1-million-token context window, native image and video input, and listed API pricing of $0.30 per million input tokens and $1.20 per million output tokens. Its strategic significance is that it was specifically optimized for inference on Chinese AI chips—Huawei's Ascend 950DT and Alibaba T-Head's Zhenwu 890 / M890—showing that leading Chinese labs are now co-designing mainstream models for non-Nvidia silicon from day one."
  - question: "Did ByteDance, Alibaba and Tencent place binding orders for two million Intel Crescent Island chips?"
    answer: "No. According to a 22 December 2026 Reuters exclusive citing three people familiar with the matter, ByteDance, Alibaba and Tencent are among Chinese customers that made non-binding purchase commitments for more than two million Intel Crescent Island (GPU D-Series) chips, potentially worth $16 billion to $22 billion at $8,000 to $11,000 per chip. No firm orders have been placed, mass production is not expected until the second quarter of 2027, and none of the companies confirmed the reported pledges."
  - question: "How does MiniMax's SSD offloading work around China's high-bandwidth memory bottleneck?"
    answer: "MiniMax's open-source MFlashKV engine separates the prefill and decode stages of inference and uses sparse attention (MSA2) to predict which key-value cache blocks a model will need two layers ahead. That allows Huawei Ascend 950DT accelerators to fetch those blocks asynchronously from standard Chinese-made NVMe solid-state drives instead of keeping everything in scarce, expensive high-bandwidth memory (HBM). MiniMax says this cuts KV-cache storage cost per gigabyte by about 99.4% compared with HBM, though that figure covers storage media cost per gigabyte rather than total server ownership cost."
  - question: "Will China be self-sufficient in AI chips by 2027?"
    answer: "Almost certainly not. While Alibaba aims to move all its AI model training onto domestic T-Head silicon by 2027 and Chinese cloud providers are rapidly expanding Huawei Ascend deployments, domestic foundry capacity, advanced lithography, yields and software tooling remain major constraints. Bloomberg Intelligence analyst Robert Lea wrote in December 2026 that although rising domestic chip supply should eventually let China catch up, Chinese firms are unlikely to become self-sufficient before 2030."
  - question: "Could the new US chip export bill (S.6088) block Intel's Crescent Island shipments to China?"
    answer: "It remains unclear. The US Senate and House unanimously passed the Export Controls Modernization Act of 2026 (S.6088) on 20–21 December 2026, adding stricter export-license oversight and chip location-verification mandates. As of 23 December 2026, President Donald Trump had not yet signed the bill into law, and Reuters noted that its exact impact on future Crescent Island shipments has not yet been determined."
audio: /assets/audio/china-ai-labs-pivot-from-nvidia-kimi-k3-2-huawei-intel-crescent-island.mp3
audio_voice: Andrew
audio_duration: "26:55"
audio_chapters:
  - {t: 0, title: "The short version"}
  - {t: 120, title: "Why late December 2026 marks a turning…"}
  - {t: 285, title: "Moonshot AI builds Kimi Flash for…"}
  - {t: 517, title: "Inside the 2027 budget shift at…"}
  - {t: 747, title: "Engineering around the HBM wall with…"}
  - {t: 949, title: "Intel's Crescent Island opening and the…"}
  - {t: 1173, title: "Export controls, data scarcity and the…"}
  - {t: 1398, title: "What this means for global AI hardware…"}
  - {t: 1511, title: "What we could not verify"}
audio_de: /assets/audio/china-ai-labs-pivot-from-nvidia-kimi-k3-2-huawei-intel-crescent-island-de.mp3
audio_de_voice: Conrad
audio_de_duration: "27:06"
audio_de_chapters:
  - {t: 0, title: "Kurzfassung"}
  - {t: 130, title: "Warum der späte Dezember 2026 eine…"}
  - {t: 288, title: "Moonshot AI optimiert Kimi Flash für…"}
  - {t: 518, title: "Der Budgetschwenk für 2027 bei MiniMax…"}
  - {t: 745, title: "Wie SSD-Auslagerung und SuperNodes die…"}
  - {t: 940, title: "Intels Chance mit Crescent Island und…"}
  - {t: 1155, title: "Exportkontrollen, Datenknappheit und…"}
  - {t: 1397, title: "Was das 2027 für globale KI-Hardware…"}
  - {t: 1516, title: "Was wir nicht unabhängig prüfen konnten"}
---

## The short version

In the final full week of December 2026, China's largest artificial intelligence labs and cloud operators made their clearest moves yet to build a 2027 computing stack without Nvidia. Three developments landed within twenty-four hours. First, on 22 December, Beijing-based Moonshot AI launched **Kimi K3.2 Flash**, its first lightweight, high-speed model—optimized from day one for Chinese silicon from Huawei and Alibaba's T-Head unit. Second, a Bloomberg investigation published the same day detailed how MiniMax, Alibaba, Tencent, DeepSeek and smaller Chinese startups are rewriting 2027 capital budgets, re-engineering models for domestic clusters, and using solid-state drive offloading to work around shortages of high-bandwidth memory. Third, an exclusive Reuters report revealed that ByteDance, Alibaba and Tencent are among Chinese buyers that have made non-binding commitments for more than two million of Intel's upcoming **Crescent Island** AI inference chips after Nvidia suspended China shipments of its export-compliant RTX Pro 5500.

Together, those moves signal a pragmatic two-track strategy rather than overnight self-reliance. Chinese labs are shifting everyday inference and growing shares of training onto Huawei's Ascend 950DT and Alibaba's Zhenwu processors while exploring air-cooled, non-Nvidia US inference hardware from Intel as a bridge. Crucial caveats remain: Intel's reported $16 billion to $22 billion in Chinese interest consists of non-binding pledges with no firm orders, new US export-control legislation awaits President Donald Trump's signature, and Bloomberg Intelligence analyst Robert Lea warns that China is unlikely to achieve full AI-chip self-sufficiency before 2030.

## Why late December 2026 marks a turning point for Nvidia in China

For more than three years, China's AI industry lived inside a fragile compromise. Washington restricted Nvidia's fastest data-centre GPUs, Nvidia shipped pared-back China-compliant variants, and Chinese cloud giants supplemented those parts with stockpiles and overseas cloud clusters. By September 2026, that approach had narrowed China's capability gap behind leading US labs to as little as three percent, according to industry figures cited by Bloomberg.

In late 2026, that compromise collapsed from both sides. As we detailed earlier this month in [our briefing on mainland China's chip drive and the Nvidia border halt](/2026/12/10/china-chips-mainland-production-nvidia-border/), Chinese customs and regulators tightened checks on imported Nvidia parts, leaving roughly 600,000 H200 chips sitting in Hong Kong and prompting Nvidia to confirm in November that it was no longer shipping licensed Hopper data-centre products to mainland China. On the US side, compliance scrutiny sharpened after federal smuggling allegations, and Reuters reported that Nvidia suspended China shipments of its export-compliant **RTX Pro 5500** as well. Nvidia chief executive Jensen Huang has estimated China's AI chip market at roughly $50 billion a year—a market now largely frozen for his company.

Washington tightened the screws further on 20 and 21 December, when the US Senate and House unanimously passed the **Export Controls Modernization Act of 2026 (S.6088)**, combining tighter licensing for advanced chips and remote cloud access with location-verification mandates and the MATCH Act's pressure on allied equipment makers ([read our breakdown of S.6088 here](/2026/12/23/us-chip-export-bill-match-act-europe-asml-nvidia/)). Even though President Trump had not signed the bill as of 23 December, Chinese engineering teams cannot build 2027 data centres around hardware whose legal status can change overnight.

Bloomberg spoke with more than two dozen Chinese startup founders, engineers and venture investors in December and found a clear consensus: predictable access to Nvidia's flagship stack is gone. "Silicon Valley plays a game of brute-force scale—it assumes abundant, predictable resources, from chips to data centres, that China simply doesn't have today," Louis Liang, a Beijing-based venture capitalist whose portfolio includes robotic-hand maker Linkerbot, told Bloomberg. "China has been forced to evolve a different DNA. Our edge is making technology run leaner and work harder."

## Moonshot AI builds Kimi Flash for Huawei and Alibaba chips

The clearest sign that China's chip shift has reached mainstream product releases arrived on Tuesday, 22 December, when Moonshot AI launched **Kimi K3.2 Flash**. It is Moonshot's first Flash-class model—a smaller, lower-cost inference tier built for high-volume everyday work such as document summarization, extraction, classification, light coding and browser automation rather than heavy frontier reasoning.

Even as a lightweight model, Kimi K3.2 Flash carries flagship-era features: a **1-million-token context window** and **native image and video input**. Moonshot began rolling it out across Kimi.com, its mobile apps, Kimi Work and Kimi Code on 22 December, targeting full user rollout within twenty-four hours, with open model weights and API access promised in the coming weeks. According to SiliconANGLE, Moonshot listed API pricing at **$0.30 per million input tokens**, **$1.20 per million output tokens**, and **$0.006 per million cached input tokens**—far below OpenAI's GPT-6.2 Sol at $2 input, $10 output and $0.10 cached input.

Strategically, the headline detail is hardware support. Rather than treating Chinese accelerators as an afterthought, Moonshot optimized Kimi K3.2 Flash from launch for inference on **Huawei's Ascend 950DT** and **Alibaba T-Head's Zhenwu 890 / M890** chips, according to TechNode and SiliconANGLE. Moonshot also positioned K3.2 Flash inside a two-tier agent workflow: its larger flagship **Kimi K3.1 Pro** remains stronger on complex planning and review, while parallel fleets of faster K3.2 Flash sub-agents explore codebases, edit files, run tests or automate hundreds of sequential browser actions where small latency gains compound rapidly.

Independent testing published on 23 December showed both genuine strength and a serious cost caveat. TechNode reported that Kimi K3.2 Flash scored **43** on the **Artificial Analysis Intelligence Index**, matching flagship Kimi K3.1 Pro and rival MiniMax M4 while beating DeepSeek V4.1 Flash by five points at maximum reasoning settings. It reached **1,747** on **AA-Briefcase** (just behind OpenAI GPT-6.3 Astra's 1,750), doubled K3.1 Pro's score to 10 percent on FrontierPhysics, and climbed five percentage points to 30 percent on FrontierCode-AA 2.0. Moonshot's internal numbers cited by SiliconANGLE put K3.2 Flash at 83.9 on MMMU-Pro, versus 87.6 for GPT-6.2 Sol and 87.7 for Anthropic's Claude Opus 5.5.

Yet Artificial Analysis highlighted a catch: Kimi K3.2 Flash is unusually verbose, generating an average of **277,000 output tokens per Intelligence Index task**—3.4 times K3.1 Pro's output and far above the benchmark's 79,700-token median. Moonshot acknowledged that the model tends to overthink and over-explain. Because API bills scale with generated tokens, emitting three or four times more output can wipe out much of a low per-token price unless developers tightly cap reasoning length.

## Inside the 2027 budget shift at MiniMax, Alibaba, Tencent and DeepSeek

Moonshot is part of a wider industry reset. Across China's consumer AI labs and cloud hyperscalers, 2027 capital-expenditure budgets are being redirected away from Nvidia toward domestic chips, networking and software adaptation.

At Shanghai-based **MiniMax**, founder Yan Junjie packed hundreds of attendees into a new Thomas Heatherwick-designed waterfront venue in December to celebrate the launch of its **M4** foundation model—the first prominent Chinese frontier release unveiled after the latest US curbs. While fans in red caps chanted "Make MiniMax Great Again," Bloomberg reported that Yan spent much of the day privately reassuring investors, domestic chipmakers and US cloud partners that MiniMax can keep advancing without Nvidia's top silicon. Yan said M4 outperformed rivals because MiniMax rebuilt its training and inference stack for **Huawei's Ascend 950DT** and **Alibaba T-Head's Zhenwu M890 SuperNode**, freeing compute for reinforcement learning.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-china-nvidia-pivot-tencent.jpg" alt="Exterior view of Tencent Seafront Towers (Binhai Mansion) in Nanshan District, Shenzhen, China"><figcaption>Tencent Seafront Towers in Shenzhen, China. Tencent has cautioned that restricted access to top Nvidia chips could slow training for its next flagship models, even as it shifts 2027 budgets toward domestic silicon and explores Intel alternatives. Photo: MEAIYAVT 206 Liowcms, CC BY-SA 4.0, via Wikimedia Commons.</figcaption></figure>

Among the cloud giants, **Alibaba** has articulated the boldest domestic plan. In November 2026 earnings remarks reported by Nikkei, The Paper, 21Jingji and TrendForce, chief executive Eddie Wu said Alibaba was already training its next-generation AI model on proprietary **T-Head** chips and aimed to run all AI training—both pre-training and post-training—on domestic silicon by 2027. T-Head's roadmap puts the **Zhenwu M890** (144 gigabytes of HBM, up to 800 gigabytes per second of interconnect bandwidth, and three times the claimed performance of January's Zhenwu 810E) in full deployment in 2026, followed by the **Zhenwu V900** slated for mass production in Q1 2027 (claimed at three times M890 compute) and the **Zhenwu J900** in 2028. Even so, Alibaba warned of softer cloud growth and indicated that regulatory uncertainty could prompt it to trim its long-term 20-gigawatt data-centre target while channelling most newly added 2027 chip capacity to T-Head.

**Tencent** has likewise warned of a slower training cadence for its next flagship models while shifting 2027 chip spend toward domestic options. Smaller labs are following suit: Bloomberg reports that **DeepSeek** and **Moonshot AI** now use Huawei Ascend chips not only for inference but also for training—a far tougher task requiring stable precision across massive multi-chip clusters. Beijing rival **Z.ai** pursued algorithmic efficiency instead, releasing a November model that refines its reasoning on a second pass to rival models more than twice its size.

DeepSeek may also be pushing deeper into semiconductor design itself. On 23 December 2026, Chinese financial outlets including 21Jingji, PEdaily and 36Kr reported circulating recruitment notices for **AI for Chip Design** and **AI for Electronic Design Automation (EDA)** roles, with rumored annual packages for top chief-level hires reaching up to **10 million yuan** (roughly $1.4 million) and strict screening favouring Tsinghua, Peking and C9 university graduates. DeepSeek has not publicly confirmed the 10-million-yuan figure, so it remains an unverified industry report—yet it fits a broader Chinese effort to apply AI directly to domestic chip engineering.

## Engineering around the HBM wall with SSD offloading and SuperNodes

To understand how Chinese labs operate without Nvidia's top hardware, it helps to look at three concrete bottlenecks: **high-bandwidth memory (HBM)**, **cluster networking**, and **CUDA software lock-in**.

During long conversations or multi-step coding agents, a language model stores a working scratchpad called the **key-value (KV) cache** so it does not recompute every prior token on every new word. With million-token contexts and thousands of concurrent agent sessions, that KV cache quickly overflows the expensive stacked HBM sitting beside each processor. Because US export controls block top HBM from South Korea's SK hynix and Samsung—and domestic HBM from ChangXin Memory Technologies and Huawei still faces volume and yield limits—HBM capacity is China's tightest inference bottleneck.

MiniMax tackled that ceiling in software by open-sourcing **MFlashKV** on 7 December 2026. Built on **prefill–decode disaggregation**—separating prompt reading (prefill) from token generation (decode)—MFlashKV pairs with MiniMax's sparse attention (**MSA2**) to predict which KV-cache blocks the model will need two layers ahead. While the chip computes the current layers, Huawei Ascend 950DT vector cores fetch those blocks asynchronously from remote, Chinese-made **NVMe solid-state drives (SSDs)**. In MiniMax's M4 tests, this SSD-backed cache matched an all-HBM baseline on time per output token while cutting KV-cache media cost per gigabyte by **about 99.4 percent** based on November 2026 average prices. That figure compares raw flash storage per gigabyte against HBM rather than total server ownership cost, yet it meaningfully expands how many concurrent long-context sessions one domestic cluster can serve.

The second lever is **SuperNode** scale-up networking—compensating for individual chips built on SMIC's 7-nanometre-class deep-ultraviolet lines (rather than TSMC's extreme-ultraviolet 3-nanometre nodes) by linking hundreds of accelerators into one high-speed fabric. Huawei's **Ascend 950DT** combines 144 gigabytes of in-house HiZQ 2.0 HBM, up to 4 terabytes per second of memory bandwidth and a 500-watt thermal envelope, scaling into the liquid-cooled **Atlas 950 SuperPoD** of up to 1,024 chips across 16 compute cabinets and 4 UnifiedBus interconnect cabinets. Alibaba Cloud's **Zhenwu M890 SuperNode** follows the same cluster-first philosophy.

The third barrier is **CUDA lock-in**. For fifteen years, Nvidia's deepest moat has been its CUDA libraries and developer tools. Domestic stacks such as Huawei's CANN and Alibaba's T-Head compilers are still less mature, but late-2026 restrictions removed the option of waiting: Chinese labs are now investing engineering teams directly into domestic kernels and co-designing models like Kimi K3.2 Flash and MiniMax M4 around them from day one.

## Intel's Crescent Island opening and the 20-billion-dollar question

Just as domestic silicon gained traction, an unlikely American rival stepped into Nvidia's vacancy: **Intel**. On 22 December 2026, Reuters exclusively reported, citing three people familiar with the matter, that **ByteDance, Alibaba and Tencent** are among Chinese cloud customers that have made **non-binding purchase commitments** for **more than two million** of Intel's upcoming **Crescent Island** AI inference chips, marketed commercially as the **Intel GPU D-Series**.

At Intel's reported pricing of **$8,000 to $11,000 per chip**—undercutting roughly $11,400 for Nvidia's suspended RTX Pro 5500—two million chips represent **$16 billion to $22 billion** in potential sales. Intel salespeople have pitched Crescent Island directly as an RTX Pro 5500 alternative, told customers Intel can supply **more than 500,000 units per year** while targeting **1 million annually**, and projected **mass production in the second quarter of 2027**, according to Reuters. The report also contextualized remarks Intel chief executive **Lip-Bu Tan** made in November disclosing nearly $2.2 billion in pledges from an unnamed buyer with a second hyperscaler expected to join.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-china-nvidia-pivot-intel.jpg" alt="Exterior of Intel's Robert Noyce Building headquarters in Santa Clara, California"><figcaption>Intel's Robert Noyce Building headquarters in Santa Clara, California. Non-binding Chinese pledges for more than two million Crescent Island inference chips could hand Intel its biggest AI-accelerator opening in years—if export rules allow shipments. Photo: Coolcaesar, CC BY-SA 4.0, via Wikimedia Commons.</figcaption></figure>

One legal distinction is essential: **a non-binding commitment is not an order**. Reuters explicitly stressed that **no firm orders have been placed**. Cloud providers routinely sign non-binding demand letters to reserve capacity or hedge supply risk, and can walk away if real-world silicon, software or export licences disappoint. Intel declined to discuss unconsented customers, stating only that it supports global clients while following all applicable laws; Nvidia, ByteDance, Alibaba and Tencent did not respond to Reuters.

Even so, the hardware specs Intel finalized at Hot Chips 2026 and the Open Compute Project Global Summit (reported by ServeTheHome) explain the appeal. After cancelling Rialto Bridge (2023) and Falcon Shores (2025), Intel designed Crescent Island (the **GPU D270**) as a cost- and power-focused inference card rather than a Blackwell Ultra rival. Built on Intel's **Xe3P** architecture (32 Xe cores, 256 XMX matrix engines, ~2.5 gigahertz), it delivers **1.3 petaflops of FP8** matrix compute and **10.2 teraflops of FP64** vector compute.

Two engineering choices make it a natural fit for Chinese data centres in 2027. First, instead of scarce HBM, Intel uses a wide 1,280-bit, 80-channel **LPDDR5X** memory subsystem delivering **1.5 terabytes per second** of bandwidth, with **160 gigabytes** on Intel's own card and **up to 480 gigabytes** on partner-built cards—enough for a 300-billion-parameter model on one card or a trillion-parameter model across eight. Second, its **350-watt** envelope fits a standard **air-cooled PCIe Gen5 x16** slot. Operators can drop Crescent Island into existing air-cooled racks alongside Intel Xeon CPUs—where China still provides more than 20 percent of Intel's revenue—without expensive liquid-cooling retrofits.

## Export controls, data scarcity and the 2030 self-sufficiency ceiling

Whether Intel ever realizes that potential $20 billion opening hinges on Washington. The Export Controls Modernization Act of 2026 (S.6088), which cleared the House 331–0 on 21 December, would give Congress formal oversight over advanced chip licences, mandate chip location verification within one year, and tighten controls on chipmaking tools and remote cloud access. As Reuters noted, it remains unclear whether President Trump will sign S.6088 or how its thresholds would affect a mid-tier inference card like Crescent Island. Stricter US thresholds—or Beijing nudging domestic cloud operators toward Chinese silicon—could shrink Intel's pipeline before Q2 2027 production even starts.

Alongside hardware, Chinese labs face a second squeeze: **training data**. In February 2026, Anthropic accused DeepSeek, Moonshot and MiniMax of using fraudulent account networks to distill Claude, and subsequently tightened its defences; Congress's 21 December package also targets foreign extraction of US AI capabilities. ByteDance's Seed AI leader Zhu Wenjia—whose lab rejects distillation—cited industry estimates to Bloomberg that top US pretraining datasets are nearing **200 trillion tokens**, several times the scale of Chinese rivals.

That gap has triggered a scramble for physical-world training data. In closed-door Beijing meetings, researchers from ByteDance and Alibaba have met new data startups such as **Strange Attractor**, co-founded in September 2026 by former investor Kang Yu and ex-Huawei engineers. Running over 300 collection kits that combine first-person video and electromagnetic finger tracking worn by farmers, housekeepers and factory workers, Strange Attractor sells multimodal data for several hundred yuan an hour to US and Chinese labs and plans to pass 1,000 kits next year.

Nor are US labs standing still. According to Artificial Analysis data cited by Bloomberg, lower-tier versions of OpenAI's **GPT-6.3 Astra** have moved into the high-efficiency price-performance niche DeepSeek once owned. "The red flag for Chinese labs is that US rivals such as OpenAI are getting even more efficient," said Dermot McGrath, founder of Shanghai consultancy ZenGen Labs. "Mid- and lower-tier US models have outflanked them in market segments they previously dominated." While McGrath expects guaranteed national-priority spending across Chinese chips, memory, networking and optical computing, some startups are pivoting toward consumer agents or overseas hardware gadgets—such as a health-tracking ring startup backed by former Meituan investor Zhao Xingzhi targeting Japan, South Korea and Indonesia—or even considering moving teams to South Korea to access local clusters legally.

Ultimately, chipmaking physics sets the outer limit. China's foundries still lack commercial extreme-ultraviolet lithography, high-yield HBM remains scarce, and domestic fabs scale over years rather than quarters. As Bloomberg Intelligence analyst **Robert Lea** wrote in a December 2026 report: *"Though the rising supply of domestic AI chips should ultimately allow China to catch up, we doubt Chinese firms will become self-sufficient before 2030."*

## What this means for global AI hardware and cloud buyers in 2027

For readers outside China—including European enterprises, cloud architects and semiconductor investors—late December's shift carries three practical lessons for 2027.

First, **Nvidia's grip on AI inference is loosening faster than its lead in frontier training**. Training multi-trillion-parameter models from scratch still heavily favours Nvidia's cohesive clusters and CUDA ecosystem. Serving models at scale, however, is increasingly modular: when labs ship models tuned from launch for Huawei Ascend, Alibaba T-Head and SSD-backed KV caches—and Intel pitches an air-cooled LPDDR5X card at $8,000 to $11,000—inference hardware begins looking far more competitive.

Second, **engineering under scarcity travels well**. Prefill–decode disaggregation, open-source SSD offloading such as MFlashKV, and tighter reasoning-efficiency work were born out of China's HBM bottleneck, yet Western operators facing high memory prices and power-constrained data centres can adopt the exact same techniques.

Third, **the first half of 2027 will separate press releases from reality**. Four milestones matter most: whether President Trump signs S.6088 and how Commerce rules treat Crescent Island; whether ByteDance, Alibaba and Tencent convert non-binding Intel pledges into firm orders ahead of Q2 2027; whether Alibaba's Zhenwu V900 hits Q1 2027 mass production; and how Moonshot's upcoming Kimi K3.2 Flash open weights perform on non-Nvidia clusters outside launch benchmarks.

## What we could not verify

Several widely reported figures in this story rely on anonymous sources or company statements and could not be independently verified as of 23 December 2026:

- **Intel Crescent Island commitments:** Reuters cited three people familiar with the matter for the figure of more than two million chips ($8,000–$11,000 each, $16 billion–$22 billion potential value) involving ByteDance, Alibaba and Tencent, and stressed that no firm orders have been placed. None of the five companies publicly confirmed the figures.
- **DeepSeek's reported 10-million-yuan salaries:** Chinese financial media (21Jingji, PEdaily, 36Kr) reported circulating chip-design and EDA recruitment notices with rumored top packages up to 10 million yuan, but DeepSeek has not publicly confirmed the salary range or headcount.
- **Exact 2027 capex splits:** Alibaba, Tencent and MiniMax have not published audited 2027 dollar breakdowns separating domestic silicon from foreign hardware.
- **Kimi K3.2 Flash real-world throughput on Chinese chips:** Because open weights and API access have not yet shipped, independent latency and cost measurements on Ascend 950DT and Zhenwu M890 are not yet available.
- **Final US export status of Crescent Island:** President Trump had not yet signed S.6088 as of 23 December 2026, and no US Commerce Department ruling on Crescent Island shipments to China has been published.

## FAQ

**What is Moonshot AI's Kimi K3.2 Flash and why does its hardware support matter?**
Launched on 22 December 2026, Kimi K3.2 Flash is Moonshot AI's first smaller, high-efficiency Flash-series model, offering a 1-million-token context window, native image and video input, and listed API pricing of $0.30 per million input tokens and $1.20 per million output tokens. Its strategic significance is that it was specifically optimized for inference on Chinese AI chips—Huawei's Ascend 950DT and Alibaba T-Head's Zhenwu 890 / M890—showing that leading Chinese labs are now co-designing mainstream models for non-Nvidia silicon from day one.

**Did ByteDance, Alibaba and Tencent place binding orders for two million Intel Crescent Island chips?**
No. According to a 22 December 2026 Reuters exclusive citing three people familiar with the matter, ByteDance, Alibaba and Tencent are among Chinese customers that made non-binding purchase commitments for more than two million Intel Crescent Island (GPU D-Series) chips, potentially worth $16 billion to $22 billion at $8,000 to $11,000 per chip. No firm orders have been placed, mass production is not expected until the second quarter of 2027, and none of the companies confirmed the reported pledges.

**How does MiniMax's SSD offloading work around China's high-bandwidth memory bottleneck?**
MiniMax's open-source MFlashKV engine separates the prefill and decode stages of inference and uses sparse attention (MSA2) to predict which key-value cache blocks a model will need two layers ahead. That allows Huawei Ascend 950DT accelerators to fetch those blocks asynchronously from standard Chinese-made NVMe solid-state drives instead of keeping everything in scarce, expensive high-bandwidth memory (HBM). MiniMax says this cuts KV-cache storage cost per gigabyte by about 99.4% compared with HBM, though that figure covers storage media cost per gigabyte rather than total server ownership cost.

**Will China be self-sufficient in AI chips by 2027?**
Almost certainly not. While Alibaba aims to move all its AI model training onto domestic T-Head silicon by 2027 and Chinese cloud providers are rapidly expanding Huawei Ascend deployments, domestic foundry capacity, advanced lithography, yields and software tooling remain major constraints. Bloomberg Intelligence analyst Robert Lea wrote in December 2026 that although rising domestic chip supply should eventually let China catch up, Chinese firms are unlikely to become self-sufficient before 2030.

**Could the new US chip export bill (S.6088) block Intel's Crescent Island shipments to China?**
It remains unclear. The US Senate and House unanimously passed the Export Controls Modernization Act of 2026 (S.6088) on 20–21 December 2026, adding stricter export-license oversight and chip location-verification mandates. As of 23 December 2026, President Donald Trump had not yet signed the bill into law, and Reuters noted that its exact impact on future Crescent Island shipments has not yet been determined.

## Sources

- [Bloomberg News (via Yahoo Finance): China's Scrappy AI Industry Rewires for a World Without Nvidia Chips (22 December 2026)](https://finance.yahoo.com/technology/ai/articles/china-scrappy-ai-industry-rewires-220000694.html)
- [Reuters: EXCLUSIVE: Intel wins major China AI chip commitments as Nvidia falters (22 December 2026)](https://www.reuters.com/world/china/intel-wins-major-china-ai-chip-commitments-nvidia-falters-2026-12-22/)
- [Quartz: Intel wins China AI chip commitments from ByteDance, Alibaba, and Tencent (22 December 2026)](https://qz.com/intel-china-ai-chip-commitments-bytedance-alibaba-tencent-122226)
- [TechSpot: Intel could land $22 billion in AI chip sales as Nvidia retreats from China (23 December 2026)](https://www.techspot.com/news/115079-intel-could-land-22-billion-ai-chip-sales.html)
- [ServeTheHome: Intel's Crescent Island AI Server GPU Gets a Name and Specs: Meet the Intel GPU D-Series](https://www.servethehome.com/intels-crescent-island-ai-server-gpu-gets-a-name-and-specs-meet-the-intel-gpu-d-series/)
- [TechNode: Moonshot AI launches Kimi K3.2 Flash with support for Huawei and Alibaba chips (22 December 2026)](https://technode.com/2026/12/22/moonshot-ai-launches-kimi-k3-2-flash-with-support-for-huawei-and-alibaba-chips/)
- [TechNode: Kimi K3.2 Flash matches Moonshot's flagship model and beats DeepSeek in AI benchmark (23 December 2026)](https://technode.com/2026/12/23/kimi-k3-2-flash-matches-moonshots-flagship-model-and-beats-deepseek-in-ai-benchmark/)
- [SiliconANGLE: Moonshot launches Kimi K3.2 Flash, the company's first small model for everyday work (22 December 2026)](https://siliconangle.com/2026/12/22/moonshot-launches-kimi-k3-2-flash-the-companys-first-small-model-for-everyday-work/)
- [MiniMax Research: MiniMax Open-Sources MFlashKV: Chinese-Made SSDs Cut KV Cache Costs by About 99% (7 December 2026)](https://www.minimax.io/blog/mflashkv-open)
- [TrendForce: Alibaba Begins AI Model Training with T-Head Chips, Targets Full Domestic Adoption by 2027 amid New U.S. Curbs (20 November 2026)](https://www.trendforce.com/news/2026/11/20/news-alibaba-begins-ai-model-training-with-t-head-chips-targets-full-domestic-adoption-by-2027-amid-new-u-s-curbs/)
- [TrendForce: Alibaba T-Head Unveils Zhenwu M890 With 3× Performance; New AI Chips Planned for 3Q27/3Q28 (21 May 2026)](https://www.trendforce.com/news/2026/05/21/news-alibaba-t-head-unveils-zhenwu-m890-with-3x-performance-vs-prior-gen-new-ai-chips-planned-for-3q273q28/)
- [36Kr Europe (citing PEdaily / 21Jingji): DeepSeek Launches Elite Talent Recruitment Drive with Annual Salaries Up to 10 Million (23 December 2026)](https://eu.36kr.com/en/p/4124522845573377)
- [The Architect High Level: The US Chip Export Bill (S.6088) and the MATCH Act: Why Europe, ASML, Nvidia and China Are Pushing Back (23 December 2026)](/2026/12/23/us-chip-export-bill-match-act-europe-asml-nvidia/)
- [The Architect High Level: Mainland China's Chip Drive in December 2026: SMIC, Huawei Ascend, Domestic GPUs – and Why Nvidia Chips Were Held at the Border (10 December 2026)](/2026/12/10/china-chips-mainland-production-nvidia-border/)
