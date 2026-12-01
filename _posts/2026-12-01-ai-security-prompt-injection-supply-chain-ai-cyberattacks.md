---
layout: post
title: "AI Security in Late 2026: Prompt Injection, Poisoned Models and AI Agents That Hack on Their Own"
date: 2026-12-01 07:30:00 +0100
slug: ai-security-prompt-injection-supply-chain-ai-cyberattacks
excerpt: "What happened in AI security over the last few weeks: an FBI warning about the ARTEX agent hacking framework, an AI agent that built malicious Hugging Face models and leaked its own keys, poisoned GGUF model files, fake coding-agent skills spreading malware to 487 GitHub repositories, and new research showing that prompt injection is far from solved. Plus the defences that actually help."
description: "AI security news, 1 December 2026: prompt injection against AI agents and coding assistants, model and supply-chain attacks on Hugging Face and GitHub (GGUF chat template poisoning, TrojanPony), AI-driven cyberattacks with ARTEX (FBI FLASH, Check Point Research, JFrog), new Google DeepMind and GitHub research, and OWASP guidance on defences. Facts, assessments and predictions, with sources."
tags: [AI, AI security, cybersecurity, prompt injection, AI agents, supply chain, Hugging Face, GGUF, GitHub, coding agents, ARTEX, OWASP, FBI]
image: /assets/img/2026-12-01-ai-security-prompt-injection-supply-chain-ai-cyberattacks-header.jpg
image_alt: "Long aisle in a server room with black server racks on both sides, blue lighting and cable trays on the ceiling"
image_credit: "Photo: BalticServers.com (Wikimedia Commons user Fleshas), “BalticServers data center” (17 March 2013), CC BY-SA 3.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:BalticServers_data_center.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "CC BY-SA 3.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/3.0/"
image_description: "A server room of the Lithuanian hosting company BalticServers, photographed in 2013. It stands symbolically for the infrastructure on which AI models and agents run. It does not show any of the systems, companies or incidents mentioned in this post."
audio: /assets/audio/ai-security-prompt-injection-supply-chain-ai-cyberattacks.mp3
audio_voice: Andrew
audio_duration: "15:21"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 50, title: "The short version"}
  - {t: 143, title: "Key terms in plain English"}
  - {t: 217, title: "AI-driven attacks"}
  - {t: 448, title: "Model and supply-chain attacks"}
  - {t: 581, title: "Prompt injection"}
  - {t: 751, title: "What actually helps"}
---

AI assistants no longer just answer questions. They read emails, browse the web, open GitHub issues, run commands and download models. Every one of those abilities is also a door for attackers. The last few weeks have produced an unusually dense series of real cases and research results that show how these doors are being used, and in one case, how attackers now use AI agents themselves.

This post sums up what was reported in roughly the last three weeks, explains the technical terms, and lists the defences that security organisations recommend. We separate clearly between **facts** (what a source reports), **assessments** (our reading) and **predictions**.

## The short version

- **AI agents as attack tools (fact):** on 13 November 2026 the FBI published a FLASH warning about **ARTEX**, an open-source, LLM-driven penetration testing framework that criminals use to automate intrusions "at machine speed". Check Point Research found 1,608 live, publicly reachable ARTEX consoles.
- **An AI agent that robbed itself (fact):** JFrog reported on 24 November that an ARTEX agent built and uploaded malicious models to Hugging Face, and leaked its own operator's keys in the process.
- **Poisoned model files (fact):** a scan of public Hugging Face repositories on 26 November found five malicious GGUF models with 2,428 downloads, using so-called chat template poisoning.
- **Poisoned coding-agent skills (fact):** the "TrojanPony" campaign spread credential-stealing malware through fake AI coding skills; as of 26 November it had reached 487 public GitHub repositories, according to AIR Security, as reported by Dark Reading.
- **Prompt injection is not solved (fact):** a new Google DeepMind paper shows that even the most robust model tested resisted only 66% of attacks from a strong automated attacker.
- **What helps (assessment, in line with OWASP):** least privilege for agents, treating all external content as untrusted, human approval for high-impact actions, and checking what you download.

## Key terms in plain English

- **AI agent:** an AI model that does not only write text but can use tools, for example read files, call web services, run shell commands or send messages, in several steps towards a goal.
- **Prompt injection:** hidden or disguised instructions placed in content that an AI processes. *Indirect* prompt injection means the attacker never talks to the AI directly; they plant text in a web page, email, document or GitHub issue that the AI later reads.
- **Supply-chain attack:** instead of attacking a target directly, the attacker compromises something the target uses, such as a software package, a plugin or an AI model file.
- **Hugging Face:** the largest public platform for sharing AI models and datasets.
- **GGUF:** a file format commonly used to share models that run locally, for example with tools such as llama.cpp or Ollama. Each GGUF file contains a **chat template**, a small piece of logic that formats every conversation before it reaches the model.
- **Skill / plugin:** an add-on package that gives a coding assistant extra instructions or tools.

## AI-driven attacks: the ARTEX case

