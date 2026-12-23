---
layout: post
title: "AI Designing Chips in China: MiniMax's M4 Accelerator, Four Domestic EDA Deals, and the Real Gap to Commercial Silicon"
date: 2026-12-23 17:40:00 +0100
slug: ai-chip-design-china-minimax-m4-domestic-eda-partnerships
excerpt: "On December 22, 2026, Shanghai AI lab MiniMax signed partnerships with four leading Chinese chip-design software firms—Empyrean, Primarius, Giga Design Automation, and Xpeedic—and unveiled a 4.275-million-gate sparse-attention accelerator designed by its M4 model. Here is what is verified, why EDA is China's sharpest chokepoint, and how far an FPGA prototype sits from a taped-out commercial chip."
description: "A sourced deep dive into MiniMax's December 22, 2026 strategic partnerships with four Chinese EDA vendors (Empyrean Technology, Primarius Technologies, Giga Design Automation, and Xpeedic) and the National Center of Technology Innovation for EDA: M4's 55-nanometre sparse-attention accelerator benchmarks, Analog Design Bench, US export-control pressure on Synopsys and Cadence, comparison with OpenAI's GPT-Ada and Western AI-EDA tools, and the engineering gap between FPGA verification and commercial ASIC tape-out."
tags: [China, AI, chip design, EDA, MiniMax, M4, Empyrean Technology, Primarius Technologies, Giga Design Automation, Xpeedic, FPGA, ASIC, Synopsys, Cadence, Siemens EDA, export controls, semiconductors, sparse attention, GPT-Ada]
image: /assets/img/2026-12-23-minimax-eda-header.jpg
image_alt: "Super-macro photograph of a silicon microchip die showing intricate integrated circuit structures and fine silver bond wires"
image_credit: "Photo: Zephyris, “EPROM Microchip SuperMacro”, CC BY-SA 3.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:EPROM_Microchip_SuperMacro.jpg (scaled to 1,920 px width and re-encoded as JPEG)"
image_license: "CC BY-SA 3.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/3.0/"
image_description: "A macro photograph of an exposed silicon microchip die and its connecting wire bonds. The image illustrates integrated-circuit hardware and is not a photograph of MiniMax's M4 accelerator prototype."
faq:
  - question: "Which four Chinese EDA companies partnered with MiniMax on December 22, 2026?"
    answer: "MiniMax signed strategic partnerships with Empyrean Technology (华大九天, chip-design AI agents), Primarius Technologies (概伦电子, analog chip design), Giga Design Automation (鸿芯微纳, digital chip design), and Xpeedic (芯和半导体, advanced chip packaging), alongside the National Center of Technology Innovation for EDA led by Southeast University."
  - question: "What did MiniMax's M4 model actually design?"
    answer: "Working with Empyrean Technology and the ChipGPT team at the Institute of Computing Technology, Chinese Academy of Sciences, MiniMax says M4 used seven domestic EDA tools to complete an RTL-to-physical-layout design for a 55-nanometre sparse-attention (MSA) AI accelerator with about 4.275 million logic gates across 12.05 mm² (7.406 million total equivalent gates including 184 memory macros)."
  - question: "Has MiniMax's 7.86-times energy efficiency claim been independently verified?"
    answer: "No. The claim—up to 7.86 times the energy efficiency of an NVIDIA RTX PRO 6000 Blackwell CUDA implementation at a 32,000-token context and equal latency—is a company-reported evaluation by the project team on a specific sparse-attention workload and prototype configuration, and has not been independently audited."
  - question: "What is the difference between FPGA verification and a commercial ASIC tape-out?"
    answer: "FPGA verification emulates digital logic on a reconfigurable chip to confirm functional correctness—here across 49.2 million test stimuli at 100 MHz. A commercial ASIC tape-out requires sending physical photomask layouts to a semiconductor foundry after passing strict sign-off checks for parasitics, timing, power drop, thermal limits, and manufacturing yield, which are vastly harder at leading-edge nodes such as 5 nm or 3 nm than at 55 nm."
  - question: "Why is EDA software such a critical chokepoint for China's chip industry?"
    answer: "Three Western-aligned vendors—Synopsys, Cadence Design Systems, and Siemens EDA—control roughly 70 to 80 percent of the global EDA market and over 70 percent of China's domestic market. Although Washington lifted its May 2025 EDA curbs in July 2025, renewed US export legislation in December 2026 underscored the ongoing risk of sudden licence restrictions."
  - question: "Will frontier AI models replace EDA software companies?"
    answer: "Unlikely in the foreseeable future. MiniMax itself concluded after months of closed-loop testing that the cheaper AI generation becomes, the more valuable deterministic EDA verification becomes, because chip designs must still pass strict physical simulation and foundry sign-off."
