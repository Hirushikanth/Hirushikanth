<!--
  COPPER TIDE
  Ink #0A0F14 · Deep #0F3D3E · Teal #2E6F73 · Mist #7FB3B8 · Cream #FCE9D8 · Copper #A14E22
-->

<!-- ═══════════════ HEADER ═══════════════ -->
<div align="center">

<img src="assets/header.svg" alt="Hirushikanth — Software Engineer · Full-Stack · AI Systems · Audio Tech. Turning ideas into working software." width="100%"/>

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-Hirushikanth-0F3D3E?style=for-the-badge&logo=github&logoColor=FCE9D8)](https://github.com/Hirushikanth)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-2E6F73?style=for-the-badge&logo=linkedin&logoColor=FCE9D8)](https://www.linkedin.com/in/hirushikanth/)
[![Email](https://img.shields.io/badge/Email-Say%20hello-A14E22?style=for-the-badge&logo=gmail&logoColor=FCE9D8)](mailto:hirushi123m@gmail.com)

![Profile views](https://komarev.com/ghpvc/?username=Hirushikanth&style=flat-square&color=A14E22&labelColor=0F3D3E&label=PROFILE+VIEWS)

</div>

---

## 👨‍💻 About Me

I'm a **Software Engineer from Batticaloa, Sri Lanka 🇱🇰**. I studied Software Engineering at Cardiff Metropolitan University (ICBT Campus Colombo), and I like understanding how things work under the hood. I work across the whole stack: interfaces, APIs, data modelling, architecture, and the systems behind an application.

My background also includes **graphic design** (NVQ Level 4), which is probably why my projects share a recognisable look: dark, cinematic, glassy, with copper and teal accents.

```rust
struct Hirushikanth {
    role:      &'static str,
    focus:     Vec<&'static str>,
    obsessed:  Vec<&'static str>,
    learning:  Vec<&'static str>,
    based_in:  &'static str,
}

impl Hirushikanth {
    fn now() -> Self {
        Self {
            role:     "Software Engineer",
            focus:    vec!["Full-Stack", "AI Agents", "Backend Systems"],
            obsessed: vec!["Spatial Audio", "Home Theater Tech", "Clean Ledgers"],
            learning: vec!["Rust", "Systems Programming", "Software Architecture"],
            based_in: "Batticaloa, Sri Lanka",
        }
    }
}
```

|  |  |
|---|---|
| 🔭 **Building** | Spatial-audio tools, AI fact-checking, and ledger-based finance apps |
| 🤖 **Exploring** | Local LLMs on consumer hardware, multi-agent workflows, practical AI |
| 🎧 **Geeking out on** | Audio codec internals (TrueHD, EAC-3, Atmos object metadata) and home theater tech |
| 📈 **On the side** | Investing, with a focus on the Colombo Stock Exchange |
| ⚙️ **Digging into** | Backend engineering, systems programming, architecture |

---

## 🚀 Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>🎬 <a href="https://github.com/Hirushikanth/Theater-Simulator">Dolby Atmos Theater Visualizer</a> &nbsp;<sub>⭐ Featured</sub></h3>
      <p>A desktop <b>object-based audio visualizer</b> that decodes TrueHD DAMF, ADM BWF and E-AC-3 JOC streams and renders every object in real time on screen. The <b>successor</b> to my Rust-based Theater Simulator, rebuilt on a web-tech desktop stack.</p>
      <p>
        <img src="https://img.shields.io/badge/Electron-0F3D3E?style=flat-square&logo=electron&logoColor=7FB3B8" alt="Electron"/>
        <img src="https://img.shields.io/badge/React-0F3D3E?style=flat-square&logo=react&logoColor=7FB3B8" alt="React"/>
        <img src="https://img.shields.io/badge/Three.js-0F3D3E?style=flat-square&logo=threedotjs&logoColor=7FB3B8" alt="Three.js"/>
      </p>
      <p><sub>Unofficial, educational-use project · not affiliated with Dolby Laboratories.</sub></p>
    </td>
    <td width="50%" valign="top">
      <h3>🧠 <a href="https://github.com/Hirushikanth/FactCheck-AI">FactCheck AI</a></h3>
      <p>My final year project: an autonomous <b>multi-agent fact-checking system</b> (Extractor, Verifier, Reporter, Dialogue, Orchestrator) running entirely on <b>locally hosted LLMs</b> via Ollama.</p>
      <p>
        <img src="https://img.shields.io/badge/Python-0F3D3E?style=flat-square&logo=python&logoColor=7FB3B8" alt="Python"/>
        <img src="https://img.shields.io/badge/FastAPI-0F3D3E?style=flat-square&logo=fastapi&logoColor=7FB3B8" alt="FastAPI"/>
        <img src="https://img.shields.io/badge/LangGraph-0F3D3E?style=flat-square&logoColor=7FB3B8" alt="LangGraph"/>
        <img src="https://img.shields.io/badge/Ollama-0F3D3E?style=flat-square&logo=ollama&logoColor=7FB3B8" alt="Ollama"/>
        <img src="https://img.shields.io/badge/React-0F3D3E?style=flat-square&logo=react&logoColor=7FB3B8" alt="React"/>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>💸 <a href="https://github.com/Hirushikanth/Tally">Tally</a></h3>
      <p>A collaborative group expense tracker with a <b>double-entry-inspired, immutable event ledger</b>. A zero-sum invariant across members keeps every balance provable.</p>
      <p>
        <img src="https://img.shields.io/badge/NestJS-0F3D3E?style=flat-square&logo=nestjs&logoColor=7FB3B8" alt="NestJS"/>
        <img src="https://img.shields.io/badge/Prisma-0F3D3E?style=flat-square&logo=prisma&logoColor=7FB3B8" alt="Prisma"/>
        <img src="https://img.shields.io/badge/PostgreSQL-0F3D3E?style=flat-square&logo=postgresql&logoColor=7FB3B8" alt="PostgreSQL"/>
        <img src="https://img.shields.io/badge/React-0F3D3E?style=flat-square&logo=react&logoColor=7FB3B8" alt="React"/>
      </p>
    </td>
    <td width="50%" valign="top">
      <h3>Theater Simulator (Rust) &nbsp;<sub>🧪 Predecessor</sub></h3>
      <p>The native Rust experiments that came before the Visualizer: a lightweight <b>spatial-audio player and theater simulation</b> built directly on wgpu, egui and CPAL. Not public yet.</p>
      <p>
        <img src="https://img.shields.io/badge/Rust-0F3D3E?style=flat-square&logo=rust&logoColor=7FB3B8" alt="Rust"/>
        <img src="https://img.shields.io/badge/wgpu-0F3D3E?style=flat-square&logoColor=7FB3B8" alt="wgpu"/>
        <img src="https://img.shields.io/badge/egui-0F3D3E?style=flat-square&logoColor=7FB3B8" alt="egui"/>
        <img src="https://img.shields.io/badge/CPAL-0F3D3E?style=flat-square&logoColor=7FB3B8" alt="CPAL"/>
      </p>
    </td>
  </tr>
</table>

### 🧪 More Experiments

- 🧰 **`mediaxtract`** · a CLI tool for bitstream demuxing (private for now).
- 🔮 **[Vedic Horoscope App](https://github.com/Hirushikanth/Horoscope)** · Python/FastAPI and React/TypeScript, with **Kalyana Porutham** marriage matching — all 11 checks and 10-point scoring, computed from the NASA JPL DE440 ephemeris via Skyfield.
- 📊 **[Algorithm Visualizer](https://github.com/Hirushikanth/algorithmVisualizer)** · React 19 + Vite frontend with a Java 17 / Spring Boot backend — an early learning project.

---

## 🛠️ Tech Stack

**Languages**

<img src="https://skillicons.dev/icons?i=js,ts,py,java,rust,cpp,cs&theme=dark" alt="Languages"/>

**Frontend & Backend**

<img src="https://skillicons.dev/icons?i=react,vite,tailwind,nodejs,nestjs,dotnet,fastapi,electron,tauri&theme=dark" alt="Frontend and backend"/>

**Data & Tooling**

<img src="https://skillicons.dev/icons?i=postgres,prisma,sqlite,supabase,git,github,docker,linux&theme=dark" alt="Data and tooling"/>

**AI & Graphics:** LangGraph · Ollama · Three.js · wgpu

---

## 🎓 Education

- 🎓 **BSc (Hons) Software Engineering** · Cardiff Metropolitan University programme, ICBT Campus Colombo
- 📘 **Higher Diploma in Computing & Software Engineering** · Cardiff Metropolitan University, UK (2025)
- 🎨 **NVQ Level 4 Graphic Designing** · Government Technical College, Batticaloa (2024)

---

## 📊 GitHub Activity

<div align="center">

<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Hirushikanth&bg_color=0A0F14&border_color=0F3D3E&title_color=FCE9D8&text_color=7FB3B8&icon_color=A14E22" alt="GitHub profile summary: repositories, stars, commits, pull requests, issues and contributions" width="100%"/>

<img height="200" src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=Hirushikanth&bg_color=0A0F14&border_color=0F3D3E&title_color=FCE9D8&text_color=7FB3B8&icon_color=A14E22" alt="Most used languages by commit"/>
<img height="200" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=Hirushikanth&bg_color=0A0F14&border_color=0F3D3E&title_color=FCE9D8&text_color=7FB3B8&icon_color=A14E22" alt="Most used languages by repository"/>

<img src="https://streak-stats.demolab.com?user=Hirushikanth&hide_border=true&background=0A0F14&stroke=0F3D3E&ring=A14E22&fire=A14E22&currStreakLabel=7FB3B8&currStreakNum=FCE9D8&sideNums=FCE9D8&sideLabels=7FB3B8&dates=7FB3B8" alt="Contribution streak"/>

</div>

---

## 🤝 Let's Connect

I'm always up for conversations about software, local AI, audio tech, or building things well. Reach me on [LinkedIn](https://www.linkedin.com/in/hirushikanth/) or by [email](mailto:hirushi123m@gmail.com).

<div align="center">

> *"Curiosity-driven. Build-focused. Always improving."*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:A14E22,45:0F3D3E,100:0A0F14&height=120&section=footer" alt="Footer" width="100%"/>

</div>