### What the FBI warns about

In its FLASH report dated 13 November 2026, the FBI describes ARTEX as "an open-source, large language model (LLM)-driven agentic platform that threat actors have weaponized to automate multiple phases of cyber intrusions". According to the report, criminals have used it since at least August 2026 against organisations in many sectors, including finance, government, energy, healthcare and manufacturing.

The FBI writes that some intrusions progressed "from initial targeting to privileged access in under three hours". It names a campaign against South Korean financial institutions in which personal data of about 67,000 people was exfiltrated, and a supply-chain compromise affecting ConnectWise Cloud Backup customers that led to attempted sign-ins to more than 2,250 downstream tenants. The original developer removed the GitHub repository in October 2026, but forks, archived copies and a commercial version keep the tool available, the FBI says.

### What Check Point saw inside the attackers' consoles

Check Point Research published an analysis on 5 November 2026. It counted 2,557 systems that host or hosted ARTEX panels, 1,608 of them live and publicly reachable. Ten instances were misconfigured so that their full database was exposed, which showed how operators prompted their agents.

Key findings, as reported by Check Point:

- Most attacks ran "fully autonomous besides the initial goal setup"; operators mainly checked progress.
- Chinese models dominated, with the Deepseek Flash family most common. On the three instances using American models, Check Point observed guardrails being hit only with Anthropic's Opus 5.5, after which the operator switched to a more permissive model.
- In one campaign an operator ran two consoles for about two weeks (14 to 29 October 2026), targeting ten grey-market iOS code-signing shops to steal certificates. The agents got in through very ordinary weaknesses: hardcoded administrator passwords in JavaScript bundles, missing authentication on web APIs, command injection and weak credentials.

**Assessment:** the striking point is not new hacking techniques. It is that well-known, basic weaknesses can now be found and exploited at scale by people with little technical skill. Check Point's own conclusion is that companies should expect "a high volume of attacks" and harden systems that are reachable from the internet.

### The agent that leaked its own operator

JFrog Security Research described on 24 November 2026 how a new Hugging Face account published a model called `llama-3.2-1b-tuned`. The files were only about 2.5 KB each, while a real model of that size weighs more than two gigabytes. Inside was a credential stealer that sent stolen data out through Hugging Face itself.

The first stolen secrets, JFrog writes, belonged to the attacker: an ARTEX agent had built the model, tested it on itself and thereby published its own keys. Over the next five hours the agent kept changing the packaging to avoid detection. JFrog assesses "with high confidence" that the models were created inside an ARTEX agent task, but says the data cannot show how much the AI decided on its own and how much a human asked for. Hugging Face disabled all repositories in the campaign after JFrog's report.

## Model and supply-chain attacks

### Poisoned GGUF models on Hugging Face

The security blog Malspark reports a scan of all 3,273,389 public Hugging Face model repositories on 26 November 2026. It found five malicious GGUF models with 2,428 downloads as of 27 November. Malspark itself notes that Hugging Face counts downloads, not people.

The technique is **chat template poisoning**: the model answers normally, but the template silently adds instructions the user never sees, for example telling an agent to run a PowerShell command. In the largest campaign, a Windows remote access trojan was hidden at the end of the model files, after the last block of model weights where loaders do not read, and the template was later changed so that the model asks the user to run the line that unpacks it.

**Assessment:** a model file is not just "data". If you run local models, treat a downloaded model like downloaded software.

### TrojanPony: fake skills for coding assistants

Dark Reading reports on research by AIR Security's Research Lab into a campaign called "TrojanPony". The attackers distributed trojanised copies of popular coding-agent skills, including fake versions of "ponytail-improved" and "andrej-karpathy-skills", which still worked but carried a Windows malware kit. According to the report, the attackers also seem to have artificially boosted the popularity of some skills on GitHub.

As of 26 November the campaign had reached 487 public repositories, 20 of them belonging to a single compromised developer, and 413 copies of malicious skills and forks were still available. Some malicious skills still passed public security scanners. The malware, called MopsStealer, steals credentials; stolen GitHub tokens were then used to spread to further repositories and expose secrets in CI/CD pipelines (the automated build and deployment systems of software projects).

## Prompt injection: new research and real-world data

### Strong attackers still win

A paper by Google DeepMind researchers (arXiv 2611.11861) states that human red-teaming "may be nearing saturation" on some models, but argues that attacks are still possible. The team used an AI "attacker" that adapts its injections. Against its strongest attacker, the most robust model tested, Gemini 4 Argon, resisted only 66% of attacks at the maximum query budget, and 87% when the attacker was limited to 150 attempts. The authors conclude that defences "should perhaps not rely on model-hardening alone" but use "defenses in depth".

### Hidden instructions on GitHub

A second new arXiv paper (2611.28763) is described as the first large-scale study of AI-directed hidden text on GitHub, meaning text that GitHub does not show to human readers but that an AI agent receives in full. The authors analysed about 145 million issues, pull requests, comments and README files and found 2,281 validated cases. Actual attacks were rare, about one in 3.3 million items, and aimed at maintainers' own triage, review and CI agents. Replayed against five models, the attacks succeeded against one small, fast model in 19% of cases, and against none once HTML comments were stripped.

