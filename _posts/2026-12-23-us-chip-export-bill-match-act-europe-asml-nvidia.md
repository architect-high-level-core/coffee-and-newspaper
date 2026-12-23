---
layout: post
title: "The US Chip Export Bill (S.6088) and the MATCH Act: Why Europe, ASML, Nvidia and China Are Pushing Back"
date: 2026-12-23 13:36:00 +0100
slug: us-chip-export-bill-match-act-europe-asml-nvidia
excerpt: "The US Congress unanimously passed the Export Controls Modernization Act of 2026 (S.6088), combining chip location checks, cloud-access rules and the MATCH Act's 150-day push on allied toolmakers. Here is what the bill requires, why chip stocks fell, and how Europe and China responded."
description: "A sourced briefing on the US Export Controls Modernization Act of 2026 (S.6088) and its MATCH Act provisions: the 331-0 House vote after the Nvidia Megaspeed smuggling scandal, location verification and cloud rules, the 150-day clock for the Netherlands and Japan, Tuesday's sell-off in Lam Research, Applied Materials, ASML, Nvidia and AMD, pushback from Ursula von der Leyen and Dutch PM Rob Jetten, and China's warning ahead of the 10 January trade truce deadline."
tags: [export controls, semiconductors, chips, S.6088, MATCH Act, Nvidia, ASML, AMD, Lam Research, Applied Materials, European Union, Netherlands, China, US Congress, AI chips]
image: /assets/img/2026-12-23-us-chip-export-bill-header.jpg
image_alt: "West front of the United States Capitol building in Washington, D.C."
image_credit: "Photo: Architect of the Capitol, “United States Capitol - west front”, Public domain, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:United_States_Capitol_-_west_front.jpg (scaled to 1,920 px width)"
image_license: "Public domain"
image_license_url: "https://creativecommons.org/publicdomain/mark/1.0/"
image_description: "The west front of the United States Capitol in Washington, D.C., where the Senate and House of Representatives unanimously passed S.6088, the Export Controls Modernization Act of 2026, in late December 2026."
faq:
  - question: "What is the Export Controls Modernization Act of 2026 (S.6088)?"
    answer: "S.6088 is a bipartisan US bill introduced by Senator Tom Cotton that passed the Senate by unanimous consent on 20 December 2026 and the House by 331–0 on 21 December 2026. It combines stricter licensing for advanced AI chips and remote cloud access, a one-year mandate for chip security and location verification mechanisms, higher civil fines, and the MATCH Act targeting foreign chipmaking equipment."
  - question: "How does ping-based chip location verification work?"
    answer: "Under Section 4 of S.6088, chipmakers can use audits, attestations by US-headquartered operators, or ping-based location verification via a trusted landmark server. Because data signals cannot travel faster than light, a round-trip reply of roughly one millisecond proves a chip is within about 150 kilometres of the reference server. The bill does not require a remote kill switch."
  - question: "Why are the European Union and the Netherlands objecting to the MATCH Act?"
    answer: "Section 3 gives allied supplier countries such as the Netherlands and Japan 150 days from enactment to align their export and servicing controls on chipmaking tools with Washington. If the US certifies an ally as lagging, it can impose extraterritorial US controls on foreign-made machines containing any US content—directly affecting Dutch lithography giant ASML."
  - question: "Has President Donald Trump signed S.6088 into law?"
    answer: "Not as of 23 December 2026. The bill was presented to the White House on 21 December. On 22 December, President Trump was noncommittal, telling reporters 'We'll see, I'm looking at it now,' and telling the Wall Street Journal he had reservations because the law could push chip stocks lower."
  - question: "How does this connect to China's own chip push and the 10 January deadline?"
    answer: "China's Commerce Ministry called the bill egregious and warned of countermeasures. Both the fragile US-China trade truce and Beijing's suspension of its October 2025 extraterritorial rare-earth export rules expire on 10 January 2027. Meanwhile, S.6088 targets the deep-ultraviolet (DUV) tools and maintenance services that Chinese foundries like SMIC still depend on."
