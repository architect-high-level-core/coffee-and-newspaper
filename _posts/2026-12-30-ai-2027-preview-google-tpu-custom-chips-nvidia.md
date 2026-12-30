---
layout: post
title: "AI 2027 Preview: Google TPUs and Custom Chips Challenge Nvidia, but Units Are Not Revenue"
date: 2026-12-30 23:46:55 +0100
slug: ai-2027-preview-google-tpu-custom-chips-nvidia
excerpt: "Google reportedly expects its 2027 TPU production to roughly match Nvidia's, and custom AI accelerators are forecast to outship AI GPUs. This preview explains the difference between units and revenue and reviews the 2027 roadmaps from Nvidia, AMD, Amazon and TSMC."
description: "AI chip race 2027: the reported Google TPU production plans, Meta and Crux AI, DigiTimes shipment forecasts, Nvidia Rubin Ultra, AMD MI500, TSMC and high-bandwidth memory supply."
tags: [AI 2027 Preview, Google TPU, Nvidia, AMD, custom AI chips, ASIC, Rubin Ultra, TSMC, HBM, Meta, semiconductors, 2027]
image: /assets/img/2026-12-31-2027-chips-google-tpu-header.jpg
image_alt: "Blue circuit board of an earlier Google Tensor Processing Unit 3.0 with four copper cooling plates and grey tubing"
image_credit: "Photo: Zinskauf, “Tensor Processing Unit 3.0”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Tensor_Processing_Unit_3.0.jpg (scaled to 1,600 px width)"
image_license: "CC BY-SA 4.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
image_description: "A liquid-cooled Google TPU 3.0 board, an earlier generation of the custom AI processors Google is expanding in competition with Nvidia."
inline_images:
  - file: /assets/img/2026-12-31-2027-chips-tsmc.jpg
    credit: "Photo: 曾 成訓, “TSMC Global R＆D Center at night”, CC BY 2.0, via Wikimedia Commons"
    license: "CC BY 2.0"
    license_url: "https://creativecommons.org/licenses/by/2.0/"
    source: "https://commons.wikimedia.org/wiki/File:TSMC_Global_R%EF%BC%86D_Center_at_night.jpg"
  - file: /assets/img/2026-12-31-2027-chips-amd-hbm.jpg
    credit: "Photo: C. Spille/pcgameshardware.de, “AMD Fiji GPU package with GPU, HBM memory and interposer”, CC BY-SA 4.0, via Wikimedia Commons"
    license: "CC BY-SA 4.0"
    license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
    source: "https://commons.wikimedia.org/wiki/File:AMD_Fiji_GPU_package_with_GPU,_HBM_memory_and_interposer.jpg"
faq:
  - question: "Will Google produce as many AI chips as Nvidia in 2027?"
    answer: "Reuters reported on 29 December 2026, citing two unnamed people familiar with Google's plans, that Google expects its 2027 chip production to roughly match Nvidia's. Google declined to comment, and Reuters did not report specific chip volumes."
  - question: "What is the reported deal between Meta and Crux AI?"
    answer: "Reuters reported, citing one unnamed person, that Meta agreed to lease most of Crux AI's 2027 capacity for Google TPUs. Crux AI is backed by Google and Blackstone and plans to bring its first 500 megawatts online in 2027."
  - question: "Will custom AI chips overtake GPUs in 2027?"
    answer: "DigiTimes Research forecasts that shipments of custom AI accelerators will exceed AI GPU shipments for the first time in 2027. This is a forecast of unit shipments. Nvidia sells expensive chips and complete systems and can remain the revenue leader even if its share of units falls."
  - question: "When is Nvidia Rubin Ultra expected?"
    answer: "Nvidia said in November 2026 that Vera Rubin Ultra remained on track for 2027, with Feynman planned for 2028. Its earlier roadmap placed Rubin Ultra in the second half of 2027. No exact launch day has been announced."
  - question: "Could memory shortages limit AI chip production in 2027?"
    answer: "DigiTimes Research forecasts that high-bandwidth memory supply will remain insufficient in 2027 and, together with advanced substrates, constrain accelerator shipments. Micron said in December 2026 that its HBM supply for the following year was effectively sold out."
