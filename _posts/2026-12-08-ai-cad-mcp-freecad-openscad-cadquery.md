---
layout: post
title: "AI Meets Open-Source CAD: Driving FreeCAD, OpenSCAD and CadQuery Through Local MCP Servers"
date: 2026-12-08 07:45:06 +0100
slug: ai-cad-mcp-freecad-openscad-cadquery
excerpt: "AI assistants can now operate open-source CAD programs directly, through small local bridge programs called MCP servers. We explain what the Model Context Protocol is, which real open-source servers exist for FreeCAD, OpenSCAD, CadQuery and Blender, how a local setup works, what DXF and DWG files mean in this context – and how to keep it safe."
description: "A plain-English guide to MCP servers for open-source CAD: FreeCAD MCP, FreeCAD Robust MCP Server, OpenSCAD MCP Server, agentcad (build123d/CadQuery) and MCP for Blender – with licences, a local setup example, DXF/DWG handling with ezdxf, LibreDWG and the ODA File Converter, 2D drawing limits, security tips and a clearly labelled outlook."
tags: [AI, MCP, Model Context Protocol, CAD, FreeCAD, OpenSCAD, CadQuery, build123d, Blender, DXF, DWG, ezdxf, LibreDWG, open source, local AI]
image: /assets/img/2026-12-08-ai-cad-mcp-header.jpg
image_alt: "FreeCAD's Arch workbench showing a 3D model of a two-storey building section with floor slabs, windows and dimension lines, and the Python console below"
image_credit: "Screenshot: MarinSile, “FreeCAD wiki Arch”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:FreeCAD_wiki_Arch.png (resized and converted to JPEG)"
image_license: "CC BY-SA 4.0"
image_license_url: "https://creativecommons.org/licenses/by-sa/4.0/"
image_description: "A screenshot of the open-source CAD program FreeCAD with its Arch (architecture) workbench and a Croatian-language interface. The model shows a building detail with floors, a balcony and dimensions. At the bottom is the Python console – the same scripting interface that AI bridge tools use to control FreeCAD. The screenshot was not made with any of the AI tools in this post."
audio: /assets/audio/ai-cad-mcp-freecad-openscad-cadquery.mp3
audio_voice: Andrew
audio_duration: "14:26"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 50, title: "The short version"}
  - {t: 138, title: "Key terms in plain English"}
  - {t: 246, title: "What MCP is and why it matters for CAD"}
  - {t: 313, title: "Which open-source MCP servers exist for…"}
  - {t: 519, title: "How a local setup works"}
  - {t: 598, title: "DXF and DWG"}
  - {t: 745, title: "Security"}
audio_de: /assets/audio/ai-cad-mcp-freecad-openscad-cadquery-de.mp3
audio_de_voice: Conrad
audio_de_duration: "17:13"
audio_de_chapters:
  - {t: 0, title: "Einleitung"}
  - {t: 58, title: "Die Kurzfassung"}
  - {t: 160, title: "Wichtige Begriffe einfach erklärt"}
  - {t: 292, title: "Was MCP ist und warum es für CAD…"}
  - {t: 369, title: "Welche Open-Source-MCP-Server es für…"}
  - {t: 604, title: "Wie ein lokales Setup funktioniert"}
  - {t: 702, title: "DXF und DWG"}
  - {t: 804, title: "2D-Zeichnungen, Layouts und…"}
  - {t: 876, title: "Sicherheit"}
  - {t: 971, title: "Ausblick (Prognose, keine Tatsache)"}
---

For decades, CAD software was something you operated with a mouse, a keyboard and a lot of patience. A new kind of connector is changing that. With the **Model Context Protocol (MCP)**, an AI assistant can talk to a CAD program on your own computer: create a part, change a dimension, export a file, render a preview.

Several open-source projects already do this for **FreeCAD**, **OpenSCAD**, **CadQuery** and **Blender**. In this post we explain how it works, which projects exist, where the limits are – especially for 2D drawings and DWG files – and how to set it up without opening your machine to the world.

## The short version

