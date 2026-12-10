---
layout: post
title: "AI Copyright Lawsuits in December 2026: The Revived Raw Story Case Against OpenAI and Where NYT, Authors, Anthropic, Meta, Getty, Suno, Midjourney and GEMA Stand"
date: 2026-12-03 07:00:00 +0100
slug: ai-copyright-lawsuits-raw-story-openai-nyt-anthropic-meta-getty-gema
excerpt: "A US appeals court has revived a lawsuit by the news sites Raw Story and AlterNet that accuses OpenAI of stripping author and title information from articles used for training. It is a ruling on standing, not on the merits. We explain what the court decided, what happens next, and where the other big AI copyright cases stand – from the New York Times to Anthropic's 1.5-billion-dollar settlement, Getty in London and GEMA in Munich."
description: "Plain-English overview of AI copyright litigation as of early December 2026: the Second Circuit's 4 December 2026 decision reviving Raw Story and AlterNet's DMCA section 1202(b)(1) claim against OpenAI and Judge Stein's 7 December order on a possible stay; the status of NYT v. OpenAI and Microsoft, the Authors Guild cases, Bartz v. Anthropic, Kadrey v. Meta, Thomson Reuters v. Ross, Getty Images v. Stability AI in the UK, the music labels' cases against Suno and Udio, Disney and Universal v. Midjourney, GEMA v. OpenAI and GEMA v. Suno, and the CJEU Like Company case; plus US fair use versus the EU text-and-data-mining exception. Not legal advice."
tags: [AI, copyright, lawsuits, OpenAI, Raw Story, AlterNet, DMCA, copyright management information, New York Times, Microsoft, Authors Guild, Anthropic, Bartz, Meta, Kadrey, Thomson Reuters, Ross Intelligence, Getty Images, Stability AI, Suno, Udio, Midjourney, Disney, GEMA, CJEU, fair use, text and data mining, EU copyright law]
image: /assets/img/2026-12-03-ai-copyright-lawsuits-header.jpg
image_alt: "The granite tower of the Thurgood Marshall United States Courthouse in Manhattan rising above trees against a blue sky with white clouds"
image_credit: "Photo: Kidfly182, “Thurgood Marshall United States Courthouse 008” (21 September 2024), CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Thurgood_Marshall_United_States_Courthouse_008.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "CC BY 4.0"
image_license_url: "https://creativecommons.org/licenses/by/4.0/"
image_description: "The Thurgood Marshall United States Courthouse in Lower Manhattan, home of the US Court of Appeals for the Second Circuit, which decided the Raw Story appeal discussed in this post. The photo shows the building only."
faq:
  - question: "Did the court rule that OpenAI broke copyright law?"
    answer: "No. The Second Circuit ruled on 4 December 2026 only that Raw Story and AlterNet plausibly have standing to sue under section 1202(b)(1) of the DMCA, and that they must be allowed to amend their complaint. Whether OpenAI violated the law has not been decided."
  - question: "What is copyright management information?"
    answer: "Information that identifies a work and its rights, such as the title, the author's name, the copyright notice and terms of use. Section 1202(b) of the US Digital Millennium Copyright Act forbids intentionally removing it when the person knows or has reasonable grounds to know this will enable or conceal an infringement."
  - question: "What happens next in the Raw Story case?"
    answer: "On 7 December 2026 Judge Sidney Stein ordered the publishers to explain in writing by 21 December 2026 why their case should not be paused until summary judgment motions in the other cases in the OpenAI copyright litigation are decided. OpenAI may respond by 30 December."
  - question: "Has any court decided whether AI training is fair use?"
    answer: "Several US trial courts have ruled on specific facts. In 2025 judges found training to be fair use in Bartz v. Anthropic, while separating out pirated copies, and in Kadrey v. Meta, because the authors had not shown market harm. In Thomson Reuters v. Ross, a court rejected fair use for a competing legal research tool, and the Third Circuit affirmed that on 29 September 2026. There is no Supreme Court ruling."
  - question: "How is EU law different from US fair use?"
    answer: "The EU has no general fair use clause. Instead, the 2019 Copyright Directive allows text and data mining for any purpose if access is lawful and the rightholder has not reserved the right in an appropriate, for online content machine-readable, way. Courts are now deciding how this applies to AI training and to models that memorise works."
  - question: "Is this legal advice?"
    answer: "No. This article summarises public court documents and reporting. The cases are ongoing and the law differs between countries. Anyone with a concrete question should consult a qualified lawyer."
