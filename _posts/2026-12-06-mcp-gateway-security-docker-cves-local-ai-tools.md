---
layout: post
title: "MCP Gateway Security: What Two Critical Docker Flaws Teach Anyone Letting AI Control Local Tools"
date: 2026-12-06 07:00:00 +0100
slug: mcp-gateway-security-docker-cves-local-ai-tools
excerpt: "On 2 December 2026 the US vulnerability database NVD published two critical records for Docker's open-source MCP Gateway. The bugs were fixed months ago, but they show a simple lesson for anyone who lets AI drive local software: a gateway is not automatically a security boundary."
description: "Docker MCP Gateway vulnerabilities CVE-2026-76092 (CVSS 4.0 score 9.2) and CVE-2026-76099 (9.0), fixed in version 0.43.1, explained in plain English: what an MCP gateway is, what went wrong, who was affected, and a practical checklist for running local MCP gateways safely, based on the official advisories, NVD and the MCP specification."
tags: [AI, MCP, Model Context Protocol, AI agents, security, Docker, MCP Gateway, CVE, local AI, cybersecurity]
image: /assets/img/2026-12-06-mcp-gateway-security-header.jpg
image_alt: "A network rack with patch panels, neatly bundled grey Ethernet cables and two network switches"
image_credit: "Photo: Dsimic, “19-inch rackmount Ethernet switches and patch panels”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:19-inch_rackmount_Ethernet_switches_and_patch_panels.jpg (unchanged)"
image_license: "CC BY-SA 4.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
image_description: "A small network rack with patch panels and switches, connected by neatly bundled cables. It stands symbolically for a gateway that routes connections in one controlled place. It does not show Docker, any MCP software or any system mentioned in this post."
audio: /assets/audio/mcp-gateway-security-docker-cves-local-ai-tools.mp3
audio_voice: Andrew
audio_duration: "11:27"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 61, title: "The short version"}
  - {t: 137, title: "Key terms in plain English"}
  - {t: 251, title: "Bug 1: no password on the front door…"}
  - {t: 349, title: "Bug 2: anyone could rearrange the tools…"}
  - {t: 424, title: "Why this matters beyond Docker"}
  - {t: 513, title: "A practical checklist for local MCP…"}
---

More and more people let AI assistants operate real software on their own computers: file systems, browsers, databases, even CAD programs. The standard plumbing for this is the **Model Context Protocol (MCP)**, and a popular way to manage many MCP connections at once is an **MCP gateway**.

On 2 December 2026, the US National Vulnerability Database (NVD) published two records rated **critical** for Docker's open-source MCP Gateway. The fixes have existed since mid-2026, so this is not a new emergency. But the two bugs are a very clear lesson for anyone building or using a local AI control setup.

In this post we explain what happened, separate **facts** (what the advisories and NVD say) from **our assessment**, and end with a practical checklist.

## The short version

- **What (fact):** two vulnerabilities in Docker's MCP Gateway, CVE-2026-76092 and CVE-2026-76099, were published by NVD on 2 December 2026. NVD lists CVSS 4.0 scores of 9.2 and 9.0, both "critical".
- **Bug 1 (fact):** in container mode, the gateway's HTTP endpoints ran **without any authentication**. Anyone who could reach the port could use every connected tool, including tools that act with stored secrets and login tokens.
- **Bug 2 (fact):** two management tools could add or configure servers **without an authorisation check**, which could let an attacker mount sensitive host paths and, under certain conditions, run code as root on the host.
- **Fix (fact):** both are patched in **version 0.43.1**. GitHub's security advisories for both were published on 9 July 2026.
- **Lesson (our assessment):** the word "gateway" does not mean "secure". Authentication, network binding and the rights you give each tool still decide how safe your setup is.

## Key terms in plain English

