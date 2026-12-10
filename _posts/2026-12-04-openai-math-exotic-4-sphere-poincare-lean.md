---
layout: post
title: "OpenAI Claims to Disprove the Smooth Four-Dimensional Poincaré Conjecture: Exotic 4-Spheres, Two Lean Proofs and a Year of AI Mathematics"
date: 2026-12-04 07:00:00 +0100
slug: openai-math-exotic-4-sphere-poincare-lean
excerpt: "On 4 December 2026 OpenAI said an unreleased model had found exotic four-dimensional spheres, which would settle the last open case of a question Henri Poincaré raised in 1904. A computer-checked Lean proof came with it, and a second, independent Lean proof from Anthropic followed days later. We explain what was claimed, what the machine checks do and do not prove, what mathematicians are saying, and how this fits a year of AI results, retractions and protests in mathematics."
description: "A detailed, plain-English explainer: OpenAI's claimed disproof of the smooth 4D Poincaré conjecture (family 381 of github.com/openai/math), exotic 4-spheres, Khovanov homology and skein lasagna, the OpenAI and Anthropic Lean 4 proofs checked by MIT's Andrew Sutherland, what formal verification does and does not show, reactions reported by Nature, and the wider context: IMO gold, AlphaProof, FrontierMath, the Erdős episode, the Navier-Stokes and Riemann Hypothesis claims, OpenAI's withdrawals and the Fields Medallists' declaration."
tags: [AI, mathematics, OpenAI, Anthropic, Poincaré conjecture, exotic spheres, four-manifolds, topology, Lean, Mathlib, formal verification, Khovanov homology, Riemann Hypothesis, Navier-Stokes, IMO, AlphaProof, FrontierMath, Terence Tao]
image: /assets/img/2026-12-04-openai-math-header.jpg
image_alt: "Colourful nested rings and tori on a white background, a computer visualisation of the Hopf fibration"
image_credit: "Image: Niles Johnson, “Hopf Fibration” (2012), CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Hopf_Fibration.png (scaled to 1,920 px and re-encoded as JPEG)"
image_license: "CC BY 4.0"
image_license_url: "https://creativecommons.org/licenses/by/4.0/"
image_description: "A visualisation of the Hopf fibration, a classic way of picturing the three-dimensional sphere as a family of linked circles. It is shown here as an illustration of higher-dimensional spheres in general; it does not depict the exotic four-spheres described in this post, which cannot be drawn faithfully."
faq:
  - question: "Has the smooth four-dimensional Poincaré conjecture been disproved?"
    answer: "OpenAI claimed on 4 December 2026 that it has, and two independent Lean 4 proofs, one from OpenAI and one from Anthropic, have been accepted by Lean's checkers in a public verification by MIT mathematician Andrew Sutherland. That is strong evidence that the headline statement is true as formalised. The written manuscripts are not peer-reviewed, and mathematicians quoted by Nature said they had only begun to study the details."
  - question: "What is an exotic four-sphere?"
    answer: "A space that is the same as the ordinary four-dimensional sphere if you are allowed to stretch and bend it continuously, but not the same once you also require smoothness, meaning no creases or corners in the way coordinates fit together. Exotic spheres were known in dimension seven and some higher dimensions since 1956; dimension four was the last case where nobody knew the answer."
  - question: "What does a Lean proof prove?"
    answer: "Lean is a proof assistant: software that checks every logical step of a proof against a small trusted core. If Lean accepts a proof, the stated theorem follows from the definitions and axioms used. It does not show that the definitions say what mathematicians mean, that any person understands the argument, or that other claims in the accompanying papers are correct."
  - question: "Did OpenAI's AI prove that there are infinitely many exotic four-spheres?"
    answer: "OpenAI's manuscripts claim infinitely many. The Lean proofs, as described by the public verification, cover the existence of at least one. The infinite-family claims rest on the written papers, which have not yet been independently checked."
  - question: "Is this the first major problem solved by AI?"
    answer: "No. In 2026 OpenAI also claimed a Navier-Stokes blow-up result that settled one option of the Clay Millennium Problem, though mathematicians dispute how much it means, and an Anthropic mathematician working with Claude produced a Lean proof of the Riemann Hypothesis that the Lean and Mathlib communities certified as correct. Earlier milestones include AI gold-medal performance at the 2025 International Mathematical Olympiad."
  - question: "Why are some mathematicians critical?"
    answer: "In September 2026, 25 Fields Medallists signed a declaration saying the push by AI companies to solve problems as benchmarks is detrimental to mathematics, citing rushed announcements, attribution and plagiarism concerns and the loss of human understanding. There have also been overstated claims and withdrawn papers."
