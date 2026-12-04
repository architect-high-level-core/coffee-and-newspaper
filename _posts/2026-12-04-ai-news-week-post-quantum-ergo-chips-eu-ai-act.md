---
layout: post
title: "The Most Important AI News of the Week: Post-Quantum Alarm, Amazon's Open Ergo Model, Chip Export Pressure and a New EU AI Act Ban"
date: 2026-12-04 07:15:47 +0100
slug: ai-news-week-post-quantum-ergo-chips-eu-ai-act
excerpt: "The week from 27 November to 4 December 2026 in AI: US security agencies and nine big tech firms urge a fast move to post-quantum encryption after AI-driven discoveries, Amazon releases its first open-weight model Ergo, US lawmakers push new AI chip export rules while Chinese tech giants shift budgets to domestic chips, and the EU AI Act ban on nudification apps now applies. Facts, assessments and predictions, with sources."
description: "AI news of the week, 27 November to 4 December 2026: NSA warning and joint tech statement on post-quantum cryptography, Amazon Ergo open-weight model (1.1 trillion parameters, 1 million token context), US congressional push on AI chip exports and Nvidia, Tencent, Alibaba and ByteDance shifting to domestic chips, and the EU AI Act prohibition on nudification apps and AI-generated child abuse material from 2 December 2026. Verified against primary sources and Reuters, The Verge, CNBC and TechCrunch."
tags: [AI, AI news, weekly review, post-quantum cryptography, AI security, Amazon Ergo, open-weight models, AI chips, export controls, Nvidia, China, EU AI Act, AI regulation]
image: /assets/img/2026-12-04-ai-news-week-post-quantum-ergo-chips-eu-ai-act-header.jpg
image_alt: "Rows of black server racks with blinking lights and neatly bundled network cables in a data centre"
image_credit: "Photo: Victor Grigas, “Wikimedia Foundation Servers-8055 35” (16 July 2012), CC BY-SA 3.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Wikimedia_Foundation_Servers-8055_35.jpg (scaled to 1,600 px width, otherwise unchanged)"
image_license: "CC BY-SA 3.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/3.0/"
image_description: "Server racks of the Wikimedia Foundation, photographed in 2012. The picture stands symbolically for the computing infrastructure, chips and encryption that dominated this week's AI news. It does not show any of the companies, products or people mentioned in this post."
audio: /assets/audio/ai-news-week-post-quantum-ergo-chips-eu-ai-act.mp3
audio_voice: Andrew
audio_duration: "14:11"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 53, title: "The short version"}
  - {t: 148, title: "Key terms in plain English"}
  - {t: 217, title: "AI pushes the post-quantum deadline…"}
  - {t: 336, title: "Amazon releases Ergo, its first…"}
  - {t: 444, title: "Washington tightens its grip on AI chips"}
  - {t: 561, title: "Chinese tech giants turn to domestic…"}
  - {t: 625, title: "EU AI Act"}
---

This week's AI news was less about flashy chatbots and more about the foundations underneath them: the encryption that protects the internet, the chips that train models, the rules that limit what AI may produce, and who gets to run powerful models on their own hardware.

We picked five stories from the period of roughly 27 November to 4 December 2026 and checked each against primary sources or established news outlets. As always, we separate clearly between **facts** (what a source reports), **assessments** (our reading) and **predictions**. Topics we covered earlier this week, such as our 2 December post on AI agents in everyday use, are not repeated here.

## The short version

- **Post-quantum alarm (fact):** the US National Security Agency (NSA) told operators of national security systems to speed up their move to post-quantum cryptography, citing "recent discoveries". Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle backed the guidance in a joint statement on 2–3 December. US agencies say recent AI advances are not an "immediate and widespread threat".
- **Amazon goes open (fact):** on 1 December Amazon released **Ergo**, its first in-house open-weight model, with 1.1 trillion parameters (55 billion active per token) and a 1 million token context window, aimed at coding and agent work.
- **Chip export pressure (fact):** US lawmakers from both parties are pushing tighter curbs on China's access to advanced AI chips, and Nvidia said it would require certain non-US cloud providers to use its chip-location tracking technology (Reuters).
- **China shifts budgets (fact, sourced report):** according to four people familiar with the matter, Tencent, Alibaba and ByteDance are redirecting part of their 2027 Nvidia budgets to domestic chips (Reuters).
- **New EU ban (fact):** since 2 December 2026 the EU AI Act prohibits AI systems that generate non-consensual intimate material of identifiable people or child sexual abuse material ("nudification apps").

