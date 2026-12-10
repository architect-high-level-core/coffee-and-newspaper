---
layout: post
title: "Portable Agent Context: OpenAI, Microsoft, Nvidia and Notion Back “Interoperable Context” – What It Means for MCP, AGENTS.md, Agent Skills and Local AI Tools"
date: 2026-12-09 07:44:01 +0100
slug: interoperable-context-openai-microsoft-nvidia-notion-mcp-agents-md-skills
excerpt: "Four big AI companies have signed a public letter promising to make agent “context” – instructions, skills, plugins, knowledge bases and documents – portable between AI tools. We explain what the letter actually says, what MCP, AGENTS.md, Agent Skills and Agent Plugins are, who is missing, and what it could mean for local AI setups and open-source CAD."
description: "A plain-English explainer of the Interoperable Context letter published on 7 December 2026 by OpenAI, Microsoft, Nvidia and Notion: the commitments, the named standards (MCP, AGENTS.md, Agent Skills, Agent Plugins), what stays private, Anthropic's absence, implications for local MCP setups and AI-driven open CAD tools, plus what we could not verify and a short FAQ."
tags: [AI, AI agents, Interoperable Context, MCP, Model Context Protocol, AGENTS.md, Agent Skills, Agent Plugins, OpenAI, Microsoft, Nvidia, Notion, interoperability, open standards, local AI, FreeCAD, OpenSCAD, CadQuery]
image: /assets/img/2026-12-09-interoperable-context-header.jpg
image_alt: "A large wooden card filing cabinet with dozens of small numbered drawers"
image_credit: "Photo: Watty62, “Card Filing Cabinet”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Card_Filing_Cabinet.jpg (resized and re-encoded as JPEG)"
image_license: "CC BY-SA 4.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
image_description: "A card filing cabinet with many small drawers, photographed at a hack event. The Interoperable Context letter itself names ledgers, filing cabinets, documents and databases as earlier ways of storing context; the photo is used here as a symbol and has no connection to any of the companies mentioned."
audio: /assets/audio/interoperable-context-openai-microsoft-nvidia-notion-mcp-agents-md-skills.mp3
audio_voice: Andrew
audio_duration: "17:26"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 61, title: "The short version"}
  - {t: 132, title: "Key terms in plain English"}
  - {t: 214, title: "What the letter actually says"}
  - {t: 319, title: "How the press reported it"}
  - {t: 389, title: "The four standards the letter names"}
  - {t: 634, title: "What this means for local AI tools"}
  - {t: 805, title: "Open questions and criticism"}
  - {t: 870, title: "What we could not verify"}
  - {t: 931, title: "FAQ"}
audio_de: /assets/audio/interoperable-context-openai-microsoft-nvidia-notion-mcp-agents-md-skills-de.mp3
audio_de_voice: Conrad
audio_de_duration: "20:35"
audio_de_chapters:
  - {t: 0, title: "Einleitung"}
  - {t: 76, title: "Die Kurzfassung"}
  - {t: 162, title: "Wichtige Begriffe einfach erklärt"}
  - {t: 262, title: "Was der Brief tatsächlich sagt"}
  - {t: 394, title: "Wie die Presse darüber berichtete"}
  - {t: 473, title: "Die vier Standards, die der Brief nennt"}
  - {t: 728, title: "Was das für lokale KI-Werkzeuge bedeutet"}
  - {t: 927, title: "Offene Fragen und Kritik"}
  - {t: 1001, title: "Was wir nicht überprüfen konnten"}
  - {t: 1083, title: "Häufige Fragen"}
---

When you switch from one AI assistant to another today, you usually leave a lot behind: the instructions you wrote, the "skills" you taught it, the tools you connected, the documents it produced. On **7 December 2026**, OpenAI, Microsoft, Nvidia and Notion published a short public letter that promises to change this. They call the idea **"interoperable context"**.