audio: /assets/audio/openai-math-exotic-4-sphere-poincare-lean.mp3
audio_voice: Andrew
audio_duration: "26:24"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 103, title: "The short version"}
  - {t: 193, title: "Key terms in plain English"}
  - {t: 288, title: "What OpenAI announced on 4 December"}
  - {t: 469, title: "A 120-year-old question"}
  - {t: 578, title: "What an exotic four-sphere is, and how…"}
  - {t: 696, title: "Two Lean proofs, checked at MIT"}
  - {t: 846, title: "What Lean does and does not prove"}
  - {t: 1026, title: "A year of AI mathematics"}
  - {t: 1290, title: "The controversies"}
audio_de: /assets/audio/openai-math-exotic-4-sphere-poincare-lean-de.mp3
audio_de_voice: Conrad
audio_de_duration: "32:33"
audio_de_chapters:
  - {t: 0, title: "Einleitung"}
  - {t: 127, title: "Das Wichtigste in Kürze"}
  - {t: 238, title: "Wichtige Begriffe einfach erklärt"}
  - {t: 355, title: "Was OpenAI am 4. Dezember angekündigt hat"}
  - {t: 569, title: "Eine 120 Jahre alte Frage"}
  - {t: 705, title: "Was eine exotische Vier-Sphäre ist und…"}
  - {t: 849, title: "Zwei Lean-Beweise, geprüft am MIT"}
  - {t: 1040, title: "Was Lean beweist und was nicht"}
  - {t: 1269, title: "Ein Jahr KI-Mathematik"}
  - {t: 1585, title: "Die Kontroversen"}
---

On 4 December 2026, OpenAI added six new manuscripts to its public mathematics repository and made a remarkable claim: an unreleased internal model had found **exotic four-dimensional spheres**. If correct, this settles the last open case of a family of questions that began with the French mathematician **Henri Poincaré** in 1904. It would mean that the **smooth Poincaré conjecture in dimension four**, one of the most famous open problems in topology, is false.

Unusually for an AI claim, the announcement came with a **computer-checked proof** in the proof assistant Lean. Three days later a second, independent Lean proof appeared, produced at **Anthropic**. By 8 December, an MIT mathematician had run both through a battery of checks and reported that Lean accepts them.

This post explains what was claimed, what the key terms mean, what the machine checks do and do not establish, and what mathematicians are saying. It then places the result in the context of a turbulent year for AI in mathematics, from olympiad medals to Millennium Problems, withdrawn papers and a public protest by Fields Medallists.

*Editor's note: this post was published on 9 December 2026 and backdated to 4 December as part of a series. It may cite sources dated after its post date, including Nature's report of 5 December, the Anthropic Lean proof of 7 December and MIT's verification page, last updated on 8 December.*

## The short version

