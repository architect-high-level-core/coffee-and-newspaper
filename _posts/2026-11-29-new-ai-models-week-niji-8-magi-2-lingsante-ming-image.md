---
layout: post
title: "New AI Models of the Week: Niji 8, MAGI-2, LingSante-3.1, Ming-Image-0.2 and Taan V1"
date: 2026-11-29 07:45:13 +0100
slug: new-ai-models-week-niji-8-magi-2-lingsante-ming-image
excerpt: "Between 22 and 29 November 2026, five notable AI models arrived: Midjourney's anime image model Niji 8, Sand AI's 480-billion-parameter video model MAGI-2, inclusionAI's open-weight medical model LingSante-3.1-flash, Ant Group's open design image model Ming-Image-0.2-Design and Taan AI's controllable music model Taan V1. What each one does, what is open, and what is still only a promise."
description: "Weekly overview, 29 November 2026: new AI model releases from 22 to 29 November. Midjourney Niji 8 (anime images, edit model), Sand AI MAGI-2 (30-second 1080p video with sound, $0.08 per second), inclusionAI LingSante-3.1-flash (560B open-weight medical MoE, MIT licence, research only), Ming-Image-0.2-Design (6B open image model, #1 open-weight on Artificial Analysis) and Taan V1 (timing-controlled music). Facts, claims and predictions, with sources."
tags: [AI, AI models, Midjourney, Niji 8, Sand AI, MAGI-2, video generation, inclusionAI, Ant Group, LingSante, medical AI, Ming-Image, image generation, Taan AI, music AI, open weights]
image: /assets/img/2026-11-29-new-ai-models-week-niji-8-magi-2-lingsante-ming-image-header.jpg
image_alt: "Close-up of several black server racks full of rack-mounted servers with small blue and white status lights, photographed at an angle in a dark data centre"
image_credit: "Photo: Victor Grigas, “Wikimedia Foundation Servers-8055 35” (16 July 2012), CC BY-SA 3.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Wikimedia_Foundation_Servers-8055_35.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "CC BY-SA 3.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/3.0/"
image_description: "Server racks of the Wikimedia Foundation, photographed in 2012. The picture is a generic illustration of the computing hardware that AI models are trained and served on; it does not show any of the companies or models discussed in this article."
audio: /assets/audio/new-ai-models-week-niji-8-magi-2-lingsante-ming-image.mp3
audio_voice: Andrew
audio_duration: "10:40"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 78, title: "The short version"}
  - {t: 145, title: "Midjourney Niji 8"}
  - {t: 221, title: "Sand AI MAGI-2"}
  - {t: 344, title: "inclusionAI LingSante-3.1-flash"}
  - {t: 425, title: "Ming-Image-0.2-Design"}
  - {t: 501, title: "Taan V1: music that follows the clock"}
  - {t: 565, title: "Facts versus predictions"}
---

Every week brings new AI models, but only a few are more than a version number. This overview covers five releases from **22 to 29 November 2026** that were announced by the companies themselves and can be checked: one image model for anime art, one video model that also creates sound, one open medical language model, one open design image model and one music model built for precise timing.