audio: /assets/audio/ai-copyright-lawsuits-raw-story-openai-nyt-anthropic-meta-getty-gema.mp3
audio_voice: Andrew
audio_duration: "18:50"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 75, title: "The short version"}
  - {t: 176, title: "Key terms in plain English"}
  - {t: 252, title: "What the Second Circuit decided on 4…"}
  - {t: 386, title: "What happens next"}
  - {t: 455, title: "The wider US landscape"}
  - {t: 688, title: "Europe: the UK, Munich and Luxembourg"}
  - {t: 839, title: "Fair use versus EU text and data…"}
  - {t: 1007, title: "FAQ"}
audio_de: /assets/audio/ai-copyright-lawsuits-raw-story-openai-nyt-anthropic-meta-getty-gema-de.mp3
audio_de_voice: Conrad
audio_de_duration: "24:32"
audio_de_chapters:
  - {t: 0, title: "Einleitung"}
  - {t: 96, title: "Die Kurzfassung"}
  - {t: 238, title: "Fachbegriffe einfach erklärt"}
  - {t: 348, title: "Was der Second Circuit am 4"}
  - {t: 511, title: "Wie es weitergeht"}
  - {t: 601, title: "Die Lage in den USA insgesamt"}
  - {t: 904, title: "Europa: Großbritannien, München und…"}
  - {t: 1091, title: "Fair Use und europäisches Text- und…"}
  - {t: 1298, title: "Häufige Fragen"}
  - {t: 1402, title: "Was wir nicht überprüfen konnten"}
---

Almost every large AI company is being sued over the data its models learned from. Authors, news publishers, music labels, photo agencies, film studios and collecting societies argue that copying their work to train AI without permission or payment is infringement. The companies answer that training is a lawful, transformative use. The answers are now arriving piece by piece, in different courts and different countries.

The latest piece came on **4 December 2026**, when the US Court of Appeals for the Second Circuit revived a lawsuit by two news websites, **Raw Story and AlterNet**, against OpenAI. This post explains what that decision does and does not mean, and then maps the status of the other major cases.

> **Not legal advice.** This article explains public court documents and reporting in plain language. Cases are ongoing, details may change quickly, and the law differs between countries.

*Editor's note: this post was published on 9 December 2026 and backdated to 3 December 2026 as part of a series. It may cite sources dated after its post date.*

## The short version

- **Raw Story v. OpenAI (fact):** on 4 December 2026 the Second Circuit vacated the dismissal of the publishers' claim that OpenAI removed author names, titles and other copyright information from their articles before training. It held that they **plausibly have standing**, the right to bring the case. Judge Dennis Jacobs dissented.
- **Not a merits ruling (fact):** no court has decided whether OpenAI did anything unlawful. On 7 December Judge Sidney Stein ordered the publishers to explain by **21 December 2026** why the case should not be stayed.
- **NYT and authors v. OpenAI and Microsoft (fact):** cross-motions for summary judgment on fair use are pending; no ruling yet.
- **Bartz v. Anthropic (fact):** settled for **1.5 billion US dollars**, with final approval on 20 July 2026.
- **Kadrey v. Meta (fact):** training was found to be fair use in June 2025; a claim about distributing books via BitTorrent remains open.
- **Thomson Reuters v. Ross (fact):** the first appeals court ruling against fair use for AI training, from the Third Circuit on 29 September 2026.
- **Europe (fact):** Munich courts ruled largely for GEMA against OpenAI (2025) and Suno (2026), both not final; Getty's UK appeal against Stability AI awaits judgment; an Advocate General at the EU Court of Justice has suggested LLM training is, as a rule, covered by the text-and-data-mining exception.

