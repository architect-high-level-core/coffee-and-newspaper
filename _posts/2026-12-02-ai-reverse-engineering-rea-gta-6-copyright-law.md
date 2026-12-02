---
layout: post
title: "AI Reverse Engineering, REA and GTA 6: Where Copyright, Licences and Anti-Circumvention Law Draw the Line"
date: 2026-12-02 10:00:00 +0100
slug: ai-reverse-engineering-rea-gta-6-copyright-law
excerpt: "AI agents now decompile and recompile software in days. REA, an open-source toolkit for agent-driven reverse engineering, has passed 480,000 GitHub stars, and leaked console builds of Grand Theft Auto VI triggered a wave of AI-assisted PC ports that Take-Two answered with DMCA notices covering about 7,800 GitHub repositories. What copyright, licence terms, the DMCA and the EU Software Directive actually allow, and where the risks are."
description: "IP and legal problems around AI-driven reverse engineering in December 2026: what REA (Reverse Engineer Anything) does and what its own disclaimer rules out, the GTA 6 leaks and Take-Two's DMCA takedowns of unofficial PC ports on GitHub, Rockstar's mod guidelines, the re3 lawsuit, and the law: copyright in code, EULAs, DMCA section 1201 and its interoperability exception, Articles 5, 6 and 8 of the EU Software Directive, CJEU case law and clean-room reimplementation. Not legal advice."
tags: [AI, reverse engineering, REA, AI agents, MCP, decompilation, static recompilation, GTA 6, Grand Theft Auto VI, Rockstar Games, Take-Two, DMCA, copyright, EULA, EU Software Directive, interoperability, clean-room design, modding, game leaks]
image: /assets/img/2026-12-02-ai-reverse-engineering-rea-gta-6-copyright-law-header.jpg
image_alt: "The downtown Miami skyline at night, with lit high-rise towers reflected in the dark water of Biscayne Bay"
image_credit: "Photo: Don Ramey Logan, “Miami night skyline by Don Ramey Logan” (8 June 2015), CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Miami_night_skyline_by_Don_Ramey_Logan.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "CC BY 4.0"
image_license_url: "https://creativecommons.org/licenses/by/4.0/"
image_description: "Downtown Miami at night, photographed in 2015. Grand Theft Auto VI is set in Vice City, the series' fictional take on Miami, so the skyline stands symbolically for the game discussed in this post. It is not a screenshot and does not show any game, company or person mentioned here."
faq:
  - question: "Is reverse engineering software legal?"
    answer: "It depends on the purpose, the country, how you got the copy and what you publish. Studying how a program behaves while running it is broadly allowed in the EU for lawful users. Decompiling code is allowed in the EU only under narrow conditions for interoperability, and in the US it can be fair use and is covered by a narrow DMCA exception for interoperability. Copying and distributing the protected code or assets is not covered by these exceptions."
  - question: "Is REA illegal to use?"
    answer: "REA is an MIT-licensed open-source tool. Using a tool is not illegal in itself; what matters is what you analyse and what you do with the results. REA's own disclaimer says it is for lawful research, interoperability, preservation and analysis of software you own or are authorised to examine, and it rules out circumventing DRM or anti-cheat systems and copying proprietary code or assets."
  - question: "Why did Take-Two take down GTA 6 PC ports on GitHub?"
    answer: "Take-Two's notices say the projects decompile and recompile leaked Xbox and PlayStation 5 builds of GTA VI into an unauthorised PC version before an official PC release. It argues this infringes its rights to reproduce, adapt and distribute the game, breaches section 2.3 of Rockstar's terms, and facilitates circumvention. GitHub said it could not confirm the anti-circumvention claim but found other valid copyright claims."
  - question: "Does ‘bring your own game files’ make a port legal?"
    answer: "Not automatically. It helps when users own a legitimate copy and the project contains no original code or assets. In the GTA 6 case Take-Two argues that the only files available are leaked ones, so the instruction is misleading. EU interoperability rules also only protect people who have a right to use their copy, which a leaked build does not give."
  - question: "What is clean-room reverse engineering?"
    answer: "A method in which one team studies the original program and writes a functional specification, and a separate team that has never seen the original code writes new code from that specification. It is designed to show that the new program reproduces ideas and functions, which copyright does not protect, rather than protected expression."
  - question: "Is this legal advice?"
    answer: "No. This article explains public documents and general legal principles. Whether a specific project is lawful depends on the facts and the country. Anyone planning to publish a decompilation, a port or a commercial product should talk to a lawyer who knows software and copyright law."
