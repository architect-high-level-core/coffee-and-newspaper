---
layout: post
title: "Agents Talking to Agents: Meta's Muse Network, Google's Antigravity Mobile App, and the New Push for Background AI"
date: 2026-12-23 13:40:00 +0100
slug: agent-to-agent-networks-meta-muse-google-antigravity
excerpt: "In late December 2026, Meta launched Muse Network so personal AI agents can coordinate plans directly over encrypted channels, while Google brought its Antigravity coding-agent controller to phones — except in Europe. Alongside Anthropic's passkey-locked browser logins and Shopify's experimental Shell app, AI agents are leaving the chat box and colliding with privacy and regulatory limits."
description: "A sourced look at late-December 2026 agent launches: Meta's Muse Network and its VM-to-VM encrypted architecture with a second-model exit reviewer, Google's Antigravity mobile app for Android and iOS and its exclusion of the EEA, UK, and Switzerland, plus Anthropic's Claude saved logins beta and Shopify's Shell app for merchants."
tags: [AI agents, Meta, Muse Network, Google, Antigravity, Anthropic, Claude, Shopify, Shell, privacy, encryption, Europe, EEA, coding agents]
image: /assets/img/2026-12-23-agent-networks-header.jpg
image_alt: "Close-up of a hand tapping a smartphone screen displaying tiles for artificial intelligence and security topics"
image_credit: "Photo: Océanos y dados, “Smartphone Use”, CC0 1.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Smartphone_Use.jpg"
image_license: "CC0 1.0"
image_license_url: "https://creativecommons.org/publicdomain/zero/1.0/"
image_description: "A person interacting with a smartphone screen. The photo illustrates the shift toward controlling and coordinating AI agents from mobile devices rather than desktop chat windows; it is not from any company press kit."
faq:
  - question: "What is Meta's Muse Network?"
    answer: "Announced on 21 December 2026, Muse Network lets a user's personal Meta Muse AI agent connect with the Muse agents of trusted friends, family members, or colleagues to coordinate schedules, plans, and shared projects in the background."
  - question: "How does Meta say Muse Network protects privacy?"
    answer: "According to Meta's engineering post, each Muse runs in its own virtual machine and talks to another Muse directly over an encrypted channel without a central message relay. Each network conversation runs in an isolated container, an incoming classifier checks for prompt injection, and a separate second model reviews every proposed outgoing message against the user's sharing rules before it is sent. These claims come from Meta's own documentation and have not yet been independently audited."
  - question: "What does Google's Antigravity mobile app do?"
    answer: "Launched on 21 December 2026 for Android and iOS, the Antigravity mobile app lets developers start cloud-based coding agents, pair with local desktop or command-line sessions over an encrypted connection, inspect syntax-highlighted code diffs, comment on plans, and approve or deny terminal commands from a phone."
  - question: "Why is Google Antigravity Mobile unavailable in Europe?"
    answer: "Google's launch announcement excludes the European Economic Area (including the EU), the United Kingdom, and Switzerland, and also excludes Gemini Enterprise accounts. Google did not publish an official explanation for the regional exclusion; Antigravity remains available in those countries on desktop, web, IDE, and command-line tools."
  - question: "What other late-December 2026 launches fit this trend?"
    answer: "On 18 December 2026, Anthropic launched a US beta of saved logins for Claude's cloud browser, locking credentials behind passkey approval by default. On 21 December 2026, Shopify Labs released Shell, an experimental app where AI agents build custom store software and automations on live Shopify data while staging changes in drafts by default."
audio: /assets/audio/agent-to-agent-networks-meta-muse-google-antigravity.mp3
audio_voice: Andrew
audio_duration: "15:33"
audio_chapters:
  - {t: 0, title: "The short version"}
  - {t: 113, title: "Key terms in plain language"}
  - {t: 205, title: "Meta's Muse Network and background…"}
  - {t: 321, title: "How Meta tries to keep agent-to-agent…"}
  - {t: 502, title: "Google Antigravity Mobile for coding…"}
  - {t: 617, title: "Why Europe and enterprise accounts are…"}
  - {t: 720, title: "Saved logins and store harnesses in…"}
  - {t: 846, title: "What to watch in 2027"}
