---
layout: post
title: "AI-Driven 2D Drafting via MCP: DXF, DWG, Layouts and Paper Space with Open Tools"
date: 2026-11-30 07:30:00 +0100
slug: ai-2d-drafting-mcp-dxf-dwg-paper-space-open-tools
excerpt: "A follow-up to our post on local MCP gateways for FreeCAD: this time the focus is on 2D drawings. How AI assistants create DXF plans with ezdxf, how sheets with paper space layouts and viewports work, why DWG is still the hard part, and what changed in the last week, including the LibreDWG 0.15 release on 28 November 2026."
description: "AI 2D drafting with the Model Context Protocol (MCP), 30 November 2026: headless DXF generation with ezdxf, paper space layouts and viewports explained, MCP servers such as autocad-mcp, aiblueprint-mcp and DraftSeal, LibreCAD previews, the DWG situation with LibreDWG 0.15 and the ODA File Converter, and new open drafting apps with MCP. Facts, assessments and predictions, with sources."
tags: [AI, MCP, Model Context Protocol, CAD, 2D drafting, DXF, DWG, ezdxf, paper space, viewports, LibreCAD, LibreDWG, ODA File Converter, open source, architecture]
image: /assets/img/2026-11-30-ai-2d-drafting-mcp-dxf-dwg-paper-space-open-tools-header.jpg
image_alt: "Historic hand-drawn architectural sheet with the elevation of a long Gothic-style building with a central tower at the top and the matching first-floor plan below, with a drawn scale bar at the bottom left"
image_credit: "Drawing: “Elevation of the South Front. / Plan of the first Floor” (February 1841, Robert Mills' Public Building Plan), unknown author, U.S. National Archives and Records Administration, public domain, via Wikimedia Commons – https://commons.wikimedia.org/wiki/File:Elevation_of_the_South_Front._-_Plan_of_the_first_Floor_-_NARA_-_102279186.jpg (scaled to 1,920 px width, otherwise unchanged)"
image_license: "Public domain"
image_license_url: "https://commons.wikimedia.org/wiki/File:Elevation_of_the_South_Front._-_Plan_of_the_first_Floor_-_NARA_-_102279186.jpg"
image_description: "A drawing sheet from 1841 held by the U.S. National Archives, combining an elevation and a floor plan on one sheet with a scale bar. It illustrates the classic idea that paper space layouts reproduce digitally: several views of one model arranged on one printable sheet. It does not show any software or AI-generated work."
audio: /assets/audio/ai-2d-drafting-mcp-dxf-dwg-paper-space-open-tools.mp3
audio_voice: Ryan
audio_duration: "16:49"
audio_chapters:
  - {t: 0, title: "Intro"}
  - {t: 55, title: "The short version"}
  - {t: 138, title: "Key terms in plain English"}
  - {t: 234, title: "Why 2D is easier for AI than it looks"}
  - {t: 346, title: "MCP servers for 2D drafting"}
  - {t: 539, title: "Paper space and viewports"}
  - {t: 684, title: "DWG: what changed this week with…"}
  - {t: 819, title: "New open drafting apps with MCP built in"}
---

