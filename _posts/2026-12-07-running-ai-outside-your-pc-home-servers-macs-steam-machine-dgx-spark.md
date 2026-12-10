---
layout: post
title: "Running AI Outside Your Built-In PC: Home Servers, Macs, the Steam Machine, DGX Spark, Strix Halo, Raspberry Pi and SSD Tricks Explained"
date: 2026-12-07 07:00:00 +0100
slug: running-ai-outside-your-pc-home-servers-macs-steam-machine-dgx-spark
excerpt: "You do not need a big tower PC to run AI models locally. We compare the realistic options as of December 2026 – home servers and mini PCs, Apple Silicon Macs, Valve's new Steam Machine, Nvidia DGX Spark, AMD Strix Halo boxes, external GPUs and the Raspberry Pi – and explain what MiniMax's SSD-based MFlashKV does and does not mean for home users."
description: "A plain-English guide to running AI language models away from your main computer in December 2026: why memory decides what fits, home servers and NAS boxes, MiniMax MFlashKV and SSD-based KV caches (and why the '176 times cheaper' figure is per gigabyte only), Mac Studio with unified memory and MLX, what Valve's Steam Machine actually is and whether it makes sense for AI, Nvidia DGX Spark, AMD Ryzen AI Max+ 395 (Strix Halo), external GPUs, Raspberry Pi AI HAT+ 2, Ollama, llama.cpp and LM Studio, plus privacy, power and cost trade-offs. Not purchase advice."
tags: [AI, local AI, local LLM, home server, mini PC, NAS, Apple Silicon, Mac Studio, MLX, Steam Machine, Valve, Nvidia DGX Spark, AMD Strix Halo, Ryzen AI Max+ 395, external GPU, Raspberry Pi, edge AI, MiniMax, MFlashKV, KV cache, SSD, Ollama, llama.cpp, LM Studio, privacy]
image: /assets/img/2026-12-07-ai-outside-your-pc-header.jpg
image_alt: "A Raspberry Pi 5 single-board computer on a white background, showing its green circuit board, processor, USB and network ports"
image_credit: "Photo: SimonWaldherr, “Raspberry Pi 5 SBC” (14 January 2024), CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Raspberry_Pi_5_SBC.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "CC BY 4.0"
image_license_url: "https://creativecommons.org/licenses/by/4.0/"
image_description: "A Raspberry Pi 5, a credit-card-sized single-board computer. It stands for the smallest end of the hardware range discussed in this post. The photo is not from any of the companies' press material and does not show an AI accessory."
faq:
  - question: "Can I run an AI chatbot at home without a powerful gaming PC?"
    answer: "Yes, for smaller open-weight models. Mini PCs, Macs with Apple Silicon, small AI boxes and even a Raspberry Pi with an accelerator board can run models with one to a few dozen billion parameters. Very large frontier models still need far more memory than consumer devices have."
  - question: "What matters most when choosing hardware for local AI?"
    answer: "Memory. The model's weights have to fit into fast memory – graphics memory (VRAM) on a graphics card, or unified memory on Apple Silicon, DGX Spark or Strix Halo systems. Memory bandwidth then largely decides how fast text is generated."
  - question: "Is Valve's Steam Machine a good AI computer?"
    answer: "Not really. It is a SteamOS gaming PC with a 6-core AMD Zen 4 processor, a graphics chip with 8 GB of GDDR6 memory and 16 GB of system memory. That is enough for small quantised models, but Valve makes no AI claims and the memory is far smaller than on machines built for local AI."
  - question: "Does MiniMax's MFlashKV let me run big models from my home SSD?"
    answer: "No. MFlashKV is data-centre software that moves part of the KV cache, the model's working memory for long conversations, onto NVMe SSDs. It needs Nvidia Hopper-class or newer GPUs with RDMA networking or Huawei Ascend hardware, and the open-source release contains only the transport layer."
  - question: "Is running AI locally more private?"
    answer: "Usually, because prompts and documents stay on your own hardware. It is only as private as your setup: downloaded models, plugins, web interfaces and remote access can still leak data if they are misconfigured."
  - question: "Is this article purchase advice?"
    answer: "No. It explains what the hardware categories can and cannot do, with prices and specifications as published by the makers on the dates given. Prices have changed sharply during 2026 because of memory shortages."