audio: /assets/audio/ai-chip-design-china-minimax-m4-domestic-eda-partnerships.mp3
audio_voice: Andrew
audio_duration: "29:33"
audio_chapters:
  - {t: 0, title: "The short version"}
  - {t: 121, title: "What MiniMax announced on December 22"}
  - {t: 346, title: "Inside the M4 sparse attention…"}
  - {t: 615, title: "Benchmarks, reinforcement learning and…"}
  - {t: 948, title: "Why EDA is China's most sensitive chip…"}
  - {t: 1174, title: "How China's AI chip design push…"}
  - {t: 1401, title: "From FPGA prototype to commercial…"}
  - {t: 1622, title: "What this means for 2027"}
audio_de: /assets/audio/ai-chip-design-china-minimax-m4-domestic-eda-partnerships-de.mp3
audio_de_voice: Conrad
audio_de_duration: "29:19"
audio_de_chapters:
  - {t: 0, title: "Die Kurzfassung"}
  - {t: 152, title: "Was MiniMax am 22"}
  - {t: 419, title: "Im Inneren des M4-Beschleunigers für…"}
  - {t: 712, title: "Benchmarks, bestärkendes Lernen und…"}
  - {t: 1066, title: "Warum EDA Chinas empfindlichster…"}
  - {t: 1266, title: "Wie Chinas KI-Chipdesign im Vergleich…"}
  - {t: 1462, title: "Vom FPGA-Prototyp zum kommerziellen Chip"}
  - {t: 1639, title: "Was das für 2027 bedeutet"}
---

## The short version

On December 22, 2026, Shanghai-based AI developer **MiniMax** (Hong Kong: 00100.HK) announced strategic partnerships with four major Chinese **electronic design automation (EDA)** companies—**Empyrean Technology** (华大九天), **Primarius Technologies** (概伦电子), **Giga Design Automation** (鸿芯微纳), and **Xpeedic** (芯和半导体)—alongside the **National Center of Technology Innovation for EDA** (国家集成电路设计自动化技术创新中心), led by Southeast University.

Alongside those agreements, MiniMax disclosed a technical milestone: working with Empyrean Technology and the **ChipGPT** team at the Institute of Computing Technology, Chinese Academy of Sciences (ICT, CAS), its flagship **M4** model drove seven domestic EDA tools through a full digital design flow—from register-transfer level (RTL) code to physical layout—for a **sparse-attention AI accelerator**. According to MiniMax, the 55-nanometre design integrates about **4.275 million logic gates** across **12.05 mm²**, passed **49.2 million test stimuli** bit-for-bit on two field-programmable gate array (FPGA) platforms, and reached up to **7.86 times** the energy efficiency of an **NVIDIA RTX PRO 6000 Blackwell** CUDA implementation at equal latency on a 32,000-token sparse-attention workload.

Those benchmarks are company-reported and have not been independently audited. Even at face value, an FPGA-verified 55-nanometre accelerator block remains far from a taped-out, leading-edge commercial chip. Still, the partnerships signal a notable strategic shift: Chinese frontier AI labs and domestic chip-software firms are co-training directly on each other's workflows to counter US export-control pressure on Western EDA tools.

## What MiniMax announced on December 22

MiniMax's December 22 announcement stands out in China's semiconductor industry because it connects a single frontier-model developer simultaneously across all four core pillars of chip-design software: AI agent orchestration, analog design, digital implementation, and advanced packaging. Senior executives from all four vendors attended the signing ceremony—**Wu Lifeng**, Deputy General Manager of Empyrean Technology; **Dan Shengzhao**, Senior Vice President of Primarius Technologies; **Wang Yucheng**, Senior Vice President and Chief Technology Officer of Giga Design Automation; and **Dai Wenliang**, President of Xpeedic—according to MiniMax's research blog and Chinese trade reports.

Each partner covers a distinct slice of the chip-design stack:

- **Empyrean Technology (华大九天, Shenzhen: 301269.SZ):** China's largest domestic EDA supplier will jointly develop **chip-design AI agents** with MiniMax, pairing Empyrean's full-flow tools and engineering know-how with M4's planning and reasoning. The goal is letting agents plan tasks, invoke multiple tools in sequence, and iterate from verification reports. MiniMax says it has already integrated more than ten domestic EDA tools into its reinforcement-learning environment with Empyrean's support.
- **Primarius Technologies (概伦电子, Shanghai STAR: 688206.SH):** The partners will collaborate on **analog chip design**, leveraging Primarius's transistor device modelling, high-precision SPICE simulation, and analog platforms. Planned work includes using large models to analyze simulation outputs, optimize circuit parameters, and—together with foundries—explore AI-assisted design-technology co-optimization and manufacturing yield improvement.
- **Giga Design Automation (鸿芯微纳, Shenzhen):** Occasionally confused in brief summaries with other listed Chinese EDA firms, Shenzhen-based Giga Design Automation focuses on **digital chip implementation**. Its work with MiniMax spans logic synthesis, placement and routing, and timing and power sign-off, aiming to balance **power, performance, and area (PPA)** across stages. Giga Design Automation is also developing its own language-model optimization platform to shift digital toolchains from manual operation toward higher autonomy.
- **Xpeedic (芯和半导体, Shanghai):** Specializing in electromagnetic solvers, radio-frequency simulation, and **advanced packaging**, Xpeedic will begin with structured tasks—component package libraries, schematic symbol libraries, data organization, and automated validation—before expanding into package layout and routing, signal integrity, power integrity, power-delivery networks, thermal analysis, and system-level multiphysics simulation for chiplets and stacked chips.

Joining the four companies is the **National Center of Technology Innovation for EDA**, led by **Southeast University**. According to Chinese semiconductor outlet ICViews and Sina Finance, the national centre provides a shared testbed and standards forum covering foundational EDA technologies, next-generation intelligent EDA, advanced-node tools, and talent training.

Financial terms and commercial schedules were not disclosed. Yet the logic of the coalition is clear: no single Chinese EDA vendor matches the full end-to-end suite of Synopsys or Cadence, so uniting four domestic specialists around a shared AI agent layer is China's most practical route toward a cohesive home-grown toolchain.

## Inside the M4 sparse attention accelerator

To show that its partnerships rest on working engineering rather than intent alone, MiniMax's **10x Team** published detailed technical results from an internal hardware project: designing a dedicated accelerator for **MSA**, MiniMax's **sparse-attention** algorithm.

In standard transformer models, attention compares every token in a prompt against every other token, causing compute and memory demands to surge as context windows reach hundreds of thousands or millions of tokens. Sparse attention trims that load by selecting only the most relevant token blocks. MiniMax says MSA cuts attention computation by a factor of **28.4** on a **109-billion-parameter** model at a **1-million-token** context. Because sparse attention relies on irregular memory accesses and dynamic block-selection scheduling, however, it runs inefficiently on general-purpose graphics processing units (GPUs) optimized for dense matrix multiplication. Turning algorithmic savings into real energy savings therefore requires specialized hardware.

Working with Empyrean Technology and the **ChipGPT** team at the **Institute of Computing Technology, Chinese Academy of Sciences (ICT, CAS)**, MiniMax integrated **seven Chinese-developed EDA tools** into M4's training environment, covering simulation, logic synthesis, placement and routing, timing analysis, and physical verification. Training progressed from individual tools to multi-tool coordination and finally full-flow autonomy.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-minimax-eda-eda-tool.jpg" alt="Screenshot of open-source electronic design automation software showing schematic capture and layout verification windows"><figcaption>Schematic capture and layout verification windows in an electronic design automation suite. MiniMax integrated more than ten domestic Chinese EDA tools—seven for the digital flow—into its M4 reinforcement-learning environment. Photo: Peter Clifton, “Gschem and gerbv”, CC BY 3.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Gschem_and_gerbv.jpg.</figcaption></figure>

For the MSA accelerator, the ICT, CAS ChipGPT team led architectural exploration, performance evaluation, and translation of the algorithm into a hardware specification. MiniMax supplied M4 with the MSA paper and that specification. Using MiniMax Code, M4 wrote the **register-transfer level (RTL)** hardware code—which defines how data moves between registers and logic blocks on each clock cycle—and test benches, invoked the seven EDA tools autonomously, and refined the design from verification and timing reports.

The design targeted **Zhejiang ICsprout's 55-nanometre CMOS** process engineering design kit (ePDK) and an open-source standard cell library. According to MiniMax, the completed layout reached:

- **Logic gates:** approximately **4.275 million**
- **Standard cells:** **2.127 million**
- **Memory macros:** **184**
- **Total equivalent gates (including memory macros):** **7.406 million**
- **Chip layout area:** **12.05 mm²**
- **Utilization:** **72.35 percent**
- **Estimated power:** **308 milliwatts** at **1.2 volts** and **100 megahertz**

The team validated the hardware on two **field-programmable gate array (FPGA)** platforms, including **HyperS2C's VeriTiger-QV19P**. Running at **100 megahertz**, the accelerator passed **49.2 million sets of test stimuli** with bit-for-bit identical outputs, executing a single attention layer at a **32,000-token** context in **136 microseconds**.

To test practical utility, the team paired the FPGA prototype with a GPU during live inference on MiniMax's **H3** video model, letting the FPGA handle part of the attention computation while the GPU handled the rest. Together they generated a **960 by 544 pixel** video lasting about **5.17 seconds** with stereo audio.

