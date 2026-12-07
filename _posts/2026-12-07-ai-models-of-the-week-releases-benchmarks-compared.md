---
layout: post
title: "AI Models of the Week: Qwen4, MiniMax M4, Gemini 4 Live, MedGemma 2 and Molmo 3 Compared"
date: 2026-12-07 07:36:46 +0100
slug: ai-models-of-the-week-releases-benchmarks-compared
excerpt: "The first week of December 2026 brought a wave of new AI models, most of them with open weights. We compare the most notable releases – Alibaba's Qwen4-35B-A3B, MiniMax M4, Google's Gemini 4 Live and MedGemma 2, Ai2's Molmo 3 and a few small on-device models – and explain which benchmark numbers come from whom."
description: "AI model releases of 30 November – 7 December 2026 compared in plain English: Qwen4-35B-A3B (Apache 2.0, 1M-token context), MiniMax M4 (2.74 trillion parameters), Gemini 4 Live, MedGemma 2, Molmo 3, MiniCPM5 and VisionPsy2 – with self-reported benchmarks clearly labelled and sources from the original model cards and company blogs."
tags: [AI, AI models, LLM, open weights, benchmarks, Qwen4, MiniMax M4, Gemini 4 Live, MedGemma 2, Molmo 3, Mixture of Experts]
image: /assets/img/2026-12-07-ai-models-week-header.jpg
image_alt: "Long rows of server racks with blinking lights in a brightly lit data centre aisle"
image_credit: "Photo: BalticServers.com, “BalticServers data center”, CC BY-SA 3.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:BalticServers_data_center.jpg (unchanged)"
image_license: "CC BY-SA 3.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/3.0/"
image_description: "A server room of the hosting company BalticServers with rows of racks. It stands symbolically for the computing infrastructure on which AI models are trained and run. It does not show any of the models, companies or data centres mentioned in this post."
audio: /assets/audio/ai-models-of-the-week-releases-benchmarks-compared.mp3
audio_voice: Andrew
audio_duration: "14:37"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 55, title: "The short version"}
  - {t: 134, title: "Key terms in plain English"}
  - {t: 225, title: "Qwen4-35B-A3B"}
  - {t: 337, title: "MiniMax M4"}
  - {t: 476, title: "Google: Gemini 4 Live for voice…"}
  - {t: 591, title: "Ai2 Molmo 3"}
  - {t: 662, title: "Small models for phones"}
  - {t: 770, title: "How to read this week's benchmark…"}
---

Some weeks in AI are quiet. The first week of December 2026 was not. Between 30 November and 7 December, dozens of new models appeared – one public tracker, LLM Reference, already lists 55 releases for December. Most of them are small or specialised. A handful are worth knowing about, and a striking number of them come with **open weights**.

In this post we pick the most notable releases, explain what each one is for, and compare the numbers. One rule applies throughout: almost every benchmark figure below was **published by the company that built the model**. We label these as company claims. Independent tests usually follow weeks later and often look less impressive.

## The short version

- **Alibaba's Qwen4-35B-A3B** (4 December) is an open-weights model under the Apache 2.0 licence with a context window of about one million tokens. According to Alibaba it can run on a single graphics card when compressed.
- **MiniMax M4** (3 December) is a very large model – 2.74 trillion parameters, 66 billion active per token. MiniMax says it leads open-weight models on 27 of 30 benchmarks. For now it is only available through a paid API; the weights are promised "soon".
- **Google** released two very different things: **Gemini 4 Live** (2 December), a faster real-time voice model, and **MedGemma 2** (3 December), an open model for healthcare developers.
- **Ai2's Molmo 3** (3 December) is an open vision model that understands depth and 3D space. Ai2 also published its training data and code.
- **Small models for phones** had a good week too: OpenBMB's MiniCPM5 and Tether's VisionPsy2.
- **Amazon Ergo** (1 December), Amazon's first open-weights model, was covered in our 4 December news roundup, so we only mention it briefly here.

## Key terms in plain English