On 22 November we looked at [local MCP gateways that let AI control open CAD programs such as FreeCAD](https://thearchitecthighlevel.com/2026/11/22/local-mcp-gateways-ai-open-cad-freecad/), mostly from a 3D point of view. This follow-up is about a part of the job that matters every day for small architecture, landscape and interior design offices: **2D drawings**. Plans, sections, sheets with title blocks, and the file formats DXF and DWG that clients and consultants exchange every day.

The question: how far can an AI assistant get today when it drafts 2D drawings through MCP, using only open or free tools? And what is genuinely new since our last post?

## The short version

- **DXF is the open door (fact):** the Python library [ezdxf](https://ezdxf.readthedocs.io/) writes DXF files without any CAD program, including paper space layouts and scaled viewports. Most open AI drafting servers build on it.
- **MCP servers for 2D (fact):** [puran-water/autocad-mcp](https://github.com/puran-water/autocad-mcp) (MIT) offers a headless ezdxf backend next to its AutoCAD LT backend; [thebossnow/aiblueprint-mcp](https://github.com/thebossnow/aiblueprint-mcp) targets site plans and architectural drafting and renders previews with LibreCAD.
- **Big DWG news (fact):** [LibreDWG 0.15](https://github.com/LibreDWG/libredwg/releases/tag/0.15), released on 28 November 2026, says that "encoding to all versions" is now supported. Until now, its writer was described as good only for DWG versions up to R2000.
- **A wave of new projects (fact):** in November 2026 several open drafting apps with built-in MCP appeared on GitHub, for example [DraftCraft](https://github.com/DraftCraft-DEV/DraftCraft). Most are very young; treat them as experiments (assessment).
- **Still true (assessment):** an AI that draws a DXF is not an AI that checks a design. Every project that takes this seriously says so itself.

## Key terms in plain English

- **MCP (Model Context Protocol):** an open standard that lets an AI assistant call "tools" offered by a small local program, the MCP server. The [MCP specification](https://modelcontextprotocol.io/) defines how the two talk. For CAD, a tool might be "draw a line", "add a layer" or "export a preview image".
- **DXF (Drawing Exchange Format):** a CAD exchange format created by Autodesk whose structure is publicly documented. Many programs read and write it, which is why open tools prefer it.
- **DWG:** the native file format of AutoCAD and the de-facto standard for exchanging drawings in practice. It is not openly documented by Autodesk, so other programs depend on reverse-engineered libraries such as those of the Open Design Alliance (ODA) or GNU LibreDWG.
- **Model space:** the "endless" drawing area in which you draw the building at real size, usually 1 unit = 1 mm or 1 m.
- **Paper space / layout:** a separate sheet of a defined paper size (for example A1 or A3) on which you arrange what will be printed: title block, notes, and views of the model.
- **Viewport:** a window placed on a paper space sheet that shows a part of the model space at a chosen scale, for example 1:100 for a floor plan and 1:20 for a detail on the same sheet.

## Why 2D is easier for AI than it looks

A 2D plan in DXF is basically a list of entities: lines, polylines, arcs, text, dimensions, hatches and blocks, each on a layer. That is very close to what a language model is good at, which is producing structured instructions. LibreCAD, the free 2D CAD program, has no scripting API of its own; the aiblueprint-mcp README puts it neatly: LibreCAD's "API" is the DXF file format.

The typical open pipeline therefore looks like this (according to the READMEs of the projects below):

1. The assistant calls MCP tools such as "create layer", "draw polyline" or "add dimension".
2. The MCP server translates them into ezdxf calls and writes a DXF file, without any CAD program running.
3. A renderer creates a PNG preview, so the assistant (and you) can see the result and correct it.
4. A person opens the DXF in a CAD program, checks it and continues.

![Screenshot of the LibreCAD 3 development version with drawing tools, a Lua script window, a customize-toolbar dialog and the tabs Model, Paper 1 and Paper 2 at the top left of the drawing area](/assets/img/2026-11-30-ai-2d-drafting-mcp-dxf-dwg-paper-space-open-tools-librecad.jpg)

*Screenshot: Appsoft4, “LibreCAD 3 screenshot” (14 September 2023), CC BY-SA 4.0 ([licence](https://creativecommons.org/licenses/by-sa/4.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:LibreCAD_3_screenshot.png). Converted from PNG to JPEG, otherwise unchanged. Note the "Model", "Paper 1" and "Paper 2" tabs: model space and two paper space layouts. LibreCAD 3 is a development version; the current stable release line is 2.2.1 ([v2.2.1.6, October 2026](https://github.com/LibreCAD/LibreCAD/releases)). The image does not show AI-generated work.*

## MCP servers for 2D drafting: what they actually do

We checked the README of each project on GitHub on 30 November 2026. Descriptions are the projects' own claims unless marked otherwise.

- **[puran-water/autocad-mcp](https://github.com/puran-water/autocad-mcp)** (MIT, about 700 GitHub stars): "Two backends, one API". The File IPC backend drives AutoCAD LT 2024 or newer on Windows; the **ezdxf backend runs on any platform and needs no AutoCAD**, with previews rendered by matplotlib. It exposes eight consolidated tools (`drawing`, `entity`, `layer`, `block`, `annotation`, `pid`, `view`, `system`). The README is unusually clear that "neither a successful CAD command nor a screenshot approves a design".
- **[thebossnow/aiblueprint-mcp](https://github.com/thebossnow/aiblueprint-mcp)**: built on the ezdxf backend architecture of autocad-mcp and extended with offset, fillet, dimension overrides and solid fills. It is "purpose-built for site plans, architectural drafting, and pool bid layouts" and runs on Linux, macOS, WSL or a Chromebook. Previews come from LibreCAD's `dxf2png` converter. Its last update on GitHub was on 26 November 2026.
- **[U-C4N/Autocad-MCP](https://github.com/U-C4N/Autocad-MCP)** (MIT): advertises more than 240 tools for drawing, editing and reading DWG/DXF, either via a live AutoCAD over COM or headless with ezdxf. It lists floor plans among its use cases.
- **[luomufanye-cloud/draftseal](https://github.com/luomufanye-cloud/draftseal)** (MIT, documentation mainly in Chinese, with an English README): a CAD and DXF toolkit for AI agents with offline drawing, geometry checks and "independent review via MCP". According to its README, it can export vector PDFs at a fixed paper size and scale. Offline DWG exchange is an optional backend that calls a separately installed LibreCAD command-line build with DWG support; the project itself lists that backend as "blocked" until a real round trip has been verified on the user's machine. That is a refreshingly honest status label.
- **[XiaoGuai23/cad-operations-skill](https://github.com/XiaoGuai23/cad-operations-skill)** (MIT): a 28-tool MCP server and "skill" for several engineering disciplines, with a `--read-only` audit mode and tool allowlists. Its README warns that its calculations are for education and preliminary cross-checks only, "never as a formal construction design basis".

For a quick overview of the field, the curated list **[mlightcad/awesome-cad-agent](https://github.com/mlightcad/awesome-cad-agent)** (started on 6 November 2026) collects open-source CAD MCP servers, agents and skills, with a separate "AutoCAD and DWG/DXF" section.

## Paper space and viewports: how an AI can build a real sheet

Most AI drawing demos stop at model space: lines on an endless canvas. For a client or a permit, however, you need **sheets**. This is where ezdxf is genuinely useful, because its documentation contains a full [tutorial for viewports in paper space](https://ezdxf.readthedocs.io/en/stable/tutorials/psp_viewports.html). Key points from it:

- A layout is configured with `page_setup()`, which defines paper size, margins, units and rotation. Model space and paper space units are independent, but the tutorial recommends using the same unit system for both.
- A viewport is added with `add_viewport()`: `center` and `size` set its position and size on the sheet, `view_center_point` and `view_height` define which part of the model it shows.
- **The scale is implicit:** it is the ratio between the viewport height on paper and `view_height`. Equal values mean 1:1; a `view_height` five times larger means 1:5. For a floor plan in millimetres at 1:100, the viewport therefore has to look at an area 100 times its own height.
- The viewport frame is shown by default; its visibility is controlled through the layer the viewport sits on ("VIEWPORTS" by default), and layers can be frozen per viewport.
- Important limitation: the tutorial says that paper space layouts need **DXF R2000 or newer**, because page dimensions do not export correctly for DXF R12. The author also notes that this part of the DXF reference is poorly documented and that much was worked out by trial and error.

**Assessment:** these are exactly the kinds of rules an AI assistant gets wrong without help, above all the implicit scale. A good MCP tool should therefore offer a high-level function such as "place plan at 1:100 on A1" and calculate `view_height` itself, instead of letting the model guess numbers. In the READMEs we checked, layout and viewport tools are mentioned far less often than entity and layer tools, so in practice sheet composition is still the weakest link (assessment based on what the projects document, not on our own tests).

![Black-and-white photo of an architect sitting at a large drafting table with a parallel ruler, working on a drawing, in an office in 1987](/assets/img/2026-11-30-ai-2d-drafting-mcp-dxf-dwg-paper-space-open-tools-drafting-table.jpg)

*Photo: Rob Bogaerts for Anefo, “Architecte Luzia Hartsuyker-Curjel achter de tekentafel” (2 July 1987), Nationaal Archief, CC0 1.0 ([licence](https://creativecommons.org/publicdomain/zero/1.0/)), via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Architecte_Luzia_Hartsuyker-Curjel_achter_de_tekentafel,_Bestanddeelnr_934-0259.jpg). Scaled to 1,920 px width, otherwise unchanged. Paper space digitises what used to happen here: arranging views at fixed scales on one sheet.*

## DWG: what changed this week with LibreDWG 0.15

DXF is easy to produce, but many clients and engineers still expect DWG. In our 22 November post we quoted the LibreDWG project page, which described its writer as "good enough for R1.1 - R2000". That has now changed, at least on paper:

- **Fact:** GNU [LibreDWG 0.15](https://github.com/LibreDWG/libredwg/releases/tag/0.15) was released on **28 November 2026** and is described as "a major feature release".
- According to the release notes, "encoding to all versions and all DXF roundtrips without ODA errors are now supported". The release also brings many security fixes, big-endian support, and a new `dwgplot` tool that replaces the now deprecated `dwg2SVG` and `dwg2ps`. Details are in the project's [NEWS file](https://github.com/LibreDWG/libredwg/blob/0.15/NEWS).
- LibreDWG is free software under the GNU General Public License (see the [project page](https://www.gnu.org/software/libredwg/)). Anyone building a commercial product on it must check the licence obligations first.

**Assessment:** if this holds up in practice, an AI drafting pipeline could for the first time create current DWG files with a fully open toolchain (ezdxf → DXF → LibreDWG → DWG). But the release is two days old. Before sending such a file to a client, test it: open it in the recipient's software, check layers, blocks, dimensions, hatches and layouts, and keep the DXF as the master.

The established alternative remains the **ODA File Converter**, which ezdxf supports through its documented [odafc add-on](https://ezdxf.readthedocs.io/en/stable/addons/odafc.html). It is free to download but not open source, and it has to be installed separately.

A note on boundaries: this article is about open file formats and published libraries. We do not cover, and do not recommend, decompiling or circumventing commercial CAD software.

## New open drafting apps with MCP built in

A GitHub search on 30 November 2026 for "DXF" and "MCP" shows a striking number of drafting projects with MCP support, several of them created in November 2026 (fact; the quality claims below are the projects' own):

- **[DraftCraft](https://github.com/DraftCraft-DEV/DraftCraft)** (MIT or Apache 2.0): "open-source 2D drafting with the ribbon you know, built in pure Rust", with DWG and DXF, layers, dimensions, hatches, blocks and layouts, for macOS, Windows and Linux, and an MCP server for agents. It labels itself "in active development".
- **[Freehold CAD](https://github.com/Remade-With-Rust/freehold-cad)**: 2D drafting for plans and technical drawings (DXF, DWG) in Rust with a CLI and MCP, explicitly "pre-alpha".
- **[ArchLang](https://github.com/ChanMeng666/archlang)** (MIT, older than the others: created in June 2026 and still actively updated): "floor plans as code". The AI writes a plan description, and a compiler draws a dimensioned plan as SVG, DXF or PDF and reports errors back.

**Prediction (our opinion):** the next months will bring consolidation. Many of these projects will stop, and one or two may become serious open alternatives for simple 2D work. For a small office, it is sensible to watch them, test them on copies of real drawings, and not to build a workflow on any of them yet.

## What a small office can try today

A realistic, low-risk setup (assessment, not a recommendation of a specific product):

1. Use an ezdxf-based MCP server (for example the headless backend of autocad-mcp or aiblueprint-mcp) in a separate project folder, never on your only copy of a drawing.
2. Ask the assistant for limited, checkable tasks: draw a room schedule as a table, set up a layer structure, place a site boundary from given coordinates in metres, add standard dimensions.
3. Check every result in a CAD program you trust, including scales on the sheet.
4. If DWG is needed, convert at the end and compare the result with the DXF.

## Facts versus predictions

- **Facts:** ezdxf documents paper space layouts and viewports; the named MCP servers exist with the licences and features stated in their READMEs; LibreDWG 0.15 was released on 28 November 2026 with the quoted release notes.
- **Assessments:** sheet composition is the weakest part of current AI drafting tools; LibreDWG 0.15 needs real-world testing before production use.
- **Predictions:** consolidation of the many new MCP drafting projects; growing interest in fully open DXF-to-DWG pipelines.

## Sources

- Our previous post: [Local MCP gateways: how AI controls open CAD software like FreeCAD](https://thearchitecthighlevel.com/2026/11/22/local-mcp-gateways-ai-open-cad-freecad/)
- Model Context Protocol: [Specification](https://modelcontextprotocol.io/)
- ezdxf: [Documentation](https://ezdxf.readthedocs.io/), [Tutorial for Viewports in Paperspace](https://ezdxf.readthedocs.io/en/stable/tutorials/psp_viewports.html), [ODA File Converter add-on](https://ezdxf.readthedocs.io/en/stable/addons/odafc.html)
- GitHub: [puran-water/autocad-mcp](https://github.com/puran-water/autocad-mcp)
- GitHub: [thebossnow/aiblueprint-mcp](https://github.com/thebossnow/aiblueprint-mcp)
- GitHub: [U-C4N/Autocad-MCP](https://github.com/U-C4N/Autocad-MCP)
- GitHub: [luomufanye-cloud/draftseal](https://github.com/luomufanye-cloud/draftseal)
- GitHub: [XiaoGuai23/cad-operations-skill](https://github.com/XiaoGuai23/cad-operations-skill)
- GitHub: [mlightcad/awesome-cad-agent](https://github.com/mlightcad/awesome-cad-agent)
- GNU LibreDWG: [Release 0.15](https://github.com/LibreDWG/libredwg/releases/tag/0.15), [NEWS](https://github.com/LibreDWG/libredwg/blob/0.15/NEWS), [project page](https://www.gnu.org/software/libredwg/)
- LibreCAD: [Releases on GitHub](https://github.com/LibreCAD/LibreCAD/releases)
- GitHub: [DraftCraft-DEV/DraftCraft](https://github.com/DraftCraft-DEV/DraftCraft), [Remade-With-Rust/freehold-cad](https://github.com/Remade-With-Rust/freehold-cad), [ChanMeng666/archlang](https://github.com/ChanMeng666/archlang)