According to the project team's evaluation, at a **32,000-token** context and equal latency constraint, the MSA accelerator achieved up to **7.86 times** the energy efficiency of a CUDA implementation measured on an **NVIDIA RTX PRO 6000 Blackwell** GPU. MiniMax explicitly noted the scope of that claim: it reflects one specific sparse-attention workload, latency target, 55-nanometre library, and prototype setup, and has not been independently audited.

## Benchmarks, reinforcement learning and analog circuit conversion

A central argument in MiniMax's technical post is why software coding leaderboards fail to predict chip-design competence. Ordinary software often only needs to pass unit tests. Silicon circuits must simultaneously obey device physics, layout rules, and competing electrical targets—gain, bandwidth, noise, stability, and power—across **process, voltage, and temperature (PVT) corners**, ensuring the chip still operates when manufacturing tolerances shift, voltage sags, or temperatures swing.

MiniMax found that models with identical scores on software benchmarks such as **DeepSWE** could differ by **nearly 30 percentage points** on analog circuit pass rates, while public digital RTL benchmarks suffered from incomplete specifications, weak test suites, and data contamination.

To build a cleaner yardstick, MiniMax's 10x Team collaborated with **12 academic institutions** in China and abroad on **Analog Design Bench** (published at chipfirstexam.ai, with a paper accepted at **ICLR 2027**). The benchmark contains **50 original problems** across six circuit families: power management, operational amplifiers and operational transconductance amplifiers, signal chains, data conversion, radio-frequency and high-speed circuits, and interface drivers. Tasks range from a five-transistor amplifier to a 6-bit, 100-megasample-per-second asynchronous analog-to-digital converter, a 28-gigabit-per-second current-mode logic driver, and a 2.4-gigahertz low-noise amplifier, with the hardest problems enforcing over **2,000 electrical checks** across PVT corners and Monte Carlo mismatch simulations.

Agents iterate autonomously for hours inside a dual-sandbox environment using the open-source **SKY130** (130-nanometre) process kit and **ngspice** simulator. They submit only a plain SPICE netlist to a hidden verifier; idealized shortcuts are banned, and credit requires passing every check.

Progress accelerated sharply once verifiable grading existed. When the 50 problems were built between June and August 2026, the top model globally scored **78.0 percent** while many scored 10 to 30 percent; four months later, frontier models hit **100 percent**, prompting MiniMax to prepare a harder edition. Inside MiniMax's own lineup—where circuit engineering became one of **28 specialized reinforcement-learning tracks**—single-attempt pass rates jumped from **6.0 percent** on **M3** in June 2026, to **24.0 percent** on **M3.1-Flash** in October, to **88.7 percent** on **M4** in December. Chinese trade reports also cite **94.3** for M4 on **Razavi-Bench**, which MiniMax says ranks first among Chinese and open-weight models tested.

From more than **3,600 hour-scale simulation runs**, MiniMax reported three broader lessons:

1. **Multi-constraint physics, not syntax, drives failure.** Syntax errors and invalid tool calls caused under 1 percent of failed runs; over **98 percent** stemmed from competing electrical specs failing to converge across PVT corners. Verifiable reinforcement learning boosted pass rates by over **30 percentage points** above supervised fine-tuning while cutting average solve time from **97 minutes** to roughly **66 minutes**.
2. **Topology reuse beats written manuals.** Extra written manuals or decision trees changed six-hour pass rates by only a few percentage points and sometimes hurt judgment. Supplying reference circuit topologies with component values removed—structured intellectual-property reuse—lifted pass rates by nearly **20 percentage points**. Testing one model across five agent frameworks showed a **16-percentage-point** gap at two hours that shrank to **under 6 percentage points** at six hours, confirming that core physical reasoning outweighs prompt scaffolding.
3. **Small standalone domain models fall short.** Chip design demands device physics, mathematics, coding, and long-horizon planning together, favouring a strong general-purpose frontier model refined with verifiable domain reinforcement learning.

MiniMax also tackled a commercial analog bottleneck using Empyrean's **Aether** schematic platform and **ALPS** simulator. Instead of engineers manually redrawing classic analog circuits from papers, M4 reads structured descriptions, calls **PyAether** APIs to place devices and wiring, passes mandatory database readback verification that blocks any connectivity mismatch, and runs DC, AC, and transient simulations in ALPS. Using this workflow, MiniMax batch-converted **200 open-source analog topologies** across nine categories—including low-dropout regulators, comparators, oscillators, data converters, filters, and static random-access memory—averaging **8.5 seconds per circuit**.

## Why EDA is China's most sensitive chip chokepoint