audio: /assets/audio/ai-reverse-engineering-rea-gta-6-copyright-law.mp3
audio_voice: Guy
audio_duration: "18:05"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 92, title: "The short version"}
  - {t: 176, title: "Key terms in plain English"}
  - {t: 241, title: "What REA is, and what it says about…"}
  - {t: 338, title: "GTA 6: launch, leaks and AI-assisted…"}
  - {t: 584, title: "What the law says"}
  - {t: 795, title: "Clean-room design in the age of AI…"}
  - {t: 912, title: "FAQ"}
  - {t: 1016, title: "What we could not verify"}
---

AI agents have made reverse engineering fast. Tasks that once took a skilled person weeks, such as reading a compiled program, naming its functions, translating it to another platform and testing the result, can now be handed to an agent that works through them in hours or days. Two stories from the last few weeks show what that means in practice: the open-source toolkit **REA** keeps growing, and the leak of **Grand Theft Auto VI** console builds led to a burst of AI-assisted PC ports that the publisher is now taking down.

This post explains what happened, which rules apply, and where the legal lines run. We separate clearly between **facts** (what a source reports), **assessments** (our reading) and **predictions**. It builds on our October post on [AI providers' rules for reverse engineering games](https://thearchitecthighlevel.com/2026/10/31/ai-terms-reverse-engineering-games/).

> **Not legal advice.** This article explains public documents and general legal principles in plain words. Laws differ between countries, and whether a specific project is allowed depends on the facts. If you plan to publish a decompilation, a port or a commercial product, talk to a lawyer who knows software and copyright law in your country.

*Editor's note: this post was written on 2 December 2026 as part of a five-part series and uses sources published up to that day.*

## The short version

- **REA (fact):** "Reverse Engineer Anything" is an MIT-licensed toolkit that lets AI agents analyse binaries, apps, websites, firmware and network activity. Its own disclaimer rules out circumventing DRM or anti-cheat systems and copying proprietary code or assets.
- **GTA 6 (fact):** the game launched on 19 November 2026 for PlayStation 5 and Xbox Series X|S only. Leaked console builds appeared online within days, followed by AI-assisted projects to recompile them for PC.
- **Takedowns (fact):** Take-Two's DMCA notices removed the Leonida project and 3,007 related repositories on 24 November; XDA Developers counts 11 notices and about 7,800 removed repositories by 1 December.
- **The law (fact):** EU law allows decompilation only in narrow cases for interoperability, and only for people with a right to use the copy. US law has a narrow interoperability exception to its anti-circumvention rule. Neither covers copying and distributing the protected code or assets.
- **Assessment:** AI changes the speed and scale of reverse engineering, not the legal tests. Leaked builds remove the main legal defences before any code is written.

## Key terms in plain English

- **Reverse engineering:** working out how a product works from the product itself, for example by running it, watching its network traffic or reading its compiled code.
- **Decompilation:** turning machine code back into human-readable source-like code. It always involves copying the program, which is why copyright law cares about it.
- **Static recompilation:** translating a compiled program for one platform into a program that runs natively on another, instead of emulating the original hardware.
- **EULA / terms of service:** the licence contract a user accepts. Many forbid reverse engineering.
- **DMCA:** the US Digital Millennium Copyright Act. It contains the notice-and-takedown system platforms such as GitHub use, and section 1201, which forbids circumventing technical protection measures.
- **Clean-room design:** a method where the people who write new code have never seen the original code (see below).

## What REA is, and what it says about itself

REA is hosted at [github.com/morluto/rea](https://github.com/morluto/rea) and describes itself as "One MCP for reverse engineering across binaries, applications, and runtime behavior". MCP (Model Context Protocol) is the standard that lets AI agents call external tools. According to its README, REA covers native binaries, JavaScript and Electron apps, websites, .NET assemblies, Android apps, firmware and recorded runtime and network activity. The repository was created in April 2026 and, according to GitHub's public API, had more than 480,000 stars on 2 December 2026.

REA's [disclaimer](https://github.com/morluto/rea/blob/main/DISCLAIMER.md) is unusually explicit. The project says it is built for security research, malware analysis, interoperability, software preservation and "debugging or auditing software you own or are authorized to examine". It states that it does not support, and will not help with, "circumventing DRM, license checks, anti-cheat systems or other technical protection measures", "developing game cheats" or "copying proprietary software or reproducing its protected code and assets". It also warns that "possession of a file" does not by itself establish permission.

**Assessment:** the disclaimer does not make every use lawful, and it does not make the tool unlawful. It puts the responsibility where the law puts it: on the person who chooses the target and directs the agent.

![Two Xbox Series consoles, a large black tower and a smaller white model, displayed on a shop shelf with boxed games](/assets/img/2026-12-02-ai-reverse-engineering-rea-gta-6-copyright-law-xbox.jpg)

*Photo: Kyu3a, “Xbox Series XとSeries S” (18 January 2025), CC BY-SA 4.0 ([licence](https://creativecommons.org/licenses/by-sa/4.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Xbox_Series_X%E3%81%A8Series_S.jpg). Scaled to 1,920 px width, otherwise unchanged. Photographed in an electronics store in Nagoya, Japan. The leaked GTA VI build discussed here came from the Xbox Series version; the photo does not show the game.*

## GTA 6: launch, leaks and AI-assisted ports

### The facts so far

Rockstar [lists](https://www.rockstargames.com/VI/out-now) Grand Theft Auto VI as available worldwide since 19 November 2026 for PlayStation 5 and Xbox Series X|S. No PC version has been announced.

On launch day, [PC Gamer reported](https://www.pcgamer.com/games/grand-theft-auto/cyberleek-drops-what-they-claim-is-a-near-complete-gta-6-xbox-build-online/) that the anonymous leaker known as Cyberleek had released what they claimed was a near-complete Xbox build of the game, withholding only the main executable. [XDA Developers](https://www.xda-developers.com/gta-6-xbox-executable-leaked-opening-door-for-pc-recompilation-projects-begin-testing/) reported on 23 November that the executable had followed, completing a 209 GB build, and that several projects were trying to turn it into a PC game through static recompilation. XDA notes that the leading project, Leonida, was "AI-assisted", like "nearly every similar project that's launched recently".

### Take-Two's response

GitHub publishes the takedown notices it receives. In the [notice of 24 November 2026](https://github.com/github/dmca/blob/master/2026/11/2026-11-24-take-two.md), Take-Two's IP enforcement team says stolen files from an Xbox Series build were "publicly distributed" on 20 November and that the Leonida repository opened the next day. It calls the repository a derivative work, cites section 2.3 of Rockstar's terms, which forbids users to "disassemble, decompile, decrypt, hack, derive source code from, reverse engineer", and argues that the instruction to "bring your own files" is "intentionally misleading". GitHub disabled the whole network of 3,007 repositories.

A [later notice dated 1 December](https://github.com/github/dmca/blob/master/2026/12/2026-12-01-take-two.md) adds that PlayStation 5 builds have also leaked and that third parties "decompile, translate, and recompile these leaked console binaries" into a PC build. It invokes the exclusive rights to reproduce, adapt and distribute (17 U.S.C. § 106) and the anti-circumvention rule (§ 1201). According to [XDA Developers](https://www.xda-developers.com/rockstars-biggest-gta-6-dmca-takedown-yet-wipes-7800-pc-ports-off-github/), 11 notices had removed about 7,800 repositories by 1 December. GitHub told Take-Two it "did not find sufficient information to determine a valid anti-circumvention claim" but found "other valid copyright claim(s)". Some teams dispute the notices and say their repositories contain no Rockstar code; many other port projects remain online.

The leaks are older than the launch. [Digital Citizen](https://www.digitalcitizen.life/take-two-gta-6-leak-subpoenas-court-record/) found that in August 2026 Take-Two applied in a New York federal court for DMCA subpoenas against Microsoft, Discord, Google and X to identify the people behind earlier leaks; two were granted. And the [BBC reported](https://www.bbc.com/news/articles/cqpv9kr7pxmro) on 23 November that Arion Kurtaj, who hacked Rockstar in 2022 and leaked early footage, was sentenced to seven years and released on licence the same day. Rockstar told the court the hack cost it 5 million US dollars to recover from.

### Rockstar's rules for mods

Rockstar updated its guidelines for single-player mods in September 2026, as [reported by MP1st](https://mp1st.com/news/ahead-of-gta-6s-release-rockstar-updates-modding-guidelines-monetization-multiplayer). Among the new rules: "Do not modify our games to operate on consoles, hardware devices, or other platforms where they have not been officially released by Rockstar Games." The guidelines also forbid using other parties' IP and voice performances, and limit multiplayer mods to Rockstar's licensed platform.

### A precedent: re3 and reVC

This is not Take-Two's first fight over reverse-engineered GTA code. In 2021 it had GitHub remove re3 and reVC, reverse-engineered versions of GTA III and Vice City; after a [counter-notice](https://torrentfreak.com/reverse-engineered-gta-code-back-online-after-dmca-counter-notice-210628/) the code briefly returned, and Take-Two sued the developers in a US federal court. The case ended in April 2023 with a [joint dismissal with prejudice](https://torrentfreak.com/images/3-21-cv-06831-Take-Two-v-Papenhoff-Joint-Stipulation-for-Dismissal-230403.pdf) after a settlement whose terms were not published ([GamesRadar+](https://www.gamesradar.com/gta-owner-settles-lawsuit-against-creators-of-vice-city-reverse-engineering-project-before-case-reaches-court/)). There was no court ruling on the merits.

## What the law says

### Copyright protects code, not ideas

In both the EU and the US, computer programs are protected like literary works. What is protected is the *expression*, the code itself and creative assets such as art, music, dialogue and voice acting. Ideas, functions and interfaces are not. The Court of Justice of the EU confirmed this in [SAS Institute (C-406/10)](https://curia.europa.eu/juris/liste.jsf?num=C-406/10): neither a program's functionality, nor its programming language, nor its data file formats are protected as such.

### The EU Software Directive

The [Software Directive 2009/24/EC](https://eur-lex.europa.eu/eli/dir/2009/24/oj) gives lawful users three relevant rights:

1. **Article 5(3):** a person with a right to use a copy may "observe, study or test the functioning" of the program to understand its ideas and principles while loading and running it normally.
2. **Article 6:** decompilation is allowed only when it is "indispensable" to obtain information needed for the interoperability of an independently created program, is done by a licensee or another person with a right to use the copy, concerns only the necessary parts, and the information was not already readily available. The information may not be used to create a program "substantially similar in its expression".
3. **Article 8:** contract terms that override Article 6 or Article 5(2) and (3) are "null and void". A EULA cannot take these rights away.

In [Top System (C-13/20)](https://curia.europa.eu/juris/liste.jsf?num=C-13/20) the Court added that a lawful purchaser may also decompile a program where necessary to correct errors affecting its operation.

**Assessment:** a recompiled PC version of a full game is not an "independently created program" that merely needs to talk to the original. It reproduces the original. And a leaked build gives nobody "a right to use" that copy. Article 6 therefore does not help such projects.

![The modern facade of the Court of Justice of the European Union in Luxembourg, with tall dark glass panels behind a gold-coloured screen of vertical slats](/assets/img/2026-12-02-ai-reverse-engineering-rea-gta-6-copyright-law-cjeu.jpg)

*Photo: FrDr, “Court of Justice of the European Union Luxembourg 01” (27 September 2026), CC BY-SA 4.0 ([licence](https://creativecommons.org/licenses/by-sa/4.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Court_of_Justice_of_the_European_Union_Luxembourg_01.jpg). Scaled to 1,920 px width, otherwise unchanged. The Court's rulings in SAS Institute and Top System shape how the Software Directive is read.*

### The United States: fair use, DMCA § 1201 and contracts

US courts have treated intermediate copying during reverse engineering as fair use where it was needed to reach unprotected, functional elements, notably in *Sega v. Accolade* (1992) and *Sony v. Connectix* (2000). But the DMCA's [section 1201](https://www.law.cornell.edu/uscode/text/17/1201) separately forbids circumventing technical measures that control access to a work. Its subsection (f) allows circumvention for reverse engineering only to achieve interoperability of an independently created program, and only by someone who has lawfully obtained the right to use the program. The Copyright Office adds narrow, time-limited exemptions every three years, most recently in its [2024 rulemaking](https://www.copyright.gov/1201/2024/). Unlike EU law, US law generally lets contracts such as EULAs restrict reverse engineering, so a breach of terms can matter on its own.

### Leaks add trade-secret problems

Unreleased builds and source code are also trade secrets. In the EU, the [Trade Secrets Directive (EU) 2016/943](https://eur-lex.europa.eu/eli/dir/2016/943/oj) treats using or disclosing a secret as unlawful when the person knew or should have known it was obtained unlawfully. **Assessment:** working with leaked files therefore adds legal exposure even before any copyright question is asked.

## Clean-room design in the age of AI agents

Clean-room design is the classic way to reimplement software legally. One team studies the original and writes a functional specification without copying code. A second team, which has never seen the original code, writes new code from that specification. The separation is documented, so that the new code can be shown to share ideas and functions but not expression.

**Assessment:** AI agents make this both easier and riskier. An agent can write a specification quickly, but if the same agent, or the same conversation, also saw decompiled code, the "clean" side is no longer clean. Generated code can reproduce protected expression, and logs and prompts may later show what the model was given. A defensible AI clean room needs separate agents and sessions, no access to original code on the implementation side, and records of what each side saw.

## Facts versus predictions

- **Facts:** REA's description, licence and disclaimer; GTA VI's release on 19 November 2026; the leaks as reported by PC Gamer and XDA; the content of Take-Two's DMCA notices of 24 November and 1 December; XDA's count of about 7,800 removed repositories; the re3 settlement; the cited laws and judgments.
- **Assessments:** EU and US interoperability exceptions do not cover full ports built from leaked builds; AI changes speed and scale, not the legal tests; clean-room work with AI needs strict separation.
- **Predictions (our opinion):** more takedowns are likely as long as no official PC version exists, and some disputed notices may end in counter-notices or lawsuits. Publishers are likely to rely more on terms that specifically address AI agents and on platform enforcement.

## FAQ

**Is reverse engineering software legal?**
Partly. In the EU, lawful users may study how a program runs, and decompilation is allowed only under narrow interoperability conditions. In the US, fair use and a narrow DMCA exception apply. Copying and distributing protected code or assets is not covered.

**Is REA illegal to use?**
No tool is unlawful in itself. REA is MIT-licensed, and its disclaimer limits its purpose to lawful analysis of software you own or are authorised to examine. The legal question is always the target and what you do with the results.

**Why did Take-Two remove GTA 6 PC ports from GitHub?**
Its notices say the projects recompile leaked console builds into an unauthorised PC version, infringing its exclusive rights and Rockstar's terms. GitHub accepted the copyright claims but said it could not confirm the anti-circumvention claim.

**Does "bring your own files" make a port legal?**
Not by itself. It helps when users own a legitimate copy and the project contains no original code or assets. A leaked build gives no right to use the copy.

**What is clean-room design?**
Two separated teams: one writes a functional specification from the original, the other writes new code from the specification without ever seeing the original code.

**Is this legal advice?**
No. Ask a qualified lawyer about any specific project.

## What we could not verify

- **Whether the leaked builds are genuine and complete.** We rely on press reports and on Take-Two's own notices, which describe them as stolen builds; we did not download or examine any leaked material.
- **The disputed repositories.** Some teams say their code contains no Rockstar material. We did not inspect any removed repository, so we cannot say which claims are correct.
- **How much of each port was written by AI.** XDA describes Leonida as AI-assisted; we found no reliable measure of how far AI was used in these projects.
- **REA's star count** comes from GitHub's public API on 2 December 2026; stars do not equal active users.
- **The 7,800 figure** is XDA Developers' count across 11 notices; we checked the two notices linked above directly.
- **Rockstar's September 2026 mod guidelines** are quoted as reported by MP1st; Rockstar's support page did not load from our location during research.

## Sources

- REA: [GitHub repository and README](https://github.com/morluto/rea), [DISCLAIMER.md](https://github.com/morluto/rea/blob/main/DISCLAIMER.md), [rea.tools](https://rea.tools/)
- Rockstar Games: [Grand Theft Auto VI: Out Now](https://www.rockstargames.com/VI/out-now)
- PC Gamer: [Cyberleek drops what they claim is a near-complete GTA 6 Xbox build online](https://www.pcgamer.com/games/grand-theft-auto/cyberleek-drops-what-they-claim-is-a-near-complete-gta-6-xbox-build-online/)
- XDA Developers: [GTA 6's Xbox executable has leaked](https://www.xda-developers.com/gta-6-xbox-executable-leaked-opening-door-for-pc-recompilation-projects-begin-testing/), [Rockstar's biggest GTA 6 DMCA takedown yet wipes 7,800 unofficial PC ports off GitHub](https://www.xda-developers.com/rockstars-biggest-gta-6-dmca-takedown-yet-wipes-7800-pc-ports-off-github/)
- GitHub DMCA repository: [Take-Two notice, 24 November 2026](https://github.com/github/dmca/blob/master/2026/11/2026-11-24-take-two.md), [Take-Two notice, 1 December 2026](https://github.com/github/dmca/blob/master/2026/12/2026-12-01-take-two.md)
- Digital Citizen: [Take-Two Won Two Court Orders Over GTA 6 Leaks](https://www.digitalcitizen.life/take-two-gta-6-leak-subpoenas-court-record/)
- BBC News: [GTA 6 hacker released on licence with warning 'don't let this happen again'](https://www.bbc.com/news/articles/cqpv9kr7pxmro)
- MP1st: [Ahead of GTA 6's Release, Rockstar Updates Modding Guidelines](https://mp1st.com/news/ahead-of-gta-6s-release-rockstar-updates-modding-guidelines-monetization-multiplayer)
- TorrentFreak: [Reverse-Engineered GTA Code Back Online After DMCA Counter-Notice](https://torrentfreak.com/reverse-engineered-gta-code-back-online-after-dmca-counter-notice-210628/), [Take-Two v. Papenhoff, joint stipulation of dismissal (PDF)](https://torrentfreak.com/images/3-21-cv-06831-Take-Two-v-Papenhoff-Joint-Stipulation-for-Dismissal-230403.pdf)
- GamesRadar+: [GTA owner settles lawsuit against creators of Vice City reverse-engineering project](https://www.gamesradar.com/gta-owner-settles-lawsuit-against-creators-of-vice-city-reverse-engineering-project-before-case-reaches-court/)
- EUR-Lex: [Directive 2009/24/EC on the legal protection of computer programs](https://eur-lex.europa.eu/eli/dir/2009/24/oj), [Directive (EU) 2016/943 on trade secrets](https://eur-lex.europa.eu/eli/dir/2016/943/oj)
- Court of Justice of the EU: [C-406/10 SAS Institute](https://curia.europa.eu/juris/liste.jsf?num=C-406/10), [C-13/20 Top System](https://curia.europa.eu/juris/liste.jsf?num=C-13/20)
- Cornell Legal Information Institute: [17 U.S.C. § 1201](https://www.law.cornell.edu/uscode/text/17/1201), [17 U.S.C. § 106](https://www.law.cornell.edu/uscode/text/17/106)
- US Copyright Office: [Section 1201 rulemaking, 2024](https://www.copyright.gov/1201/2024/)
- The Architect High Level: [Did Anthropic Ban Reverse Engineering of Games?](https://thearchitecthighlevel.com/2026/10/31/ai-terms-reverse-engineering-games/)
