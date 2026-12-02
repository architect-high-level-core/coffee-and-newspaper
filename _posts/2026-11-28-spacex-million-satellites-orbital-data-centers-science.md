---
layout: post
title: "SpaceX's One Million Data-Centre Satellites: What the FCC Approved and What the Science Says About Computing in Orbit"
date: 2026-11-28 10:00:00 +0100
slug: spacex-million-satellites-orbital-data-centers-science
excerpt: "On 25 November 2026 the US Federal Communications Commission granted SpaceX authority for 'Starmind', a constellation of up to one million satellites designed as orbital AI data centres. What the filing and the licence actually say, what Nvidia announced, and what research papers find about power, heat, radiation, launch costs, latency, space debris and the night sky."
description: "SpaceX's plan for up to one million orbital data-centre satellites (Starmind), November 2026: the January 2026 FCC application, the 25 November 2026 FCC grant (DA 26-1273) with its altitudes, deployment milestones and deferred disposal waiver, petitions from Amazon, Viasat and the American Astronomical Society, Nvidia's Kyber Galaxy system, and scientific papers on space-based computing: Google's Project Suncatcher, Turyshev on spacecraft constraints and economics, van Berkel on network limits, heat rejection physics, radiation, latency and the Kessler syndrome. Facts, assessments and predictions, with sources."
tags: [AI, SpaceX, Starmind, orbital data centers, space-based computing, satellites, FCC, Starlink, Nvidia, Kyber Galaxy, Project Suncatcher, space debris, Kessler syndrome, astronomy, heat rejection, data centers, energy]
image: /assets/img/2026-11-28-spacex-million-satellites-orbital-data-centers-science-header.jpg
image_alt: "The International Space Station above the blue Earth, with its large golden-brown solar arrays on both sides and white radiator panels near the centre"
image_credit: "Photo: NASA / Crew of STS-132, “International Space Station after undocking of STS-132” (23 May 2010), public domain, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:International_Space_Station_after_undocking_of_STS-132.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "Public domain (work of the U.S. federal government, NASA)"
image_license_url: "https://creativecommons.org/publicdomain/mark/1.0/"
image_description: "The International Space Station photographed from Space Shuttle Atlantis in 2010. Its solar arrays and radiators show the two things any orbital data centre needs at very large scale: power from sunlight and surfaces to radiate waste heat. It does not show any SpaceX, Starmind or Nvidia hardware."
faq:
  - question: "Did the FCC really approve one million SpaceX satellites?"
    answer: "Yes, in part. On 25 November 2026 the FCC's Space Bureau granted SpaceX authority, with conditions, for a constellation of 1,000,000 satellites called Starmind at altitudes from 500 to 1,002 km. The grant covers radio frequencies for backup and emergency control links; the satellites mainly use laser links. SpaceX's request to dispose of some satellites in orbit instead of by re-entry was deferred."
  - question: "When must SpaceX launch the satellites?"
    answer: "Under the licence, SpaceX must operate its first satellite by 25 November 2033, 10% of the authorised number by 25 November 2035, 50% by 25 November 2038 and the full constellation by 25 November 2040, or the authorisation becomes void for the missing satellites. Elon Musk has said he expects the first data-centre satellites to launch in the third quarter of 2027."
  - question: "Why put data centres in space at all?"
    answer: "SpaceX argues that satellites have near-constant access to solar power and can avoid the strain on terrestrial power grids. Data-centre electricity demand is growing quickly because of AI. Research papers agree that sunlight is abundant in orbit but find that heat rejection, mass, launch cost, radiation, communications and replacement cycles decide whether it pays off."
  - question: "How do you cool computers in space?"
    answer: "Only by radiating heat away, because there is no air or water to carry it off. The radiated power per square metre rises with the fourth power of the radiator’s temperature. One 2026 study estimates that a 1-megawatt orbital computing node needs about 2,500 square metres of radiator and about 5,640 square metres of solar panels."
  - question: "What are the risks for astronomy and space debris?"
    answer: "The American Astronomical Society says the satellites would be large, bright and numerous, would add infrared and radio noise and would raise collision risks. Astronomer Jonathan McDowell estimates each satellite could be about 150 metres across and visible to the naked eye. With many more objects in orbit, the risk of collision cascades, known as the Kessler syndrome, also grows."