- **The claim (fact that it was made):** on 4 December 2026, OpenAI published six manuscripts, family 381 in its repository, giving two approaches to constructing **exotic four-spheres**. The lead paper is titled "Exotic four-spheres detected by Khovanov homology".
- **The machine check (fact):** OpenAI's Lean proof, and a separate Lean proof from Anthropic that shares no code with it, pass every check in a public verification by **Andrew Sutherland** of MIT. Both prove that a smooth four-dimensional space exists that behaves like the four-sphere but is not smoothly the same as it.
- **What is not yet established:** the written papers are **not peer-reviewed**. The claim of **infinitely many** exotic four-spheres, and the specific Khovanov-homology method, are not what the Lean proofs cover. Mathematicians quoted by Nature had "just started to look at the details".
- **OpenAI's own caveat:** the company calls its manuscripts "a form of raw research data, rather than polished academic papers" and says some unformalized results "could have issues". It withdrew three papers in October after a sign error.
- **The wider picture:** 2026 brought an AI-assisted Lean proof of the **Riemann Hypothesis**, a disputed **Navier-Stokes** result and a declaration by 25 Fields Medallists that AI companies' goals and mathematics are "severely misaligned".

## Key terms in plain English

- **Topology:** the branch of mathematics that studies shapes up to continuous deformation, like stretching rubber without tearing it.
- **n-sphere:** the set of points at a fixed distance from a centre in a space with one more dimension. The surface of a ball is the 2-sphere; the four-sphere, written S⁴, lives in five-dimensional space.
- **Manifold:** a space that looks like ordinary flat space when you zoom in close enough. A four-manifold looks locally like four-dimensional space.
- **Homeomorphic:** the same shape for a topologist: one can be turned into the other by a continuous, reversible deformation.
- **Diffeomorphic:** the same shape for a differential geometer: the deformation must also be smooth, with no creases, so that calculus works the same way on both.
- **Homotopy sphere:** a space that cannot be told apart from a sphere by the basic algebraic tools that detect holes and loops.
- **Exotic sphere:** a space that is homeomorphic to a standard sphere but not diffeomorphic to it.
- **Lean:** a proof assistant, software in which mathematicians write proofs so precisely that a computer can check every step. **Mathlib** is Lean's large shared library of formalised mathematics.
- **Khovanov homology:** an algebraic tool from the 1990s that assigns calculable invariants, meaning fingerprints that do not change under deformation, to knots. **Skein lasagna modules** extend this idea to four-dimensional spaces.

## What OpenAI announced on 4 December

OpenAI's public repository, github.com/openai/math, collects mathematical manuscripts and proof files produced by what it calls "an unnamed internal OpenAI model". According to its README, the catalogue now holds 736 manuscripts in 376 families. On average, each result used "three hours of ChatGPT Pro thinking compute", and over the course of the evaluation the model "was posed approximately 4,000 problems". About 42 per cent of the top-line results have Lean formalisations.

The repository's history page lists six new manuscripts for 4 December under the heading "Exotic four-spheres and the smooth Poincaré conjecture". They "give two approaches to constructing exotic four-spheres, one using Khovanov homology and the other using nonabelian monopoles", a tool from mathematical physics. The six titles are:

- Exotic four-spheres detected by Khovanov homology
- Gluing, sweep operators and skein width in dimension four
- A smoothly knotted two-sphere with infinite cyclic knot group
- Polynomial monopole degrees and infinitely many exotic four-spheres
- The exact Yamabe invariant of an exotic four-sphere
- The connected-sum monoid of smooth homotopy four-spheres

The history page adds: "The accompanying Lean proof establishes that a smooth four-manifold exists which is homeomorphic but not diffeomorphic to the standard four-sphere."

Nature, which reported the claim on 5 December, summarised the lead paper. It constructs an infinite family of spaces and proves that each can be mapped continuously onto the standard four-sphere. It then uses Khovanov homology, through skein lasagna modules, to show that these spaces are not smoothly the same as the ordinary sphere. Nature describes the AI's construction as "infinitely many 4D spaces" that, although spherical in shape, "cannot be mapped onto one another without developing any kinks".

### OpenAI's caveats

OpenAI's repository is unusually explicit about its limits. Its README says:

- "This collection includes results at different stages of verification. Not all have accompanying Lean formalizations."
- "Some of the unformalized results could have issues. We will endeavor to fix any such issues quickly."
- "In our view, these manuscripts are best understood as a form of raw research data, rather than polished academic papers. We defer to the math community completely on matters of credit, precedence, and concurrent work."

These caveats are not hypothetical. On 7 October 2026 the history page recorded that in one manuscript "a sign error invalidates a stabilization-trace cancellation argument and the construction used by two dependent papers". Three manuscripts were withdrawn.

![Black-and-white photograph of Henri Poincaré, a bearded man with glasses in a dark suit, sitting in a chair](/assets/img/2026-12-04-openai-math-poincare.jpg)

*Photo: Henri Manuel, “Henri Poincaré sitting” (before 1912), public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Henri_Poincar%C3%A9_sitting.jpg). Scaled to 1,000 px width. Poincaré (1854–1912) asked in 1904 whether every space that looks like a three-dimensional sphere must be one.*

## A 120-year-old question: from Poincaré to the last open case

In 1904, Poincaré asked whether the three-dimensional sphere is the only finite three-dimensional space in which every loop can be shrunk to a point. Mathematicians later generalised the question to every dimension. There are two versions:

- The **topological** version asks whether every homotopy sphere is homeomorphic to the standard sphere.
- The **smooth** version asks the stronger question of whether it is also diffeomorphic, which would mean no exotic spheres exist in that dimension.

The answers arrived over a century:

- **1956:** John Milnor found exotic spheres in dimension seven, showing that the smooth version fails there.
- **1961:** Stephen Smale proved the topological version for dimensions five and higher.
- **1982:** Michael Freedman proved the topological version in dimension four.
- **2002–2003:** Grigori Perelman proved the original three-dimensional conjecture. He declined both the Fields Medal and the 1 million US dollar Millennium Prize. In three dimensions the smooth and topological versions coincide.

That left one case: is every smooth homotopy four-sphere diffeomorphic to the ordinary one? Dimension four is famously strange. Since the 1980s, mathematicians have known that ordinary four-dimensional space itself admits exotic smooth structures, something that happens in no other dimension. But no one had found an exotic four-sphere, and no one had proved that none exists. Paul Wedrich of the University of Hamburg told Nature: "This is a question about the fundamental nature of smooth four-dimensional spaces, the kind used to model the spacetime we inhabit."

## What an exotic four-sphere is, and how Khovanov homology helps

An analogy helps, though it is imperfect. Imagine two maps of the same territory. A topologist accepts them as the same if every place on one corresponds to a place on the other, without tearing. A differential geometer also requires that the correspondence be smooth everywhere, so that speeds, slopes and other calculus measurements translate cleanly. An exotic sphere is a space that passes the first test against the ordinary sphere but fails the second, everywhere and in every possible way of matching them.

Proving that something is exotic is hard because you must rule out every conceivable smooth matching. Mathematicians do this with **invariants**: quantities that any two diffeomorphic spaces must share. If an invariant differs, the spaces cannot be smoothly the same.

According to Nature, the lead paper uses an invariant built on **Khovanov homology**, invented in the 1990s by Mikhail Khovanov, now at Johns Hopkins University. Its four-dimensional extension, the **skein lasagna module**, came in 2019 from Wedrich and collaborators. The name is a joke: an older tool for knotted loops was nicknamed "skein spaghetti", and the four-dimensional version stacks it in layers. OpenAI's paper says that on the standard sphere, the empty surface spans this module, while on its new spaces certain surfaces represent infinitely many independent classes. In plain terms, the fingerprint of the new spaces is bigger than the sphere's, so they cannot be the sphere.

Robert Gompf of the University of Texas at Austin told Nature that skein lasagna had looked like "a potentially powerful tool, but extremely hard to compute". He added: "I suppose humans would have gotten there eventually, but it seems AI is much better with difficult computations."

## Two Lean proofs, checked at MIT

### Two independent developments