- **MCP** is an open standard that lets AI applications use external tools. Its official documentation calls it "a USB-C port for AI applications".
- **Real open-source MCP servers** exist for FreeCAD (for example *neka-nat/freecad-mcp*, MIT licence, and *FreeCAD Robust MCP Server*, Apache 2.0), OpenSCAD (*OpenSCAD-MCP-Server*, MIT), code-based CAD (*agentcad* for build123d and CadQuery, Apache 2.0) and Blender (*MCP for Blender*, GPL-3.0).
- A typical setup is fully **local**: AI client → MCP server on your machine → CAD program on your machine.
- **DXF** files can be handled well with open libraries such as **ezdxf**. **DWG** is harder: **LibreDWG** reads most files, but writing is limited to older versions; the free **ODA File Converter** is a common workaround, but it is not open source.
- Most current servers focus on **3D models**. Proper 2D drawing sheets (layouts, paper space, title blocks) are still a weak spot.
- **Security matters**: several servers can run arbitrary Python code inside the CAD program. Keep them local, sandboxed and on a short leash.

## Key terms in plain English

- **CAD (computer-aided design):** software for drawing and modelling buildings, parts and products precisely.
- **MCP (Model Context Protocol):** a common "language" that AI apps use to discover and call tools. The AI app is the **client**; the bridge program is the **server**.
- **MCP server:** a small program that offers tools to the AI, such as "create box", "export STEP" or "render preview".
- **stdio:** the AI app starts the server as a local process and talks to it through standard input and output – no network port needed.
- **Parametric CAD:** models are built from dimensions and rules, so changing one number (for example a wall thickness of 240 mm) updates the whole model.
- **Code-CAD:** you describe the model in code instead of drawing it. OpenSCAD has its own language; CadQuery and build123d use Python.
- **STEP / STL:** common 3D exchange formats. STEP keeps exact geometry; STL is a triangle mesh, often used for 3D printing.
- **DXF / DWG:** 2D/3D drawing formats from Autodesk. DXF is publicly documented; DWG is AutoCAD's native, more closed format.
- **Model space / paper space (layouts):** in DXF/DWG drawings, model space holds the geometry at real size; paper space holds the printable sheets with viewports, scale, title block and notes.
- **Sandbox:** an isolated environment (for example a container or separate user account) that limits what a program can touch.

## What MCP is and why it matters for CAD

According to the official documentation at modelcontextprotocol.io, MCP is "an open-source standard for connecting AI applications to external systems". The same page even lists an example that fits this topic: AI models that "create 3D designs on Blender and print them out using a 3D printer".

Technically, MCP messages are encoded as JSON-RPC. The specification defines two standard transports: **stdio** for local processes and **Streamable HTTP** for network connections. Clients are asked to support stdio "whenever possible".

For CAD, the key point is this: open-source programs like FreeCAD and Blender already have a full Python interface, and OpenSCAD and CadQuery are code-based by design. An MCP server simply wraps these interfaces as tools the AI can call – and sends back results such as screenshots, error messages or measurements, so the AI can check its own work.

## Which open-source MCP servers exist for CAD

All projects below are community projects, not official products of FreeCAD, OpenSCAD, CadQuery or the Blender Foundation. Star counts are as shown on GitHub on 8 December 2026 and change daily.

**FreeCAD**

- **neka-nat/freecad-mcp** (MIT, about 3,600 stars): "Control FreeCAD from Claude Desktop and other MCP clients. Create and edit models, run Python scripts, inspect documents, and run FEM analyses." It has two parts: an add-on inside FreeCAD that starts a local RPC server, and the MCP server launched by the AI client. Connections use localhost by default, and there is an opt-in "restricted mode" that disables the Python tools.
- **FreeCAD Robust MCP Server** by spkane (Apache 2.0, about 290 stars): an MCP server plus a "MCP Bridge" workbench add-on, also available via PyPI and Docker. It targets AI-assisted development of models, macros and workbenches.
- **freecad-ai** by ghbalf (LGPL-2.1, about 650 stars) takes a different route: an AI assistant workbench inside FreeCAD itself rather than a pure MCP server.