We did not include **Google's Gemini 4** family, which we covered in earlier posts, or **Thinking Machines' Inkling 2 Mini**, which appeared in our [guide to open-weight and local AI](https://thearchitecthighlevel.com/2026/11/28/open-weight-ai-models-local-ai-guide/) yesterday.

A few terms first. A **parameter** is one of the numbers a model learns during training; more parameters usually mean more capacity, but also more hardware. **Open weights** means the trained numbers can be downloaded and run on your own machines. A **mixture-of-experts (MoE)** model contains many specialised sub-networks ("experts") but uses only a few of them for each piece of input, so the "active" parameters are far fewer than the total.

## The short version

- **Niji 8 (Midjourney, 24 Nov):** a new anime-style image model with better prompt following and an edit feature for consistent characters ([Niji blog](https://nijijourney.com/blog/niji-8)).
- **MAGI-2 (Sand AI, 24 Nov):** a 480-billion-parameter video model that makes up to 30 seconds of 1080p video with sound in one pass; open weights promised, not yet released ([Sand AI](https://sand.ai/blog/magi-2/)).
- **LingSante-3.1-flash (inclusionAI):** an open-weight medical model with 560 billion parameters under the MIT licence, explicitly for research, not diagnosis ([Hugging Face](https://huggingface.co/inclusionAI/LingSante-3.1-flash)).
- **Ming-Image-0.2-Design (inclusionAI / Ant Group, 25–26 Nov):** a 6-billion-parameter design image model, ranked first among open-weight text-to-image models on Artificial Analysis ([Hugging Face](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design)).
- **Taan V1 (Taan AI, 24 Nov):** a music model that follows timing instructions such as "drums in at 10 seconds" ([Taan](https://taan.ai/)).

## Midjourney Niji 8: anime images with an edit model

**Niji** is the anime-focused model line that Midjourney develops with the studio Spellbrush. On **24 November** Midjourney announced that "Niji V8 is now live", describing it as its latest anime model "with precision prompting, consistent characters, best in class coherence, a dedicated editing model and more" ([Midjourney updates](https://www.midjourney.com/updates/announcements)). Users switch it on by adding `--niji 8` to a prompt on Discord or by picking "Niji 8" in the web version ([Niji blog](https://nijijourney.com/blog/niji-8)).

The main practical change is **character consistency**. The older "character reference" feature from Niji 6 is replaced by an **edit feature**: you can upload a character sheet and a background and ask the model to place the character into the scene. Midjourney's [documentation](https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model) says the edit model accepts up to four reference images and supports **inpainting** (changing a selected area) and **outpainting** (extending the canvas). The Niji team also highlights better **spatial reasoning** – correctly arranging several objects described in one prompt – and simple multi-panel comic pages. Japan's ASCII.jp [reported](https://ascii.jp/en/elem/000/004/454/4454596/) the launch on 25 November, Japan time.

## Sand AI MAGI-2: 30 seconds of video with sound

![A large hall full of grey server cabinets in rows under a bright ribbed ceiling, with yellow cable trays in the background](/assets/img/2026-11-29-new-ai-models-week-niji-8-magi-2-lingsante-ming-image-cern-servers.jpg)

*Photo: Florian Hirzinger, “CERN Server 03” (25 February 2009), CC BY-SA 3.0, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:CERN_Server_03.jpg) (resized). The CERN computer centre near Geneva, shown as a generic illustration of large-scale computing; it is not linked to any model in this article.*

The Chinese start-up **Sand AI** launched **MAGI-2** on **24 November**. According to its [own blog post](https://sand.ai/blog/magi-2/), the model has **480 billion total parameters**, of which about **28 billion are active** at a time (an MoE design), and was trained on roughly **4 trillion tokens** of data. A token is a small unit of data the model processes – here, pieces of text, video and audio.

MAGI-2 generates up to **30 seconds of 1080p video at 25 frames per second**, with sound produced in the same pass: dialogue with lip-sync, sound effects ("foley"), ambient sound and music. It can take up to **20 reference files** per request (up to 10 images, 5 videos and 5 audio clips) to keep characters, places or voices consistent, and offers timeline and shot-cut control plus editing of existing video. Sand AI reports that its average score in the blind-comparison **Artificial Analysis Video Arena** rose from 998.5 for the August preview to 1,150.3. Scores like these are **Elo ratings**, the chess-style system in which a model gains points each time human judges prefer its output in a side-by-side test.

For now, MAGI-2 is available only through the platform **Higgsfield**, which [lists it](https://open.higgsfield.ai/models/sand/magi-2/image-to-video/api-reference) at **$0.08 per second** of video – about $2.40 for a full 30-second clip, by our calculation. Higgsfield [says](https://higgsfield.ai/announcing-magi-2) the model ranked second of six on its own video arena, behind Seedance 2.5. Sand AI's blog also lists limits: very fast motion can still produce continuity errors, and complex soundscapes "still have room for richer layering". The company says it "will open-source MAGI-2" and publish a technical report, but gives no date or licence yet.

## inclusionAI LingSante-3.1-flash: an open medical model

**inclusionAI**, the AI research unit of Ant Group, published **LingSante-3.1-flash** on Hugging Face. The [model card](https://huggingface.co/inclusionAI/LingSante-3.1-flash) describes an open-weight MoE model with **560 billion total parameters**, **25 billion active per token** and a **context window of 1 million tokens** – the amount of text it can consider at once. It is built on the company's general model Ling-3.1-flash and trained for complex medical reasoning, evidence-based research, professional communication and **long-horizon tasks**, meaning multi-step workflows that use tools and search.

The licence is **MIT**, one of the most permissive open licences. The card is unusually clear about limits: the model "is not a medical device and must not be used as an independent basis for diagnosis, prescriptions, or treatment", and benchmark results "do not establish clinical effectiveness". Running it is a data-centre job: the full checkpoint is about **574 GB**, and a compressed **MXFP4** version (a 4-bit number format that shrinks the file) is still about **313 GB** ([Hugging Face](https://huggingface.co/inclusionAI/LingSante-3.1-flash-MXFP4)).

## Ming-Image-0.2-Design: Ant Group's open design image model

The same team released **Ming-Image-0.2-Design**, a text-to-image model aimed at design work: e-commerce product images, UI drafts, posters, infographics and spatial renderings. Its image-generating part, a **diffusion transformer** (a model that builds an image step by step out of random noise), has **6 billion parameters** ([Hugging Face](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design), [GitHub](https://github.com/inclusionAI/Ming-Image)). The weights are under the **MIT licence**.

According to the model card, it ranked **first among open-weight models** on the **Artificial Analysis** text-to-image leaderboard as of 25 November. The news site ORIENS [reports](https://ai-oriens.com/en/news/ming-image-0-2-design/) an Elo score of **1,095**, ahead of MiniMax's H3-Image (1,067) and Alibaba's Qwen-Image-2.1 (1,049), but 171 points behind the overall leader, an OpenAI model. On hardware, posts on X claimed it runs on consumer graphics cards; the developers' own **validated** setup is one GPU with **80 GB of memory**, which is server-class hardware.

## Taan V1: music that follows the clock

**Taan AI**, a start-up backed by Y Combinator, launched **Taan V1** on **24 November**, with a short film recreating a scene from the movie *Whiplash*. Taan's pitch is **control** rather than catchy songs: you can tell the model that the drums come in at exactly 12 seconds, or change one instrument without regenerating the whole track ([Taan](https://taan.ai/)). It accepts text, video, scripts, MIDI and reference audio as input.

Taan says it trains on **100% licensed music** with about 1/1,000 of the data and compute of frontier music models. In its own **TimingBench** test (250 prompts, 30-second instrumental tracks), Taan reports **96.1%** of timing instructions followed, against **28.9%** for the next-best system it tested ([Taan](https://taan.ai/), [Taan API docs](https://taan.ai/docs/api/)). These are the company's own figures, and the comparison measures timing control, not overall sound quality.

## Facts versus predictions

**Facts (from the companies' own pages):**

- Niji 8, MAGI-2 and Taan V1 were announced on 24 November 2026; Ming-Image-0.2-Design's weights appeared on 25 November.
- MAGI-2 costs $0.08 per second on Higgsfield; its 480-billion-parameter weights are **not** downloadable yet.
- LingSante-3.1-flash and Ming-Image-0.2-Design are downloadable under the MIT licence.

**Company claims, not independently verified:**

- Benchmark scores such as Taan's 96.1%, Sand AI's arena gains and LingSante's medical rankings come from the developers or from leaderboards they cite. Independent tests may differ.

**Predictions and rumours:**

- Sand AI promises open weights and a technical report for MAGI-2, with no date.
- Posts on X discussed an unannounced "Claude Opus 5.6" and a stealth coding model called "HungerG" with a reveal said to be planned for 1 December. Neither has been confirmed by an official announcement, so we treat both as rumours.

## Sources

1. Nijijourney – [Welcome to Niji 8!](https://nijijourney.com/blog/niji-8) (24 Nov 2026)
2. Midjourney – [Updates and announcements](https://www.midjourney.com/updates/announcements)
3. Midjourney Docs – [Edit Model](https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model)
4. ASCII.jp – [Midjourney Unveils 'Niji V8' Anime Image Generation AI](https://ascii.jp/en/elem/000/004/454/4454596/) (25 Nov 2026)
5. Sand AI – [MAGI-2: A 480B Frontier Video Generation Model](https://sand.ai/blog/magi-2/) (24 Nov 2026)
6. Higgsfield – [Announcing MAGI-2](https://higgsfield.ai/announcing-magi-2)
7. Higgsfield API – [MAGI-2 API reference and pricing](https://open.higgsfield.ai/models/sand/magi-2/image-to-video/api-reference)
8. Hugging Face – [inclusionAI/LingSante-3.1-flash](https://huggingface.co/inclusionAI/LingSante-3.1-flash)
9. Hugging Face – [inclusionAI/LingSante-3.1-flash-MXFP4](https://huggingface.co/inclusionAI/LingSante-3.1-flash-MXFP4)
10. Hugging Face – [inclusionAI/Ming-Image-0.2-Design](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design)
11. GitHub – [inclusionAI/Ming-Image](https://github.com/inclusionAI/Ming-Image)
12. ORIENS – [inclusionAI releases weights for Ming-Image-0.2-Design](https://ai-oriens.com/en/news/ming-image-0-2-design/) (28 Nov 2026)
13. Taan AI – [Taan.ai: Foundation music models](https://taan.ai/)
14. Taan AI – [Taan Music API v1 and TimingBench](https://taan.ai/docs/api/)
15. The Architect High Level – [Open-weight AI models and local AI: a guide](https://thearchitecthighlevel.com/2026/11/28/open-weight-ai-models-local-ai-guide/) (28 Nov 2026)