audio_de: /assets/audio/agent-to-agent-networks-meta-muse-google-antigravity-de.mp3
audio_de_voice: Conrad
audio_de_duration: "18:00"
audio_de_chapters:
  - {t: 0, title: "Die Kurzfassung"}
  - {t: 141, title: "Wichtige Begriffe einfach erklärt"}
  - {t: 253, title: "Metas Muse Network und Koordination im…"}
  - {t: 391, title: "Wie Meta den Austausch zwischen Agenten…"}
  - {t: 601, title: "Google Antigravity Mobile für…"}
  - {t: 728, title: "Warum Europa und Unternehmenskonten…"}
  - {t: 835, title: "Gespeicherte Logins und Shop-Agenten…"}
  - {t: 974, title: "Worauf es 2027 ankommt"}
---

## The short version

Within four days in late December 2026, four major technology companies shipped features that push AI agents out of the single-user chat box and into autonomous background coordination:

- **Meta** launched **Muse Network** on 21 December 2026, allowing one person's personal Muse agent to talk directly to a partner's, friend's, or colleague's Muse agent over an encrypted virtual-machine-to-virtual-machine channel to sort out calendars, trips, and follow-ups, backed by a separate second model that checks outgoing messages for privacy.
- **Google** released its **Antigravity mobile app** on 21 December 2026 for Android and iOS, turning smartphones into remote controls for cloud and desktop coding agents — while excluding the **European Economic Area (EEA), the United Kingdom, and Switzerland**, as well as **Gemini Enterprise** accounts.
- **Anthropic** introduced a US beta of **saved logins** for Claude's cloud browser on 18 December 2026, using passkey approval by default so an agent can sign in to websites without seeing password fields.
- **Shopify** unveiled **Shell** on 21 December 2026, an experimental Shopify Labs app where a team of agents builds custom store tools and scheduled automations on live merchant data, staging changes in drafts before publication.

Taken together, these launches show where consumer and developer AI is heading in 2027: agents that act continuously in the background, coordinate across accounts, and ask humans only for decisions. They also expose the two biggest friction points of that shift — **security against manipulation** and **uneven regional rollouts**, especially in Europe.

---

## Key terms in plain language

Before looking at each launch, five technical terms come up repeatedly:

- **Agent-to-agent coordination:** Instead of two people messaging back and forth to find a free evening or divide tasks, each person's AI assistant exchanges structured messages with the other person's assistant and reports back with options or a proposed plan.
- **End-to-end encrypted channel:** A communication link where messages are scrambled on the sender's system and unscrambled only on the recipient's system. In Meta's design, the two endpoints are the two users' dedicated cloud virtual machines rather than a central chat server.
- **Prompt injection:** An attack in which hidden or manipulative instructions inside incoming text — such as a message from another user's agent — try to trick an AI assistant into leaking private data or taking an unauthorized action.
- **Passkey approval:** A cryptographic sign-in method tied to your device and unlocked with your face, fingerprint, or screen lock. Instead of handing an AI model a plain-text password, you approve each sign-in locally on your phone or computer.
- **EEA regulatory scope:** The **European Economic Area** covers all 27 European Union member states plus Iceland, Liechtenstein, and Norway. Technology companies often group the EEA with the United Kingdom and Switzerland when delaying mobile or AI features that touch personal data, platform competition, or local compliance rules.

---

## Meta's Muse Network: agents coordinating behind the scenes

On 21 December 2026, Meta announced **Muse Network**, an extension of its personal AI agent **Muse**. Meta Chief AI Officer Alexandr Wang introduced the feature as a way for trusted people — partners, family members, close friends, and work colleagues — to link their personal agents so the software handles routine coordination in the background.

In Meta's examples, two parents' Muses can adjust school pickups when a flight is delayed, a group of friends can let their Muses compare calendars and preferences for a dinner or week-long trip, and colleagues can coordinate a content calendar or draft customer follow-ups for human approval. Each person continues to manage their own Muse, preferences, and calendar independently. If you ask your Muse to arrange dinner with a friend, your Muse checks your calendar and asks your friend's Muse which evenings are free, without handing over your full schedule.

Alongside Muse Network, Meta made **Spaces** — small interactive mini-apps such as shared shopping lists, concert trackers, or mood boards that users generate in plain language — shareable either privately or publicly, including with people outside a user's Muse Network. Users can send invitations from the Network tab inside the Muse app or directly inside **WhatsApp**.