## Key terms in plain English

- **Standing:** the right to sue. A US federal court can only hear a case if the plaintiff shows a concrete injury caused by the defendant.
- **Copyright management information (CMI):** the title, author's name, copyright notice and terms of use attached to a work.
- **DMCA section 1202(b)(1):** a US rule that forbids intentionally removing CMI when the person knows, or has reasonable grounds to know, that this will enable or conceal an infringement.
- **Merits:** the actual question of whether the defendant broke the law, as opposed to procedural questions such as standing.
- **Summary judgment:** a decision without a full trial, when the key facts are not in dispute.
- **MDL (multidistrict litigation):** a US procedure that bundles similar cases before one judge for pre-trial proceedings. The OpenAI cases are bundled in New York before Judge Sidney Stein.
- **Fair use:** a US defence that allows some unlicensed uses, judged on four factors including purpose and market harm.
- **Text and data mining (TDM):** automated analysis of large amounts of text or data to find patterns. EU law has specific exceptions for it.

## What the Second Circuit decided on 4 December

Raw Story Media and AlterNet Media filed their complaint in February 2024. Unlike most news cases, they did not sue for copyright infringement directly. Their single claim was that OpenAI removed CMI from their articles in violation of section 1202(b)(1).

The process at the centre of the case is called **text extraction**. In the court's words, it "works by separating 'the main article content' from an article's CMI and extracting only the main article content into a new copy; the result is an additional copy of the article without the CMI" ([Second Circuit opinion](https://ww3.ca2.uscourts.gov/decisions/OPN/25-1756_complete_opn.pdf)).

**The history (fact):** in November 2024 District Judge Colleen McMahon dismissed the complaint for lack of standing. The publishers asked to amend it, adding details about text extraction and a new theory: that the extraction itself was a traditional kind of copyright harm, because it created an unauthorised copy. After the case moved into the OpenAI MDL, Judge Stein denied reconsideration and entered judgment for OpenAI.

