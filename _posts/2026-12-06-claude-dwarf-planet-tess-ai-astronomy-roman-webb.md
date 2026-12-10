---
layout: post
title: "Claude, a Dwarf-Planet Candidate Hidden in Old Telescope Data, and How AI Is Changing Astronomy"
date: 2026-12-06 07:00:00 +0100
slug: claude-dwarf-planet-tess-ai-astronomy-roman-webb
excerpt: "A PhD student asked Claude to look for Planet Nine. Five hours later the AI had found something else: a bright, distant object 700 to 900 kilometres across, hidden in public TESS images since 2019. An MIT team found the same object independently. We explain the science, the shift-and-stack method, what the find does and does not prove, and how machine learning is reshaping astronomy from exoplanets to Rubin, Webb and the new Roman Space Telescope."
description: "A detailed, scientific explainer: the trans-Neptunian dwarf-planet candidate TESS TNO-2, found by Nolan Koblischke with Anthropic's Claude and independently by Te Han's MIT team in TESS full-frame images; its estimated size and orbit; how shift-and-stack works; the 2026 ED138 discovery by Rubin; machine learning for exoplanets, transients, gravitational lenses and JWST data; the first images from NASA's Nancy Grace Roman Space Telescope; plus what we could not verify and an FAQ."
tags: [AI, astronomy, Claude, Anthropic, dwarf planet, trans-Neptunian objects, TESS, shift and stack, Planet Nine, MIT, Vera C. Rubin Observatory, LSST, James Webb Space Telescope, Nancy Grace Roman Space Telescope, exoplanets, machine learning, gravitational lensing]
image: /assets/img/2026-12-06-claude-dwarf-planet-header.jpg
image_alt: "Pluto in true colour, a pale beige and reddish globe with a large bright heart-shaped plain, against a black background"
image_credit: "Image: NASA/Johns Hopkins University Applied Physics Laboratory/Southwest Research Institute/Alex Parker, “Pluto in True Color – High-Res” (14 July 2015), public domain, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Pluto_in_True_Color_-_High-Res.jpg (scaled to 1,920 px and re-encoded as JPEG)"
image_license: "Public domain"
image_license_url: "https://commons.wikimedia.org/wiki/File:Pluto_in_True_Color_-_High-Res.jpg"
image_description: "Pluto as seen by NASA's New Horizons spacecraft on 14 July 2015. Pluto is the best-known dwarf planet. The new candidate described in this post is estimated at roughly one third of Pluto's diameter; no close-up image of it exists, and this picture does not show it."
faq:
  - question: "Did Claude discover a new dwarf planet?"
    answer: "Claude, directed by University of Toronto PhD student Nolan Koblischke, found a new dwarf-planet candidate in public TESS images. An MIT team led by Te Han found the same object independently and lists it as TESS TNO-2. It is a candidate: the International Astronomical Union has not classified it as a dwarf planet, and its size depends on an unmeasured surface reflectivity."
  - question: "How big is the object and where is it?"
    answer: "Anthropic's post estimates 700 to 900 kilometres across, about one third of Pluto's diameter. The MIT preprint gives an orbit with an average distance of about 62.6 astronomical units from the Sun, a closest approach of about 34.4 and a current distance of about 56.9 astronomical units. One astronomical unit is about 150 million kilometres."
  - question: "Was Planet Nine found?"
    answer: "No. The prompt asked Claude to look for Planet Nine, a proposed but never observed large planet. The search found a dwarf-planet candidate instead. Planet Nine remains hypothetical."
  - question: "What is shift and stack?"
    answer: "A method for finding objects too faint to see in single images. Astronomers shift each image along a guessed path of motion so that the moving object's light falls on the same pixels, then add the images. Because the true path is unknown, a search tries thousands of possible paths and must then confirm any detection in independent data."
  - question: "Which new space telescope started work in early December 2026?"
    answer: "NASA's Nancy Grace Roman Space Telescope, launched on 30 August 2026, released its first images on 7 December 2026. It is still being commissioned; NASA expects full science operations by 1 January 2027."
  - question: "Can AI results in astronomy be trusted?"
    answer: "Only after independent confirmation. In this case the candidate was recovered in images from several other telescopes, including one image not used to fit the orbit, and found independently by a second team. Machine-learning tools in astronomy are usually tested with fake signals injected into real data and checked against other observations."