audio: /assets/audio/spacex-million-satellites-orbital-data-centers-science.mp3
audio_voice: Andrew
audio_duration: "14:25"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 57, title: "The short version"}
  - {t: 139, title: "What SpaceX applied for"}
  - {t: 217, title: "What the FCC approved on 25 November"}
  - {t: 338, title: "The hardware"}
  - {t: 401, title: "What the science says"}
  - {t: 679, title: "Facts versus predictions"}
  - {t: 743, title: "FAQ"}
---

Data centres for artificial intelligence need enormous amounts of electricity. SpaceX's answer is to move them into orbit. In January 2026 the company asked the US Federal Communications Commission (FCC) for permission to launch up to **one million satellites** that would work as orbital data centres. On 25 November 2026 the FCC said yes, with conditions.

This post looks at what was actually filed and approved, and at what scientific papers say about computing in space. As always, we separate clearly between **facts** (what a source reports), **assessments** (our reading) and **predictions**.

*Editor's note: this post was written on 2 December 2026 as part of a five-part series and uses sources published up to that day.*

## The short version

- **The filing (fact):** on 30 January 2026 SpaceX applied for a non-geostationary system of up to one million satellites at 500 to 2,000 km altitude, communicating mainly by laser through the Starlink network.
- **The licence (fact):** on 25 November 2026 the FCC granted the "Starmind" constellation in part, at 500 to 1,002 km, with deployment milestones from 2033 to 2040. A request to dispose of satellites in orbit instead of by re-entry was deferred.
- **The hardware (fact):** Nvidia announced on 1 December a space-qualified system with 72 Rubin GPUs and 36 Vera CPUs, co-designed with SpaceX; Elon Musk expects first launches in the third quarter of 2027.
- **The science (fact):** studies find that power is not the main obstacle. Heat rejection, mass, launch cost, communications and short hardware lifetimes are. Orbital *inference* may work; training frontier models in orbit is unlikely to compete with ground data centres.
- **Concerns (fact):** astronomers, Amazon and Viasat petitioned against the plan, citing brightness, radio interference and collision risk.

## What SpaceX applied for