On 8 December, Andrew Sutherland of MIT published a public verification page for two Lean 4 proofs that "the smooth Poincaré conjecture fails in dimension four". He states that the checks were run with Claude Code, Anthropic's coding agent, and the page was last updated on 8 December at 03:12 Vienna time.

- **OpenAI's development** is part of the openai/math repository. The part used for this proof is 2,545 modules with 417,326 lines of Lean.
- **Anthropic's development** was posted on 7 December by **Ciprian Manolescu** of Stanford University in a repository called ExoticFourSphere. According to its README, the Lean code was produced by **Levent Alpöge** at Anthropic. It has 6,421 modules and 722,721 lines.

"They share no code," the page says. The two developments also state the result in slightly different ways. One says that not every smooth four-manifold homotopy equivalent to the four-sphere is diffeomorphic to it. The other says that a compact one exists that is not. OpenAI's also proves the stronger form with "homeomorphic" in place of "homotopy equivalent". Sutherland's page reports proving in Lean that these statements are equivalent, so both developments prove the same core result.

### What was checked

For each development, the page lists checks that all pass. Among them:

- a clean build with no errors;
- an **axiom check**: every theorem depends only on three standard axioms of Lean's logic, so nothing was simply assumed;
- a replay of every step through Lean's own kernel, the small trusted core that checks proofs, and through several independent checkers written by other people;
- Lean's **comparator** tool, which confirms that the proved theorem matches a separately written challenge statement. It reported "Your solution is okay!" for both.

Nature reported that Alpöge had obtained similar results but "opted not to post them online", and that he wrote on X on 5 December that he had sent a manuscript to "pton", possibly a reference to Princeton University, a major centre of four-dimensional topology. Manolescu's posting of the Anthropic Lean code followed two days later.

## What Lean does and does not prove

Formal verification is powerful, but its scope is narrow and precise. Sutherland's own caveats are the clearest statement of it:

- "These checks show that Lean accepts proofs of the stated theorems from the three standard axioms. They say nothing about whether either argument has been read or understood by a mathematician. Anthropic's README says of the accompanying documents, 'We do not claim to understand these documents yet.'"
- "A passing check establishes the statements as Lean elaborates them. Whether they say what 'exotic 4-sphere' is understood to mean is a matter of reading them and Mathlib's definitions of smooth manifolds".

In practice, this means:

- **What is established:** if Mathlib's definitions of smooth manifolds, diffeomorphisms and homotopy equivalences are faithful, and the definitions are widely used and reviewed, then a counterexample to the smooth four-dimensional Poincaré conjecture exists. With two independent proofs and several independent checkers, an error in the logic is very unlikely.
- **What is not established by the Lean checks:** that there are **infinitely many** exotic four-spheres; that the **Khovanov-homology** argument in the lead paper is correct; the claims about knotted spheres, the Yamabe invariant and connected sums; and whether any human understands why the construction works. OpenAI's Lean theorem sits in a part of its code named after the Yamabe invariant, which suggests it follows a different manuscript from the Khovanov paper; we did not confirm this.

Kevin Buzzard of Imperial College London, a leading advocate of Lean, has put the key question for any such proof this way: "what is the statement of the theorem in the Lean code, and does this correspond to the actual theorem statement". For this result, the statements are short enough for experts to read, which is a strength.

## What mathematicians are saying

Reactions so far are interested and cautious. These quotes come from Nature's report of 5 December:

- **Paul Wedrich**, University of Hamburg: "We've just started to look at the details." And: "My understanding is that there are two proposed proofs".
- **Robert Gompf**, University of Texas at Austin, quoted above on the difficulty of skein lasagna calculations and AI's strength with "difficult computations".
- **Ciprian Manolescu**, Stanford University, is "excited", according to Nature, partly because the proof involves new ideas and partly because it builds on his own work on skein lasagna theory with Wedrich and others.

Our assessment: no named mathematician we found has dismissed the result, and none has yet endorsed the written papers. The Lean proofs make the core existence claim far more credible than an unchecked manuscript would be. The deeper mathematical value, whether humans learn something new about four-dimensional space, will take months or years to judge.