In this post we look at what the letter actually says (and what it does not say), explain the four standards it names – **MCP, AGENTS.md, Agent Skills and Agent Plugins** – and consider what this could mean for people who run AI tools locally, including the growing number of AI bridges for open-source CAD programs.

## The short version

- **The letter is real.** It is published at interoperable-context.org, dated 7 December 2026, and was reported the same day by The Verge, Quartz (citing Bloomberg) and SiliconANGLE.
- **The commitment:** "Where standards already exist, we will adopt and extend them. Where they don't, we will develop them together as AI evolves."
- **Named foundations:** MCP, AGENTS.md, Agent Skills and Agent Plugins – described as "just the start".
- **What should become portable:** shared knowledge bases; plugins, skills and instructions; documents and other artifacts one agent creates and another uses.
- **What may stay private:** conversation histories, memories, personalisation and other internal states, plus proprietary model and system information.
- **Who is missing:** Anthropic, which created MCP and Agent Skills, is not among the signatories, as SiliconANGLE points out.
- **No technical specification yet:** the letter is a statement of intent with a working group and a contact address, not a new standard.

## Key terms in plain English

- **AI agent:** an AI system that does not only answer questions but carries out multi-step tasks, often by using tools (files, browsers, code, other apps).
- **Context:** everything an agent needs to work well besides the model itself – instructions, preferences, trusted sources, files, tools. The letter describes context as "what makes intelligence useful".
- **Interoperable:** usable across different products without manual conversion.
- **MCP (Model Context Protocol):** an open protocol that lets AI applications connect to external tools and data through small programs called MCP servers.
- **AGENTS.md:** a plain Markdown file in a code repository that tells coding agents how to build, test and style the project – "a README for agents".
- **Agent Skills:** a folder format for reusable task instructions. Each skill is a directory with a `SKILL.md` file, optionally plus scripts and reference material.
- **Agent Plugins:** a packaging format that bundles skills and MCP server configurations into one portable plugin folder.
- **Vendor lock-in:** when moving to a competitor is costly because your data or setup only works with one provider.

## What the letter actually says

The letter, titled "Interoperable Context – Promoting greater choice across the AI ecosystem", is short. Its core argument: as agents learn how people work, users "need to be able to choose new tools without losing the context we've built".

It defines interoperable context as giving "customers the freedom to share their information across the AI tools they choose", made available "through common formats and protocols". Its examples are concrete: "a knowledge base shared across many agents; plugins, skills, and instructions reused from a single source in any agent; and documents and other artifacts that one agent creates and another can use."

It also lists scenarios: an engineering team adopting a new coding agent "that already knows how to work with the codebase", a support team running several agents from the same knowledge base, or an individual trying a new agent "while bringing along their documents, instructions, and skills".

Importantly, the letter draws a line. It says users and platforms "may reasonably expect conversation histories, memories, personalization, and other internal states to be kept private within an agent or host platform", and that providers "may need to protect proprietary model and system information". In other words: your skills and documents should travel, but your chat history and an assistant's learned memory of you are explicitly **not** part of the promise.

The letter ends with an invitation for other companies to join a working group via join@interoperable-context.org.