**The appeal (fact):** the panel of Judges Dennis Jacobs, Richard Wesley and Eunice Lee, with Judge Wesley writing for the majority, was "persuaded by Appellants' second theory of standing". It found that "OpenAI's alleged removal of CMI through the copying process of text extraction is, on its face, an infringement of the publishers' exclusive right to 'reproduce' their copyrighted articles 'in copies'", and therefore a "traditionally recognized harm". The court vacated the judgment and remanded the case ([Courthouse News](https://courthousenews.com/news-outlets-score-win-in-openai-copyright-fight/)).

**The dissent (fact):** Judge Jacobs agreed with much of the opinion but doubted causation. In his view, the publishers "would have suffered the same injury whether or not OpenAI's unauthorized copies included CMI", so the removal of CMI is "incidental, and no part of the harm".

**Reactions (fact):** Raw Story publisher Wendy Greenlaw called it "a victory not only for Raw Story, but for independent journalism", according to Courthouse News. OpenAI had not commented when Courthouse News published.

## What happens next

The case goes back to Judge Stein in the Southern District of New York. On **7 December 2026** he ordered the publishers "to show cause in writing on or before December 21, 2026, why this action should not be stayed pending the resolution of summary judgment motions in the other active cases in this multidistrict litigation". OpenAI's response, if any, is due by **30 December 2026** ([court order](https://storage.courtlistener.com/recap/gov.uscourts.nysd.616533/gov.uscourts.nysd.616533.514.0.pdf)).

**Assessment:** the decision matters beyond one small case. Other courts have been sceptical of section 1202(b) claims against AI companies – according to the AI Lawsuit Tracker, the Ninth Circuit affirmed the dismissal of such a claim in the GitHub Copilot case in September 2026. A Second Circuit ruling that the copying step itself can supply standing makes such claims harder to dismiss early in New York. But the publishers still have to prove the removal was intentional and that OpenAI knew or had reasonable grounds to know it would enable or conceal infringement – and OpenAI will argue that training copies are fair use anyway.

![The neo-Gothic stone facade of the Royal Courts of Justice on the Strand in London, with its arched main entrance and towers](/assets/img/2026-12-03-ai-copyright-lawsuits-london.jpg)

*Photo: David Castor, “Royal Courts of Justice 2019” (20 April 2019), CC0 1.0 (public domain dedication) ([licence](https://creativecommons.org/publicdomain/zero/1.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Royal_Courts_of_Justice_2019.jpg). Scaled to 1,920 px width, otherwise unchanged. The Court of Appeal of England and Wales, which heard Getty Images' appeal in November 2026, sits in this building.*

## The wider US landscape

The following statuses were checked against court documents and reporting in early December 2026. Where we rely on a case tracker, we say so.

**New York Times and other news publishers v. OpenAI and Microsoft.** The Times sued in December 2023, alleging both training on its articles and outputs that reproduce them. The case is part of the MDL before Judge Stein. Cross-motions for summary judgment on fair use were filed in September 2026, with OpenAI arguing that training is fair use and the news plaintiffs seeking a finding of liability ([Reuters](https://www.reuters.com/legal/litigation/openai-new-york-times-case-tees-up-key-test-ai-training-under-copyright-law-2026-09-08/)). According to the AI Lawsuit Tracker, reply briefs were filed on 20 November, and on 25 November the news plaintiffs filed a separate motion on retrieval-augmented generation and outputs, with OpenAI's opposition due on 11 December. No ruling yet.

**Authors Guild and other authors v. OpenAI.** The class actions by authors, filed from September 2023, are also in the MDL, with summary judgment motions pending and no ruling, according to the tracker.

**Bartz v. Anthropic.** In June 2025 Judge William Alsup found that training on lawfully acquired books was fair use, but that downloading and keeping millions of pirated books was not covered. Anthropic then agreed to a **1.5-billion-dollar** class settlement. Judge Araceli Martínez-Olguín, who took over the case, granted final approval on **20 July 2026** ([Reuters](https://www.reuters.com/world/us-judge-approves-anthropics-15-billion-settlement-copyright-lawsuit-2026-07-20/), [AP](https://apnews.com/article/ai-anthropic-copyright-settlement-claude-books-bartz-74b140444023898aeba8579b6e9f0d63)). The case tracker reports that first payments were scheduled for the week of 23 November 2026. Authors who opted out have filed their own suits.

**Kadrey v. Meta.** In June 2025 Judge Vince Chhabria ruled for Meta on fair use, mainly because the authors had not shown that Llama harmed the market for their books, while warning that other plaintiffs with better evidence might win. A remaining claim that Meta distributed books while downloading them via BitTorrent is still open; a summary judgment hearing is scheduled for February 2027, according to reporting on the court's scheduling order ([Chat GPT Is Eating the World](https://chatgptiseatingtheworld.com/2026/03/27/kadrey-v-meta-gets-scheduling-order-summary-judgment-motion-hearing-for-distribution-claim-wont-be-heard-until-feb-25-2027/)).

**Thomson Reuters v. Ross Intelligence.** On 29 September 2026 the Third Circuit affirmed that Ross's copying of Westlaw headnotes to train a competing legal research tool was not fair use ([Third Circuit opinion](https://www2.ca3.uscourts.gov/opinarch/252153p.pdf)). It is the first US appeals ruling on fair use in AI training, though it concerns a non-generative tool that competed directly with the source.

**Music labels v. Suno and Udio.** The major labels sued both AI music services in 2024. Since then the fronts have shifted: Warner Music Group settled with Udio and with Suno in November 2025 and entered licensing deals ([Reuters on Udio](https://www.reuters.com/legal/litigation/warner-music-settles-with-ai-firm-udio-plans-joint-platform-2025-11-19/), [Reuters on Suno](https://www.reuters.com/legal/litigation/warner-music-group-settles-copyright-case-with-suno-licensed-ai-music-2025-11-25/)). Universal Music settled with Udio in October 2025. According to reporting and the case tracker, Universal remains in litigation with Suno, Sony is still suing both, and a second suit against Suno over its newer model was filed in September 2026.

**Disney and Universal v. Midjourney.** The film studios sued the image generator in June 2025, describing it as a "bottomless pit of plagiarism"; Warner Bros. Discovery followed in September 2025. The case is in its early stages; according to the tracker, Midjourney moved for judgment on the pleadings on one claim in July 2026.

**Getty Images v. Stability AI (US).** A separate US case continues in parallel to the UK one; a motion to dismiss was granted in April 2026 only for one claim about false CMI, according to the tracker.

## Europe: the UK, Munich and Luxembourg

**Getty Images v. Stability AI (UK).** In November 2025 the High Court in London rejected Getty's remaining copyright claim. Because Stable Diffusion was trained outside the UK, Getty had dropped its main training claims; the remaining question was whether the model itself is an "infringing copy" imported into the UK. The judge held it is not, because the model weights never stored Getty's images. Getty won only a small part of its trade mark claim. The Court of Appeal heard Getty's appeal on **11 and 12 November 2026**, with the music industry body BPI intervening on Getty's side ([Burges Salmon](https://www.burges-salmon.com/articles/102o9ee/getty-images-v-stability-ai-court-of-appeal-hearing/)). Judgment is awaited.

**GEMA v. OpenAI (Germany).** On **11 November 2025** the Munich Regional Court (Landgericht München I) ruled largely for GEMA, the German music collecting society. It held that song lyrics memorised in GPT-4 and GPT-4o models are reproduced in the model, and that the text-and-data-mining exception does not cover such memorisation ([judgment, 42 O 14139/24](https://www.gesetze-bayern.de/Content/Document/Y-300-Z-GRURRS-B-2025-N-30204?hl=true)). OpenAI has appealed to the Munich Higher Regional Court; the ruling is not final.

**GEMA v. Suno (Germany).** On **31 July 2026** the same Munich court ruled largely for GEMA against the AI music service Suno, finding relevant memorisation in two Suno models and unlawful reproduction and communication to the public through outputs ([Bavarian Ministry of Justice press release](https://www.justiz.bayern.de/gerichte-und-behoerden/landgericht/muenchen-1/presse/2026/16.php), [BR24](https://www.br.de/nachrichten/netzwelt/gericht-gibt-gema-klage-gegen-musik-ki-suno-weitgehend-statt,VQvvmxV)). This ruling is also not final.

**Like Company v. Google (EU Court of Justice).** A Hungarian publisher sued Google over Gemini, and a Budapest court asked the EU Court of Justice for guidance. On **3 November 2026** Advocate General Maciej Szpunar advised the Court to declare the training questions inadmissible because there is no evidence the articles were used for training – but added, "for the sake of completeness", that training an LLM on protected works "is, as a rule, freely permitted under the text and data mining exception". On chatbot answers that reuse news articles in real time, he said the press publishers' right "may be infringed in certain circumstances", in particular where content was accessed by circumventing a paywall or where the answer reuses the article's expression so closely that users no longer need the original ([CJEU press release](https://curia.europa.eu/site/upload/docs/application/pdf/2026-11/cp260155en.pdf)). The opinion is not binding; the Court's judgment will follow later.

![The domed Palace of Justice in Munich, a large stone building from the late nineteenth century, seen across a street with trees on a sunny day](/assets/img/2026-12-03-ai-copyright-lawsuits-munich.jpg)

*Photo: Pixelteufel, “Justizpalast München 2010” (26 August 2010), CC BY 2.0 ([licence](https://creativecommons.org/licenses/by/2.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Justizpalast_M%C3%BCnchen_2010.jpg). Scaled to 1,920 px width, otherwise unchanged. The Munich Palace of Justice stands symbolically for the Munich court rulings discussed here; we have not confirmed in which building the chambers concerned sit.*

## Fair use versus EU text and data mining, in plain words

**United States.** US copyright law has a flexible defence called **fair use**. Courts weigh four factors: the purpose and character of the use (including whether it is "transformative"), the nature of the work, how much was taken, and the effect on the market for the original. AI companies argue that training is highly transformative, because the model learns statistical patterns rather than republishing works. Rightholders argue that the copying is massive, commercial and harms existing and emerging licensing markets. The 2025 and 2026 rulings show that the answer depends on facts: how the copies were obtained, whether the AI product competes with the originals, and what evidence of market harm exists.

**European Union.** EU law has no general fair use clause, only specific exceptions. The 2019 Copyright in the Digital Single Market Directive contains two **text-and-data-mining exceptions**: one for research organisations and cultural heritage institutions, and a general one for any purpose, provided access to the works is lawful and the rightholder has not **reserved** the right. For content published online, that reservation must be made in a machine-readable way, for example in a website's terms or technical signals. The AI Act adds that providers of general-purpose AI models must have a policy to respect such opt-outs and publish a summary of their training content.

**The open questions (assessment):** whether the TDM exception covers training at all, which the Advocate General now says it does as a rule; whether a model that has **memorised** works contains copies, which the Munich court said it can; and whether real-time retrieval for chatbot answers is a separate use, which the Advocate General treats differently from training. The UK, outside the EU, has only a narrow research exception for TDM, which is one reason the Getty case turned on where the training took place.

## Facts versus predictions

- **Facts:** the decisions, orders, dates and settlements listed above, as documented by the courts and the outlets cited.
- **Assessments:** our reading that the Second Circuit decision strengthens section 1202(b) claims in New York, and that the European cases are moving towards a split between training (more permissive) and memorisation and output (less permissive).
- **Predictions (ours, not reported):** we expect a first ruling on the fair use summary judgment motions in the OpenAI MDL during 2027, and more licensing settlements, especially in music, before final judgments are reached.

## FAQ

**Did the court rule that OpenAI broke copyright law?**
No. It ruled only on standing and allowed the publishers to amend their complaint. The merits are undecided.

**What is copyright management information?**
The title, author's name, copyright notice and terms of use that identify a work. US law forbids intentionally removing it to enable or conceal infringement.

**What happens next in the Raw Story case?**
The publishers must explain by 21 December 2026 why the case should not be paused while the other OpenAI cases are decided; OpenAI may respond by 30 December.

**Has any court decided whether AI training is fair use?**
US trial courts have ruled on specific facts in both directions, and the Third Circuit rejected fair use in the Ross case. There is no Supreme Court ruling.

**How is EU law different?**
The EU relies on a text-and-data-mining exception with an opt-out for rightholders instead of fair use. How it applies to AI training and memorisation is still being decided.

**Is this legal advice?**
No. Consult a qualified lawyer for any concrete question.

## What we could not verify

- **Some current statuses** – the Authors Guild cases, the music labels' remaining cases, Midjourney and Getty's US case – are based on the AI Lawsuit Tracker and secondary reporting, not on every individual docket.
- **The Bartz payments.** We could not independently confirm that first settlement payments were made in late November 2026.
- **OpenAI's reaction to the Raw Story decision.** We found no public statement from OpenAI.
- **The Getty appeal judgment.** Judgment was reserved after the November hearing; we found no published decision as of early December 2026.
- **Quotes from the Midjourney complaint** come from 2025 press coverage of the filing; we did not re-read the complaint itself.

## Sources

- US Court of Appeals for the Second Circuit: [In re: OpenAI, Inc. Copyright Infringement Litigation (Raw Story Media v. OpenAI), No. 25-1756, decided 4 December 2026 (PDF)](https://ww3.ca2.uscourts.gov/decisions/OPN/25-1756_complete_opn.pdf)
- US District Court, S.D.N.Y.: [Order of 7 December 2026, 25-md-3143, Document 514 (PDF via CourtListener)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.616533/gov.uscourts.nysd.616533.514.0.pdf)
- Courthouse News Service: [News outlets score win in OpenAI copyright fight](https://courthousenews.com/news-outlets-score-win-in-openai-copyright-fight/) (4 December 2026)
- Reuters: [OpenAI, New York Times case tees up key test of AI training under copyright law](https://www.reuters.com/legal/litigation/openai-new-york-times-case-tees-up-key-test-ai-training-under-copyright-law-2026-09-08/) (8 September 2026); [US judge approves Anthropic's $1.5 billion settlement of copyright lawsuit](https://www.reuters.com/world/us-judge-approves-anthropics-15-billion-settlement-copyright-lawsuit-2026-07-20/) (20 July 2026); [Warner Music Group, Udio settle copyright case](https://www.reuters.com/legal/litigation/warner-music-settles-with-ai-firm-udio-plans-joint-platform-2025-11-19/); [Warner Music Group settles copyright case with Suno](https://www.reuters.com/legal/litigation/warner-music-group-settles-copyright-case-with-suno-licensed-ai-music-2025-11-25/)
- AP: [Judge approves a $1.5B Anthropic settlement over books used to train Claude](https://apnews.com/article/ai-anthropic-copyright-settlement-claude-books-bartz-74b140444023898aeba8579b6e9f0d63)
- US Court of Appeals for the Third Circuit: [Thomson Reuters v. Ross Intelligence, No. 25-2153 (PDF)](https://www2.ca3.uscourts.gov/opinarch/252153p.pdf)
- Chat GPT Is Eating the World: [Kadrey v. Meta gets scheduling order](https://chatgptiseatingtheworld.com/2026/03/27/kadrey-v-meta-gets-scheduling-order-summary-judgment-motion-hearing-for-distribution-claim-wont-be-heard-until-feb-25-2027/)
- AI Lawsuit Tracker: [AI copyright lawsuits – 180 tracked cases](https://ailawsuittracker.com/ai-copyright-lawsuits/) (status overview, checked 9 December 2026)
- Burges Salmon: [Getty Images v Stability AI – Court of Appeal hearing](https://www.burges-salmon.com/articles/102o9ee/getty-images-v-stability-ai-court-of-appeal-hearing/) (12 November 2026)
- Landgericht München I: [GEMA v. OpenAI, judgment of 11 November 2025, 42 O 14139/24](https://www.gesetze-bayern.de/Content/Document/Y-300-Z-GRURRS-B-2025-N-30204?hl=true); Bavarian Ministry of Justice: [press release on GEMA v. Suno (2026)](https://www.justiz.bayern.de/gerichte-und-behoerden/landgericht/muenchen-1/presse/2026/16.php); BR24: [Gericht gibt GEMA-Klage gegen Musik-KI Suno weitgehend statt](https://www.br.de/nachrichten/netzwelt/gericht-gibt-gema-klage-gegen-musik-ki-suno-weitgehend-statt,VQvvmxV)
- Court of Justice of the EU: [Press release No 155/26, Opinion of Advocate General Szpunar in Case C-250/25 Like Company (3 November 2026, PDF)](https://curia.europa.eu/site/upload/docs/application/pdf/2026-11/cp260155en.pdf)