![Old photograph of the mathematician Paul Erdős leaning over a table with a young boy, Terence Tao, working on a problem](/assets/img/2026-12-04-openai-math-erdos-tao.jpg)

*Photo: either Billy or Grace Tao, “Paul Erdos with Terence Tao” (1985), CC BY-SA 2.0 ([licence](https://creativecommons.org/licenses/by-sa/2.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Paul_Erdos_with_Terence_Tao.jpg). Shown at its original size. Paul Erdős with a ten-year-old Terence Tao at the University of Adelaide. Problems posed by Erdős became an early test for AI, and Tao is now one of the most prominent voices on AI in mathematics.*

## A year of AI mathematics: from olympiads to Millennium Problems

The four-sphere claim is the latest in a rapid sequence. The milestones below are listed with their verification status.

### Competition mathematics

- **IMO 2024:** Google DeepMind's AlphaProof and AlphaGeometry 2 reached the silver-medal standard at the International Mathematical Olympiad, solving four of six problems for 28 points. Experts first had to translate the problems into Lean. AlphaProof was later described in a Nature paper published in November 2025.
- **IMO 2025:** an advanced version of Gemini Deep Think solved five of six problems for 35 of 42 points, gold-medal level, working in natural language within the 4.5-hour time limit. Its solutions were officially graded and certified by IMO coordinators. OpenAI announced the same score for an experimental model, but, as Ars Technica reported, it did not go through the IMO's official process and instead had former IMO participants grade its answers.

### Research problems

- **Erdős problems, October 2025:** an OpenAI vice president posted that "GPT-5 found solutions to 10 (!) previously unsolved Erdős problems". Thomas Bloom, who maintains the erdosproblems.com database, called this "a dramatic misrepresentation": the model had found existing papers that already solved them. The post was deleted, and Google DeepMind's chief executive Demis Hassabis wrote: "This is embarrassing." Finding forgotten literature is useful, but it is not solving open problems.
- **Navier-Stokes, September 2026:** OpenAI claimed a solution to one formulation of the Clay Millennium Problem on fluid equations, showing that solutions can "blow up" when a specially built external force is applied. Scientific American reported that this is allowed by option C of the official problem statement. Luis Silvestre of the University of Chicago said: "The most important problem is unsolved… The Clay problem is settled, but the main problem for the Navier-Stokes equations is not." In October, King's College London researchers reported that OpenAI's Lean version did not fully match the written proof. Their co-author Alexander Bastounis said: "verifying the correctness of the output of an AI remains exceptionally difficult."
- **Riemann Hypothesis, November 2026:** on 20 November, Anthropic mathematician Levent Alpöge announced that he and Claude had proven the Riemann Hypothesis, the most famous open problem about prime numbers. The Lean source runs to about 17.4 million lines in 175,187 files. The next day, the Lean Focused Research Organization and the Mathlib Initiative stated: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct." Sutherland told Scientific American: "Honestly the chance that anything is fishy here is approximately zero." Yet he also told IEEE Spectrum: "We know now that the Riemann hypothesis is true… But a proof is also supposed to be an argument that other mathematicians can understand, and by that standard we do not yet have one". Kevin Buzzard took the opposite view: "Yes, the Riemann Hypothesis is proven." The Clay Mathematics Institute has not yet recognised it; its rules require, among other things, publication and a waiting period.

### OpenAI's broader list of claims

OpenAI's repository also contains claims that, if correct, would transform theoretical computer science, including manuscripts titled "VP and VNP are different", "The matrix multiplication exponent is nine fourths", "Strongly polynomial linear programming", described as answering Smale's ninth problem, and "The Exponential Time Hypothesis is False". For the last one, OpenAI says an independent working group led by Russell Impagliazzo, Ramamohan Paturi and Ryan Williams will examine the proof. We treat all of these as **claims** until independent experts report.

## The controversies

### Speed versus understanding

On 11 September 2026, 25 Fields Medallists, including Terence Tao, Peter Scholze, James Maynard, Maryna Viazovska and Simon Donaldson, published a declaration. It says that "the push by AI companies to solve mathematical problems as a benchmark is detrimental to the science of mathematics", and that "The goals of the AI companies and the goals of the mathematical community are severely misaligned." It warns that "the mass production at faster and faster pace of 'true/false' statements could destroy fertile ground", and that rushed announcements raise "severe attribution and plagiarism questions".

On the Hard Fork podcast in late November, Tao described a coming era of "Big Math", with large human-AI teams mapping thousands of problems. According to The Decoder's report, he also criticised the big companies' autonomous proofs, saying they produce answers the models cannot explain, and called them "toxic waste" from the companies' point of view: an unwanted by-product of training better models. The Decoder also reports that in October Tao and other mathematicians called for a boycott of OpenAI.

### Credit and timing

Scientific American reported a heated dispute over the Navier-Stokes result: two mathematicians posted a related AI-assisted blow-up result on 7 September, and OpenAI completed its result less than a day later. OpenAI's statement that it defers "completely" to mathematicians on "credit, precedence, and concurrent work" addresses this concern on paper, but the speed of releases makes it hard in practice.

### Benchmarks and conflicts of interest

In January 2025, the research group Epoch AI clarified that OpenAI had commissioned and owns the 300 core problems of its **FrontierMath** benchmark, and has access to the problems and solutions except for a 50-problem holdout set. Epoch said its communication with contributing mathematicians "should have been more systematic and transparent". The episode showed how hard it is to measure AI progress in mathematics when the tested company funds the test.

### Errors at scale

OpenAI's October withdrawals and the Erdős episode show the other side of high-volume output: more results mean more errors and more misleading headlines. Lean helps, because a formal proof either checks or does not, but only about 42 per cent of OpenAI's headline results have formalisations, and formal statements can still differ subtly from what mathematicians mean.

## Facts versus predictions

- **Facts:** OpenAI's 4 December announcement and its six manuscript titles; the repository's caveats and October withdrawals; the two Lean developments and the results of Sutherland's checks; the quotes reported by Nature, Scientific American, IEEE Spectrum and King's College London; the Fields Medallists' declaration; the IMO results; Epoch AI's FrontierMath disclosure.
- **Claims not yet independently verified:** the infinite family of exotic four-spheres; the Khovanov-homology and monopole arguments in the written papers; OpenAI's other claimed results in complexity theory and elsewhere.
- **Predictions (our opinion):** the core existence result will likely be accepted, given two independent formal proofs. The written papers will take months to study and may need corrections. The debate will shift from "can AI prove theorems?" to who gets credit, how results are published, and how humans come to understand proofs they did not write.

## FAQ

**Has the smooth four-dimensional Poincaré conjecture been disproved?**
OpenAI claims so, and two independent Lean proofs of the core statement pass extensive public checks. The written papers are not yet peer-reviewed.

**What is an exotic four-sphere?**
A space that is continuously the same as the ordinary four-sphere but not smoothly the same. Before this claim, none was known.

**What does a Lean proof prove?**
That the stated theorem follows from the definitions and axioms used. It does not show that the definitions match mathematicians' intent, that anyone understands the argument, or that other claims in the papers are correct.

**Did the AI prove there are infinitely many exotic four-spheres?**
The manuscripts claim so; the Lean proofs cover the existence of at least one.

**Why are some mathematicians critical?**
They worry about rushed announcements, credit and plagiarism, errors at scale and the loss of human understanding, as set out in the Fields Medallists' declaration.

## What we could not verify

- **The written proofs.** We did not, and could not, check the mathematics in OpenAI's manuscripts. We rely on Nature's summary, OpenAI's descriptions and Sutherland's verification of the Lean code.
- **Which manuscript the Lean proof follows.** OpenAI's Lean theorem is filed under the Yamabe-invariant part of its code; we did not confirm which written argument it formalises.
- **Alpöge's unpublished manuscript.** Nature reported it; its contents are not public, and "pton" as Princeton is Nature's suggestion, not a confirmed fact.
- **The full Hard Fork interview.** We rely on The Decoder's report for Tao's "toxic waste" remark and the boycott call.
- **The Navier-Stokes timing dispute.** We report it as described by Scientific American; we did not examine the competing papers.
- **Mathlib's definitions.** Whether they capture exactly what topologists mean by an exotic four-sphere is a question for experts; Sutherland's page flags it explicitly.

## Sources

- OpenAI: [openai/math repository](https://github.com/openai/math), including the [README](https://github.com/openai/math/blob/main/README.md) and [history](https://github.com/openai/math/blob/main/history.md) (4 December 2026 and earlier entries)
- Nature: [OpenAI claims another maths breakthrough as Poincaré conjecture falls to AI (5 December 2026)](https://www.nature.com/articles/d41586-026-03994-0)
- MIT, Andrew Sutherland: [Two Lean proofs that the smooth Poincaré conjecture fails in dimension four: verification files](https://math.mit.edu/~drew/exotic4sphere/)
- GitHub, Ciprian Manolescu: [ExoticFourSphere (Anthropic Lean development, 7 December 2026)](https://github.com/manolesc/ExoticFourSphere)
- Lean community blog: [Lean verification of the Riemann Hypothesis](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- Scientific American: [The AI Riemann hypothesis proof is true, independent mathematicians confirm (20 November 2026)](https://www.scientificamerican.com/article/the-ai-riemann-hypothesis-proof-is-almost-certainly-true-independent-mathematicians-attest/)
- IEEE Spectrum: [Inside the Riemann AI Proof Shaking Prime Number Theory (2 December 2026)](https://spectrum.ieee.org/riemann-ai-proof)
- Scientific American: [Did OpenAI solve the wrong Navier-Stokes problem? (21 September 2026)](https://www.scientificamerican.com/article/did-openai-solve-the-wrong-navier-stokes-problem/)
- King's College London: [OpenAI's Navier-Stokes proof called into question (27 October 2026)](https://www.kcl.ac.uk/news/openais-navier-stokes-proof-called-into-question)
- Terence Tao: [A Severe Misalignment of AI in Mathematics (11 September 2026)](https://terrytao.wordpress.com/2026/09/11/a-severe-misalignment-of-ai-in-mathematics/) and [Math and AI declaration](https://mathandai.org/)
- The Decoder: [Terence Tao sees AI ushering in "Big Math," but calls major tech firms' proofs "toxic waste" (28 November 2026)](https://the-decoder.com/terence-tao-sees-ai-ushering-in-big-math-but-calls-major-tech-firms-proofs-toxic-waste/)
- Google DeepMind: [Advanced version of Gemini with Deep Think officially achieves gold-medal standard at the International Mathematical Olympiad (21 July 2025)](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)
- Ars Technica: [Gemini Deep Think learns math, wins gold medal at International Math Olympiad (21 July 2025)](https://arstechnica.com/ai/2025/07/google-deepmind-earns-gold-in-international-math-olympiad-with-new-gemini-ai/) and Axios: [In math Olympiad, OpenAI, Google reach gold level](https://www.axios.com/2025/07/21/openai-deepmind-math-olympiad-ai)
- Nature: [Olympiad-level formal mathematical reasoning with reinforcement learning (AlphaProof, November 2025)](https://www.nature.com/articles/s41586-025-09833-y)
- TechCrunch: [OpenAI's 'embarrassing' math (19 October 2025)](https://techcrunch.com/2025/10/19/openais-embarrassing-math/)
- Epoch AI: [Clarifying the creation and use of the FrontierMath benchmark (January 2025)](https://epoch.ai/latest/openai-and-frontiermath)