To see why MiniMax's four domestic software deals drew immediate attention in Beijing and on Wall Street, consider how concentrated global EDA really is. Modern AI chips pack tens of billions of transistors onto a fingernail-sized silicon die. No human team can manually draw, simulate, route, and verify those connections. **EDA software** is the indispensable industrial stack that automates synthesis, placement, routing, timing closure, power analysis, and photomask verification.

Three Western-aligned vendors—**Synopsys** and **Cadence Design Systems** of the United States, plus **Siemens EDA** (owned by Germany's Siemens)—control roughly **70 to 80 percent** of the global EDA market and **more than 70 percent** of mainland China's domestic market, according to industry analyses and Chinese market data. Leading foundries such as TSMC and Samsung certify their newest process design kits first and most thoroughly on those three suites.

China's domestic EDA industry remains far smaller and fragmented. **Empyrean Technology** is the clear local leader, yet industry estimates place its share of China's own EDA market at roughly **5.9 to 6 percent**, with reported 2025 revenue of about **1.32 billion renminbi** (roughly 180 million US dollars). Empyrean is strong in analog full-flow tools, flat-panel display chips, and mature-node sign-off, but domestic vendors still trail heavily in leading-edge digital flows below 7 nanometres. Consolidation has also stumbled: Washington placed Empyrean on the US **Entity List** in **December 2024**—after which state-owned China Electronics Corporation took controlling authority—and in **July 2025** Empyrean dropped its attempted acquisition of Xpeedic.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-minimax-eda-die.jpg" alt="Microscope photograph of a silicon integrated circuit die showing dense metal interconnect layers and bond pads"><figcaption>Microscope view of an integrated circuit die showing metallic interconnects and functional blocks. Modern AI chips pack thousands of times more transistors onto a single die, making EDA software indispensable. Photo: Ioan Sameli, “Intel 8742”, CC BY-SA 2.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Intel_8742_153056995.jpg.</figcaption></figure>

Recent US policy swings showed how abruptly EDA access can become geopolitical leverage:

- **May 29, 2025:** The US Bureau of Industry and Security (BIS) ordered Synopsys, Cadence, and Siemens EDA to halt shipments and revoke export licences for Chinese clients, targeting tools for chips at **10 nanometres and below**.
- **July 2–3, 2025:** Following US-China trade talks in London, Washington rescinded those May 29 restrictions, allowing all three vendors to restore subscriptions, renewals, and technical support in China.
- **December 21–22, 2026:** Just as MiniMax announced its domestic EDA deals, the US Congress unanimously passed the **MATCH Act (S.6088)**, covered in our [analysis of the US chip export bill and Europe's reaction](/2026/12/23/us-chip-export-bill-match-act-europe-asml-nvidia/). Although the bill primarily targets AI chips and chipmaking machines, renewed China-revenue fears and AI-disruption anxieties hit EDA stocks hard on December 22: **Cadence fell 13.9 percent**—its worst day since December 2008—and **Synopsys fell 10.7 percent**.

For Chinese chip designers—already navigating the foundry and customs pressures detailed in our [December 2026 briefing on mainland China's chip drive](/2026/12/10/china-chips-mainland-production-nvidia-border/)—the 2025 whiplash proved that temporary diplomatic thaws do not remove licence risk. Making domestic EDA suites dramatically more capable through AI agents is therefore treated as vital strategic insurance.

## How China's AI chip design push compares with the West

MiniMax is entering a race that Western firms are already running along two parallel tracks: incumbent EDA giants embedding AI agents into foundry-certified production flows, and frontier AI labs testing how far general-purpose reasoning models can push into hardware design.

Among Western incumbents, **Synopsys** pioneered commercial reinforcement-learning optimization with **DSO.ai** across its compiler stack, paired with **Synopsys.ai Copilot**. **Cadence** has pushed deeply into agentic workflows: alongside its **Cerebrus** optimization engine and **Maestro** domain-specialized models, Cadence unveiled its **ChipStack AI Super Agent** framework in 2026—including a Level-5 autonomous virtual engineer built with **NVIDIA** on NVIDIA's **OpenShell** secure runtime to coordinate multiple virtual engineers across Cadence tools. **NVIDIA** has also developed **ChipNeMo**, a family of domain-adapted models trained on internal chip-design data for bug analysis, scripting, and verification queries.

Frontier AI research labs have approached silicon from the model-first side:

- **Google DeepMind's AlphaChip:** Published in *Nature* in 2021 and updated with a 2024 addendum and open pre-trained checkpoint, AlphaChip uses deep reinforcement learning to generate macro floorplans for Google's Tensor Processing Units (TPUs). It showed that reinforcement learning can compress weeks of floorplanning into hours, though outside academics have debated how broadly its gains hold against top commercial placers.
- **OpenAI's GPT-Ada:** One day before MiniMax's announcement, on December 21, 2026, OpenAI unveiled **GPT-Ada** inside its invite-only **Voyager** partner program (with named partners including **AMD** and **Diode Computers**), detailed in our [report on gated frontier AI models](/2026/12/23/gated-frontier-ai-models-claude-5-6-gpt-6-2-cyber-gpt-ada/). OpenAI claimed GPT-Ada designed a **64-bit out-of-order RISC-V processor core (RV64GC)** in RTL from a written spec and area limit, verified with EDA tools and the Spike simulator, with 90 percent of max-effort runs passing all criteria and booting Linux in simulation. Like MiniMax's efficiency numbers, OpenAI's claims remain company-reported pending independent audit.

The real difference between East and West is structural. Western incumbents already dominate 2-nanometre and 3-nanometre foundry sign-off; AI agents are force multipliers layered onto an entrenched verification monopoly. Chinese EDA vendors lack that leading-edge lock-in, so opening headless programmable APIs—such as PyAether—directly to an open-weight model like M4 is an attempt to build **AI-native** toolchains from the ground up.

This also answers the question shaking software stocks on December 22: will AI models kill EDA companies? MiniMax's own verdict after months of closed-loop testing is concise: **"the cheaper generation becomes, the more valuable verification becomes."** Models can propose thousands of RTL or circuit variants quickly, but without deterministic physics simulators, timing analyzers, and sign-off engines to separate working designs from subtle failures, faster generation only accelerates errors. AI is shifting EDA value from graphical point-and-click interfaces toward headless APIs and verification engines—not erasing the underlying software.

## From FPGA prototype to commercial silicon: the real gap

Evaluating MiniMax's milestone fairly requires separating genuine engineering progress from the much harder road to commercial silicon. Completing a 4.275-million-gate RTL-to-layout flow with domestic EDA tools and passing 49.2 million test stimuli bit-for-bit on two FPGA platforms is not a toy demo. It proves an AI agent can drive commercial-style digital tools through synthesis, placement, routing, and timing closure on a real accelerator block that runs inside live video inference.

Yet an **FPGA prototype** is not a **taped-out commercial application-specific integrated circuit (ASIC)**, and a **55-nanometre** node is not leading-edge AI hardware.

First, **FPGAs emulate logic; they do not prove silicon manufacturability.** An FPGA uses pre-fabricated reconfigurable logic blocks running at modest speeds—here **100 megahertz**. Passing 49.2 million stimuli confirms functional correctness, a vital first hurdle, but it does not prove that a 12.05 mm² physical layout will yield reliably on a wafer, meet timing across worst-case manufacturing drift, or survive mass production without electrical defects.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-minimax-eda-fpga.jpg" alt="Close-up photograph of a Xilinx Spartan field-programmable gate array integrated circuit mounted on a printed circuit board"><figcaption>A Xilinx Spartan field-programmable gate array (FPGA) mounted on a circuit board. FPGAs let engineering teams verify digital logic against tens of millions of test vectors before committing to costly silicon mask sets, but they do not replace full physical sign-off. Photo: Raimond Spekking, “Xerox ColorQube 8570 - Main controller - Xilinx Spartan XC3S400A-0205”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Xerox_ColorQube_8570_-_Main_controller_-_Xilinx_Spartan_XC3S400A-0205.jpg.</figcaption></figure>

Second, **scaling from 55 nanometres to leading-edge nodes is non-linear.** Commercial AI accelerators today are built at **5 nanometres, 4 nanometres, or 3 nanometres** (and in China, at SMIC's 7-nanometre and 5-nanometre-class multi-patterning nodes). At 55 nanometres—a mature node roughly two decades behind the bleeding edge—interconnects are relatively wide and transistor behaviour is predictable. Below 7 nanometres, **parasitic effects** (unwanted resistance, capacitance, and inductance between microscopic wires), **crosstalk**, **IR drop** (voltage sag across dense power grids), **electromigration**, and localized **thermal hotspots** dominate engineering effort.

Third, **tape-out sign-off is chipmaking's most unforgiving gate.** Before spending millions—or at advanced nodes, tens of millions—of dollars on lithography photomasks, every transistor, clock tree, power rail, and **design-for-testability (DFT)** circuit must clear foundry-certified **sign-off** checks. One missed timing violation or unmodelled parasitic coupling can ruin an entire wafer batch.

Fourth, **comparing a single-purpose accelerator block against a general-purpose GPU has strict limits.** The up-to-7.86-times efficiency estimate against an NVIDIA RTX PRO 6000 Blackwell GPU covers one narrow sparse-attention kernel at 32,000 tokens under equal latency, omitting high-bandwidth memory interfaces, host interconnects, packaging, compiler overhead, and flexibility across changing model architectures.

To its credit, MiniMax states these boundaries clearly. It notes that **Analog Design Bench** currently tests pre-layout 130-nanometre netlists without physical layout or post-parasitic-extraction sign-off, that the 7.86-times figure applies only to one workload and prototype setup, and that human engineers remain in charge of **top-level architecture, task boundaries, acceptance criteria, and final tape-out sign-off**.

## What this means for 2027

Separating verified facts from 2027 expectations yields a clear picture of AI-assisted chip design at the close of 2026.

What is **already demonstrated** is that frontier reasoning models, linked to deterministic industrial simulators via reinforcement learning, can automate real chunks of chip engineering. Batch-converting 200 analog topologies into verified schematics in 8.5 seconds each, iterating through RTL and timing reports across seven domestic EDA tools, and cutting analog convergence time by one-third are concrete productivity gains—not hype. They also show why verifiable industrial software environments are becoming a prime frontier for model post-training in 2027.

What remains **unproven** is whether China's domestic AI-plus-EDA coalition can narrow the commercial gap at advanced process nodes. Three signposts will matter most over the next twelve months:

- **First real tape-outs:** Whether MiniMax and its four partners move from FPGA prototypes and 55-nanometre flows to fabricated commercial silicon—most plausibly starting with mature-node analog circuits, power-management chips, or chiplet packaging projects with Primarius and Xpeedic before tackling leading-edge digital logic.
- **Independent audits:** Whether outside researchers reproduce MiniMax's Analog Design Bench results, test its upcoming harder benchmark edition, and measure energy efficiency on fabricated silicon rather than FPGA estimates.
- **Export-control fallout:** How US implementation of the MATCH Act (S.6088) and any follow-on BIS rules affect Synopsys, Cadence, and Siemens EDA access in China during 2027—and whether tighter curbs push Chinese design houses faster onto domestic suites.

For engineers and chipmakers globally, the message is consistent. AI agents are not replacing senior silicon architects or verification software vendors. Instead, they are turning chip design into a faster exploration loop—where humans define the architecture and sign-off bar, AI agents test far more candidates per cycle, and deterministic EDA verification becomes more strategically indispensable than ever.

## FAQ

**Which four Chinese EDA companies partnered with MiniMax on December 22, 2026?**
MiniMax signed strategic partnerships with Empyrean Technology (华大九天, chip-design AI agents), Primarius Technologies (概伦电子, analog chip design), Giga Design Automation (鸿芯微纳, digital chip design), and Xpeedic (芯和半导体, advanced packaging), alongside the National Center of Technology Innovation for EDA led by Southeast University.

**What did MiniMax's M4 model actually design?**
Working with Empyrean Technology and the ChipGPT team at the Institute of Computing Technology, Chinese Academy of Sciences, MiniMax says M4 drove seven domestic EDA tools from RTL code to physical layout for a 55-nanometre sparse-attention (MSA) accelerator containing about 4.275 million logic gates across 12.05 mm² (7.406 million total equivalent gates including 184 memory macros).

**Has MiniMax's 7.86-times energy efficiency claim been independently verified?**
No. The estimate—up to 7.86 times the energy efficiency of an NVIDIA RTX PRO 6000 Blackwell GPU running CUDA at 32,000 tokens and equal latency—is company-reported for one specific sparse-attention workload and prototype configuration, and has not been independently audited.

**What is the difference between FPGA verification and a commercial ASIC tape-out?**
FPGA verification confirms that digital logic produces bit-for-bit correct outputs on a reconfigurable prototyping chip. A commercial ASIC tape-out commits final photomask blueprints to a foundry after clearing strict sign-off checks for parasitic effects, timing closure, power-grid integrity, thermal behaviour, and wafer yield—hurdles that grow steeply below 7 nanometres.

**Why is EDA software such a critical chokepoint for China's chip industry?**
Synopsys, Cadence Design Systems, and Siemens EDA account for roughly 70 to 80 percent of the global EDA market and more than 70 percent of China's domestic market. Even though Washington rescinded its May 2025 EDA curbs in July 2025, ongoing US export legislation keeps licence-revocation risk high for Chinese chipmakers.

**Will frontier AI models replace EDA software companies?**
Not according to MiniMax's own engineering findings. As AI models make generating circuit candidates cheaper and faster, deterministic physics simulators and sign-off verification tools become more valuable rather than less.

## What we could not verify

- **Independent verification of MiniMax's benchmarks:** Neither the 7.86-times energy-efficiency comparison against an NVIDIA RTX PRO 6000 Blackwell GPU nor M4's 88.7 percent score on Analog Design Bench and 94.3 score on Razavi-Bench has been independently audited outside MiniMax and its academic partners as of December 23, 2026.
- **Commercial terms and tape-out commitments:** None of the four EDA partners or MiniMax disclosed contract values, revenue-sharing structures, exclusivity terms, or a firm schedule to tape out the MSA accelerator as a fabricated ASIC.
- **Full paywalled text of some press coverage:** The South China Morning Post's December 23, 2026 article on the partnerships was only partially accessible without a subscription; all factual details in this post were verified directly against MiniMax's primary December 22 research blog and open Chinese and English trade reports.
- **2026 market shares of individual smaller Chinese EDA vendors:** While multiple industry analyses place Empyrean Technology at roughly 5.9 to 6 percent of China's EDA market and the top three foreign vendors above 70 percent combined, audited 2026 market-share figures for Primarius Technologies, Giga Design Automation, and Xpeedic were not publicly available.

## Sources

- MiniMax Research (Dec 22, 2026): [MiniMax Forms Strategic Partnerships with Four Leading EDA Companies to Advance AI-Powered Chip Design](https://www.minimax.io/blog/eda-chip-design)
- Analog Design Bench / Chip First Exam: [chipfirstexam.ai](https://chipfirstexam.ai/)
- South China Morning Post (Dec 23, 2026): [MiniMax teams up with 4 Chinese chip software firms to boost AI-powered EDA tools](https://www.scmp.com/tech/tech-trends/article/3379127/minimax-teams-four-chinese-chip-software-firms-boost-ai-powered-eda-tools)
- IT Home (Dec 22, 2026, Chinese): [MiniMax signs strategic partnerships with four leading domestic EDA firms](https://www.ithome.com/1/045/673.htm)
- ICViews / Bandao Zongheng (Dec 22, 2026, Chinese): [MiniMax partners with four domestic EDA leaders and National EDA Innovation Center](https://www.icviews.cn/news/39194/7)
- Sina Finance (Dec 22, 2026, Chinese): [MiniMax (00100) signs with four domestic EDA companies and National EDA Innovation Center](https://finance.sina.com.cn/stock/hkstock/ggscyd/2026-12-22/doc-inkeytry1000869.shtml)
- Pandaily (Dec 22, 2026): [MiniMax 10x Team Partners With Four Domestic EDA Firms as M4 Designs Million-Gate Accelerator](https://pandaily.com/minimax-10x-team-four-domestic-eda-firms-m4-million-gate-accelerator)
- Reuters (May 29, 2025): [US curbs chip design software, chemicals, other shipments to China](https://www.reuters.com/world/china/trump-tells-us-chip-designers-stop-selling-china-ft-reports-2025-05-28/)
- Reuters (July 3, 2025): [As trade war truce with China holds, US lifts curbs for chip design software and ethane](https://reuters.com/world/china/siemens-says-us-has-lifted-chip-software-curbs-china-bloomberg-news-reports-2025-07-03/)
- TrendForce (July 10, 2025): [Chinese EDA Consolidation Falters as Empyrean Drops Xpeedic Acquisition](https://www.trendforce.com/news/2025/07/10/news-chinese-eda-consolidation-falters-as-empyrean-drops-xpeedic-acquisition/)
- Tom's Hardware (Dec 2024): [Empyrean Technology gives control to CEC after U.S. blacklisting](https://www.tomshardware.com/tech-industry/empyrean-technology-gives-control-to-cec-after-u-s-blacklisting-chinas-top-developer-of-chip-design-systems-hands-reins-to-state-owned-firm)
- EMSNow (2026): [Cadence Unveils Industry's First Fully Autonomous Virtual Engineer for Chip Design, powered by NVIDIA](https://www.emsnow.com/cadence-unveils-industrys-first-fully-autonomous-virtual-engineer-for-chip-design-powered-by-nvidia/)
- Google DeepMind (Sept 2024): [How AlphaChip transformed computer chip design](https://deepmind.google/blog/how-alphachip-transformed-computer-chip-design/)
- Trefis (Dec 23, 2026): [Cadence (CDNS) Stock Down 14%: Overreaction After Chip Bill?](https://www.trefis.com/stock/cdns/articles/637873/cadence-cdns-stock-down-14-overreaction-after-chip-bill/2026-12-23)
- Related on this blog: [Frontier AI Models With Strings Attached: Claude 5.6, GPT-6.2 Cyber and OpenAI Voyager](/2026/12/23/gated-frontier-ai-models-claude-5-6-gpt-6-2-cyber-gpt-ada/)
- Related on this blog: [US Chip Export Bill (S.6088) and the MATCH Act](/2026/12/23/us-chip-export-bill-match-act-europe-asml-nvidia/)
- Related on this blog: [Mainland China's Chip Drive in December 2026](/2026/12/10/china-chips-mainland-production-nvidia-border/)