audio: /assets/audio/ai-2027-preview-google-tpu-custom-chips-nvidia.mp3
audio_voice: Andrew
audio_duration: "18:28"
audio_chapters:
  - {t: 0, title: "The short version"}
  - {t: 67, title: "Two kinds of AI chips"}
  - {t: 166, title: "Google turns its TPUs into a wider…"}
  - {t: 293, title: "Units, performance and revenue tell…"}
  - {t: 456, title: "AMD, Amazon and the question of software"}
  - {t: 642, title: "What Nvidia and AMD plan to launch next"}
  - {t: 764, title: "TSMC and memory limit every competitor"}
  - {t: 983, title: "What to watch in 2027"}
audio_de: /assets/audio/ai-2027-preview-google-tpu-custom-chips-nvidia-de.mp3
audio_de_voice: Conrad
audio_de_duration: "21:49"
audio_de_chapters:
  - {t: 0, title: "Die Kurzfassung"}
  - {t: 84, title: "Zwei Arten von KI-Chips"}
  - {t: 194, title: "Google macht seine TPUs zu einem…"}
  - {t: 344, title: "Stückzahlen, Leistung und Umsatz zeigen…"}
  - {t: 541, title: "AMD, Amazon und die Frage der Software"}
  - {t: 760, title: "Nvidias und AMDs nächste Produkte"}
  - {t: 913, title: "TSMC und Speicher begrenzen alle…"}
  - {t: 1143, title: "Worauf 2027 zu achten ist"}
---

## The short version