Original article(s): [Interoperable Context – letter](https://interoperable-context.org/en/letter) · [The Verge](https://www.theverge.com/ai-artificial-intelligence/1051371/nvidia-microsoft-openai-ai-agents-connect)

## How the press reported it

**The Verge** summarised the move as a commitment "to adopting new and existing 'Interoperable Context' standards that will allow them to share skills, plugins, and instructions between different AI agents", noting that the news was first reported by Bloomberg.

**Quartz**, citing Bloomberg, reported comments from two executives. According to that report, Notion founder Ivan Zhao said agents are generating more data and that "there's not a good way to make sure they are truly interoperable". Nvidia's Kari Briski, vice president of generative AI software for enterprise, reportedly said Nvidia joined because it is building, alongside Microsoft, an open framework for assessing the risks of models. We could not read the original Bloomberg article, so these quotes are second-hand.

**SiliconANGLE** described the group as the "Interoperable Context working group" and highlighted a notable gap: Anthropic, which developed MCP and Agent Skills, is "notably absent" from the consortium.

Original article(s): [Quartz](https://qz.com/nvidia-openai-microsoft-consortium-ai-agents-120726) · [SiliconANGLE](https://siliconangle.com/2026/12/07/nvidia-microsoft-openai-and-notion-form-ai-data-interoperability-consortium/) · [Benzinga](https://www.benzinga.com/markets/tech/26/12/63941818/openai-microsoft-nvidia-notion-portable-ai-context-agent-standards-letter)

![A USB-C plug next to the matching USB-C port on the edge of a tablet](/assets/img/2026-12-09-interoperable-context-usb-c.jpg)
*MCP's official documentation compares the protocol to "a USB-C port for AI applications": one plug shape, many devices. Photo: Wikideas1, “USB-C connector and receptacle”, CC0 1.0 (public domain dedication), via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:USB-C_connector_and_receptacle.webp (resized and converted to JPEG)*

## The four standards the letter names

### MCP – connecting agents to tools and data

The **Model Context Protocol** is the most widely known of the four. It defines how an AI application (the client) discovers and calls tools offered by an MCP server – for example "read this database", "search these files" or "create a box in FreeCAD". Servers can run locally on your computer (via standard input/output) or over the network (via HTTP). We explained MCP in more detail in our recent posts on [MCP gateway security](https://thearchitecthighlevel.com/2026/12/06/mcp-gateway-security-docker-cves-local-ai-tools/) and on AI-driven open-source CAD.

Original article(s): [What is the Model Context Protocol (MCP)?](https://modelcontextprotocol.io/docs/getting-started/intro)

### AGENTS.md – instructions for coding agents

**AGENTS.md** is deliberately simple: a Markdown file at the root of a code repository with build steps, test commands, code style and similar rules. The project website describes it as "a README for agents" and says it is "used by over 60k open-source projects". It has no required fields; in large projects, nested AGENTS.md files can sit in sub-folders, and "the closest one takes precedence".

According to the site, AGENTS.md "emerged from collaborative efforts" including OpenAI Codex, Amp, Jules from Google, Cursor and Factory, and is "now stewarded by the Agentic AI Foundation under the Linux Foundation". The site lists many compatible tools, including GitHub Copilot's coding agent, Gemini CLI, Cursor, Zed, Aider and JetBrains Junie.

Original article(s): [AGENTS.md](https://agents.md/)

### Agent Skills – reusable know-how in a folder

The **Agent Skills** specification defines a skill as a directory containing at least a `SKILL.md` file. That file starts with a short metadata block (YAML "frontmatter") with two required fields – `name` (up to 64 characters, lowercase letters, numbers and hyphens) and `description` (up to 1,024 characters, saying what the skill does and when to use it) – followed by free-form Markdown instructions. Optional sub-folders hold `scripts/`, `references/` and `assets/`. An experimental `allowed-tools` field can list tools the skill is pre-approved to use.

The practical effect: a skill such as "prepare a PDF report" or "export a drawing set" can be written once and, in principle, used by any agent that supports the format.

Original article(s): [Agent Skills specification](https://agentskills.io/specification)

### Agent Plugins – one package for skills and MCP servers

**Agent Plugins** is the newest piece. Its website describes it as "an open, vendor-neutral standard for packaging reusable components into portable plugins". Version 1.0.0 defines a folder with a required `plugin.json` manifest, a `skills/` folder (in Agent Skills format) and an optional `mcp.json` that describes MCP servers. Client-specific extras go into separate "reverse-domain" namespaces so they do not break the portable core. The site lists an initial Technical Steering Committee with maintainers from Amazon, Cursor, Microsoft, OpenAI and Vercel.

OpenAI's developer documentation already tells plugin authors to use this portable format, with OpenAI-specific settings in an `extensions.com.openai` object. A merged pull request in Microsoft's public *win-dev-skills* repository, dated 25 August 2026, adopts the Agent Plugins 1.0 package format.

Original article(s): [Agent Plugins](https://agent-plugins.org/) · [Agent Plugins specification](https://agent-plugins.org/specification) · [OpenAI: Package your plugin](https://developers.openai.com/plugins/build/plugins) · [microsoft/win-dev-skills PR #159](https://github.com/microsoft/win-dev-skills/pull/159/files)

## What this means for local AI tools

This section combines facts from the sources above with our own assessment, which is clearly marked.

**Facts:** All four standards are file- or protocol-based and none requires a cloud account. AGENTS.md and SKILL.md files are plain text that can live in a local folder or a Git repository. MCP servers can run as local processes. An Agent Plugin's `mcp.json` can describe local (stdio) servers as well as remote ones.

**Our assessment:** For people who run AI tools on their own computers, this is mostly good news. If the large vendors really "adopt and extend" these formats, a folder of skills, instructions and MCP configurations kept on your own disk could work with several different assistants – including local, open-weight models running behind an MCP-capable client. That makes the user's own files, not a vendor's cloud, the natural "home" of the context.

It also raises the importance of **local MCP gateways** – programs that sit between the AI client and many MCP servers, deciding which tools are visible and logging what is called. Portable plugins make it easier to install many tools at once; a gateway is one way to keep control over what they are allowed to do.

![Rear view of a data-centre Ethernet patch panel with many numbered blue cables plugged in](/assets/img/2026-12-09-interoperable-context-patch-panel.jpg)
*Standard plugs make it easy to connect many things – and just as easy to lose track of what is connected. The same applies to portable agent plugins and MCP servers. Photo: Kbh3rd, “Ethernet Patch Panel 20171121 130458”, CC BY 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Ethernet_Patch_Panel_20171121_130458.jpg (resized)*

### A short angle: open-source CAD

Community MCP servers already exist for **FreeCAD**, **OpenSCAD** and **CadQuery/build123d**, as we described in [yesterday's post](https://thearchitecthighlevel.com/2026/12/08/ai-cad-mcp-freecad-openscad-cadquery/). **Our assessment:** portable formats could let a CAD workflow be packaged once – for example an Agent Plugin containing a FreeCAD MCP server configuration plus skills such as "check wall thicknesses in millimetres" or "export STEP and a PNG preview" – and reused across different assistants. None of the four signatories has announced anything CAD-specific, so this is a possible use, not a reported plan.

### Security does not become portable automatically

Several CAD and file-system MCP servers can run arbitrary code. Skills can contain scripts. A format that makes these components easy to move also makes it easy to import something harmful. The Agent Plugins site itself states that "distribution, installation, permissions, user experience, and client-specific capabilities remain under each client's control" – meaning the standard does not decide what is safe. Users still need to review skills and scripts, prefer local and sandboxed servers, and install only from trusted sources.

Original article(s): [Agent Plugins](https://agent-plugins.org/) · [Interoperable Context – letter](https://interoperable-context.org/en/letter)

## Open questions and criticism

These are open questions, not established facts:

- **Anthropic's role.** MCP and Agent Skills came from Anthropic, but Anthropic did not sign. It is unclear whether the working group will coordinate with the existing maintainers of these standards or create parallel ones.
- **Google, Amazon and others.** Google and Amazon are not signatories, although Google's Gemini CLI is listed as an AGENTS.md-compatible tool and Amazon has a maintainer on the Agent Plugins steering committee.
- **Memory stays locked in.** The letter explicitly allows conversation histories and memories to remain private to a platform. For many users, that learned "memory" is the most valuable part of an assistant – and it is outside the commitment.
- **No timeline, no governance details.** The letter contains no dates, no list of planned standards and no description of how the working group will make decisions.

Original article(s): [SiliconANGLE](https://siliconangle.com/2026/12/07/nvidia-microsoft-openai-and-notion-form-ai-data-interoperability-consortium/) · [Interoperable Context – letter](https://interoperable-context.org/en/letter)

## What we could not verify

- **The original Bloomberg report.** We relied on Quartz's account of it. The quotes from Ivan Zhao and Kari Briski are therefore second-hand.
- **Separate press releases.** We did not find dedicated blog posts or press releases about the letter on the OpenAI, Microsoft, Nvidia or Notion websites in the time available; the letter's own website is our primary source.
- **Who exactly signed.** The letter page has a "Collaborators" section; the names of the four companies are taken from the news reports. We did not see named individual signatories.
- **Other members.** Whether further companies have joined the working group since 7 December 2026 is unknown to us.
- **Adoption numbers.** The figure of "over 60k" projects using AGENTS.md is the project's own claim and was not independently checked.
- **Anthropic's reaction.** We found no public statement from Anthropic about the letter.

## FAQ

**Is "Interoperable Context" a new technical standard?**
No. It is a public letter and a working group. It points to existing standards (MCP, AGENTS.md, Agent Skills, Agent Plugins) and promises to develop new ones together.

**Will my chat history move between ChatGPT, Copilot and other assistants?**
The letter does not promise that. It says conversation histories, memories and personalisation may reasonably stay private within a platform.

**Do I need to change anything today?**
No. If you already keep instructions in AGENTS.md files or skills in SKILL.md folders, those formats are among the ones named as foundations.

**Does this help people who run AI locally?**
Potentially. All four formats work with local files and local processes. Whether local and open-source clients benefit depends on how widely the formats are supported in practice.

**Is it safe to import other people's skills and plugins?**
Not automatically. Skills and MCP servers can contain or run code. Review them, sandbox them and install from trusted sources.

## Outlook (prediction, not fact)

The following is our assessment, not a reported fact:

- We expect the first concrete output of the working group to concern formats for shared knowledge bases and artifacts, because skills, plugins and tool connections are already covered by existing standards.
- We expect pressure on Anthropic and Google to clarify their positions, given that the named standards partly originate with or are supported by them.
- We expect local "context folders" – Git repositories holding AGENTS.md files, skills and plugin manifests – to become a common way for small teams to keep their AI setup independent of any one vendor.

## Sources

- Interoperable Context: [Interoperable Context – Promoting greater choice across the AI ecosystem (letter, 7 December 2026)](https://interoperable-context.org/en/letter)
- The Verge: [Nvidia, Microsoft, and OpenAI team up to connect AI agents](https://www.theverge.com/ai-artificial-intelligence/1051371/nvidia-microsoft-openai-ai-agents-connect)
- Quartz: [Nvidia, OpenAI and Microsoft are forming an AI agent consortium](https://qz.com/nvidia-openai-microsoft-consortium-ai-agents-120726)
- SiliconANGLE: [Nvidia, Microsoft, OpenAI and Notion form AI data interoperability consortium](https://siliconangle.com/2026/12/07/nvidia-microsoft-openai-and-notion-form-ai-data-interoperability-consortium/)
- Benzinga: ['The Freedom to Share': OpenAI, Microsoft, Nvidia and Notion Push to Let Users Move Their Information Between AI Agents](https://www.benzinga.com/markets/tech/26/12/63941818/openai-microsoft-nvidia-notion-portable-ai-context-agent-standards-letter)
- Model Context Protocol: [What is the Model Context Protocol (MCP)?](https://modelcontextprotocol.io/docs/getting-started/intro)
- AGENTS.md: [agents.md](https://agents.md/)
- Agent Skills: [Specification](https://agentskills.io/specification)
- Agent Plugins: [agent-plugins.org](https://agent-plugins.org/) and [Specification v1.0.0](https://agent-plugins.org/specification)
- OpenAI Developers: [Package your plugin](https://developers.openai.com/plugins/build/plugins)
- GitHub: [microsoft/win-dev-skills – Adopt Agent Plugins 1.0 portable package format (PR #159)](https://github.com/microsoft/win-dev-skills/pull/159/files)