audio: /assets/audio/running-ai-outside-your-pc-home-servers-macs-steam-machine-dgx-spark.mp3
audio_voice: Andrew
audio_duration: "25:51"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 74, title: "The short version"}
  - {t: 187, title: "Key terms in plain English"}
  - {t: 345, title: "Home servers, NAS boxes and mini PCs"}
  - {t: 439, title: "SSDs and the KV cache"}
  - {t: 640, title: "Apple Silicon Macs"}
  - {t: 756, title: "The Valve Steam Machine"}
  - {t: 915, title: "Nvidia DGX Spark and AMD Strix Halo"}
  - {t: 1250, title: "Privacy, power and cost"}
  - {t: 1397, title: "FAQ"}
audio_de: /assets/audio/running-ai-outside-your-pc-home-servers-macs-steam-machine-dgx-spark-de.mp3
audio_de_voice: Conrad
audio_de_duration: "30:57"
audio_de_chapters:
  - {t: 0, title: "Einleitung"}
  - {t: 83, title: "Die Kurzfassung"}
  - {t: 220, title: "Fachbegriffe einfach erklärt"}
  - {t: 415, title: "Heimserver, NAS-Geräte und Mini-PCs"}
  - {t: 527, title: "SSDs und der KV-Cache"}
  - {t: 765, title: "Macs mit Apple Silicon"}
  - {t: 901, title: "Die Valve Steam Machine"}
  - {t: 1088, title: "Nvidia DGX Spark und AMD Strix Halo"}
  - {t: 1485, title: "Datenschutz, Stromverbrauch und Kosten"}
  - {t: 1666, title: "Häufige Fragen"}
---

Most people meet AI through a browser tab or an app that sends every question to a data centre. A growing number of people want to run the models themselves – for privacy, to avoid subscription costs, to experiment, or simply because they like owning their tools. But the computer under the desk is often the wrong place: a laptop has too little memory, a gaming PC is loud and power-hungry, and an office PC was never designed for AI.

This post looks at the alternatives **outside the built-in PC**: home servers and mini PCs, Apple Silicon Macs, Valve's new **Steam Machine**, Nvidia's **DGX Spark**, AMD's **Strix Halo** chips, external graphics cards and the **Raspberry Pi**. We also explain the **SSD trick** that made headlines this week with MiniMax's MFlashKV, and why it matters far more for data centres than for living rooms. Prices and specifications are given with "as of" dates; this is an explainer, not a buying guide.

*Editor's note: this post was published on 9 December 2026 and backdated to 7 December 2026 as part of a series. It may cite sources dated after its post date.*

## The short version