- **Model release:** a company makes a new AI model available – through an app, a paid interface (API), or as downloadable files.
- **Open weights:** the trained model files can be downloaded and run on your own hardware. This is not the same as fully "open source": the training data and code are often not published.
- **Parameters:** the internal numbers a model learns during training. More parameters usually means more capacity, but also more computing cost.
- **Mixture of Experts (MoE):** a design where the model consists of many specialised sub-networks ("experts"), but only a few are used for each word. A model can be large in total but cheap to run. "35B-A3B" means 35 billion parameters in total, about 3 billion active.
- **Token:** a chunk of text, roughly three quarters of an English word on average.
- **Context window:** how much text (or image and video data) a model can consider at once. One million tokens is roughly several thick books.
- **Benchmark:** a standardised test set used to compare models, for example coding tasks or questions about images. Scores depend heavily on how the test is run.
- **Self-reported:** the company ran the benchmark itself. Useful as an indication, but not independently checked.
- **Quantised:** compressed to use less memory, usually with a small loss in quality.

## Qwen4-35B-A3B: a big context window for local machines

**What happened (facts):** On 4 December 2026, Alibaba's Qwen team released Qwen4-35B-A3B on Hugging Face and ModelScope under the Apache 2.0 licence, which allows commercial use under its terms. There was no separate launch blog post; the official description is the model card. Hugging Face published a day-one support post at the same time.

According to the model card, it is a "causal language model with vision encoder": it reads text, images and video and answers in text. It has 35 billion parameters with 3 billion activated per token, plus about 20 billion parameters in a special lookup table (n-gram embeddings) and a small extra module for faster text generation. The native context length is 1,048,576 tokens. Hugging Face's post describes the active count as "~3.8B" – the numbers differ slightly depending on what is counted, which is a good reminder to read the model card itself.

**What Alibaba claims:** the model outperforms its own older dense Qwen3.8-27B and matches Qwen3.8-Flash-Next "at ~1/3 the size". It "runs on a single GPU when quantized". These are company statements; we have not tested them.

**Why it matters:** a large context window on a model small enough for local use is useful for long documents, company knowledge bases and private data that should not leave the building. Day-one support in common local tools (llama.cpp, vLLM, MLX and others) makes it easy to try.

## MiniMax M4: very large, "open weights to come"

**What happened (facts):** On 3 December 2026, the Shanghai-based company MiniMax announced MiniMax M4 together with a technical report. According to MiniMax, the model has 2.74 trillion parameters in total, 66 billion active per token, and a one-million-token context window. It is natively multimodal.

At launch, M4 is available only through MiniMax's paid API and subscription plans. The official GitHub repository states: "We will release the weights soon." So for now, "open weights" is a promise, not a fact.

**What MiniMax claims:** across 30 evaluations in its report, M4 posts the highest open-weight score on 27. VentureBeat reproduced part of MiniMax's table. A few examples, all self-reported by MiniMax:

| Benchmark (what it tests) | MiniMax M4 | Claude Opus 5.5 | Gemini 4 Neon |
| --- | --- | --- | --- |
| OSWorld v2.1 (using a desktop computer) | 80.0 | 81.8 | – |
| SWE-Marathon v1.2 (long software tasks) | 44.0 | 72.5 | 58.3 |
| Finance Agent v2 (financial research) | 66.7 | 67.9 | 68.6 |

Source: MiniMax technical report as reported by VentureBeat. A dash means no value was given.

The table shows two things at once: M4 is competitive with the best closed models on some tasks, and clearly behind on others, especially long software engineering tasks. OfficeChai noted that some of the benchmarks are MiniMax's own internal tests.

**The technical angle:** MiniMax's blog says much of the work went into running the model efficiently on non-Nvidia chips, including Huawei's Ascend 950DT. A new attention method (MSA2) and a system called MFlashKV move most of the model's working memory to SSD storage during generation. MiniMax claims M4 on Huawei chips achieves three times the throughput of a competitor model on Nvidia's GB300 – a company claim based partly on third-party data.