audio: /assets/audio/claude-dwarf-planet-tess-ai-astronomy-roman-webb.mp3
audio_voice: Andrew
audio_duration: "22:50"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 80, title: "The short version"}
  - {t: 166, title: "Key terms in plain English"}
  - {t: 226, title: "What was found"}
  - {t: 459, title: "How big, and how far?"}
  - {t: 643, title: "The method"}
  - {t: 749, title: "The context"}
  - {t: 825, title: "AI in astronomy"}
  - {t: 1057, title: "The new telescope"}
  - {t: 1190, title: "What the dwarf-planet story does and…"}
audio_de: /assets/audio/claude-dwarf-planet-tess-ai-astronomy-roman-webb-de.mp3
audio_de_voice: Conrad
audio_de_duration: "28:26"
audio_de_chapters:
  - {t: 0, title: "Einleitung"}
  - {t: 100, title: "Das Wichtigste in Kürze"}
  - {t: 289, title: "Was gefunden wurde"}
  - {t: 572, title: "Wie groß und wie weit entfernt?"}
  - {t: 789, title: "Die Methode"}
  - {t: 930, title: "Der Zusammenhang"}
  - {t: 1020, title: "KI in der Astronomie"}
  - {t: 1313, title: "Das neue Teleskop"}
  - {t: 1476, title: "Was die Zwergplaneten-Geschichte zeigt…"}
  - {t: 1625, title: "Was wir nicht überprüfen konnten"}
---

Astronomers have catalogued more than 6,000 planets around other stars, yet finding a sizeable new body in our own solar system has become rare. In November 2026, one turned up in public archives. A University of Toronto PhD student asked Anthropic's AI model **Claude** to search old images from NASA's **TESS** space telescope, and within hours it had found a bright, distant object that may be large enough to be a dwarf planet. At almost the same time, a team at **MIT** found the same object with its own search.

This post explains what was found, how the search worked, and what is and is not established. It then looks at the wider role of AI and machine learning in astronomy, at recent results from the **James Webb Space Telescope**, and at the telescope that has just begun its work: NASA's **Nancy Grace Roman Space Telescope**.

*Editor's note: this post was published on 9 December 2026 and backdated to 6 December as part of a series. It cites sources dated after its post date, including Anthropic's research post of 8 December and NASA's release of Roman's first images on 7 December.*

## The short version

- **The find (fact):** Nolan Koblischke, an astrophysics PhD student at the University of Toronto who normally studies galaxies, used Claude to find a new dwarf-planet candidate in TESS images from 2019, 2022 and 2023. Claude wrote its own search software and found the object in just under five hours.
- **Independent confirmation (fact):** an MIT team led by Te Han listed the same object as **TESS TNO-2** in a preprint reporting eleven new objects beyond Neptune. Koblischke has since joined that paper as a co-author.
- **Size and orbit (estimate):** about **700 to 900 kilometres** across according to Anthropic's post, roughly one third of Pluto's diameter. Its orbit takes it to nearly twice Pluto's greatest distance from the Sun.
- **Status:** a **candidate**, not an officially recognised dwarf planet. The MIT paper is not yet peer-reviewed. **Planet Nine was not found.**
- **The bigger picture:** machine learning already helps find exoplanets, sort millions of nightly alerts from the Rubin Observatory, spot gravitational lenses and pull faint galaxies out of Webb images.
- **The "new telescope":** NASA's Roman Space Telescope released its first images on **7 December 2026**; full science operations are expected by **1 January 2027**.

## Key terms in plain English

