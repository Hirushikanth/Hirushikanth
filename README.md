<!--
  Palette — Copper Tide (complementary)
  Ink #0A0F14 · Deep #0F3D3E · Teal #2E6F73 · Mist #7FB3B8 · Cream #FCE9D8 · Copper #A14E22
  Palette — Burnt Copper (signature)
  #3B1F0E · #6A2E14 · #A14E22 · #D2693C · #E8A067 · #FCE9D8
  Contrast on ink: cream 16.3:1 · mist 8.3:1 · ember 5.3:1 · copper 3.3:1 (display/lines only)
-->

<div align="center">

<img src="assets/header.svg" width="100%" alt="Hirushikanth — software engineer. Object audio, local AI, ledgers."/>

</div>

Software engineer working on **object-based audio**, **local-first AI**, and **ledger-backed systems** — systems where correctness is enforced by the data model, not by convention.

## 01 / Focus

- **Full-stack systems** — typed APIs, relational models, and the boundaries between them.
- **Local-first AI** — multi-agent pipelines on consumer hardware; no hosted inference.
- **Object audio** — bitstream parsing and real-time spatial rendering.

## 02 / Selected systems

### [Atmos Theater Visualizer](https://github.com/Hirushikanth/Theater-Simulator)

`Electron` `React` `Three.js` `Rust · truehdd`

Real-time 3D visualization of Dolby Atmos objects from three independent metadata paths: TrueHD DAMF, ADM BWF (118+ channels), and a hand-written E-AC-3 JOC OAMD bitstream parser.

**Hard part** — one object model across three decode pipelines, with VBAP panning triangulated per speaker layout.

<sub>MIT · <a href="https://github.com/Hirushikanth/Theater-Simulator/releases/latest">v1.1.0 release</a> · unofficial, educational — not affiliated with Dolby Laboratories</sub>

### [FactCheck AI](https://github.com/Hirushikanth/FactCheck-AI)

`Python` `FastAPI` `LangGraph` `Ollama` `React`

Conversational fact-checking that decomposes text into atomic claims, retrieves evidence, and returns verdicts with confidence, rationale, and sources — all inference local.

**Hard part** — five-agent graph with parallel per-claim verification, BM25 evidence ranking, domain-credibility tiers, and a search-provider fallback chain.

<sub>SQLite session persistence · SSE pipeline streaming</sub>

### [Tally](https://github.com/Hirushikanth/Tally)

`NestJS` `Prisma` `PostgreSQL` `React 19`

Collaborative expense ledger where every balance is derived from an append-only journal and never stored.

**Hard part** — zero-sum and minimum-posting triggers, a refund-reference `CHECK`, and `UPDATE`/`DELETE` revoked from the runtime role.

<sub><a href="https://tally-spa.vercel.app">live</a> · <a href="https://tally-api-f95d.onrender.com/health">api health</a> · <a href="https://github.com/Hirushikanth/Tally/blob/main/ACCOUNTING.md">accounting model</a></sub>

## 03 / Architecture

### Claim → evidence → verdict

```mermaid
flowchart LR
  A["FastAPI · SSE"] --> O["Orchestrator"]
  O --> E["Extractor"]
  E -->|atomic claims| V["Verifier · per claim"]
  W["Web evidence · BM25"] --> V
  V --> R["Reporter"]
  R --> D["Dialogue"]
```

### Bitstream → objects → room

```mermaid
flowchart LR
  F["Container"] --> P{"probe"}
  P -->|TrueHD| T["truehdd → DAMF"]
  P -->|"E-AC-3 JOC"| J["OAMD parser"]
  P -->|"ADM BWF"| X["axml + BW64"]
  T --> O["Object trajectories"]
  J --> O
  X --> O
  O --> R["Three.js scene"]
  O --> V["VBAP panner"]
```

## 04 / Stack

**Languages** — TypeScript · Python · Java · Rust · C++ · C#

**Backend** — NestJS · FastAPI · Node · PostgreSQL · Prisma · SQLite

**Frontend** — React 19 · Vite · Three.js · Tailwind · Zustand · TanStack Query

**AI** — LangGraph · Ollama · BM25 · SSE

**Media** — FFmpeg · truehdd · WAV/BW64 · CAF · VBAP

**Infra** — Docker · Linux · GitHub Actions · Vercel · Render · Neon

## 05 / Engineering approach

- **Invariants belong in the database.** Triggers and revoked grants, not service-layer checks.
- **Derive state; never store a second truth.** Balances are read from the journal.
- **Local inference is a constraint, not a compromise.** Agent concurrency tuned to one local model.
- **Parse the bitstream yourself when the SDK is closed.** OAMD and `axml` by hand.

## 06 / Activity

<div align="center">

<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Hirushikanth&bg_color=0A0F14&border_color=0F3D3E&title_color=FCE9D8&text_color=7FB3B8&icon_color=D2693C" alt="GitHub profile summary: repositories, stars, commits, pull requests, issues and contributions" width="100%"/>

<img height="200" src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=Hirushikanth&bg_color=0A0F14&border_color=0F3D3E&title_color=FCE9D8&text_color=7FB3B8&icon_color=D2693C" alt="Most used languages by commit"/>
<img height="200" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=Hirushikanth&bg_color=0A0F14&border_color=0F3D3E&title_color=FCE9D8&text_color=7FB3B8&icon_color=D2693C" alt="Most used languages by repository"/>

<img src="https://streak-stats.demolab.com?user=Hirushikanth&hide_border=true&background=0A0F14&stroke=0F3D3E&ring=D2693C&fire=D2693C&currStreakLabel=7FB3B8&currStreakNum=FCE9D8&sideNums=FCE9D8&sideLabels=7FB3B8&dates=7FB3B8" alt="Contribution streak"/>

</div>

## Contact

[Email](mailto:hirushi123m@gmail.com) · [LinkedIn](https://www.linkedin.com/in/hirushikanth/) · [llms.txt](llms.txt)

BSc (Hons) Software Engineering — Cardiff Metropolitan University