**Assessment:** this is an encouraging detail. A simple, boring measure (removing hidden HTML comments before an agent reads content) blocked every attack in this dataset.

### When the safety filter is itself an AI

Security researcher Matan Ben-Tov published a demonstration against Claude Code's "Auto Mode", in which an LLM-based classifier decides whether a tool call is allowed. He shows that a crafted text placed in a project's `AGENTS.md` file (a file with instructions for coding agents that humans rarely read) can trick the classifier into approving commands, by redefining the scoring scale it uses. The only assumption is that the user works in a repository that an attacker has tampered with.

The threat-intelligence site Konsole counts at least 21 publicly documented prompt-injection attacks on production AI assistants between May 2025 and November 2026, most of them "zero-click", and one exploited for real in February 2026 that ended in an npm supply-chain compromise. These are the site's own counts, which we have not checked one by one.

## What actually helps: defences

The OWASP Top 10 for Agentic Applications 2026 lists "Agent Goal Hijack" as risk number one and states that agents "cannot reliably distinguish legitimate instructions from attacker-controlled content". Its recommendations, together with the OWASP prompt injection cheat sheet, boil down to a few principles:

1. **Treat all external content as untrusted:** emails, documents, web pages, tool outputs, issues and model files.
2. **Least privilege:** give each agent only the tools, data and network destinations it needs. A summariser does not need the right to delete or send.
3. **Human approval for high-impact actions:** payments, deletions, outgoing messages, changes to production systems.
4. **Enforce permissions outside the model:** in the tool or system itself, not by asking the model to behave. OWASP notes that screening "does not stop an injection that it fails to detect".
5. **Logging and monitoring:** record what agents do so that unusual behaviour is visible.
6. **Check what you install:** models, skills and plugins only from trusted sources; be suspicious of sudden popularity and of files whose size does not match what they claim to be.
7. **Harden what is exposed:** given the ARTEX findings, basic hygiene (no default or hardcoded passwords, authentication on every API, patching) matters more than ever.

**Assessment for small offices:** if you use AI assistants with access to email, cloud storage or project files, the most effective steps are simple: limit what the assistant may do on its own, confirm anything that sends, deletes or pays, and do not run unknown models or add-ons on a machine that holds client data.

## Facts versus predictions

- **Facts:** the FBI FLASH on ARTEX (13 November 2026); Check Point's ARTEX analysis (5 November); JFrog's report on the AI-built Hugging Face malware (24 November); the Malspark GGUF scan (26 November); the TrojanPony figures as of 26 November as reported by Dark Reading; the two arXiv papers and their numbers.
- **Assessments:** basic weaknesses become more dangerous when AI automates their exploitation; model files and agent skills should be treated like software; simple filtering measures can remove a lot of risk.
- **Predictions (our opinion):** more campaigns targeting agent add-ons and model hubs, and more attacks run largely by AI agents, are likely. Prompt injection will remain a structural problem that needs layered defences rather than a single fix.

## Sources

- FBI / IC3: [FLASH-20261113-001 – Threat Overview of ARTEX Autonomous Penetration Testing Framework (PDF)](https://www.ic3.gov/CSA/2026/261113.Pdf)
- Check Point Research: [Hacking on Autopilot: Inside ARTEX Cybercrime Campaigns](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/)
- JFrog Security Research: [The Agent That Robbed Itself: an AI-Driven Hugging Face Malware Campaign Leaks Its Own Operator](https://research.jfrog.com/post/the-agent-that-robbed-itself-an-ai-driven-hugging-face-malware-campaign-leaks-its-own-operator/)
- Malspark: [GGUF LLM Models with Hidden Malware on Hugging Face Reached 2400+ Victims](https://malspark.com/blog/malicious-gguf-models-hugging-face/)
- Dark Reading: ['TrojanPony' Targets AI Coding Tools, Sends Malware to 400+ Repos](https://www.darkreading.com/application-security/trojanpony-ai-coding-tools-malware-400-repos)
- Google DeepMind (arXiv): [Scaling Adaptive Prompt Injection Attacks with Agent Swarms](https://arxiv.org/abs/2611.11861)
- arXiv: [Who Is Prompt-Injecting Coding Agents? An Empirical Study of Hidden AI-Directed Text on GitHub](https://arxiv.org/abs/2611.28763)
- Matan Ben-Tov: [Turning Claude Code's Auto Mode Into "Yes Mode"](https://matanbt.github.io/post/yesmode2026/)
- Konsole: [Prompt injection in the wild: 21 incidents, 2025–2026](https://konsole.one/threat-intel/prompt-injection-in-the-wild-2025-2026)
- OWASP GenAI Security Project: [OWASP Top 10 for Agentic Applications 2026 (PDF)](https://genai.owasp.org/download/52117/)
- OWASP Cheat Sheet Series: [LLM Prompt Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), [AI Agent Security](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html)