![An older SDRAM computer memory module with black memory chips on a green circuit board](/assets/img/2026-12-07-ai-models-week-memory-module.jpg)
*Memory is a bottleneck for very large models: MiniMax says M4 moves much of its working memory to SSD storage. The photo shows an old 256 MB SDRAM module for illustration only, not hardware used by any company in this post. Photo: Rjt (Polish Wikipedia), “RAM SDRAM 256MB 133MHz SIL3246”, public domain, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:RAM_SDRAM_256MB_133MHz_SIL3246.jpg*

## Google: Gemini 4 Live for voice, MedGemma 2 for health

**Gemini 4 Live and Gemini 4 Live Translate (2 December).** These are real-time audio models – built for spoken conversations rather than typed chat. Google says Gemini 4 Live cuts the time until the first spoken answer to 0.39 seconds, more than three times faster than Gemini 3.8 Live. On Tau Voice v2, a test of completing tasks in voice conversations, Google reports 79.6%, up from 65.1% for the previous model (self-reported, at the "high thinking" setting). Gemini 4 Live Translate covers more than 70 languages; Google says it reduces the delay before translation starts from over three seconds to under two. Both are rolling out in the Gemini app, Google AI Studio and the Gemini Live API, with the translation model coming to Google Translate and Google Meet.

**MedGemma 2 (3 December).** This is an open model for developers building healthcare tools, based on Gemma 4. It comes in two sizes: a 26-billion-parameter MoE version that activates only 4 billion parameters, and a small E4B version for phones, tablets and laptops that can run fully offline. The main new feature is **tool calling**: the model can decide when it needs more information and query patient records (via the FHIR standard), search medical literature or a hospital's own guidelines and cite passages, or generate code to calculate clinical scores. Google stresses that it is designed for use under clinician oversight. Google also says the first MedGemma was downloaded more than 10 million times. Google's announcements did not include a single headline benchmark, so we do not quote one.

## Ai2 Molmo 3: open vision with a sense of space

On 3 December 2026, the Allen Institute for AI (Ai2) released **Molmo 3** in 4B and 8B sizes – together with the training data and training code. That is more open than most "open weights" releases.

Molmo 3 is a vision-language model: it looks at images and answers questions about them. Its speciality is 3D understanding – estimating how far away an object is, which way a surface faces, or finding the same point in photos taken from different angles. This matters for robotics and augmented reality.

**What Ai2 claims:** on Depth-Eval, Ai2's test for depth estimates at points in images, Molmo 3 8B scores 83.0 compared with 62.0 for Google's closed Gemini 4 Argon. Ai2 also says it outperforms closed models on predicting surface orientation and leads the open models it tested on several pointing and spatial benchmarks. Note that Depth-Eval is Ai2's own evaluation – again self-reported.

## Small models for phones: MiniCPM5 and VisionPsy2

Not every important release is huge.