audio: /assets/audio/us-chip-export-bill-match-act-europe-asml-nvidia.mp3
audio_voice: Andrew
audio_duration: "15:23"
audio_chapters:
  - {t: 0, title: "The short version"}
  - {t: 126, title: "How a chip-smuggling scandal produced a…"}
  - {t: 267, title: "What the bill actually requires"}
  - {t: 438, title: "The MATCH Act and the 150-day clock for…"}
  - {t: 565, title: "Why chip and equipment stocks dropped"}
  - {t: 651, title: "Europe and the Netherlands push back"}
  - {t: 793, title: "China's warning and the January 10…"}
audio_de: /assets/audio/us-chip-export-bill-match-act-europe-asml-nvidia-de.mp3
audio_de_voice: Conrad
audio_de_duration: "15:30"
audio_de_chapters:
  - {t: 0, title: "Kurzfassung"}
  - {t: 138, title: "Wie ein Schmuggelskandal zu einem…"}
  - {t: 286, title: "Was das Gesetz konkret verlangt"}
  - {t: 448, title: "Der MATCH Act und die 150-Tage-Frist…"}
  - {t: 576, title: "Warum Chip- und Ausrüster-Aktien fielen"}
  - {t: 657, title: "Europa und die Niederlande wehren sich"}
  - {t: 795, title: "Chinas Warnung und der…"}
---

## The short version

On 20 and 21 December 2026, the United States Congress passed a sweeping semiconductor bill without a single recorded "no" vote. **S.6088**, the **Export Controls Modernization Act of 2026**, cleared the Senate by unanimous consent on Sunday, 20 December, passed the House of Representatives **331–0** (with 101 members not voting) on Monday, 21 December, and was presented to President Donald Trump the same day.

The package merges the **AI OVERWATCH Act**, the **Chip Security Act**, the **BLADE Act**, and the **MATCH Act** (*Multilateral Alignment of Technology Controls on Hardware Act*). Propelled by a federal chip-smuggling scandal involving Nvidia GPUs and a firm called **Megaspeed**, it tightens licensing on advanced AI chips and remote cloud access, requires verifiable chip location checks within one year, quadruples maximum civil fines on day one, and gives allied toolmaking countries such as the Netherlands and Japan **150 days** after enactment to match US limits on equipment sales and servicing to China—or face unilateral US jurisdiction over their own companies' machines.

Markets and foreign capitals reacted immediately. On Tuesday, 22 December, equipment makers **Lam Research** and **Applied Materials** slid roughly 8% in midday trading, **ASML** and **Nvidia** fell around 5%, and **AMD** dropped almost 8% in the morning session. European Commission President **Ursula von der Leyen** and Dutch Prime Minister **Rob Jetten** condemned the bill's extraterritorial reach, while China's Commerce Ministry warned of countermeasures ahead of a **10 January 2027** trade truce deadline. As of 23 December, President Trump has not signed the bill, saying only: *"We'll see, I'm looking at it now."*

## How a chip-smuggling scandal produced a unanimous vote

Tougher semiconductor rules had stalled for months inside broader congressional negotiations, including an annual defence spending bill that failed to carry them. What broke the deadlock in December 2026 was a high-profile federal smuggling case.

In early December, the US Department of Justice issued a superseding indictment expanding a March 2026 case over the alleged diversion of restricted Nvidia GPUs to China. The updated indictment added Shuwei "Sam" Shao alongside earlier defendants Yih-Shyan "Wally" Liaw and Ruei-Tsang "Steven" Chang. Prosecutors alleged that Shao used front companies to finance and ship servers containing Nvidia chips for **Megaspeed** and customers in China—charges carrying up to 30 years in prison. Attorney General Todd Blanche confirmed that Justice, Commerce and the FBI had investigated the scheme for over a year.

Nvidia said it was cooperating with law enforcement, and the Justice Department stated it had no evidence that Nvidia CEO Jensen Huang broke the law. In late November 2026, Nvidia had already announced it would require overseas "neocloud" customers—smaller cloud firms renting out AI clusters—to run a tracking tool.