- **Trans-Neptunian object (TNO):** any body in the solar system that orbits the Sun, on average, farther out than Neptune. Pluto is the best-known example.
- **Dwarf planet:** in the International Astronomical Union's 2006 definition, a body that orbits the Sun and is massive enough to be round, but has not cleared its orbit of other bodies.
- **Astronomical unit (au):** the average distance between Earth and the Sun, about 150 million kilometres.
- **Absolute magnitude (H):** how bright an object would appear at a standard distance. Smaller numbers mean brighter. Brighter usually means larger, but only if you know how reflective the surface is.
- **Albedo:** the fraction of light a surface reflects. Dark, sooty ice might reflect less than a tenth of the light; fresh ice much more.
- **Preprint:** a scientific paper posted publicly before peer review.

## What was found

### A prompt about Planet Nine

Anthropic published Koblischke's own account on 8 December 2026. He writes that when the model **Claude Fable 5.2** came out in early November, he gave it several hard astrophysics problems. One was to look for **Planet Nine**, a large planet beyond Neptune that some astronomers have proposed to explain the clustered orbits of distant objects, but that no one has ever observed.

His prompt, published in full, asked Claude to "find Planet 9" in public datasets, and added that "at the very least" it could find a new dwarf-planet candidate brighter than an absolute magnitude of 4.5. According to Anthropic's footnotes, that brightness corresponds to roughly 500 kilometres, "roughly where an icy body becomes a likely dwarf planet". The prompt also included the line: "This may sound tough, that's because it is."

"In just under five hours," the post says, "Claude found an exceptionally bright new dwarf planet candidate. It was not Planet 9, but it ranks around 20th by estimated size among known dwarf planets and candidates."

### How the object was confirmed

The candidate first appeared in a TESS field from **December 2019**. Because a search that tries many paths "invariably" produces convincing flukes, a real object has to show up again where the laws of orbital motion predict. Claude found it again in TESS images from **2022 and 2023**, then in images from the ground-based **Zwicky Transient Facility**, and then at predicted positions in **Pan-STARRS** images from **2010 to 2014**. Over four years it had moved across the sky by about seven times the width of the full Moon.

Koblischke then contacted Matthew Holman and Mario Jurić, who had recently described the Rubin Observatory's first dwarf-planet candidate. On Jurić's suggestion he checked an image from Japan's **Subaru Telescope** in Hawaii, taken on 3 December 2019. "The object sat exactly where predicted." This was the strongest evidence, the post explains, because that image had not been used to calculate the orbit. Koblischke submitted the measurements to the **Minor Planet Center**, the International Astronomical Union's clearing house for such discoveries.

Scientific American quotes him: "Given that the object was observed by these telescopes, I knew it was real. I knew it wasn't just a code error."

### An independent discovery at MIT

On 16 November, Koblischke saw a new preprint from the MIT team. Titled "Eleven Trans-Neptunian Objects and Eight Candidates Discovered by TESS", it describes a blind search of TESS images taken between July 2018 and 6 November 2026, covering 572 camera fields in 95 observing periods. The team found **eleven new TNOs**, each seen in two to five TESS periods and confirmed in older ground-based images, plus eight unconfirmed candidates. The search also recovered 314 already known objects, which is a useful check that the method works.

The largest of the eleven, **TESS TNO-2**, was Koblischke's object. "Their search was far broader than mine," he writes, "and mine started from their earlier paper." The MIT team also used AI, including several Claude models and OpenAI's Codex, for help with analysis code and figures, "however, they did not have AI drive the search". Koblischke had five extra observations from Subaru and the Isaac Newton Telescope. Combining all measurements gave an orbit about four times as precise as the team's original fit, and he joined the paper as a co-author.

![Artist's impression of NASA's TESS spacecraft, with four cameras pointing upward from a box-shaped body and two blue solar panels, against a black background](/assets/img/2026-12-06-claude-dwarf-planet-tess.jpg)

*Illustration: NASA, “Transiting Exoplanet Survey Satellite artist concept (black background)” (2014), public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Transiting_Exoplanet_Survey_Satellite_artist_concept_(black_background).png). Converted to JPEG. TESS was built to find planets around other stars, but its wide, repeated images of the sky also record slow-moving objects in the outer solar system.*

## How big, and how far?

### Size depends on reflectivity