- **MCP (Model Context Protocol):** an open standard that lets an AI assistant call "tools", such as reading a file or drawing a line in a CAD program, through a common interface.
- **MCP server:** a small program that offers such tools to the AI.
- **MCP gateway:** a central proxy between the AI app and many MCP servers. Instead of configuring each server in each AI app, you connect the app once to the gateway, which starts the servers, routes requests and handles credentials.
- **Container mode:** running the gateway itself inside a Docker container rather than directly on the computer.
- **Bearer token:** a secret string a client must send with each request to prove it is allowed in.
- **CVE and CVSS:** a CVE is a public ID for a known vulnerability. CVSS is a score from 0 to 10 for its severity; 9.0 and above counts as critical.
- **Bind mount:** making a folder or file from the host computer visible inside a container.

## Why MCP gateways became popular

Without a gateway, every AI app (a chat client, a code editor, a command-line agent) needs its own list of MCP servers, its own credentials and its own updates. Docker describes its MCP Gateway as a centralised proxy that manages configuration, credentials and access control, and runs MCP servers in isolated containers. On this blog we looked at the idea for CAD work in [Local MCP gateways: how AI controls open CAD software like FreeCAD](https://thearchitecthighlevel.com/2026/11/22/local-mcp-gateways-ai-open-cad-freecad/).

The appeal is real: one place for configuration, logging and permissions. The flip side is just as real: one place where a single mistake exposes **every** tool behind it.

## Bug 1: no password on the front door (CVE-2026-76092)

According to Docker's GitHub advisory GHSA-g879-4j4f-6vj7 ("Unauthenticated access to proxied tools in container mode"), the gateway only set up its bearer-token check when it was **not** running inside a container. In container mode, the HTTP endpoints were served with no authentication at all.

Two details made this worse, according to the advisory:

- The listener bound to **all network interfaces**, not only to the local machine.
- The remaining safety check looked at the browser "Origin" header, but explicitly let through requests **without** that header. Non-browser clients such as command-line tools simply leave it out.

**Impact (as stated in the advisory):** any host that could reach the published port, for example another device on the same local network or another container on the same Docker network, got full, unauthenticated use of every proxied MCP server, including tools acting with the user's stored secrets and OAuth tokens.

**Who was affected:** versions 0.25.0 up to, but not including, 0.43.1, and only when the gateway ran in container mode with an HTTP transport and a port reachable by an untrusted host. A setup using only local "stdio" connections (the AI app talks to the gateway through a direct process pipe, not over the network) did not meet these preconditions.

![A tangled mass of blue network cables in front of a server rack](/assets/img/2026-12-06-mcp-gateway-security-cables.jpg)
*Uncontrolled sprawl is easy to create and hard to audit, whether in cables or in AI tool connections. Photo: “Cable closet bh.jpg”, public domain, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Cable_closet_bh.jpg (scaled to 1,920 px width). The picture is symbolic and unrelated to Docker or MCP.*

## Bug 2: anyone could rearrange the tools (CVE-2026-76099)

The second advisory, GHSA-mqq5-qh4g-2g8g ("Unvalidated config-driven bind mount via dynamic tools"), concerns an optional feature called **dynamic tools**. It lets the AI itself add and configure MCP servers at run time through the management tools `mcp-add` and `mcp-config-set`.

According to the advisory, these tools had no authorisation check, and configuration values were only checked against a schema, not against a list of allowed host paths. An attacker-controlled value could therefore mount a sensitive host path, such as the Docker socket (the control channel of Docker itself), into a newly started container. Combined with the gateway's own Docker rights, that could mean **code execution as root on the host**.

**Preconditions (from the advisory):** dynamic tools had to be switched on with `--dynamic-tools` (off by default), and the gateway needed access to the Docker API. Affected were versions 0.9.3 up to, but not including, 0.43.1.

## Why this matters beyond Docker

Both bugs are fixed, and NVD's records carry a CISA assessment (CISA is the US cybersecurity agency) that lists exploitation as "none" as of 3 December 2026, meaning no known attacks at that time. So why write about it?

Because the pattern is general, and it applies to every local AI control setup, including the kind of private AI-driven CAD workstation this blog has discussed:

1. **A gateway concentrates power.** It holds the keys to all connected tools. If its front door is open, everything behind it is open.
2. **"Local" is not the same as "only me".** A port that listens on all interfaces is reachable from other devices on the same Wi-Fi or office network, and from other containers.
3. **Letting the AI reconfigure its own tools is powerful and risky.** Features that add servers or change mounts at run time need their own permission checks.

The MCP specification itself reflects this split. Its current revision (dated 28 July 2026) makes authorisation **optional**. For HTTP connections it describes an OAuth-based flow; for local stdio connections it says implementations should not use that flow and should take credentials from the environment instead. In other words: for local setups, the protocol leaves much of the security to how you install and run things.

## A practical checklist for local MCP gateways

These points are drawn from the two advisories' workarounds and from the official MCP security guidance. They are general good practice, not a guarantee.

- **Update.** If you use Docker's MCP Gateway, check that you run version 0.43.1 or newer.
- **Prefer stdio for a single PC.** If only one AI app on one computer needs the tools, a direct process connection avoids an open network port altogether.
- **Bind to loopback.** If you need HTTP, listen only on `127.0.0.1` (the local machine), never on all interfaces, unless you really need network access.
- **Always require a token.** Never run an HTTP gateway without authentication. If an older build is unavoidable, put an authenticating reverse proxy in front of it, as the advisory suggests.
- **Keep dynamic tools off** unless you need them, and do not give the gateway access to the Docker socket at the same time.
- **Give each tool minimal rights.** A CAD tool needs a project folder, not your whole home directory or the internet.
- **Install only servers you trust.** An MCP server is ordinary code that runs on your machine when the agent starts.
- **Keep a human approval step** for actions that delete, send or overwrite things.

## What we could not verify

- We did not test the vulnerabilities ourselves. All technical details come from Docker's GitHub advisories and NVD.
- Security blogs have also reported other MCP-related incidents in late November and early December 2026, such as malicious MCP servers and OAuth account-takeover techniques. We have not checked those reports against original sources, so we do not cover them here.
- How many installations ran an affected version in an exposed configuration is unknown.

## FAQ

**Is MCP itself insecure?**
No single answer fits. MCP is a protocol; its safety depends on how clients, servers and gateways implement it. These two bugs were implementation flaws in one gateway, not in the protocol.

**I use an AI app with MCP on my laptop. Am I affected?**
Only if you ran Docker's MCP Gateway in an affected version under the conditions listed above. Updating to 0.43.1 or newer closes both issues.

**What is the safest simple setup?**
For one person on one computer: local stdio connections, few and trusted MCP servers, minimal folder access, and manual approval for destructive actions.

**Were the bugs exploited?**
NVD's records, as of 3 December 2026, list a CISA assessment of "none" for known exploitation.

## Sources

- Docker MCP Gateway on GitHub: [Advisory GHSA-g879-4j4f-6vj7 – Unauthenticated access to proxied tools in container mode](https://github.com/docker/mcp-gateway/security/advisories/GHSA-g879-4j4f-6vj7) (9 July 2026)
- Docker MCP Gateway on GitHub: [Advisory GHSA-mqq5-qh4g-2g8g – Unvalidated config-driven bind mount via dynamic tools](https://github.com/docker/mcp-gateway/security/advisories/GHSA-mqq5-qh4g-2g8g) (9 July 2026)
- NVD: [CVE-2026-76092](https://nvd.nist.gov/vuln/detail/CVE-2026-76092) and [CVE-2026-76099](https://nvd.nist.gov/vuln/detail/CVE-2026-76099) (published 2 December 2026)
- Docker Docs: [MCP Gateway](https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/)
- Model Context Protocol: [Authorization specification, revision 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) and [Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- OWASP: [MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html)
- Vectoree Blog: [Don't Treat an MCP Gateway as a Security Boundary by Default](https://blog.vectoree.ai/posts/dont-treat-an-mcp-gateway-as-a-security-boundary/) (4 December 2026, background)