One detail stands out for European readers: Meta launched Muse across all **27 EU member states** on 7 December 2026 for adults aged 18 and over, and its 21 December announcement states that Muse Network and shared spaces will be available everywhere Muse is. Whether every sub-feature rolls out simultaneously across all regions has not yet been independently confirmed by European users.

---

## How Meta tries to keep agent-to-agent chat private

Letting one personal AI agent talk to another creates what security researchers call the **"lethal trifecta"** for prompt injection: access to private user data, exposure to untrusted external messages, and the ability to communicate outside the user's sandbox.

In a detailed engineering post published on 21 December 2026, Meta engineer Tarek Sheasha explained how Meta built Muse Network around two core design choices:

1. **Direct virtual-machine-to-virtual-machine encryption, with no central message relay.** Every Muse already runs in its own dedicated virtual machine (VM). Rather than routing agent messages through a central server that stores everyone's chats, one user's VM connects directly to the other user's VM. Inside standard TLS, Meta runs a hybrid Noise protocol handshake combining **ML-KEM-768** (a NIST-standardized post-quantum key-encapsulation algorithm) with the **P-521** elliptic curve, paired with AES-GCM encryption and hybrid post-quantum signatures (**ML-DSA-65** plus **Ed25519**). Meta's central backend still tracks which accounts are connected and issues five-minute admission tickets so a revoked connection can be cut off quickly, and network infrastructure can still see metadata such as which VMs communicate and when — but Meta says the central backend never carries messages or holds decryption keys. To reduce impersonation, invitations also check for an existing Facebook friendship or Instagram mutual follow, and unused invite links expire after seven days.
2. **Separating reading from sending, with a second model at the exit.** Each Muse-to-Muse conversation runs inside its own isolated Linux container (which Meta calls a **peer cell**), cut off from the user's main chat and credential vault. A dedicated prompt-injection classifier inspects incoming messages. Crucially, the conversation agent that reads the other side's messages **cannot send replies**. It can only propose a draft, which is locked under a SHA-256 hash and handed to a **separate reviewer model**. That second model checks the draft against the user's sharing rules — for example, letting a spouse's Muse see full calendar details while a colleague's Muse learns only free or busy slots — and must cite valid rules that deterministic code verifies. If a draft falls outside those rules, it is held for the user's main agent to confirm in chat.

It is important to separate **verified facts** from **company claims**. It is verified that Meta launched Muse Network on 21 December 2026 and published this technical architecture. However, every security guarantee above comes from Meta's own engineering blog; **no independent third-party security audit or red-team evaluation of Muse Network has been published yet**.

---

## Google Antigravity Mobile: coding agents from your phone

On the same day, 21 December 2026, Google shipped a native mobile app for **Google Antigravity** on Android and iOS. Antigravity is Google's platform for managing AI coding agents, expanded in May 2026 with a desktop app, a command-line interface (CLI), and a software development kit.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-agent-networks-developer.jpg" alt="A software developer working at two laptops in an office"><figcaption>Remote coding agents aim to decouple software work from sitting in front of a laptop, shifting developers toward reviewing diffs and approving steps from a phone. Photo: Tsinkala, “Software Developer at Work”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Software_Developer_at_Work.jpg.</figcaption></figure>

Google describes the mobile app as **"mission control for managing agents."** Rather than writing code on a small touchscreen, developers use the phone to supervise work already running elsewhere:

- **Cloud-based Remote Agents:** Developers can connect GitHub repositories and kick off coding tasks in isolated, Google-managed cloud environments without opening a laptop, watching live app and browser previews inside the app. On Sunday 20 December 2026 — one day before the mobile launch — Antigravity lead Varun Mohan announced that Google had opened remote cloud agents to free, Plus, and Pro trial users, ending a period in which they were restricted to paying Google AI Pro and Ultra subscribers.
- **Encrypted Remote Control of local machines:** Heavier builds can stay on a developer's workstation while being steered from a phone paired with the Antigravity desktop app or CLI on macOS, Windows, Linux, or Googlebook over an encrypted connection.
- **Calm, one-handed approvals:** Push notifications trigger only when an agent finishes or gets blocked. Developers can inspect syntax-highlighted line-by-line code diffs, highlight passages in an agent's plan to leave inline comments, and approve or deny terminal commands and pre-push checks. On foldables and tablets such as iPad Pro, the layout expands into a side-by-side workspace.