**OpenSCAD**

- **jhacksman/OpenSCAD-MCP-Server** (MIT, about 220 stars): a local server that turns OpenSCAD code or primitive dimensions "into editable SCAD, STL geometry, and four PNG previews". It uses the installed OpenSCAD program and needs no API keys. Older experimental features are archived and not part of the supported server.
- **RobertCoop/openscad-mcp** (MIT, about 180 stars) is a further, smaller alternative.

**CadQuery and build123d**

- **jdilla1277/agentcad** (Apache 2.0, about 240 stars): a CAD command-line tool and MCP server for AI agents. By default the agent writes build123d Python scripts; CadQuery "remains available as an explicit compatibility mode". It handles STEP export, PNG rendering, mesh export and validation, and "runs locally and requires no signup".
- Smaller CadQuery-specific MCP servers exist (for example *rishigundakaram/cadquery-mcp-server*), but some show no licence on GitHub and little recent activity – check before using.

**Blender**

- **ahujasid/mcp-for-blender** (GPL-3.0, about 37,800 stars), formerly *blender-mcp*, is by far the most popular project in this field. It is mainly for 3D scenes and modelling rather than precise engineering CAD. It states it is "a third-party integration and not made by Blender".

The underlying CAD programs are open source too: FreeCAD (LGPL-2.1 or later), OpenSCAD (GPL-2.0) and CadQuery (Apache 2.0).

## How a local setup works

A typical local chain looks like this:

1. **AI client** – for example Claude Desktop, an IDE assistant, or a local LLM front end that supports MCP.
2. **MCP server** – started by the client on the same computer, usually via stdio.
3. **CAD program** – FreeCAD with the add-on running, or the OpenSCAD/CadQuery engine called in the background.

For FreeCAD MCP, the project README shows a short configuration entry in Claude Desktop's `claude_desktop_config.json` that launches the server with `uvx freecad-mcp`. You then open FreeCAD, start the add-on's RPC server, and ask the assistant to model something – a flange is the project's demo example.

A practical tip: ask the AI to **report dimensions back** (in millimetres) and to show a preview image after each step. Code-based tools like OpenSCAD and CadQuery have an advantage here: the result is a readable script you can review, version and rerun.

Using a fully **local language model** is possible if the client supports MCP, but smaller models are generally less reliable at multi-step tool use. Expect more corrections.

![A Rotring bow compass with a 0.5 mm technical pen drawing concentric circles on white paper against a black background](/assets/img/2026-12-08-ai-cad-mcp-inline.jpg)
*Before CAD, precise 2D drawings were made by hand – here with a bow compass and a 0.5 mm technical pen drawing circles from 1.5 to 15 mm. Clean 2D drawing sheets remain the hardest part for AI-driven CAD today. Photo: Lucasbosch, “Rotring S0214750 with Rapidograph 0.5 mm drawing 1.5–15 mm circles”, CC BY-SA 4.0, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Rotring_S0214750_with_Rapidograph_0.5_mm_drawing_1.5%E2%80%9315_mm_circles.jpg (resized)*

## DXF and DWG: what open libraries can do

Many offices still exchange drawings as DXF or DWG. Here the open-source picture is mixed.

- **ezdxf** (Python, MIT licence) can, in its own words, "read and modify existing DXF documents or create new DXF documents". It also supports layouts and viewports. It is "not a DXF converter" between versions, though.
- **GNU LibreDWG** is a free C library for DWG files. According to the project page, its reader "is done", with some very advanced R2010+ entities skipped, while "the writer is good enough for R1.1 – R2000" – that is, only older DWG versions. The project describes itself as in beta.
- **ODA File Converter** from the Open Design Alliance is a free download for Windows, macOS and Linux that converts between DWG and DXF versions, and ezdxf can call it through an add-on. It is **not open source**, has its own licence terms, and ezdxf's own documentation warns: "Execution of an external application is a big security issue!"