## Key terms in plain English

- **Post-quantum cryptography (PQC):** encryption methods designed to stay secure even against future quantum computers. The US standards body NIST has published such algorithms, for example ML-KEM for key exchange and ML-DSA for digital signatures.
- **Open-weight model:** an AI model whose trained parameters ("weights") can be downloaded, so companies can run and adapt it on their own servers instead of only using it through a provider's cloud.
- **Mixture of experts (MoE):** a model design in which each word fragment (token) passes through only a small part of the network. This makes very large models cheaper and faster to run.
- **Context window:** how much text a model can consider at once, measured in tokens (roughly word fragments).
- **Export controls:** government rules that restrict selling certain technologies, such as advanced AI chips, to particular countries or companies.
- **AI Act:** the EU's law regulating artificial intelligence by risk level. The most harmful uses are banned outright under Article 5.

## 1. AI pushes the post-quantum deadline forward

**Facts:** according to [The Verge](https://www.theverge.com/ai-artificial-intelligence/1049263/cisa-anthropic-openai-cryptographic-security-statement) and [CNBC](https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html), the NSA warned on 2 December about unspecified "recent discoveries" that pose a "significant threat to cryptographic systems" protecting sensitive data. A separate statement by the NSA, the Cybersecurity and Infrastructure Security Agency (CISA) and the Office of the National Cyber Director says the mathematical problem-solving abilities of frontier AI models "have real implications" for digital security, but that recent AI advances "do not present an immediate and widespread threat" to the cryptography in use.

In response, large tech companies published a short joint statement. In it they "strongly support" the US guidance to move to the NIST post-quantum standards and to "accelerate the migration as soon as possible". The text appears on [Anthropic's website](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) and on [Google's blog](https://blog.google/innovation-and-ai/technology/safety-security/post-quantum-cryptography-statement/), and was reported by [Reuters](https://tech.yahoo.com/cybersecurity/articles/anthropic-others-support-us-post-040539591.html). CNBC reports that Anthropic said earlier in the week that one of its internal Claude models had found a way to attack a mathematics problem central to post-quantum cryptography, adding that the findings pose no immediate threat to today's systems. Cloudflare CEO Matthew Prince wrote on X, as quoted by CNBC: "We're not doomed … but this is no longer a drill."

**Assessment:** this is the first time AI research itself, not only quantum computers, has been named publicly as a reason to hurry the encryption upgrade. For ordinary users nothing needs to be done today. For IT teams, the practical message is to check whether their VPN, TLS and code-signing systems can already handle the new algorithms.

**Prediction:** we expect more vendors to bring their post-quantum timelines forward over the coming months, and security audits to ask explicitly about PQC readiness.

## 2. Amazon releases Ergo, its first open-weight model

**Facts:** on 1 December, at its re:Invent conference, Amazon introduced [Ergo](https://www.aboutamazon.com/amazon-ergo), a model for software engineering and agentic workflows. According to Amazon it is a mixture-of-experts model with 1.1 trillion parameters in total, of which 55 billion are active per token, a context window of 1 million tokens and a maximum output of 128,000 tokens. The weights can be downloaded from Hugging Face and run with tools such as SGLang or vLLM. On Amazon Bedrock it costs 1 US dollar per million input tokens and 3 US dollars per million output tokens and, according to Amazon, generates more than 400 output tokens per second on its own Trainium3 chips. A "Turbo mode" reaching 2,200 tokens per second is in limited preview ([AWS News Blog](https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/), [AWS announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/)).

Amazon claims Ergo ranks first among US open-weight models on all seven coding benchmarks it reports. On Amazon's internal "holdback" evaluations it completed tasks 3.5 times as fast as Anthropic's Opus 5.5 at one tenth of the cost. [TechCrunch](https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/) describes it as Amazon's first internally developed open-weight model, designed for companies that want to keep their prompts and data in-house.

**Assessment:** the benchmark and cost comparisons come from Amazon itself and have not yet been confirmed independently. Strategically, the release matters because it gives companies a large US-made open-weight model as an alternative to Chinese open models, which have dominated this category.

## 3. Washington tightens its grip on AI chips

**Facts:** according to [Reuters](https://www.investing.com/news/stock-market-news/explainernvidia-faces-new-congressional-push-to-curb-chinas-access-to-ai-chips-5064726), US lawmakers from both parties are calling for tighter limits on China's access to advanced AI chips. Several bills are being discussed, some of which lawmakers want to attach to the annual defence bill:

- the **AI Overwatch Act**, giving Congress a bigger role in reviewing changes to export rules;
- the **Chip Security Act**, which would require chipmakers to track the location of advanced AI processors and report suspected diversion;
- the **MATCH Act**, which would pressure allies such as the Netherlands and Japan to restrict sales and servicing of chipmaking equipment for China;
- the **Remote Access Security Act**, which would let the Commerce Department regulate Chinese firms renting AI computing power in overseas data centres.

Reuters also reports that Nvidia said on Monday it would require certain cloud providers outside the US to use its anti-smuggling technology to track the location of advanced chips, and signalled openness to government limits on exports to US adversaries. Nvidia CEO Jensen Huang was scheduled to appear before the US Senate Banking Committee on Thursday, 3 December. The scrutiny follows media reports linking Huang to a suspected Chinese spy; according to his prepared remarks quoted by Reuters, he did not believe he had passed on sensitive information. In a separate [Reuters report](https://www.investing.com/news/stock-market-news/nvidia-lawyer-says-chinese-tech-giants-gave-us-government-feedback-on-planned-chip-sale-guardrails-5063758), a House committee said Alibaba and ByteDance had given feedback on the conditions planned for Nvidia chip sales to China. The Commerce Department said the licensing process was handled "in a thoughtful and professional manner".

**Assessment:** the direction of travel is clear: export decisions that used to be made by the US administration alone are increasingly drawing in Congress, and chip tracking could become a standard compliance obligation.

## 4. Chinese tech giants turn to domestic chips

**Facts:** citing four people familiar with the matter, [Reuters](https://www.investing.com/news/stock-market-news/exclusivetencent-alibaba-and-bytedance-shift-nvidia-budgets-to-domestic-chips-after-us-curbs-5060309) reports that Tencent, Alibaba and ByteDance are redirecting part of their 2027 budgets for Nvidia chips and computing services to domestic alternatives. Tencent is reportedly considering moving up to half of its Nvidia budget to Chinese suppliers. According to one source, it had originally planned to spend at least 30 billion yuan (about 4.2 billion US dollars) on Nvidia chips next year. Alibaba plans to spend more on its in-house chip unit T-Head, and ByteDance on its own chips as well as suppliers Huawei and Cambricon. The companies have not yet decided how much to reallocate, and domestic production capacity may not keep up with demand.

**Assessment:** in the short term this could slow Chinese model development. In the long term it strengthens China's own chip industry, which is exactly the trade-off at the centre of the US debate described above.

![The Berlaymont building, headquarters of the European Commission in Brussels, under a blue sky](/assets/img/2026-12-04-ai-news-week-post-quantum-ergo-chips-eu-ai-act-berlaymont.jpg)

*Photo: almathias, “Berlaymont building in Brussels” (7 May 2016), CC0 1.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Berlaymont_building_in_Brussels.jpg (scaled to 1,600 px width, otherwise unchanged). Symbolic image of the European Commission; it does not show any event mentioned in this post.*

## 5. EU AI Act: the ban on nudification apps now applies

**Facts:** since 2 December 2026 the AI Act prohibits AI systems that generate or manipulate realistic images, videos or audio showing an identifiable person's intimate parts or depicting them in sexually explicit activities without their consent, as well as AI systems that generate child sexual abuse material ([European Commission](https://commission.europa.eu/news-and-media/news/ai-act-ban-nudification-apps-starts-applying-2026-12-02_en), [AI Act Article 5](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5)). The new prohibitions were introduced through the "AI Omnibus" amendment. Providers may no longer place such systems on the EU market unless they include adequate technical safeguards; the ban also covers anyone who uses such apps for this purpose. According to the legal text, general-purpose systems are only covered if such output is their intended purpose or a reasonably foreseeable and reproducible outcome without reliable safeguards.

The Commission has opened a [consultation on draft guidelines](https://digital-strategy.ec.europa.eu/en/consultations/consultation-draft-guidelines-prohibited-practices-ai-systems-generating-non-consensual-intimate) for these prohibitions, open until 8 January 2027.

**Assessment:** for image and video generators the key question is now what counts as "reasonable and adequate" safeguards. The final guidelines will matter more for providers than the short legal text.

## What this week tells us

**Assessment:** the common thread is control. Governments want control over encryption standards, chip flows and harmful content; companies want control over where their models and data run. Amazon's open Ergo model and the push for on-premises AI fit the same pattern as the export debate: whoever controls the infrastructure controls a large part of the AI value chain.

**Prediction:** next week's news will likely include follow-ups on Jensen Huang's Senate hearing, further vendor timelines for post-quantum migration and the first independent benchmark results for Ergo.

## FAQ

**Is my data at risk because of the post-quantum warning?**
According to the US agencies, there is no immediate and widespread threat. The warning is about upgrading systems early, before possible attack techniques become public.

**Can I run Amazon Ergo on my own computer?**
The weights are freely downloadable, but with 1.1 trillion parameters the model needs data-centre-class hardware. For most users, access through a cloud service is more realistic.

**Does the EU ban affect normal image generators?**
Only if creating non-consensual intimate content or child sexual abuse material is their purpose, or a foreseeable and reproducible result without reliable safeguards.

**Are the US chip bills already law?**
No. According to Reuters, they are proposals that some lawmakers want to attach to the annual defence bill.

## What we could not verify

- **Which cryptographic systems are affected:** neither the NSA nor the companies have said publicly which algorithms the "recent discoveries" concern.
- **List of signatories:** the version of the joint statement on Anthropic's website also names Meta; Google's version and the Reuters report list eight companies without Meta.
- **Ergo benchmarks:** all performance and cost comparisons come from Amazon and have not been independently confirmed.
- **Other reported items:** news aggregators also reported an open-weight MiniMax M4 model, a large funding round for Cognition and a Cloudflare post-quantum target of the end of 2027. We did not check these against primary sources in time and have therefore left them out.
- **Chinese budget shifts:** these are based on anonymous sources quoted by Reuters; the companies did not comment.

## Sources

- Anthropic: [Joint statement on transition to post-quantum cryptography](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
- Google: [Supporting the U.S. government's guidance on post-quantum cryptography](https://blog.google/innovation-and-ai/technology/safety-security/post-quantum-cryptography-statement/)
- The Verge: [Anthropic, OpenAI, and others push for urgent upgrade to advanced encryption](https://www.theverge.com/ai-artificial-intelligence/1049263/cisa-anthropic-openai-cryptographic-security-statement)
- CNBC: [Anthropic, Microsoft and others urge post-quantum encryption push](https://www.cnbc.com/2026/12/03/tech-microsoft-anthropic-quantum-crypto-nsa-warning.html)
- Reuters via Yahoo: [Anthropic, others support US post-quantum encryption guidance](https://tech.yahoo.com/cybersecurity/articles/anthropic-others-support-us-post-040539591.html)
- Amazon: [Introducing Amazon Ergo](https://www.aboutamazon.com/amazon-ergo)
- AWS News Blog: [AWS builds for more ambitious agents](https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/)
- AWS: [Amazon Ergo open weight foundation model is now available on Amazon Bedrock](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/)
- TechCrunch: [Amazon releases its first open-weight model, Ergo](https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/)
- Reuters via Investing.com: [Explainer: Nvidia faces new congressional push to curb China's access to AI chips](https://www.investing.com/news/stock-market-news/explainernvidia-faces-new-congressional-push-to-curb-chinas-access-to-ai-chips-5064726)
- Reuters via Investing.com: [Nvidia lawyer says Chinese tech giants gave US government feedback on planned chip sale guardrails](https://www.investing.com/news/stock-market-news/nvidia-lawyer-says-chinese-tech-giants-gave-us-government-feedback-on-planned-chip-sale-guardrails-5063758)
- Reuters via Investing.com: [Exclusive: Tencent, Alibaba, and ByteDance shift Nvidia budgets to domestic chips after US curbs](https://www.investing.com/news/stock-market-news/exclusivetencent-alibaba-and-bytedance-shift-nvidia-budgets-to-domestic-chips-after-us-curbs-5060309)
- European Commission: [AI Act ban on nudification apps starts applying](https://commission.europa.eu/news-and-media/news/ai-act-ban-nudification-apps-starts-applying-2026-12-02_en)
- AI Act Service Desk: [Article 5: Prohibited AI practices](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-5)
- European Commission: [Consultation on the draft guidelines on prohibited practices (NCII and CSAM)](https://digital-strategy.ec.europa.eu/en/consultations/consultation-draft-guidelines-prohibited-practices-ai-systems-generating-non-consensual-intimate)