For lawmakers in both parties, voluntary tracking was not enough. On 20 December, Republican Senator **Tom Cotton** of Arkansas introduced S.6088, arguing that China's efforts to buy, smuggle and copy advanced chips threatened US national security. Democrats including Senators Elizabeth Warren and Andy Kim backed the measure, sending it unanimously to the White House.

Under the US Constitution, a president has ten days (excluding Sundays) after presentment to sign or veto a bill. At Mar-a-Lago on 22 December, President Trump said he had *"just got it"* and told reporters, *"We'll see, I'm looking at it now."* He separately told the *Wall Street Journal* he had reservations because the bill could drive chip stocks down substantially. While unanimous votes suggest veto-proof majorities if Congress stays in session, the White House's next move remains unconfirmed.

## What the bill actually requires

Unlike earlier rules issued solely by executive agencies, S.6088 writes technical obligations and statutory deadlines into federal law, all counted from enactment (Day 0).

**Two-tier chip licensing and cloud access (Section 2).** On Day 0, Commerce's Bureau of Industry and Security (BIS) must require individual licenses—no general-license shortcuts—for advanced chips going to entities located or headquartered in, or controlled by parents in, "countries of concern." That covers US arms-embargoed countries including China, Russia, Iran and North Korea, plus **Hong Kong and Macau**. The bill sets two tiers: **"restricted"** chips, barring licenses for Nvidia's Blackwell-class processors to China, and **"covered"** chips such as Nvidia's older H200, requiring 15 days' advance notice to Congress. Within **60 days**, BIS must also issue final rules licensing **remote cloud access** to covered AI clusters above a computing threshold, closing the loophole of renting banned chips online.

**Chip security and location verification (Section 4).** Drawn from the Chip Security Act, BIS must propose rules within **270 days** and issue an interim final rule within **one year**. Covered AI chips (such as classifications 3A090 and 4A090) must include a verifiable "chip security mechanism" proving they have not been diverted. Manufacturers and operators may use periodic on-site audits, attestations by US-headquartered entities keeping continuous control, or **ping-based location verification** against a trusted landmark server.

The physics of ping-based checks is simple. Data travels through fibre-optic cables at roughly two-thirds the speed of light in a vacuum (about 200,000 kilometres per second, versus 300,000 kilometres per second in vacuum). A cryptographically signed round-trip reply in **one millisecond** proves a chip cannot be more than roughly **150 kilometres** from the reference server. Contrary to rumours, S.6088 does **not** require a remote "kill switch."

**Higher fines and anti-distillation rules (Sections 5 and 6).** On Day 0, maximum civil fines under the Export Control Reform Act jump from $300,000 to **$1.2 million per violation**, or from twice to **four times the transaction value**, whichever is greater. Section 6 adds the BLADE Act (*Blocking Large-Scale Adversarial Distillation Efforts*) to deter foreign adversaries from training rival AI models by querying US frontier models at scale.

## The MATCH Act and the 150-day clock for allies

The sharpest diplomatic clash comes from **Section 3**, the **MATCH Act**, which targets the machines—and servicing—used to make chips.

Chip fabrication depends on **lithography** tools that project light through circuit patterns onto silicon wafers. Top-end systems use **extreme ultraviolet (EUV)** light at a 13.5-nanometre wavelength; Dutch firm **ASML** is the sole commercial supplier, and EUV exports to China have been blocked for years. One step below sit **deep ultraviolet (DUV)** immersion lithography machines, alongside etching, deposition, laser, optics and power-generator tools from US, Dutch and Japanese makers.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-us-chip-export-bill-asml.jpg" alt="Exterior of ASML Building 3 at the company's headquarters campus in Veldhoven, the Netherlands"><figcaption>ASML's headquarters campus in Veldhoven, the Netherlands. The MATCH Act's 150-day alignment test applies directly to toolmaking countries such as the Netherlands and Japan. Photo: ReynaersAlu1, CC BY-SA 4.0, via Wikimedia Commons.</figcaption></figure>