Astronomers can measure an object's brightness and distance quite precisely. Its size is harder, because a small bright object and a large dark one can look the same. Anthropic's post estimates **700 to 900 kilometres**, "depending on how reflective its surface is". Its footnote explains: about 700 kilometres for an albedo of 0.11, while "the MIT team quotes about 910 kilometres for 0.08". In its data table, the MIT preprint gives an absolute magnitude of about 3.6 and a size range of 520 to 1,300 kilometres across the albedos it considers. Scientific American reports that the teams hope to use a radio telescope to measure the object's heat directly, which would pin down its size.

For comparison, Pluto is about 2,377 kilometres across. The candidate is therefore roughly a third of Pluto's diameter.

### An elongated orbit

The MIT table lists TESS TNO-2's orbit as follows. These are the paper's figures; the conversions to kilometres are our approximate calculations:

- **Average distance from the Sun (semi-major axis):** about 62.6 au, roughly 9.4 billion kilometres.
- **Eccentricity:** about 0.45, which means a clearly stretched ellipse rather than a circle.
- **Closest approach (perihelion):** about 34.4 au, roughly 5.1 billion kilometres, a little outside Neptune's orbit.
- **Farthest point (aphelion):** by our calculation about 91 au, roughly 13.6 billion kilometres. Anthropic's post puts it simply: "At its farthest from the Sun, the object is nearly twice as far out as Pluto."
- **Tilt of the orbit (inclination):** about 16 degrees to the plane of the planets.
- **Current distance:** about 56.9 au, roughly 8.5 billion kilometres.

Using Kepler's third law, an orbit of this size corresponds to roughly 500 years per trip around the Sun. This is our derived estimate, not a figure from the paper.

### Why no one saw it before

The object lies only about 5 degrees from the plane of the Milky Way, according to the MIT abstract. There, the sky is so crowded with stars that faint moving objects are lost among them, so large surveys usually avoid it. Anthropic's post notes that Malena Rice and Greg Laughlin searched the same TESS images in 2020 and "might have found the object" if they had tried more paths. Laughlin told Scientific American that "suddenly 'small-timers' are relevant again", comparing today's AI-assisted researchers to the gentleman astronomers of the 19th century.

## The method: shift and stack, explained

TESS takes more than a thousand images of each patch of sky over about 27 days. A faint distant object contributes only a tiny amount of light to each image, buried in noise from the detector and the sky. Simply adding the images would smear the moving object's light along a streak.

**Shift and stack** solves this. Before adding the images, the software shifts each one to follow a guessed path of motion, so that the object's light lands on the same pixels every time. Stars do not move, so they are modelled and subtracted first. If the guess is right, the faint dot grows out of the noise. Because the speed and direction of an unknown object are not known, the search has to try many paths.

Two steps are the hardest:

- **Removing the stars.** Any starlight left behind can line up by chance and mimic a moving object. Anthropic writes that Claude "spent more effort on this than on any other part of the method", testing its approaches on fake objects planted in real images. The MIT team subtracted every star in the Gaia catalogue using a dedicated software package.
- **Separating real objects from flukes.** Trying up to 25,000 paths per patch of sky, as Claude did, raises the chance of finding faint objects, but it also produces more false alarms. That is why confirmation in independent data, ideally images not used to fit the orbit, is essential.

**Assessment:** the AI did not invent a new method. Shift and stack is an established technique. What changed is speed and reach: an agent wrote, tested and ran a full search pipeline in hours, starting from a short prompt.

## The context: Rubin's 2026 ED138 and how many objects remain

The TESS find came weeks after another discovery. In October 2026, a team using the **Vera C. Rubin Observatory** in Chile announced **2026 ED138**, the first dwarf-planet candidate found in Rubin data. Its preprint gives an absolute magnitude of 3.19, implying a diameter of 612 to 1,530 kilometres depending on albedo, and an average distance of about 43 au. Te Han's MIT team then found it in TESS images taken years before its discovery, which gave them the idea for their wider search.

Only five dwarf planets are officially recognised: Ceres, Pluto, Haumea, Makemake and Eris. Anthropic's post adds four that are widely accepted but not formally recognised, Gonggong, Quaoar, Sedna and Orcus, and about 20 strong candidates larger than 600 kilometres. The Rubin team estimates that about three more objects this bright remain undiscovered away from the Milky Way's band, "and probably more" within it.