The race to supply artificial intelligence chips enters 2027 with Nvidia still far ahead in revenue, but with more competition than it has faced in years. [Reuters reported on 29 December 2026](https://www.reuters.com/world/nvidias-grip-ai-market-loosens-huangs-troubles-persist-2026-12-29/), citing two unnamed people familiar with Google's plans, that Google expects its chip production in 2027 to roughly match Nvidia's. The same report said Meta had agreed to lease most of the 2027 capacity of Crux AI, a cloud venture backed by Google and Blackstone.

DigiTimes Research forecasts that custom AI accelerators will, for the first time, ship in larger numbers than AI graphics processors in 2027. That forecast counts units, not sales or computing power. Nvidia entered the year shipping its Vera Rubin systems and reporting data center revenue above 100 billion US dollars in a single quarter. Whether the challengers gain further ground will depend on software, memory supply and the factories that make and package chips for nearly all of the competitors.

## Two kinds of AI chips

Most large AI models are built and run on accelerators, processors designed to perform huge numbers of similar calculations in parallel. Nvidia's main product is the graphics processing unit, or GPU. GPUs began as chips for rendering images, but they are flexible enough to handle many kinds of AI workloads. AMD sells the main competing AI GPUs under its Instinct brand.

The alternative is the application-specific integrated circuit, or ASIC: a custom chip built for a narrower set of tasks. Google's Tensor Processing Unit, or TPU, is the most established example. Amazon, Microsoft and Meta also develop their own accelerators. Cloud companies design these chips to run repeated workloads efficiently and to reduce their dependence on outside suppliers. A custom design can fit a stable workload very well, but it may require more effort to adapt when models or customer requirements change.

Designing a custom chip also requires a large upfront investment. It makes the most economic sense when a company runs similar tasks at enormous scale, spreading that cost across many chips and many users. Smaller companies usually access these processors indirectly, by renting capacity from a cloud provider.

Two stages of AI computing matter here. **Training** builds a model by adjusting its internal parameters using vast amounts of data. **Inference** runs a finished model to answer a question, write code or generate an image.

## Google turns its TPUs into a wider business

For much of their history, TPUs were mainly available inside Google and through Google Cloud. That has changed. In its [third-quarter 2026 results](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm), Google's parent company Alphabet said Google Cloud revenue rose 103 percent from a year earlier to 30.7 billion US dollars, and that sales of complete TPU systems contributed meaningfully to that growth. Customers can therefore rent TPUs or install Google systems in their own data centers.

A third route is Crux AI. [Blackstone announced the joint venture](https://www.blackstone.com/news/press/blackstone-announces-joint-venture-with-google-to-create-new-tpu-cloud/) on 18 May 2026, with an initial equity commitment of 5 billion US dollars from funds it manages. The venture expects to bring its first 500 megawatts of capacity online in 2027. A megawatt measures electrical power, and data center operators use it to describe how much computing equipment a facility can support. Google supplies the hardware, software and services.

One person familiar with the plans told Reuters that Meta recently agreed to lease most of Crux AI's 2027 TPU capacity. Google and Crux AI declined to comment, and Nvidia and Meta did not respond, according to the agency as republished by [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/nvidias-grip-ai-market-loosens-170325560.html). TSMC told Reuters that it does not comment on rumours or dealings with individual customers. Neither the production comparison nor the Meta agreement has been officially confirmed. Reuters gave no number of chips for either Google or Nvidia.

Google's eighth generation divides the work between [two main designs](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/): TPU 8t for training and TPU 8i for inference, where fast responses are especially important. Google says a single TPU 8t superpod, a tightly connected group of chips, can scale to 9,600 chips. In [November 2026](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/tpu-8i-max-and-8tx/), Google added two further systems: TPU 8tx, with hardware-level protection for sensitive data, and TPU 8i Max, which combines two inference chips in one package.

## Units, performance and revenue tell different stories

DigiTimes Research expects worldwide shipments of high-end cloud AI accelerators to exceed 25 million units in 2027, with custom accelerators overtaking AI GPUs, as reported by [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027) and [Dataconomy](https://dataconomy.com/2026/12/23/custom-ai-chips-set-to-outsell-gpus-in-2027-digitimes-says/). An earlier DigiTimes forecast, reported by Taiwan's [Economic Daily News](https://money.udn.com/money/story/5612/9929428) on 9 December, put 2027 shipments at about 26 million units. It projected about 15.3 million ASICs, more than double the 2026 figure, and still placed Nvidia first among individual suppliers, ahead of Google.

That distinction is important. The combined output of Google, Amazon and other custom-chip developers can exceed the combined output of Nvidia and AMD without any single company overtaking Nvidia.

Even within those counts, one unit is not the same as another. Nvidia combines two computing dies, the individual pieces of silicon that perform the calculations, in one Rubin GPU package, while Google's TPU 8t uses one, [Tech Times noted](https://www.techtimes.com/articles/333174/20261230/google-expects-2027-tpu-output-match-nvidia-rubin-chip-lists-nearly-triple-training-peak.htm). The two Google designs also differ from each other, and the reported production outlook does not specify which generations are included.

[Nvidia lists](https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/) 288 gigabytes of high-bandwidth memory for each Rubin GPU. Google's [technical description](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/) gives TPU 8i the same memory capacity. Memory is only one factor, however. Real performance depends on the model, the software and the speed of the connections between chips. Peak figures published by manufacturers are theoretical maximums, not measurements of a customer's workload.

Revenue is different again. Nvidia [reported on 17 November 2026](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027) quarterly revenue of 115.8 billion US dollars, up 103 percent year on year, of which 107.6 billion came from data centers. Nvidia sells expensive processors as well as complete racks that combine chips, networking and cooling. Many custom chips, by contrast, are used internally or rented out through a cloud provider, so their production does not appear as comparable chip sales. Tom's Hardware expects Nvidia to remain well ahead in hardware revenue.

Reuters also reported that Nvidia says demand still exceeds supply and expects revenue to rise 75 percent in its coming fiscal year, a period that does not exactly match the calendar year. Losing a share of a growing market can therefore coincide with rising sales.

<figure class="header"><img class="header" src="/assets/img/2026-12-31-2027-chips-amd-hbm.jpg" alt="Close-up of an AMD Fiji graphics processor with four smaller high-bandwidth memory stacks beside the central chip"><figcaption>An AMD Fiji graphics processor from 2015, with high-bandwidth memory stacks placed beside the main chip. Current AI accelerators use the same basic approach with newer memory generations. Photo: C. Spille/pcgameshardware.de, CC BY-SA 4.0, via Wikimedia Commons.</figcaption></figure>

## AMD, Amazon and the question of software

AMD is the third major supplier of AI accelerators that customers can buy from an independent chip company. Its [third-quarter results](https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results), published on 3 November 2026, showed data center revenue of 8.5 billion US dollars, up 97 percent from a year earlier. That figure also includes conventional server processors. AMD said Anthropic, Meta, Microsoft, OpenAI and Oracle were running workloads on its first Helios rack systems, which use Instinct MI450 Series GPUs.

In July 2026, [AMD and Anthropic announced](https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus) a partnership to deploy up to 2 gigawatts of MI450 Series GPUs, with deployment of the first gigawatt beginning in the first half of 2027. The companies also agreed to work together on ROCm, AMD's software platform for its GPUs. AMD thus remains a general-purpose GPU supplier even as the broader category loses share in the DigiTimes forecast.

Amazon is expanding in parallel. [Amazon said on 1 December 2026](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip) that OpenAI had committed to 2 gigawatts of capacity on its Trainium chips starting in 2027, and that Trainium4 would be available in the second half of the year.

Large customers often use several suppliers at once. Nvidia's November results noted that Google Cloud offers Vera Rubin systems and that Meta plans to expand its deployment of Nvidia hardware. Microsoft executive Judson Althoff told Reuters that Nvidia was a good partner, while adding that Microsoft did not want to depend on any one provider.

Reuters described a change in how customers discuss these choices. A year earlier, according to eight people familiar with the industry, buyers were reluctant to talk openly about alternatives, fearing that doing so could jeopardize access to Nvidia chips. Smaller cloud companies that depended on Nvidia were particularly cautious. As alternatives have become more widely available, Reuters reported, customers have become more willing to consider AMD and Google.

Software remains central to Nvidia's position. Its CUDA programming platform is widely used by AI developers and does not run on competing chips. In October 2026, Google released [TorchTPU as open source](https://cloud.google.com/blog/topics/ai-infrastructure/torchtpu-is-now-open-source-run-native-pytorch-on-tpus), meaning anyone can inspect and use the code under its license. Co-developed with Meta's PyTorch team, it lets developers run programs written for PyTorch, a popular AI software framework, directly on TPUs with minimal changes, according to Google. Specialized code written for CUDA and the tuning needed to reach full speed can still make switching costly. Reuters reported that some industry experts see AI-assisted software development as making such moves easier.

## What Nvidia and AMD plan to launch next

Nvidia began shipping Vera Rubin NVL72 systems in 2026. An NVL72 rack connects 72 Rubin GPUs so that they work together as one large system. On 17 November, Nvidia said it remained on track to launch Vera Rubin Ultra in 2027, followed by its Feynman architecture in 2028, according to [a summary of its earnings call](https://www.tipranks.com/news/the-fly/nvidia-says-remains-on-track-to-launch-vera-rubin-ultra-in-2027-feynman-in-2028-thefly-news). Nvidia's earlier roadmap, reported by [Data Center Dynamics](https://datacenterdynamics.com/en/news/nvidias-rubin-ultra-nvl576-rack-expected-to-be-600kw-coming-second-half-of-2027), placed Rubin Ultra in the second half of 2027. The company has not given an exact launch day.

Launching a new accelerator is only the first step. Cloud providers must install the systems, connect them to power and cooling, and adapt their software before customers can use them widely. New products that arrive in the second half of the year may therefore account for only part of that year's deployments, while the preceding generation continues to ship.

These delivery plans come during a turbulent period for Nvidia. Its board reinstated Jensen Huang as chief executive on 23 November 2026, eleven days after he resigned, and the company faces investigations and scrutiny in Washington, Reuters reported. The agency also described some order cancellations among distributors, while noting that the immediate financial impact could be limited.

AMD has planned its next Instinct generation, the MI500 series, for 2027. At its Advancing AI event in July 2026, chief executive Lisa Su said MI500 would support both conventional copper connections and optical connections, which carry data using light, [SDxCentral reported](https://www.sdxcentral.com/news/amd-to-join-the-optical-interconnect-party-with-2027-instinct-gpus/). She described it as the largest generational leap in the history of Instinct. That is AMD's own expectation; independent results will only be possible once systems are available.

<figure class="header"><img class="header" src="/assets/img/2026-12-31-2027-chips-tsmc.jpg" alt="Illuminated TSMC Global Research and Development Center building in Taiwan at night"><figcaption>TSMC's Global Research and Development Center in Taiwan. Many competing AI chip designers rely on TSMC for manufacturing. Photo: 曾 成訓, CC BY 2.0, via Wikimedia Commons.</figcaption></figure>

## TSMC and memory limit every competitor

Google, Nvidia and AMD rely heavily on contract manufacturers, above all Taiwan Semiconductor Manufacturing Company, or TSMC. Competitors therefore queue for many of the same factories. They also need advanced packaging, the process of joining processor dies and memory into a single working unit.

TrendForce [reported in November 2026](https://www.trendforce.com/news/2026/11/30/news-tsmcs-latest-roadmap-signals-most-customers-may-stay-on-2nm-until-a14-with-a16-mainly-for-ai-chips/) that TSMC's roadmap lists its A16 manufacturing process for production in 2027. A16 delivers power to transistors from the back of the chip, which can improve performance and reduce power consumption. TrendForce described A16 as mainly relevant to AI chips, with the following major process, A14, scheduled for 2028. Existing 2-nanometre and 3-nanometre processes remain part of the transition; these nanometre labels are names for manufacturing generations rather than exact measurements of a transistor.

The other constraint is high-bandwidth memory, or HBM. HBM stacks several memory layers vertically and places them close to the processor, allowing data to move much faster than with ordinary memory. Samsung, SK hynix and Micron are the main suppliers.

DigiTimes Research expects HBM supply to remain insufficient in 2027 despite capacity expansion. It forecasts that Nvidia's share of HBM demand from high-end cloud AI chips will fall from 59.7 percent in 2026 to 38.6 percent in 2027, while Google's rises from 19.3 percent to 33.3 percent. AMD's share is forecast to rise from 6.4 to 7.8 percent. These percentages describe memory capacity, not accelerator shipments or revenue. Advancing demand from several companies also means that a smaller share need not mean less memory in absolute terms. DigiTimes expects the current HBM3E generation to remain the most widely demanded type in 2027, with newer HBM4 memory and custom accelerators driving most of the additional demand.

Another constraint is the supply of advanced substrates, the base layers that connect a packaged chip to the rest of the hardware. DigiTimes Research named both HBM and advanced substrates as limits on accelerator shipments in 2027.

On 17 December 2026, Micron chief executive Sanjay Mehrotra said the company had effectively sold out its HBM supply for the following year, at already agreed prices and volumes, as [reported by Bloomingbit](https://en.bloomingbit.io/feed/news/126850) and others. Micron also said it would invest 25 billion US dollars in its first US advanced packaging plant for HBM, in New York. Our earlier article on the [memory shortage and Nvidia's chip leasing](/2026/12/23/sk-hynix-ai-memory-shortage-2030-nvidia-chip-leasing-asia/) covers these supply constraints in more detail.

China is a separate part of the market. DigiTimes Research forecasts that Chinese AI processor developers will account for 8.3 percent of HBM demand in 2027, up from 6.7 percent in 2026. Nvidia, meanwhile, assumed no data center compute revenue from China in its outlook for the quarter ending in January 2027. For more on that market, see our report on [Chinese AI labs and domestic chips](/2026/12/23/china-ai-labs-pivot-from-nvidia-kimi-k3-2-huawei-intel-crescent-island/).

## What to watch in 2027

- **5 to 9 January:** [Nvidia lists its events](https://www.nvidia.com/en-us/events/ces/) for CES week in Las Vegas. Reuters reported that Jensen Huang was preparing to appear at the technology show.
- **8 January:** TSMC is due to publish its sales figures for December 2026, according to its [financial calendar](https://investor.tsmc.com/english/financial-calendar).
- **14 January:** TSMC holds its earnings conference for the fourth quarter of 2026, a chance to hear about manufacturing capacity and investment plans for 2027.
- **15 to 18 March:** [Nvidia GTC](https://www.nvidia.com/gtc/) takes place in San Jose, where Nvidia traditionally presents updates to its AI hardware and software.
- **First half of 2027:** Anthropic plans to begin deploying the first gigawatt of its AMD MI450 systems.
- **During 2027:** Crux AI plans to bring its first 500 megawatts online. Look for official confirmation and delivery details of the reported Meta lease.
- **Second half of 2027:** Amazon plans to make Trainium4 available. Nvidia's earlier roadmap places Rubin Ultra in this period, and AMD plans MI500 during 2027.
- **End of 2027:** Full-year shipment estimates should show whether custom accelerators actually outshipped AI GPUs and whether Google's output came close to Nvidia's.

## How to read the results

For companies choosing AI infrastructure, the most useful comparison is the cost, energy use and time required to run their own workloads, plus the effort needed to move existing software. A larger number of available suppliers could improve customers' bargaining position even if Nvidia continues to earn the most money. As of 31 December 2026, that is a plausible outcome, not a settled one: the production plans and shipment figures discussed here are reports and forecasts that the coming year will test.

## FAQ

**Will Google produce as many AI chips as Nvidia in 2027?**
Reuters reported on 29 December 2026, citing two unnamed people familiar with Google's plans, that Google expects its 2027 chip production to roughly match Nvidia's. Google declined to comment, and Reuters did not report specific chip volumes.

**What is the reported deal between Meta and Crux AI?**
Reuters reported, citing one unnamed person, that Meta agreed to lease most of Crux AI's 2027 capacity for Google TPUs. Crux AI is backed by Google and Blackstone and plans to bring its first 500 megawatts online in 2027.

**Will custom AI chips overtake GPUs in 2027?**
DigiTimes Research forecasts that shipments of custom AI accelerators will exceed AI GPU shipments for the first time in 2027. This is a forecast of unit shipments. Nvidia sells expensive chips and complete systems and can remain the revenue leader even if its share of units falls.

**When is Nvidia Rubin Ultra expected?**
Nvidia said in November 2026 that Vera Rubin Ultra remained on track for 2027, with Feynman planned for 2028. Its earlier roadmap placed Rubin Ultra in the second half of 2027. No exact launch day has been announced.

**Could memory shortages limit AI chip production in 2027?**
DigiTimes Research forecasts that high-bandwidth memory supply will remain insufficient in 2027 and, together with advanced substrates, constrain accelerator shipments. Micron said in December 2026 that its HBM supply for the following year was effectively sold out.

## What we could not verify

- **Google's production plans:** The claim that Google expects its 2027 output to roughly match Nvidia's comes from unnamed sources cited by Reuters. Neither company has published comparable official production figures for 2027.
- **Terms of Meta's reported Crux AI lease:** The companies have not officially confirmed the agreement, and the sources reviewed did not disclose its price, duration or exact capacity.
- **DigiTimes Research's full report:** We relied on reports of the research firm's forecasts by Tom's Hardware, Dataconomy and Economic Daily News. Published summaries refer to different versions of the forecast, so detailed figures vary.
- **Exact launch dates:** Nvidia, AMD and Amazon have announced years or halves of 2027 for their next accelerators, not precise launch days. Final specifications may change before release.

## Sources

- Reuters, *Nvidia's grip on AI market loosens as Huang's troubles persist (29 December 2026)*: https://www.reuters.com/world/nvidias-grip-ai-market-loosens-huangs-troubles-persist-2026-12-29/
- Yahoo Finance, *Reuters: Nvidia's grip on AI market loosens as Huang's troubles persist, syndicated text (29 December 2026)*: https://finance.yahoo.com/technology/ai/articles/nvidias-grip-ai-market-loosens-170325560.html
- Alphabet, *Alphabet Announces Third Quarter 2026 Results, SEC filing (28 October 2026)*: https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm
- Blackstone, *Blackstone Announces Joint Venture with Google to Create New TPU Cloud (18 May 2026)*: https://www.blackstone.com/news/press/blackstone-announces-joint-venture-with-google-to-create-new-tpu-cloud/
- Google, *Our eighth generation TPUs: two chips for the agentic era*: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era/
- Google, *Our newest TPUs: 8tx and 8i Max, built for the agentic era (9 November 2026)*: https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/tpu-8i-max-and-8tx/
- Tom's Hardware, *Custom AI chips projected to outsell AI GPUs for the first time in 2027, report claims (22 December 2026)*: https://www.tomshardware.com/tech-industry/artificial-intelligence/google-tpus-will-close-in-on-nvidias-hbm-share-for-ai-accelerators-next-year-report-claims-the-two-companies-will-consume-71-9-percent-of-global-hbm-supply-in-2027
- Dataconomy, *Custom AI chips set to outsell GPUs in 2027 (23 December 2026)*: https://dataconomy.com/2026/12/23/custom-ai-chips-set-to-outsell-gpus-in-2027-digitimes-says/
- Economic Daily News, *2027年高階AI加速器突破2500萬顆 ASIC出貨首超GPU (9 December 2026)*: https://money.udn.com/money/story/5612/9929428
- Tech Times, *Google Expects 2027 TPU Output to Match Nvidia; Rubin Chip Lists Nearly Triple Training Peak (30 December 2026)*: https://www.techtimes.com/articles/333174/20261230/google-expects-2027-tpu-output-match-nvidia-rubin-chip-lists-nearly-triple-training-peak.htm
- NVIDIA, *NVIDIA Vera Rubin NVL72*: https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/
- NVIDIA, *NVIDIA Announces Financial Results for Third Quarter Fiscal 2027 (17 November 2026)*: https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027
- AMD, *AMD Reports Third Quarter 2026 Financial Results (3 November 2026)*: https://ir.amd.com/news-events/press-releases/detail/1303/amd-reports-third-quarter-2026-financial-results
- AMD, *AMD and Anthropic Announce Strategic Partnership (22 July 2026)*: https://ir.amd.com/news-events/press-releases/detail/1292/amd-and-anthropic-announce-strategic-partnership-to-deploy-up-to-2-gigawatts-of-amd-instinct-mi450-series-gpus
- Amazon, *Amazon’s Trainium3SR, Trainium4, Graviton5, and Nitro v7 Explained (1 December 2026)*: https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip
- Google Cloud, *TorchTPU is now open source: Run native PyTorch on TPUs (20 October 2026)*: https://cloud.google.com/blog/topics/ai-infrastructure/torchtpu-is-now-open-source-run-native-pytorch-on-tpus
- TipRanks, *Nvidia says remains on track to launch Vera Rubin Ultra in 2027, Feynman in 2028 (November 2026)*: https://www.tipranks.com/news/the-fly/nvidia-says-remains-on-track-to-launch-vera-rubin-ultra-in-2027-feynman-in-2028-thefly-news
- Data Center Dynamics, *Nvidia's Rubin Ultra NVL576 rack expected to be 600kW, coming second half of 2027*: https://datacenterdynamics.com/en/news/nvidias-rubin-ultra-nvl576-rack-expected-to-be-600kw-coming-second-half-of-2027
- SDxCentral, *AMD to join the optical interconnect party with 2027 Instinct GPUs (July 2026)*: https://www.sdxcentral.com/news/amd-to-join-the-optical-interconnect-party-with-2027-instinct-gpus/
- TrendForce, *TSMC’s Latest Roadmap Signals Most Customers May Stay on 2nm Until A14, with A16 Mainly for AI Chips (30 November 2026)*: https://www.trendforce.com/news/2026/11/30/news-tsmcs-latest-roadmap-signals-most-customers-may-stay-on-2nm-until-a14-with-a16-mainly-for-ai-chips/
- Bloomingbit, *Micron Posts Record $63.61 Billion Revenue, Says Next Year’s HBM Supply Is Sold Out (December 2026)*: https://en.bloomingbit.io/feed/news/126850
- NVIDIA, *NVIDIA at CES 2027*: https://www.nvidia.com/en-us/events/ces/
- TSMC, *Financial Calendar*: https://investor.tsmc.com/english/financial-calendar
- NVIDIA, *NVIDIA GTC 2027*: https://www.nvidia.com/gtc/
- Wikimedia Commons, *Tensor Processing Unit 3.0*, photo by Zinskauf, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), scaled to 1,600 px and converted to JPEG: https://commons.wikimedia.org/wiki/File:Tensor_Processing_Unit_3.0.jpg
- Wikimedia Commons, *TSMC Global R＆D Center at night*, photo by 曾 成訓, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/), scaled to 1,600 px and converted to JPEG: https://commons.wikimedia.org/wiki/File:TSMC_Global_R%EF%BC%86D_Center_at_night.jpg
- Wikimedia Commons, *AMD Fiji GPU package with GPU, HBM memory and interposer*, photo by C. Spille/pcgameshardware.de, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), scaled to 1,600 px and converted to JPEG: https://commons.wikimedia.org/wiki/File:AMD_Fiji_GPU_package_with_GPU,_HBM_memory_and_interposer.jpg