Section 3 establishes a five-year framework with three deadlines:

- **Day 90:** Commerce and State send Congress a list of "key chokepoint semiconductor manufacturing equipment" and "covered facilities" in countries of concern.
- **Day 120:** Both departments report on diplomatic talks with allied supplier countries.
- **Day 150:** Commerce and State certify, **country by country**, whether each allied toolmaking nation—meaning the Netherlands and Japan individually, not the European Union as a bloc—has adopted harmonised controls on equipment exports and servicing.

If an ally aligns, its own national system governs its firms. If certified as lagging, BIS must immediately assert **US jurisdiction** over that country's chokepoint tools and items sent to covered facilities. Because the bill reaches foreign-made goods with **more than zero percent US content**, Washington could require a US license—under a presumption of denial—for a Dutch or Japanese machine and its spare-part servicing, even when the ally's government requires none. A single **90-day waiver** (to Day 240) is allowed if Commerce and State certify no security harm and outline anti-stockpiling steps.

## Why chip and equipment stocks dropped

Markets reacted swiftly on Tuesday, 22 December, with **equipment suppliers** falling harder than AI chip designers.

At midday Tuesday (12:33 p.m. Eastern Time), **Lam Research** was down **8.1%** and **Applied Materials** fell **7.9%**, versus a **2.1%** drop in the Nasdaq 100. **ASML** fell **5.1%**, matching **Nvidia's** **5.0%** decline, while **AMD** slid almost **8%** in the morning session after dropping nearly 5% premarket.

The gap reflects revenue exposure. Nvidia's current quarterly guidance already excluded mainland China data-centre sales—though the *Financial Times* reported Jefferies estimated up to **$44 billion** of Nvidia data-centre revenue next year could be at risk from S.6088 and related curbs. Toolmakers face immediate pressure on recurring maintenance revenue from machines **already installed** in China. Applied Materials disclosed in November 2025 that China generated **28%** of its fiscal 2025 systems and services revenue. According to Reuters, China accounts for about **20%** of ASML's 2026 sales, and analysts estimate roughly half could be affected if DUV immersion tools and servicing face tighter curbs.

## Europe and the Netherlands push back

Brussels and The Hague do not dispute protecting sensitive military technology; they reject **extraterritoriality**—one country extending its domestic law to bind companies inside another sovereign state.

On 21 December, European Commission President **Ursula von der Leyen** posted on X: *"We regret the adoption by the US Congress of the Match Act,"* warning it would *"introduce extraterritorial export control measures. Even on its closest partners,"* and adding, *"Protecting sensitive tech is shared challenge, and we can do it together the right way."* European Council President **António Costa** likewise called extraterritorial controls inappropriate between close partners.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-us-chip-export-bill-berlaymont.jpg" alt="The Berlaymont building, headquarters of the European Commission in Brussels, Belgium"><figcaption>The Berlaymont building in Brussels, headquarters of the European Commission. Brussels has objected to unilateral US extraterritorial rules while seeking talks with Washington. Photo: Superbass, CC BY-SA 4.0, via Wikimedia Commons.</figcaption></figure>

The Dutch government—which had lobbied Washington alongside Trade Minister Sjoerd Sjoerdsma—was blunter. Prime Minister **Rob Jetten** called the bill *"bad news for businesses and consumers alike,"* while his Cabinet termed it *"unnecessary and unwise"* and vowed with European partners to oppose any implementation harming Dutch national security sovereignty.

ASML noted that the vote *"does not in itself introduce immediate changes to ASML's operations,"* citing strong global demand and plans to boost DUV output by 30% in 2027. Yet ASML warned the law *"could further disrupt global semiconductor supply chains, exacerbating existing shortages"* across the US, Europe and other economies, adding that restricting older 11-year-old processes and servicing reduces visibility into how machines are used in China and could push Chinese rivals to innovate faster.