The [application narrative](https://regmedia.co.uk/2026/02/05/spacex-orbital-dc-sat-narrative.pdf), dated 30 January 2026, asks for authority for "a constellation of satellites with unprecedented computing capacity to power advanced artificial intelligence". The satellites would operate between 500 and 2,000 km in orbital shells "spanning up to 50 km each", in 30-degree and sun-synchronous inclinations, and would "rely nearly exclusively on high-bandwidth optical links" routed through Starlink to ground stations. Radio would serve only as a backup for telemetry, tracking and command.

SpaceX calls the system "a first step towards becoming a Kardashev II-level civilization", a reference to a hypothetical civilisation that uses its star's entire energy output. Citing the International Energy Agency's report [Energy and AI](https://www.iea.org/reports/energy-and-ai), it says data-centre electricity demand could reach about 1,200 to 1,700 terawatt-hours by 2035, up to 4% of world electricity use. The FCC [accepted the application for filing](https://docs.fcc.gov/public/attachments/DA-26-113A1.txt) on 4 February 2026 and invited comments. The [BBC](https://www.bbc.com/news/articles/cyv5l24mrjmo) noted that the filing gave no timeline.

## What the FCC approved on 25 November

The [FCC order and authorisation](https://eu-assets.contentstack.com/v3/assets/blt23eb5bbc4124baa6/bltf4cdf2af47159e12/6b071c5f5506bb38bca5b0ec/FCC_report_and_order_on_SpaceX_Starmind_AI_constellation_11-25-2026.pdf) (DA 26-1273) was "granted-in-part/deferred-in-part" by the chief of the Space Bureau. Key points (facts):

- **Size and orbits:** 1,000,000 satellites "deployed into orbital shells each spanning 50 km at altitudes from 500 to 1,002 km", with six nominal operating shells between 550 and 1,002 km.
- **Scope:** the grant itself covers radio frequencies for "backup and emergency" control in two Ka-band ranges, on an unprotected, non-interference basis.
- **Milestones:** one satellite by 25 November 2033, 10% by 25 November 2035, 50% by 25 November 2038 and the rest by 25 November 2040. The licence term is 15 years from the first satellite.
- **Debris:** the debris plan for satellites below 600 km complies with FCC rules. For higher satellites SpaceX must file a final plan first. Its request to dispose of satellites above 600 km in "Earth disposal orbits or heliocentric orbits" instead of by atmospheric re-entry was **deferred** for lack of information.
- **Out of scope:** the FCC said it would not require an environmental review and dismissed concerns about optical astronomy as outside its authority.

Petitions to deny came from Amazon's Kuiper Systems (Amazon Leo), Viasat and the American Astronomical Society, among many other comments. [Sky & Telescope](https://skyandtelescope.org/astronomy-news/fcc-greenlights-controversial-plan-for-1-million-ai-data-center-satellites/) quotes astronomer Jonathan McDowell as saying the FCC "didn't really do their job" and estimating that each satellite could be about 150 metres tip to tip and visible to the naked eye.

![White ammonia-cooled radiator panels of the International Space Station in the background, with an astronaut in a white spacesuit working outside the station in the foreground](/assets/img/2026-11-28-spacex-million-satellites-orbital-data-centers-science-radiators.jpg)

*Photo: European Space Agency, “Ammonia radiators on Station” (published 15 May 2013), CC BY-SA 3.0 IGO ([licence](https://creativecommons.org/licenses/by-sa/3.0/igo/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ammonia_radiators_on_Station_ESA291278.jpg). Scaled to 1,920 px width, otherwise unchanged. NASA astronaut Nicole Stott during a 2009 spacewalk; behind her are the ISS radiators that dump the station's waste heat into space.*

## The hardware: Nvidia's Kyber Galaxy

On 1 December 2026 [Nvidia announced](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex) Kyber Galaxy, a space-qualified version of its Vera Rubin NVL72 system that connects "72 NVIDIA Rubin GPUs and 36 NVIDIA Vera CPUs". Nvidia says it combines radiation tolerance with "liquid-cooling loops and deployable radiators" and is meant for SpaceX satellites that are "100% solar powered". [TechCrunch](https://techcrunch.com/2026/12/01/spacex-is-planning-to-launch-19-billion-of-chips-into-space-every-year/) puts the system's power need at about 220 kW, close to what a Starmind spacecraft is designed to produce, and reports that Musk expects the first data-centre satellites to launch in the third quarter of 2027.

A small-scale precedent exists. Starcloud's satellite Starcloud-1, launched in November 2025 with a single Nvidia H100 GPU, trained a small language model in orbit and ran Google's Gemma model, [CNBC reported](https://www.cnbc.com/2025/12/10/nvidia-backed-starcloud-trains-first-ai-model-in-space-orbital-data-centers.html).

## What the science says

### Heat, not power, is the hard part

In orbit there is no air or water to carry heat away. A computer must radiate it. The Stefan–Boltzmann law says radiated power per square metre is proportional to the fourth power of temperature. **Our calculation:** an ideal radiator surface at 27 °C (300 K) emits about 460 W per square metre; at 77 °C (350 K) about 850 W. Sunlight and Earth's infrared glow falling on the radiator reduce the net figure.

Physicist Slava Turyshev's paper ["Orbital Data Centers: Spacecraft Constraints and Economic Viability"](https://arxiv.org/abs/2604.27197) (April 2026) works this through for a representative 1-megawatt node: about **5,640 m² of solar panels** at the start of life, **2,500 m² of radiator**, and a total of **34 to 59 kg per kilowatt** of delivered computing power once the spacecraft structure is included. For comparison, a 220 kW Kyber Galaxy system would, on these ratios, need roughly 550 m² of radiator (our extrapolation).

### Launch cost and economics

Turyshev finds that at about 40 kg per kW, matching the cost of a terrestrial data centre allows only **250 to 1,000 US dollars per kilogram** for launch and spacecraft build combined, which he says is "3.4-13.5 times below" today's public Falcon 9 launch price alone. His conclusion: processing data that is already in space, and edge computing tied to communications, are "credible early regimes"; general computing for users on Earth works only with very low launch-plus-build costs, high utilisation and long lifetimes.

Google's [Project Suncatcher paper](https://arxiv.org/abs/2511.19468) (November 2025) is more optimistic about the trend. Its learning-curve analysis suggests launch to low Earth orbit "may reach ≲$200/kg by the mid-2030s". It proposes tightly packed clusters, such as 81 satellites within a 1 km radius, linked by free-space optics, and reports that Google's Trillium TPUs survived a radiation dose equivalent to a five-year mission "without permanent failures", while still being characterised for bit-flip errors.

### Networks: inference yes, training probably not

Kees van Berkel's ["The Cost and Network Limits of Space-Based AI Compute"](https://arxiv.org/abs/2607.14172) (July 2026) compares terrestrial data-centre networks with laser meshes between satellites. Using bandwidth and roofline models, he concludes that "LEO-based inference may be feasible", but "training frontier-scale LLMs in orbit is unlikely to be competitive" with ground facilities. **Our calculation:** the one-way light time to a satellite 550 km overhead is about 1.8 milliseconds, and about 3.3 ms at 1,000 km. Distance to the user is not the bottleneck; bandwidth between thousands of chips is.

A third approach, by Stephen Gaalema and colleagues, [integrates solar cells, compute and radiators into small panels](https://arxiv.org/abs/2604.07760) and sketches a 16-megawatt, 150-tonne satellite that would fit in one Starship. It assumes custom development of all components.

![A telescope image made of many rectangular detector chips, crossed by at least 19 bright diagonal streaks left by Starlink satellites](/assets/img/2026-11-28-spacex-million-satellites-orbital-data-centers-science-starlink-trails.jpg)

*Image: NSF's National Optical-Infrared Astronomy Research Laboratory/CTIO/AURA/DELVE, “Starlink Satellites Imaged from CTIO” (20 November 2019), CC BY 4.0 ([licence](https://creativecommons.org/licenses/by/4.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Starlink_Satellites_Imaged_from_CTIO.jpg) and [NOIRLab](https://noirlab.edu/public/images/iotw1946a/). Scaled to 1,920 px width, otherwise unchanged. A 333-second exposure with the Blanco 4-metre telescope in Chile, crossed by streaks from a batch of Starlink satellites launched in November 2019.*

### Debris and the night sky

In 1978 NASA scientists Donald Kessler and Burton Cour-Palais showed that once enough objects are in orbit, [collisions could create debris faster than it decays](https://doi.org/10.1029/JA083iA06p02637), a cascade now called the Kessler syndrome. The FCC order notes "concerns about collision risk, disposal failures, and casualty risk", and TechCrunch reports that the Secure World Foundation says traditional thresholds, such as a 1-in-10,000 chance of collision or casualty, become outdated with hundreds of thousands of spacecraft.

The [American Astronomical Society](https://aas.org/press/spacex-data-center-fcc-approval) says the satellites would be "larger (and therefore brighter) and more numerous" than Starlink, at higher altitudes, and that their waste heat "would increase the infrared background of the sky". It also points to atmospheric pollution from launches and re-entries.

![A computer-generated view of Earth surrounded by a dense cloud of white dots representing tracked objects in low Earth orbit](/assets/img/2026-11-28-spacex-million-satellites-orbital-data-centers-science-debris.jpg)

*Image: NASA Orbital Debris Program Office, “Debris-LEO1280”, public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Debris-LEO1280.jpg). Unchanged. A visualisation of tracked objects in low Earth orbit; about 95% of them are debris rather than working satellites. Dots are not to scale.*

## Facts versus predictions

- **Facts:** the content of SpaceX's application and the FCC grant of 25 November 2026, including milestones and the deferred disposal waiver; the petitions; Nvidia's announcement; the results of the cited papers; Starcloud-1's in-orbit test.
- **Assessments:** heat rejection and launch cost, not sunlight, decide feasibility; orbital inference and processing of space data are the most plausible first uses; the FCC's narrow remit leaves astronomy and environmental questions largely unregulated.
- **Predictions (our opinion):** the first Starmind satellites may well launch in 2027 or 2028, but reaching 100,000 by 2035 would need launch rates far beyond today's. The constellation will probably be smaller than one million unless launch costs fall towards the levels Google's paper projects. Disputes over disposal orbits and brightness are likely to continue.

## FAQ

**Did the FCC really approve one million satellites?**
Yes, in part: 1,000,000 satellites at 500 to 1,002 km, with conditions. The disposal waiver was deferred.

**When must SpaceX launch them?**
First satellite by November 2033, 10% by 2035, 50% by 2038 and all by 2040. Musk expects first launches in the third quarter of 2027.

**Why put data centres in space?**
To use near-constant sunlight and relieve power grids. Research says heat, mass, launch costs and lifetimes decide whether it pays off.

**How do you cool computers in space?**
By radiating heat from large radiators. One study estimates about 2,500 m² of radiator per megawatt.

**What about astronomy and debris?**
Astronomers warn of bright satellites, infrared and radio noise; more objects raise the risk of collision cascades.

## What we could not verify

- **Final satellite design.** SpaceX has not published Starmind's size, mass or brightness. The 150-metre figure is Jonathan McDowell's estimate, quoted by Sky & Telescope.
- **The 220 kW power figure** is TechCrunch's reporting; Nvidia's release does not state it.
- **The application narrative** is quoted from a copy published by The Register's media server; the FCC's own filing system did not load from our location. The FCC grant is quoted from a copy hosted by a third party; we found no differences from the FCC's public notice and press reports, but did not compare it page by page with an FCC-hosted original.
- **Costs and timelines** in the papers are model estimates; none has been tested at scale. Several papers are arXiv preprints.
- **Musk's 2027 launch target** is a company expectation, not a commitment in the licence.

## Sources

- SpaceX: [Application for Launch and Operating Authority for the SpaceX Orbital Data Center System, narrative (PDF)](https://regmedia.co.uk/2026/02/05/spacex-orbital-dc-sat-narrative.pdf)
- FCC: [Public Notice DA 26-113, 4 February 2026](https://docs.fcc.gov/public/attachments/DA-26-113A1.txt), [Memorandum Opinion and Order and Authorization DA 26-1273, 25 November 2026 (PDF copy)](https://eu-assets.contentstack.com/v3/assets/blt23eb5bbc4124baa6/bltf4cdf2af47159e12/6b071c5f5506bb38bca5b0ec/FCC_report_and_order_on_SpaceX_Starmind_AI_constellation_11-25-2026.pdf)
- BBC News: [Musk's SpaceX applies to launch a million satellites into orbit](https://www.bbc.com/news/articles/cyv5l24mrjmo)
- Sky & Telescope: [FCC Greenlights Controversial Plan for 1 Million AI Data Center Satellites](https://skyandtelescope.org/astronomy-news/fcc-greenlights-controversial-plan-for-1-million-ai-data-center-satellites/)
- American Astronomical Society: [AAS statement on FCC approval of SpaceX's orbital data center system](https://aas.org/press/spacex-data-center-fcc-approval)
- Nvidia: [NVIDIA Launches Vera Rubin NVL72 Space Computing Platform in Partnership With SpaceX](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex)
- TechCrunch: [SpaceX is planning to launch $19 billion of chips into space every year](https://techcrunch.com/2026/12/01/spacex-is-planning-to-launch-19-billion-of-chips-into-space-every-year/)
- CNBC: [Nvidia-backed Starcloud trains first AI model in space](https://www.cnbc.com/2025/12/10/nvidia-backed-starcloud-trains-first-ai-model-in-space-orbital-data-centers.html)
- arXiv: [Orbital Data Centers: Spacecraft Constraints and Economic Viability](https://arxiv.org/abs/2604.27197) (Turyshev)
- arXiv: [Towards a future space-based, highly scalable AI infrastructure system design](https://arxiv.org/abs/2511.19468) (Google, Project Suncatcher)
- arXiv: [The Cost and Network Limits of Space-Based AI Compute](https://arxiv.org/abs/2607.14172) (van Berkel)
- arXiv: [Reduced-Mass Orbital AI Inference via Integrated Solar, Compute, and Radiator Panels](https://arxiv.org/abs/2604.07760) (Gaalema et al.)
- Journal of Geophysical Research: [Kessler and Cour-Palais, Collision frequency of artificial satellites: The creation of a debris belt (1978)](https://doi.org/10.1029/JA083iA06p02637)
- IEA: [Energy and AI](https://www.iea.org/reports/energy-and-ai)
- NOIRLab: [Starlink satellites imaged from CTIO](https://noirlab.edu/public/images/iotw1946a/)