A common open workflow is therefore: convert DWG to DXF once, let the AI work with DXF through ezdxf or FreeCAD, and convert back only if really needed.

## 2D drawings, layouts and paper space: the current limits

Most CAD MCP servers today are built around **3D models**: boxes, extrusions, booleans, exports to STEP and STL. Producing a proper **drawing set** is a different task: views, sections, dimensions, hatching, line weights, scales such as 1:50 or 1:100, title blocks and multiple sheets.

FreeCAD has a TechDraw workbench for such sheets, and ezdxf can create paper-space layouts with viewports. But in the READMEs we checked, layout and paper-space handling is not a headline feature of the MCP servers. In practice that means the AI can often build the geometry, while a human still sets up and checks the printable sheets. Always verify scale and units – an AI that confuses millimetres and metres produces a model 1,000 times too large.

## Security: keep it local and on a short leash

An MCP server for CAD is not a toy. FreeCAD MCP lists "run Python scripts" among its features; that means the AI – or anything that manipulates the AI, such as a malicious instruction hidden in a downloaded file – can potentially run code on your computer.

Practical rules:

- **Prefer stdio and localhost.** The MCP specification says local HTTP servers should bind only to localhost and must validate the request origin. Do not expose CAD servers to the internet.
- **Use restricted modes** where available, such as FreeCAD MCP's opt-in restricted mode without Python tools.
- **Sandbox** the server: a container, virtual machine or separate user account with access only to one project folder.
- **Review generated code** before running it on important files, and work on copies.
- **Install only from the official repositories.** The Blender project explicitly warns that it does not distribute ZIP files from other accounts.

We covered gateway risks in more detail in our post on [MCP gateway security and Docker flaws](https://thearchitecthighlevel.com/2026/12/06/mcp-gateway-security-docker-cves-local-ai-tools/).

## Outlook (prediction, not fact)

The following is our assessment, not a reported fact:

- We expect the FreeCAD and code-CAD servers to mature quickly, with more "typed" safe operations replacing free-form Python execution.
- We expect 2D drawing output – sheets, dimensions, layouts – to become the next focus, because that is what offices actually deliver.
- DWG will likely remain the bottleneck for open tools as long as the format is not openly documented; DXF and open formats like STEP and IFC may gain ground in AI workflows.
- Verification will matter more than generation: the tools that win will be the ones that measure, check and explain what the AI built.

## Sources

- Model Context Protocol: [What is the Model Context Protocol (MCP)?](https://modelcontextprotocol.io/docs/getting-started/intro)
- Model Context Protocol specification: [Transports (version 2025-11-25)](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)
- GitHub: [neka-nat/freecad-mcp](https://github.com/neka-nat/freecad-mcp)
- GitHub: [spkane/freecad-addon-robust-mcp-server](https://github.com/spkane/freecad-addon-robust-mcp-server)
- GitHub: [ghbalf/freecad-ai](https://github.com/ghbalf/freecad-ai)
- GitHub: [jhacksman/OpenSCAD-MCP-Server](https://github.com/jhacksman/OpenSCAD-MCP-Server)
- GitHub: [RobertCoop/openscad-mcp](https://github.com/RobertCoop/openscad-mcp)
- GitHub: [jdilla1277/agentcad](https://github.com/jdilla1277/agentcad)
- GitHub: [rishigundakaram/cadquery-mcp-server](https://github.com/rishigundakaram/cadquery-mcp-server)
- GitHub: [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)
- FreeCAD: [freecad.org](https://www.freecad.org/) and [TechDraw Workbench (FreeCAD wiki)](https://wiki.freecad.org/TechDraw_Workbench)
- OpenSCAD: [openscad.org](https://openscad.org/)
- CadQuery: [CadQuery documentation](https://cadquery.readthedocs.io/)
- ezdxf: [Introduction](https://ezdxf.readthedocs.io/en/stable/introduction.html) and [ODA File Converter Support](https://ezdxf.readthedocs.io/en/stable/addons/odafc.html)
- GNU: [LibreDWG](https://www.gnu.org/software/libredwg/)