Brussels still favours talks over retaliation. On 22 December, Commission spokesperson **Olof Gill** said allied alignment *"must be agreed and discussed, not imposed via extraterritorial measures,"* and that the EU *"is ready to take necessary steps to protect its legitimate interests."* However, Gill did not adopt calls from European Parliament trade chair **Bernd Lange** to trigger the EU's **Blocking Statute** or **Anti-Coercion Instrument**. Instead, EU trade chief **Maroš Šefčovič** plans to visit Washington in January 2027 to seek exemptions.

## China's warning and the January 10 trade truce

Beijing's response was sharper—and tied to a near-term deadline. On 22 December, China's Ministry of Commerce called S.6088 *"egregious in nature,"* accused Washington of *"unilateral hegemony,"* and warned: *"If the US insists on going its own way, China will resolutely take countermeasures to firmly safeguard its national sovereignty, security and development interests."* A day earlier, China's Foreign Ministry urged the US to stop weaponising trade.

On **10 January 2027**, both the fragile **US-China trade truce** and China's suspension of its **October 2025 extraterritorial rare-earth export controls**—covering foreign-made goods with as little as **0.1%** designated Chinese-origin rare-earth value—are set to expire. Wang Zichen of the Beijing-based Center for China and Globalization told *The Straits Times* that Beijing may wait to see if President Trump signs before retaliating, but its legal framework remains ready—and could target rare earths or mirror Washington's rules on foreign chip equipment.