![The Vera C. Rubin Observatory on a mountaintop in Chile at night, its dome lit under a starry sky](/assets/img/2026-12-06-claude-dwarf-planet-rubin.jpg)

*Photo: Rubin Observatory/NSF/AURA/B. Quint, “Rubin Observatory at Night” (2021), CC BY 4.0 ([licence](https://creativecommons.org/licenses/by/4.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Rubin_Observatory_at_Night_(rubin_DSC1138-CC).jpg). Scaled to 1,920 px width. Rubin began its ten-year Legacy Survey of Space and Time on 30 June 2026.*

## AI in astronomy: from exoplanets to millions of alerts

The dwarf-planet story is new in one respect: a general-purpose language model planned and ran the search. Machine learning itself has been part of astronomy for years.

### Exoplanets

In 2017, Christopher Shallue of Google and Andrew Vanderburg trained a neural network on Kepler data and found **Kepler-90i**, an eighth planet around the star Kepler-90, making it the first known system to match our solar system's number of planets. In 2021, NASA's deep-learning tool **ExoMiner** validated **301 new exoplanets** among existing Kepler candidates. Both cases used AI to sort large numbers of weak signals, with statistical tests deciding which ones count as planets.

### Transients: things that change

A **transient** is an object that appears, brightens or fades, such as a supernova. In October 2023, Northwestern University reported that **BTSbot**, a system working with the Zwicky Transient Facility, had detected, confirmed, classified and reported a supernova, SN 2023tyk, without human involvement.

That matters for the **Rubin Observatory**, which began its ten-year **Legacy Survey of Space and Time** on 30 June 2026. According to Rubin, it collects about ten terabytes of data per night and produces as many as seven million alerts about changes in the sky. No team of humans can look at them all. Automated "alert brokers" such as ALeRCE, AMPEL, ANTARES, Fink, Lasair and Pitt-Google filter and classify the stream, often with machine-learning models.

### Gravitational lenses

A **gravitational lens** forms when a massive galaxy bends the light of a more distant one into arcs or rings. In March 2025, the **Euclid** space telescope team reported 497 strong-lens candidates in its first quick data release. Machine-learning models first screened about a million galaxies, then volunteers in the Space Warps citizen-science project and experts inspected the best candidates. It is a good example of AI and humans working in sequence.

### Webb: AI that sees deeper

For the **James Webb Space Telescope**, a team led by Yuduo Guo at Tsinghua University published **ASTERIS**, a self-supervised AI model that removes noise from images, in the journal Science. Sky and Telescope reported in March 2026 that it detects sources about a full magnitude fainter, and that applied to Webb's JADES deep-field images it turned up 162 candidate early galaxies. The team estimates a false-positive rate of about 10 per cent at that depth and checked candidates with Webb's colour filters and with deeper archival images.

## Recent Webb results worth knowing

Not every Webb result involves AI. Two from November 2026:

- **The most distant "little red dot".** Little red dots are compact, red objects in the early universe that may be growing supermassive black holes. A Kavli IPMU press release of 25 November 2026 reports a candidate named **CW-LRD-z10**, seen about 400 to 500 million years after the Big Bang, found by combining Webb's near- and mid-infrared cameras in the COSMOS-Web survey and confirmed with spectroscopy.
- **Clues inside an exploded star.** NASA reported on 23 November 2026 that Webb's mid-infrared map of dust in the supernova remnant **Cassiopeia A** supports the idea that layers inside the original star merged, possibly hours before it exploded.

## The new telescope: Roman's first images

The prompt for this article mentioned a new space telescope that had just started work. The verified answer is NASA's **Nancy Grace Roman Space Telescope**, with one important nuance.

- **Launch:** Roman launched on a SpaceX Falcon Heavy rocket from Kennedy Space Center on **30 August 2026**, and travelled to an orbit around the Sun–Earth Lagrange point L2, about 1.5 million kilometres from Earth.
- **First images:** NASA released seven first images on **Monday, 7 December 2026**, at the American Geophysical Union's annual meeting in San Francisco. They include a Carina Nebula image of more than a billion pixels, a mosaic of the Milky Way's centre stitched from 28 fields of view with about 300 million stars, and a test of the Coronagraph Instrument on the star Beta Carinae. The largest image contains more than 10 billion pixels.
- **Not yet full science:** NASA says commissioning continues, "with full science operations expected to begin by Friday, Jan. 1, 2027."

So Roman did not formally start its science mission last week. It showed what it can do. Roman is designed to survey large areas of the sky at high resolution, to study dark energy and dark matter, and to find thousands of exoplanets through a technique called microlensing, which detects the brief brightening of a distant star when a closer star, and any planet orbiting it, passes in front of it and its gravity bends and focuses the light. Its data will be public, and NASA says ground stations receive about 1.4 terabytes of science data per day. **Prediction (our opinion):** datasets of this size will rely heavily on automated and AI-assisted analysis, much like Rubin's.

We checked two other candidates. China's **Xuntian** survey telescope is currently expected to launch in 2027. ESA's **PLATO** planet hunter, once planned for December 2026, is now expected in early 2027. Neither started work in early December 2026.

![Illustration of NASA's Nancy Grace Roman Space Telescope in space, a silver spacecraft with a large sunshade against a dark, starry background](/assets/img/2026-12-06-claude-dwarf-planet-roman.jpg)

*Illustration: NASA, “Nancy Grace Roman Space Telescope Illustrations (Roman Space Telescope Still 2)”, public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nancy_Grace_Roman_Space_Telescope_Illustrations_(Roman_Space_Telescope_Still_2).jpg). Re-encoded as JPEG. An artist's view, not a photograph.*

## What the dwarf-planet story does and does not show

- **It shows** that a general AI model can plan and carry out a real scientific search on public data, and that its result can survive independent checks.
- **It shows** that the archives hold more than has been found. "Some have likely been photographed already without anyone noticing, as ours was more than a decade ago," Koblischke writes.
- **It does not show** that AI replaced astronomers. Human experts suggested the decisive archival check, a second team found the object independently, and the orbit and size still need follow-up.
- **It does not settle** the object's size or status. A precise albedo measurement and a longer orbital record are needed, and only the International Astronomical Union can classify a dwarf planet.

**Assessment:** the most important lesson may be about verification. As AI-assisted discoveries multiply, the bottleneck moves from finding candidates to confirming them. Laughlin is optimistic: "You know exactly what the orbit is, so there's a huge difference between finding them in the exabyte seas of data and then confirming them with relatively modest telescopes."

## Facts versus predictions

- **Facts:** the discovery account in Anthropic's post; the MIT preprint's numbers; the independent detections; Rubin's start date and alert volume; Roman's launch date, first images and planned start of science operations; the earlier AI results cited.
- **Estimates:** the object's size (700 to 900 kilometres, depending on albedo), our derived aphelion and orbital period.
- **Predictions (our opinion):** more dwarf-planet candidates will be found in archival data near the Milky Way's band, many with AI help; Roman and Rubin will push astronomy further towards automated analysis; verification capacity, not detection, will become the limiting factor.

## FAQ

**Did Claude discover a new dwarf planet?**
It found a dwarf-planet candidate, guided by a PhD student, and an MIT team found the same object independently. It is not officially a dwarf planet.

**How big is it and where is it?**
About 700 to 900 kilometres across, according to Anthropic's estimate, on an elongated orbit between about 34 and 91 astronomical units from the Sun.

**Was Planet Nine found?**
No. Planet Nine remains a hypothesis.

**What is shift and stack?**
Shifting many images along a guessed path of motion and adding them, so that a faint moving object becomes visible.

**Which new telescope started work in early December?**
NASA's Roman Space Telescope released its first images on 7 December 2026. Full science operations are expected by 1 January 2027.

**Can AI discoveries be trusted?**
Only after independent confirmation, which this candidate has partly received.

## What we could not verify

- **The final size and orbit.** Both depend on further observations; the MIT preprint is not yet peer-reviewed, and we did not see a Minor Planet Center designation for the object.
- **The ranking "around 20th".** This is Anthropic's estimate based on Mike Brown's tally of candidates; rankings change with new size measurements.
- **The model's working process.** We rely on Koblischke's own account of what Claude did. We did not see the code or the full session.
- **The earlier amateur find.** Anthropic mentions a separate dwarf-planet candidate of roughly 600 kilometres found by amateurs with AI help; we did not check it.
- **Our derived figures.** The aphelion of about 91 au and the orbital period of about 500 years are our calculations from the MIT preprint's values.

## Sources

- Anthropic: [Using Claude to find a new dwarf planet candidate in public telescope data (Nolan Koblischke, 8 December 2026)](https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data)
- Scientific American: [Astronomer discovers new dwarf planet with Anthropic's Claude](https://www.scientificamerican.com/article/astronomer-discovers-new-dwarf-planet-with-anthropics-claude/)
- arXiv: [Han et al., Eleven Trans-Neptunian Objects and Eight Candidates Discovered by TESS (preprint, November 2026)](https://arxiv.org/abs/2611.18452)
- arXiv: [Han et al., Seven Years of TESS Precovery Observations of the Dwarf-planet Candidate 2026 ED138 (preprint, October 2026)](https://arxiv.org/abs/2610.40106)
- arXiv: [Holman et al., 2026 ED138: A Large Trans-Neptunian Object in Early Rubin Observatory Data (preprint, October 2026)](https://arxiv.org/abs/2610.38693)
- arXiv / Planetary Science Journal: [Rice and Laughlin, Exploring Trans-Neptunian Space with TESS (2020)](https://arxiv.org/abs/2010.13791)
- NASA: [NASA Releases First Images From Nancy Grace Roman Space Telescope](https://www.nasa.gov/news-release/nasa-releases-first-images-from-nancy-grace-roman-space-telescope/)
- NASA Science: [Roman's First Images to be Revealed at AGU26 (1 December 2026)](https://science.nasa.gov/astrophysics/programs/cosmic-origins/community/romans-first-images-to-be-revealed/) and [Roman Launch](https://science.nasa.gov/mission/roman-space-telescope/roman-launch/)
- Rubin Observatory: [Rubin Observatory begins the Legacy Survey of Space and Time (30 June 2026)](https://rubinobservatory.org/news/action-rubin-lsst-begins) and [Alerts and brokers](https://rubinobservatory.org/for-scientists/data-products/alerts-and-brokers)
- NASA Science: [New Deep Learning Method Adds 301 Planets to Kepler's Total Count](https://science.nasa.gov/universe/exoplanets/new-deep-learning-method-adds-301-planets-to-keplers-total-count/)
- The Astronomical Journal: [Shallue and Vanderburg, Identifying Exoplanets with Deep Learning (2018)](https://doi.org/10.3847/1538-3881/aa9e09)
- Northwestern Now: [First supernova detected, confirmed, classified and shared by AI (2023)](https://news.northwestern.edu/stories/2023/10/first-supernova-detected-confirmed-classified-and-shared-by-ai)
- Space Warps: [Space Warps helps to find 497 spectacular lenses in Euclid data (2025)](https://blog.spacewarps.org/2025/03/19/space-warps-helps-to-find-497-spectacular-lenses-in-euclid-data/)
- Sky and Telescope: [AI Reveals New Galaxies in James Webb Space Telescope Images](https://skyandtelescope.org/astronomy-news/ai-reveals-new-galaxies-in-james-webb-space-telescope-images/) and Science: [Deeper detection limits in astronomical imaging using self-supervised spatiotemporal denoising](https://doi.org/10.1126/science.ady9404)
- Kavli IPMU: [Researchers uncover the furthest Little Red Dot in our universe (25 November 2026)](https://www.ipmu.jp/en/20261125-LRD)
- NASA Science: [NASA's Webb Shows How Supernova Dust Chronicles Star Evolution](https://science.nasa.gov/missions/webb/nasas-webb-shows-how-supernova-dust-chronicles-star-evolution/)
- ESA: [Plato mission page](https://www.esa.int/missions/about-us/directorates/science/plato)