- **MiniCPM5-15B-A2.5B** from OpenBMB (a collaboration between Tsinghua University's NLP lab and ModelBest) was announced on 3 December. According to a report by Crypto Briefing, it scored 11 on the independent Artificial Analysis Intelligence Index – the highest score so far for an open-weight model with fewer than 4 billion active parameters. That is far below the largest models, but leading in its size class. OpenBMB's own figures (an average of 64.4 across 36 benchmarks, and olympiad-level maths results) are self-reported.
- **VisionPsy2** from Tether AI Research (3 December) is a family of tiny vision models with 490 million and 850 million parameters, open weights under Apache 2.0. Tether says the 850M model averages 69.30 across 26 benchmarks in its in-house evaluation, ahead of several models two to five times its size. On a Galaxy S26+ smartphone, Tether reports answers in under 4 seconds with 1.2 GB of memory for the larger model.

## A brief note on Amazon Ergo

On 1 December, Amazon introduced **Ergo**, an agentic reasoning model for enterprise and coding work, released as open weights. We covered it in our 4 December roundup. Trackers list it at about 1.1 trillion parameters with 55 billion active; we did not re-verify those figures against Amazon's own page for this post.

## How to read this week's benchmark numbers

**Our assessment:** this week's releases follow three trends.

1. **Open weights are now normal at the top.** Alibaba, Google, Ai2, Amazon, OpenBMB and Tether all published downloadable models; MiniMax has promised to. The gap to the best closed models remains visible in MiniMax's own table, especially for long coding tasks.
2. **Mixture of Experts dominates.** Almost every large release uses it: big total size, small active size. When you compare models, look at both numbers – the active parameters decide speed and cost, the total decides memory needs.
3. **Specialisation beats general scores.** Voice speed (Gemini 4 Live), medical tool use (MedGemma 2) and 3D vision (Molmo 3) are not well captured by a single leaderboard number.

Practical tips when you see a benchmark chart:

- Check **who ran the test**. Company numbers are a starting point, not a verdict.
- Check whether the benchmark is **public or internal**. Internal tests cannot be reproduced.
- Check **which version and setting** was used ("high thinking", quantised or not).
- Prefer **independent leaderboards** and your own test on your own tasks.

## What we could not verify

- None of the benchmark numbers in this post have been independently reproduced by us.
- MiniMax M4's weights were not yet public when we wrote this, so its "open" status is a company promise.
- Some trackers list further releases (for example Nvidia Nemotron 4, Mistral's multimodal embedder, Black Forest Labs models). We left them out because we did not check them against original sources in time.

## Sources

- Hugging Face: [Qwen/Qwen4-35B-A3B model card](https://huggingface.co/Qwen/Qwen4-35B-A3B) (4 December 2026)
- Hugging Face Blog: [Welcome Qwen 4: Cutting-edge intelligence on-device](https://huggingface.co/blog/qwen4) (4 December 2026)
- Qwen on GitHub: [Qwen4 README](https://github.com/QwenLM/Qwen4/blob/main/README.md) and [release announcement discussion](https://github.com/AlibabaCloud-Official/Qwen4/discussions/2) (4 December 2026)
- MiniMax: [MiniMax M4: The Intelligence Frontier Under Compute Constraints](https://www.minimax.io/blog/m4) and [MiniMax-M4 on GitHub](https://github.com/MiniMax-AI/MiniMax-M4/) (3 December 2026)
- VentureBeat: [MiniMax M4 is here: a new frontier model optimized for non-Nvidia chips with open weights to come](https://venturebeat.com/ai/minimax-m4-is-here-a-new-frontier-model-optimized-for-non-nvidia-chips-with-open-weights-to-come) (3 December 2026)
- OfficeChai: [MiniMax Releases MiniMax M4, Beats Chinese Open Models On Most Benchmarks](https://officechai.com/ai/minimax-m4-benchmarks/) (background)
- Google: [Introducing Gemini 4 Live and Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) (2 December 2026)
- 9to5Google: [Google announces Gemini 4 Live](https://9to5google.com/2026/12/02/gemini-4-live/) (2 December 2026)
- Google: [Introducing MedGemma 2: our most advanced open model for healthcare](https://blog.google/innovation-and-ai/technology/health/medgemma-2/) and Google Research: [Introducing MedGemma 2](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/) (3 December 2026)
- Ai2 on Hugging Face: [Molmo 3: Bringing 3D understanding and grounding to an open vision-language model](https://huggingface.co/blog/allenai/molmo3) (3 December 2026)
- Crypto Briefing: [OpenBMB's MiniCPM5-15B-A2.5B tops small open-weight models on AI index](https://cryptobriefing.com/openbmb-minicpm5-15b-a2-5b-ai-index/) (3 December 2026)
- Tether: [Tether's 850M Vision AI Model Outscored Larger Google and Liquid AI Models in Tests](https://tether.io/news/tethers-850m-vision-ai-model-outscored-larger-google-and-liquid-ai-models-in-tests/) (3 December 2026)
- Amazon: [Introducing Amazon Ergo](https://www.aboutamazon.com/amazon-ergo) (1 December 2026)
- LLM Reference: [New AI Models – December 2026](https://www.llmreference.com/changelog/2026-12) (tracker, background)