- **Memory decides almost everything.** A model's weights must fit into fast memory. As a rough rule, a model needs about half a gigabyte per billion parameters at 4-bit precision, plus extra for the conversation.
- **Home servers and mini PCs** can run small models on the processor alone, but slowly. A graphics card or a chip with large unified memory makes the real difference.
- **MiniMax MFlashKV (fact):** an open-source engine, released on 7 December 2026, that lets AI accelerators read and write parts of the KV cache directly on NVMe SSDs. The widely shared "176 times cheaper" figure compares **storage cost per gigabyte** (about 1.25 US dollars for SSD versus 220 for HBM in MiniMax's estimate), not the cost of running a model.
- **Apple Silicon (fact):** the Mac Studio with M5 Ultra can be configured with up to **512 GB of unified memory** and 1.2 TB/s bandwidth, according to Apple's specifications page.
- **Steam Machine (fact):** Valve's SteamOS gaming PC, released on 22 June 2026, has 16 GB DDR5 plus 8 GB of graphics memory. **Assessment:** fine for small models, not a sensible AI purchase.
- **DGX Spark and Strix Halo (fact):** compact boxes with 128 GB of memory shared by processor and graphics. Their prices rose sharply in 2026.
- **Raspberry Pi (fact):** the AI HAT+ 2 adds an accelerator with 8 GB of its own memory for very small language models, at 200 US dollars as of December 2026.

## Key terms in plain English

- **Parameters:** the numbers a model learned during training. "8B" means about eight billion of them. More parameters usually mean a more capable but larger model.
- **Quantisation:** storing each parameter with fewer bits (for example 4 instead of 16) so the model needs less memory, at some cost in quality.
- **VRAM:** the memory on a graphics card. It is very fast, but usually limited to 8 to 32 GB on consumer cards.
- **Unified memory:** one pool of memory shared by processor and graphics chip, as on Apple Silicon, DGX Spark and Strix Halo. Large models can use most of it.
- **Memory bandwidth:** how many gigabytes per second the chip can read. Generating text means reading the active weights again and again, so bandwidth largely sets the speed.
- **KV cache:** the model's working memory for the current conversation. It grows with every token and can become very large in long agent sessions.
- **Tokens per second:** the speed at which a model writes. A token is a piece of a word; ten to twenty tokens per second feels like comfortable reading speed for most people.
- **HBM:** high-bandwidth memory, the very fast and very expensive memory stacked next to data-centre AI chips.

## Why memory decides what you can run

A language model is, in practice, a very large file of numbers. To answer a question, the hardware has to stream through the relevant numbers for every token it writes. Two consequences follow.

First, **the model must fit**. An eight-billion-parameter model quantised to 4 bits needs roughly 4 to 5 GB for its weights; a 70-billion-parameter model needs roughly 35 to 40 GB. These are approximate rules of thumb, and the conversation's KV cache comes on top. If the model does not fit into fast memory, software such as llama.cpp can split it between graphics memory and normal system memory, but speed drops sharply.

Second, **bandwidth sets the pace**. A chip that reads 1,200 GB per second will, all else being equal, generate text much faster than one that reads 273 GB per second. Raw computing power matters more for the "reading" phase, when the model processes a long prompt, than for the "writing" phase.

That is why the options below differ less in their processors than in how much fast memory they offer, and at what price.

## Home servers, NAS boxes and mini PCs

The simplest option is to put a small, always-on computer somewhere in the home and talk to it over the network. Many people already have one: a NAS (network-attached storage box) for backups, an old office PC, or a mini PC.

**What works:** small models of one to eight billion parameters run on modern processors alone, especially with tools such as llama.cpp or Ollama that are optimised for CPUs. They are good enough for summaries, simple drafting, sorting e-mails or as a private search assistant over your own documents. Ollama and llama.cpp can run as background services and offer an interface that other programs on the network can call.

**What does not work well:** anything larger. Without a graphics chip or a large unified memory pool, generation slows to a few tokens per second or less once models grow beyond about ten billion parameters. Many NAS boxes use low-power processors and little memory, because their job is storing files, not computing.

**Assessment:** a home server is a good place to *host* the AI service, the web interface and your document index, even when the heavy model runs elsewhere – or when you accept a small model. It is also the natural place to run local tool connectors, such as the MCP servers we have covered in earlier posts, that let AI assistants work with files and programs on your network.

## SSDs and the KV cache: what MiniMax's MFlashKV really does

On **7 December 2026**, Chinese AI company MiniMax open-sourced **MFlashKV**, which it describes as "a high-performance infrastructure module that powers MiniMax M4, enabling accelerators to directly issue asynchronous reads and writes of KV cache blocks on remote NVMe SSDs" ([MiniMax](https://www.minimax.io/blog/mflashkv-open)). The code is MIT-licensed and accompanied by a research paper.

**The idea in plain words:** in long agent sessions the KV cache grows huge and fills the expensive HBM next to the AI chips. MiniMax's model is trained to decide, two layers in advance, which cache blocks it will need. That gives the system time to fetch those blocks from a pool of SSDs while the chip keeps computing. Each missing block is one 4 KiB read from the SSD.

**The figures (fact, as reported):** TechNode reports MiniMax's estimate of about 1.25 US dollars per gigabyte for SSD storage versus 220 US dollars for HBM, "a roughly 99.4% reduction in unit storage cost" ([TechNode](https://technode.com/2026/12/08/minimax-open-sources-mflashkv-shifting-ai-inference-cache-from-hbm-to-ssds/)). That ratio is where the viral "176 times cheaper" headline comes from. In a replay test with 768 simultaneous sessions, the SSD-backed setup reached 99.3% of the throughput of an all-HBM setup, with the same median time of 14.2 milliseconds per output token.

**The caveats (fact, as reported):**

- The "176 times" figure is **per gigabyte of storage only**. As TechRadar points out, HBM still holds the model weights, the index and the "hot" cache blocks, "so a per-GB price ratio is not a system saving" ([TechRadar](https://www.techradar.com/pro/ssd-backed-kv-matched-all-hbm-chinas-minimax-open-sources-the-flash-engine-behind-its-2-74-trillion-parameter-m4-but-the-speed-match-comes-with-an-hbm-caveat-in-tow)).
- The 768-session result was measured at a load where the cache **still fitted into HBM**. The more interesting result comes at higher loads: according to the paper, at 1,152 sessions the all-HBM baseline collapsed because evicted histories had to be recomputed, while MFlashKV kept scaling.
- The engine needs **data-centre hardware**: according to TechRadar, a Hopper-generation Nvidia GPU or newer with RDMA networking, or Huawei's Ascend 950. A kernel module takes exclusive control of the SSD, and the README warns that raw writes can leave a filesystem unmountable.
- The public repository contains the **transport layer only**, not the cache planner or the trained model whose results the paper reports. No independent replication had been published when we checked, and the paper does not report SSD wear.

![A Samsung 980 Pro M.2 NVMe solid-state drive with a black circuit board and printed label, photographed from above on a white background](/assets/img/2026-12-07-ai-outside-your-pc-ssd.jpg)

*Photo: D-Kuru, “Samsung 980 PRO PCIe 4.0 NVMe SSD 1TB-top PNr°0915” (26 March 2022), CC BY-SA 4.0 ([licence](https://creativecommons.org/licenses/by-sa/4.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Samsung_980_PRO_PCIe_4.0_NVMe_SSD_1TB-top_PNr%C2%B00915.jpg). Scaled to 1,920 px width, otherwise unchanged. A consumer M.2 SSD of the gumstick format found in most modern PCs; MFlashKV targets dedicated data-centre drives, not boot drives like this one.*

**What it means at home (assessment):** nothing directly, for now. The broader idea – using cheap flash storage to stretch expensive fast memory – does exist in consumer tools in simpler forms: llama.cpp can memory-map model files from disk and keep only part of the model in RAM, at a large speed penalty. MFlashKV shows that the trade-off can be made much smarter when the model itself is trained for it. Whether such co-design reaches open-weight models for home use is an open question.

## Apple Silicon Macs: unified memory and MLX

Apple's M-series chips put the processor, the graphics and the memory into one package. The graphics part can use most of the unified memory, which is why Macs became popular for local AI long before Apple marketed them that way.

**The current top end (fact, Apple's specifications page, checked December 2026):** the Mac Studio starts at 2,499 US dollars with an M5 Max chip and 36 GB of unified memory, configurable up to 128 GB, with 460 or 614 GB per second of memory bandwidth depending on the chip. The M5 Ultra model starts at 5,499 US dollars with 96 GB and can be configured with 256 or 512 GB; Apple lists 1.2 TB per second of bandwidth ([Apple](https://www.apple.com/mac-studio/specs/)).

**The software:** **MLX** is Apple's open-source array framework for machine learning on Apple Silicon. In an October 2026 research post, Apple reported running an open-weight model with about 816 billion parameters across four Mac Studios connected over Thunderbolt, at "over 36 tokens per second", and showed that a single 512 GB Mac Studio fits a 128-billion-parameter model at a 65,536-token context ([Apple Machine Learning Research](https://machinelearning.apple.com/research/mlx-distributed-inference)). These are Apple's own measurements.

**Caveats:** macOS does not give the graphics part all the memory by default; independent guides put the default share at roughly three quarters, adjustable by the user. Macs are also strongest at running models; for training and for software written only for Nvidia's CUDA platform they remain second choice.

![A silver Apple Mac Studio, a compact square aluminium desktop computer, photographed from the front against a white background](/assets/img/2026-12-07-ai-outside-your-pc-mac-studio.jpg)

*Photo: Yasu, “Mac Studio (2022) front” (30 March 2022), CC BY-SA 3.0 ([licence](https://creativecommons.org/licenses/by-sa/3.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Mac_Studio_(2022)_front.jpg). Scaled to 1,920 px width, otherwise unchanged. The photo shows the first Mac Studio from 2022; the current M5 models look similar from the outside.*

## The Valve Steam Machine: what it actually is

The "Steam box" is often mentioned in forum threads about cheap AI computers, so it is worth being precise. **Valve's Steam Machine** is a compact living-room gaming PC that runs **SteamOS**, Valve's Linux-based operating system. It was announced in November 2025 and released on **22 June 2026**. It is not the Steam Deck handheld, and it is not the third-party "Steam Machines" that several PC makers sold around 2015.

**Specifications (fact, as published by Valve and reported by Polygon and GameSpot):**

- Processor: semi-custom AMD Zen 4, 6 cores and 12 threads, up to 4.8 GHz, 30 W.
- Graphics: semi-custom AMD RDNA 3 with 28 compute units, 110 W, with **8 GB of GDDR6** graphics memory.
- System memory: **16 GB of DDR5**.
- Storage: 512 GB or 2 TB NVMe SSD plus a microSD slot.
- Size: about 152 mm tall, 162 mm deep and 156 mm wide.

**Price (fact, Steam store, checked December 2026):** 1,049 US dollars for the 512 GB model and 1,349 US dollars for the 2 TB model, or 1,128 and 1,428 US dollars with a controller ([Polygon](https://www.polygon.com/steam-machine-build-parts-steamos-amd-nvidia-hardware-specs/), [GameSpot](https://www.gamespot.com/articles/steam-machine-price-and-release-date-officially-confirmed-by-valve/)).

**Is it sensible for AI? (assessment)** Plainly: not as an AI purchase. Eight gigabytes of graphics memory is enough for small quantised models of up to about eight billion parameters, and SteamOS has a desktop mode in which Linux AI tools can be installed. But the memory is a fraction of what machines built for local AI offer, the graphics memory cannot be upgraded, and Valve makes no AI claims for the device. A community benchmark reported about 18 tokens per second for a compressed mixture-of-experts model on a Steam Machine, but with system memory upgraded to 32 GB and without independent replication ([remio](https://www.remio.ai/post/qwen3-8-steam-machine-benchmark-reports-18-tokens-per-second-with-8-gb-vram)). If you already own one for games, it can run a small local assistant on the side. Buying one for AI makes little sense: Valve itself points out in its FAQ that SteamOS can run on self-built PCs, and for AI the same budget is better spent on hardware chosen for memory.

## Nvidia DGX Spark and AMD Strix Halo: the new AI mini-boxes

Two product families now target exactly the gap between gaming PCs and data-centre servers: small boxes with a large pool of shared memory.

**Nvidia DGX Spark (fact, Nvidia):** built around the GB10 Grace Blackwell chip with a 20-core Arm processor, up to 128 GB of unified LPDDR5x memory, 273 GB per second of bandwidth, a 240 W power supply and a ConnectX-7 network card for linking up to four units. Nvidia says one 128 GB unit can run inference on models of up to about 200 billion parameters ([Nvidia](https://www.nvidia.com/en-us/products/workstations/dgx-spark/)). Its US list price has risen from 3,999 US dollars at launch in October 2025 to 4,699 US dollars in February 2026 because of memory shortages ([Tom's Hardware](https://www.tomshardware.com/desktops/mini-pcs/nvidia-dgx-spark-gets-18-percent-price-increase-as-memory-shortages-bite-founders-edition-now-usd4-699-up-from-usd3-999)); Nvidia's US marketplace listed it at 6,950 US dollars when we checked in December 2026 ([Nvidia Marketplace](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/)). A 64 GB version is offered only through partner manufacturers.

**AMD Ryzen AI Max+ 395, code-named Strix Halo (fact, Framework):** a laptop-class chip with 16 processor cores and Radeon 8060S graphics with 40 compute units, paired with up to 128 GB of LPDDR5x-8000 memory. The Framework Desktop, one of several mini PCs using it, was listed at 3,449 US dollars for the 128 GB DIY edition (without SSD and operating system, as a pre-order) when we checked, in a 4.5-litre case with a 400 W power supply ([Framework](https://frame.work/products/desktop-diy-amd-aimax300/comparison)). Reviewers report that up to about 96 GB can be assigned to the graphics part.

**Assessment:** both families make 70-billion-parameter models and large mixture-of-experts models practical on a desk, at speeds that are usable rather than fast. DGX Spark's advantage is Nvidia's CUDA software ecosystem; Strix Halo is cheaper and also works as a normal Windows or Linux PC. Neither is as fast at generating text as a Mac Studio with M5 Ultra, whose bandwidth is several times higher, but both cost less than the high-memory Mac configurations.

## External graphics cards

If you have a laptop or mini PC with Thunderbolt or an OCuLink port, an **external GPU enclosure** can add a desktop graphics card. For AI this works better than many expect: the connection is slower than a slot inside a PC, which mainly slows down loading the model and any work that splits a model between the card and system memory. Once a model sits entirely in the card's VRAM, generation speed is close to that of the same card inside a desktop.

**Assessment:** a sensible way to reuse a laptop as an AI machine, provided the model fits into the card's memory. The total cost of enclosure, power supply and card often approaches that of a small desktop.

## Raspberry Pi and edge devices

At the other end of the scale sits the **Raspberry Pi 5**, from 45 US dollars for the board itself. On its own it runs only tiny models slowly. The **Raspberry Pi AI HAT+ 2**, announced in early 2026, adds a Hailo-10H accelerator rated at 40 TOPS at 4-bit precision and, unlike its predecessor, **8 GB of dedicated memory** for generative AI. At launch Raspberry Pi listed models with 1 to 1.5 billion parameters, such as Llama 3.2 1B and Qwen2.5-Coder 1.5B, running through a Hailo version of Ollama ([Raspberry Pi](https://www.raspberrypi.com/news/introducing-the-raspberry-pi-ai-hat-plus-2-generative-ai-on-raspberry-pi-5/)). The product page listed it at 200 US dollars in December 2026 ([Raspberry Pi](https://www.raspberrypi.com/products/ai-hat-plus-2/)).

**Assessment:** not a chatbot replacement, but useful for fixed tasks that must work offline and use very little power: voice commands, camera scene descriptions, sorting sensor data, or a simple local assistant in a workshop.

## The software layer: Ollama, llama.cpp and LM Studio

Hardware is only half the story. Three tools dominate home use:

- **llama.cpp** is the open-source engine (MIT licence) underneath much of the local-AI world. It runs quantised models on processors, Nvidia, AMD and Apple graphics, and can split a model between graphics memory and system memory.
- **Ollama** (MIT licence) wraps such engines in a simple command-line tool and background service, with a local interface that other applications can call. It is the usual choice for home servers.
- **LM Studio** is a free desktop application with a graphical interface for downloading and chatting with models, including MLX models on Macs. The application itself is proprietary; its command-line tool and developer kits are MIT-licensed.

On Macs, **MLX** and tools built on it are the fastest route. For data-centre-style serving of many users at once, projects such as vLLM and SGLang exist, but they are rarely needed at home.

## Privacy, power and cost

**Privacy (assessment):** local inference keeps prompts and documents on your own hardware, which is the main reason many people bother. But it is only as private as the setup. A web interface exposed to the internet without a password, a model downloaded from an unknown source, or a plugin that calls an external service can undo the benefit. Keep the AI service inside your home network, use a VPN for remote access, and treat downloaded models and tool connectors like any other software.

**Power (fact and arithmetic):** the makers' power figures give an idea of the range: a 240 W power supply for DGX Spark, a 400 W supply in the Framework Desktop, 110 W for the Steam Machine's graphics alone, and single-digit watts for a Raspberry Pi in light use. A device that draws 100 W around the clock uses 2.4 kWh per day, or about 876 kWh per year. Real consumption at idle is usually much lower than the power supply rating, so measure your own device with a plug-in meter before drawing conclusions.

**Cost (assessment):** a local machine only saves money if you use it a lot, and 2026 has made the calculation harder: memory shortages pushed up the prices of DGX Spark, high-memory Macs and Strix Halo systems during the year. For occasional use, a cloud subscription or pay-per-use API is often cheaper. For heavy, private, always-on use – an agent that reads your documents all day, or a small office that cannot send client data to the cloud – local hardware can pay off.

## Facts versus predictions

- **Facts:** the specifications and prices above, as published by Apple, Nvidia, Framework, Valve and Raspberry Pi on the dates given; MiniMax's release of MFlashKV and its published benchmark figures.
- **Assessments:** our judgements on which hardware suits which use, and that the Steam Machine is not a sensible AI purchase.
- **Predictions (ours):** we expect more consumer tools to borrow the "fast memory plus cheap flash" idea in simplified form during 2027, and we expect memory prices, not chip speed, to remain the main factor in what local AI costs.

## FAQ

**Can I run an AI chatbot at home without a powerful gaming PC?**
Yes, for smaller open-weight models. Mini PCs, Macs, small AI boxes and even a Raspberry Pi with an accelerator can run models with one to a few dozen billion parameters. The largest frontier models still need far more memory than consumer devices offer.

**What matters most when choosing hardware for local AI?**
Memory capacity first, memory bandwidth second. The model has to fit into fast memory, and bandwidth then largely decides how fast it writes.

**Is Valve's Steam Machine a good AI computer?**
Not really. It is a gaming PC with 8 GB of graphics memory and 16 GB of system memory. It can run small models, but machines designed for local AI offer many times more memory.

**Does MFlashKV let me run big models from my home SSD?**
No. It is data-centre software that needs specialised GPUs and networking, and the open-source release contains only the transport layer.

**Is running AI locally more private?**
Usually, because your data stays on your hardware, but only if the service, the downloaded models and any remote access are set up carefully.

**Is this purchase advice?**
No. Prices and availability change quickly; check the makers' pages yourself.

## What we could not verify

- **Independent MFlashKV benchmarks.** All performance figures come from MiniMax's own testbed; we found no independent replication. The SSD wear question remains open.
- **The basis of MiniMax's cost estimates.** The per-gigabyte prices for HBM, DRAM and SSD were published without a derivation.
- **European prices.** We give US list prices from the makers' US pages. European prices, including VAT, differ and were not checked for every product.
- **The Steam Machine AI benchmark.** The 18 tokens-per-second figure comes from a single community report on a machine with upgraded memory.
- **Exact power draw under AI load.** Makers publish power supply ratings, not measured consumption during inference; we did not measure the devices ourselves.
- **Usable graphics memory on Strix Halo and Macs.** The shares given come from reviewers and guides and can change with drivers and operating-system updates.

## Sources

- MiniMax: [MiniMax Open-Sources MFlashKV: Chinese-Made SSDs Cut KV Cache Costs by About 99%](https://www.minimax.io/blog/mflashkv-open) (7 December 2026), [GitHub: MiniMax-AI/MFlashKV](https://github.com/MiniMax-AI/MFlashKV), [paper on arXiv](https://arxiv.org/abs/2612.09588v1)
- TechNode: [MiniMax open-sources MFlashKV, shifting AI inference cache from HBM to SSDs](https://technode.com/2026/12/08/minimax-open-sources-mflashkv-shifting-ai-inference-cache-from-hbm-to-ssds/) (8 December 2026)
- TechRadar: ['SSD-backed KV matched all-HBM': China's MiniMax open-sources the flash engine behind its M4 …](https://www.techradar.com/pro/ssd-backed-kv-matched-all-hbm-chinas-minimax-open-sources-the-flash-engine-behind-its-2-74-trillion-parameter-m4-but-the-speed-match-comes-with-an-hbm-caveat-in-tow) (9 December 2026)
- Apple: [Mac Studio – Technical Specifications](https://www.apple.com/mac-studio/specs/); Apple Machine Learning Research: [Local and Distributed Large LLM Inference with MLX and RDMA on Mac Studio](https://machinelearning.apple.com/research/mlx-distributed-inference) (15 October 2026)
- Valve: [Steam Machine (Steamworks documentation)](https://partner.steamgames.com/doc/steamhardware/steammachine); Polygon: [You can build a Steam Machine instead of buying one, admits Valve](https://www.polygon.com/steam-machine-build-parts-steamos-amd-nvidia-hardware-specs/); GameSpot: [Steam Machine price and release date](https://www.gamespot.com/articles/steam-machine-price-and-release-date-officially-confirmed-by-valve/); Tom's Hardware: [Valve Steam Machine review](https://www.tomshardware.com/video-games/console-gaming/valve-steam-machine-review)
- remio: [Qwen3.8 Steam Machine Benchmark Reports 18 Tokens per Second With 8 GB VRAM](https://www.remio.ai/post/qwen3-8-steam-machine-benchmark-reports-18-tokens-per-second-with-8-gb-vram) (community report)
- Nvidia: [DGX Spark product page](https://www.nvidia.com/en-us/products/workstations/dgx-spark/), [Nvidia Marketplace – Personal AI Supercomputers](https://marketplace.nvidia.com/en-us/enterprise/personal-ai-supercomputers/); Tom's Hardware: [Nvidia DGX Spark gets $700 price hike as memory shortages bite](https://www.tomshardware.com/desktops/mini-pcs/nvidia-dgx-spark-gets-18-percent-price-increase-as-memory-shortages-bite-founders-edition-now-usd4-699-up-from-usd3-999)
- Framework: [Framework Desktop (AMD Ryzen AI Max 300 Series) comparison](https://frame.work/products/desktop-diy-amd-aimax300/comparison)
- Raspberry Pi: [Introducing the Raspberry Pi AI HAT+ 2](https://www.raspberrypi.com/news/introducing-the-raspberry-pi-ai-hat-plus-2-generative-ai-on-raspberry-pi-5/), [AI HAT+ 2 product page](https://www.raspberrypi.com/products/ai-hat-plus-2/)
- Software: [llama.cpp licence](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE), [Ollama licence](https://github.com/ollama/ollama/blob/master/LICENSE), [LM Studio lms licence](https://github.com/lmstudio-ai/lms/blob/main/LICENSE)