---

## Why Europe and enterprise accounts are left out

The catch in Google's announcement sits in the final "Get started" section: Antigravity Mobile is available across supported countries **excluding the European Economic Area (including the EU), the United Kingdom, and Switzerland**. In those countries, developers can still use Antigravity on desktop, web, IDE, and CLI, just not via the new mobile app.

Google also excluded **Gemini Enterprise** accounts. Personal `@gmail.com` accounts and eligible Google Workspace plans (Gemini Team plans and Workspace pay-as-you-go) are supported, though independent coverage from The Next Web noted that Workspace support landed first on Android with iOS support following soon.

<figure class="header"><img class="header" src="/assets/img/2026-12-23-agent-networks-brussels.jpg" alt="Exterior of the European Commission Berlaymont building in Brussels with European Union flags in front"><figcaption>The European Commission's Berlaymont headquarters in Brussels. Several late-2026 mobile and cloud-agent features have launched without the EEA, the UK, or Switzerland, even when desktop tools remain available. Photo: KenSwe72, “Berlaymont building Brussels”, CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Berlaymont_building_Brussels.jpg.</figcaption></figure>

Google did **not** give an official reason for skipping the EEA, the UK, and Switzerland. Analysts and developers generally point to the extra compliance review required when mobile apps combine cloud agent execution, push notifications, workspace integrations (such as Gmail, Docs, and Sheets plugins), and cross-border data processing under European privacy and platform rules — including the EU's GDPR, Digital Markets Act, and AI Act — as well as UK and Swiss equivalents. That explanation, however, remains an **informed inference, not a confirmed statement from Google**. Likewise, excluding Gemini Enterprise suggests that enterprise compliance, audit logging, and mobile device-management controls are not yet ready for the phone app.

---

## Saved logins and store harnesses: the wider late-December shift

Meta and Google are not alone. Two other late-December 2026 launches highlight the same transition from chat prompts to persistent, authenticated background agents:

- **Anthropic's Claude saved logins (18 December 2026, beta):** Anthropic added saved website logins for Claude's cloud browser (and the built-in browser on Claude for Mac) on web, macOS 15+, iOS, and Claude Duet — rolling out gradually on Pro, Max, and Ultra plans **in the United States only**. Password fields stay hidden from Claude itself, though Anthropic can see the website and username. Users choose per site between **"Ask every time"** (the default, where credentials are encrypted and locked behind the user's passkey) and **"Always allow"** (where Anthropic holds the encryption key so Claude can sign in automatically, including for scheduled tasks). Many banks and single sign-on providers cannot be saved.
- **Shopify's Shell app (21 December 2026, experimental):** Released as the first product from **Shopify Labs**, Shell is included with every Shopify plan on Mac and web (`shell.app`). Shopify calls it a **"harness"** connecting a team of AI agents to live store data, checkout, and payments so merchants can generate custom internal tools, reshape Products, Orders, and Customers pages, and run scheduled tasks. By default, Shell stages changes in a draft for human review before anything goes live, and Shopify explicitly warns merchants to "expect fast updates and sharp edges."

The pattern across all four companies is unmistakable. Agents are gaining **persistent credentials**, **scheduled execution**, **mobile approval loops**, and **direct agent-to-agent channels**. At the same time, every vendor is wrestling with the same boundary: how much autonomy to grant before a human has to tap "approve," and where regional or enterprise rules draw a hard line.

---

## What to watch in 2027

These are **projections and open questions**, not settled facts:

1. **Interoperability between rival agents:** Right now, Muse Network only connects Meta Muses to other Meta Muses. Whether consumer agents from Meta, Google, Anthropic, and OpenAI adopt shared open protocols for calendar and task negotiation — or stay inside walled gardens — will shape whether agent-to-agent networking becomes mainstream.
2. **Independent security testing:** Meta's dual-model exit reviewer and container isolation look thoughtful on paper, and Anthropic's passkey default avoids handing raw passwords to a language model. Real-world adversarial testing in 2027 will show how well these defenses hold up against creative prompt injection and social engineering.
3. **European rollout parity:** Meta managed to bring Muse to all 27 EU countries on 7 December 2026, whereas Google Antigravity Mobile skipped the EEA, UK, and Switzerland, and Anthropic's saved logins beta started in the US only. Whether European developers and consumers face a lasting "agent gap" on mobile and cloud browsers will be a closely watched policy issue in 2027.

---

## FAQ

### Does Meta's Muse Network let my friend's AI read my whole calendar?
No, according to Meta's documentation. Each Muse stays in its own virtual machine and shares only what your connection's sharing rules allow — for example, free or busy slots for a colleague versus fuller details for a partner. A separate reviewer model checks outgoing messages before they leave your virtual machine.

### Can developers in Germany, Austria, or Switzerland use Google Antigravity at all?
Yes, on desktop (macOS, Windows, Linux, and Googlebook), web, IDE, and command-line tools. Only the new Android and iOS mobile app excludes the EEA, the UK, and Switzerland as of 21 December 2026.

### Is Claude's "Always allow" login mode as private as passkey approval?
No. In Anthropic's own Help Center table, "Ask every time" encrypts your login and locks it with your personal passkey, whereas "Always allow" encrypts the login with a key held by Anthropic so Claude can sign in without asking in most cases.

### Can Shopify's Shell overwrite a live online store by accident?
By default, Shell stages changes in a draft for review before going live, and store data stays synced with the Shopify admin. Still, Shopify labels Shell an experimental Shopify Labs release with "sharp edges," so merchants remain responsible for reviewing what agents build.

---

## What we could not verify

- **Independent security audit of Muse Network:** Meta's claims about post-quantum VM-to-VM encryption, peer-cell isolation, and the second-model exit reviewer come exclusively from Meta's own engineering blog; no independent third-party audit is publicly available.
- **Exact EU availability of Muse Network sub-features:** Meta launched Muse in all 27 EU countries on 7 December 2026 and stated on 21 December that Muse Network and shared spaces will be available "everywhere Muse is," but we could not independently verify whether every EU country had live access on day one.
- **Google's exact reason for excluding Europe from Antigravity Mobile:** Google's official blog post states the exclusion of the EEA, the UK, and Switzerland without giving a legal or technical explanation, and provides no timeline for a European or Gemini Enterprise release.
- **International timeline for Claude saved logins:** Anthropic's changelog and Help Center state that saved logins are in beta in the United States only, with no published release date for Europe or other regions.

---

## Sources

- Meta Newsroom (21 December 2026): [Muse Network: Connect Your Muses and Get More Done Together](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/)
- Meta / Muse Engineering Blog by Tarek Sheasha (21 December 2026): [How We Built Muse Network](https://muse.ai/blog/how-we-built-muse-network)
- Meta Newsroom (7 December 2026): [Meet Muse: Your Personal AI Agent, Now in the EU](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/)
- The Verge (22 December 2026): [Meta Muses can now talk to each other](https://www.theverge.com/tech/1060822/meta-muse-agent-network-shared-spaces)
- TechCrunch (22 December 2026): [Have your Muse talk to my Muse, and we'll get something on the calendar](https://techcrunch.com/2026/12/22/have-your-muse-talk-to-my-muse-and-well-get-something-on-the-calendar/)
- SiliconANGLE (21 December 2026): [Meta's Muse agents can now talk to other Muse Agents and collaborate on shared goals](https://siliconangle.com/2026/12/21/metas-muse-agents-can-now-talk-to-other-muse-agents-and-collaborate-on-shared-goals/)
- Google Antigravity Blog (21 December 2026): [Introducing Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/)
- The Next Web (21 December 2026): [Google brings its Antigravity coding app to phones, but not to Europe](https://thenextweb.com/news/antigravity-mobile-app-android-ios-europe)
- Anthropic Claude Changelog (18 December 2026): [Saved logins for Claude's browser tasks](https://claude.com/changelog/saved-logins-for-browser-tasks)
- Anthropic Claude Help Center (December 2026): [Save logins so Claude can sign in for you](https://support.claude.com/en/articles/19073289-save-logins-so-claude-can-sign-in-for-you)
- Shopify Newsroom (21 December 2026): [Meet Shell: custom software for every business](https://www.shopify.com/news/introducing-shell)