This builds directly on our [10 December briefing on mainland China's chip drive](/2026/12/10/china-chips-mainland-production-nvidia-border/). There, we documented how **Beijing itself** had restricted Nvidia H20, RTX Pro 6000D and H200 imports—leaving about 600,000 H200 chips stockpiled in Hong Kong by November 2026—while pushing Huawei Ascend and foundry **SMIC** toward self-reliance. Because SMIC reached 7-nanometre and 5-nanometre-class production without EUV by stretching older **DUV immersion** tools via multi-patterning, S.6088 now targets the exact machines and maintenance services mainland fabs still rely on. Whether that slows China's progress or accelerates domestic Chinese lithography will be a defining question of 2027.

## FAQ

**What is the Export Controls Modernization Act of 2026 (S.6088)?**
S.6088 is a US bill introduced by Senator Tom Cotton that passed the Senate by unanimous consent on 20 December 2026 and the House by 331–0 on 21 December 2026. It combines stricter AI chip and cloud-access licensing, a one-year mandate for chip location verification, quadrupled civil fines, anti-distillation rules and the MATCH Act on allied chipmaking equipment.

**How does ping-based chip location verification work?**
Under Section 4, covered AI chips must use verifiable security mechanisms such as on-site audits, US-operator attestations, or ping-based checks against a trusted landmark server. Because data signals cannot exceed the speed of light, a one-millisecond round-trip reply proves a chip is within roughly 150 kilometres of the server. The bill does not require a remote kill switch.

**Why are the EU and the Netherlands opposing the MATCH Act?**
Section 3 gives allied toolmaking countries such as the Netherlands and Japan 150 days from enactment to match US equipment and servicing controls on China. If Washington certifies a country as lagging, it can assert US jurisdiction over foreign-made machines with more than zero percent US content—directly hitting Dutch supplier ASML.

**Has President Trump signed S.6088?**
Not as of 23 December 2026. The bill reached the White House on 21 December. On 22 December, President Trump said *"We'll see, I'm looking at it now"* and told the *Wall Street Journal* he had reservations about its impact on chip company stock prices.

**What happens on 10 January 2027?**
Both the US-China trade truce and China's suspension of its October 2025 extraterritorial rare-earth export controls expire on 10 January 2027, raising the risk of retaliatory steps if S.6088 is enacted.

## What we could not verify

- **Presidential action:** As of 23 December 2026, it is not verified whether President Trump will sign S.6088, veto it, or allow a pocket veto if Congress adjourns.
- **Exact equipment and facility lists:** Under Section 3, the specific list of "key chokepoint semiconductor manufacturing equipment" and "covered facilities" (which may include a classified annex) will not be compiled until up to 90 days after enactment.
- **Full-day closing prices vs intraday snapshots:** Several 22 December market reports published midday or morning session figures (12:33 p.m. ET for Lam Research, Applied Materials, ASML, Nvidia and Nasdaq 100, and morning session for AMD) rather than uniform closing bells; we report those exact timed figures rather than extrapolating.
- **Specific countermeasures:** Neither China's Commerce Ministry nor the European Commission has publicly specified which exact retaliatory tools, if any, it would deploy.
- **Reuters direct fetch:** A direct automated fetch of Reuters' 22 December EU report returned an access refusal; all EU, Dutch and ASML quotes and figures were independently corroborated via Congress.gov, Associated Press, Bloomberg (via Business Standard), Politico Europe, NL Times and The Straits Times.

## Sources

- [Congress.gov – S.6088: Export Controls Modernization Act of 2026 (All Info & Bill Text)](https://www.congress.gov/bill/119th-congress/senate-bill/6088/all-info)
- [Congress.gov – S.6088 Enrolled / Engrossed Senate Text](https://www.congress.gov/bill/119th-congress/senate-bill/6088/text/es)
- [ABC News – 'We'll see': Trump noncommittal on signing chip export control bill (22 Dec 2026)](https://abcnews.com/Politics/trump-noncommittal-signing-chip-export-control-bill-congress/story?id=139132170)
- [The Verge – Nvidia scandal propels Congress to crack down on chip exports (21 Dec 2026)](https://www.theverge.com/policy/1060680/congress-chip-export-controls-nvidia)
- [Axios – DOJ alleges new Megaspeed ties to Nvidia chip smuggling scheme (8 Dec 2026)](https://www.axios.com/2026/12/08/nvidia-megaspeed-doj-jensen-huang-charges)
- [TechTarget – Congress passes sweeping expansion of AI chip export controls (21 Dec 2026)](https://www.techtarget.com/news/senate-passes-sweeping-expansion-of-ai-chip-export-controls/886481/)
- [Traverse Intel – MATCH Act Gives Dutch and Japanese Chip-Tool Controls 150 Days From Enactment (21 Dec 2026)](https://traverseintel.com/analysis/match-act-150-day-allied-chip-tool-test-s-6088-house)
- [Associated Press – EU, Netherlands regret new US semiconductor chip legislation (22 Dec 2026)](https://apnews.com/article/asml-match-act-china-chips-nvidia-semiconductor-ba1fe950c5155986810fb0067e1c94e3)
- [Politico Europe – EU runs short of options to fend off US chip export curbs (22 Dec 2026)](https://www.politico.eu/article/eu-seeks-talks-with-us-over-chip-curbs-holds-fire-on-retaliation/)
- [Bloomberg / Business Standard – ASML warns new US AI chip export curbs may worsen global chip shortages (22 Dec 2026)](https://www.business-standard.com/world-news/asml-warns-new-us-ai-chip-export-curbs-may-worsen-global-chip-shortages-126122200513_1.html)
- [NL Times – US Congress passes MATCH Act microchip regulations that will impact ASML (22 Dec 2026)](https://nltimes.nl/2026/12/22/us-congress-passes-match-act-microchip-regulations-will-impact-asml)
- [TechTimes – Chip Export Bill: Lam Research and Applied Materials Fall 8% as China Threatens Countermeasures (22 Dec 2026)](https://www.techtimes.com/articles/332874/20261222/chip-export-bill-lam-research-applied-materials-fall-8-china-threatens-countermeasures.htm)
- [The Straits Times – China threatens countermeasures over US chip Bill, but analysts say Beijing may bide its time (22 Dec 2026)](https://www.straitstimes.com/asia/china-threatens-countermeasures-over-us-chip-bill-but-analysts-say-beijing-may-bide-its-time)
- [The Architect High Level – Mainland China's Chip Drive in December 2026](/2026/12/10/china-chips-mainland-production-nvidia-border/)
