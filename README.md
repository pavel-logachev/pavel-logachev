<a href="https://logachev.net/"><picture><source media="(max-width: 767px)" srcset="assets/profile-banner-mobile.png"><img src="assets/profile-banner.png" alt="Pavel Logachev – AI Systems & Digital Products Architect. AI Agents, Websites, Telegram & MAX Bots, Web Services & Apps · 20 Years in IT · 21 Projects · Harvard CS50 · logachev.net"></picture></a>

[logachev.net](https://logachev.net/) · [AI Setup & Public MCP](https://logachev.net/setup/) · [All 21 Projects & Live Demos](https://logachev.net/projects/) · [LinkedIn](https://www.linkedin.com/in/pavel-logachev/) · [Habr](https://habr.com/ru/users/pavel-logachev/) · [Telegram](https://t.me/pavel_logachev) · [Русская версия](README.ru.md)

AI Systems & Digital Products Architect. I design, build, and ship applied AI agents, websites, bots and Mini Apps for Telegram and MAX, web services, and native Windows/Android/iOS apps – full cycle from architecture to production. Twenty years in IT: a decade hands-on in infrastructure and security, followed by a decade leading complex B2B sales and public procurement deals (44-FZ / 223-FZ).

I work inside a dedicated multi-agent engineering workflow with role-separated models, shared long-term memory, live browser QA, and thousands of automated checks – read the full architecture and connect your AI assistant to my public read-only MCP endpoint (`https://logachev.net/mcp`) on **[logachev.net/setup/](https://logachev.net/setup/)**. This profile hosts the open-source repositories, releases, CI pipelines, and documented boundaries of each system.

## Featured Projects

<a href="https://github.com/pavel-logachev/ai-tender-radar"><picture><source media="(max-width: 767px)" srcset="assets/card-ai-tender-radar-mobile.png"><img src="assets/card-ai-tender-radar.png" alt="AI Tender Radar – Public tender discovery and verified B2B sales leads. AI Agent in production. Python, SQLite, Telegram, 726 tests, AGPL-3.0. Synthetic data."></picture></a>

**[AI Tender Radar](https://github.com/pavel-logachev/ai-tender-radar) – verified B2B sales leads from public procurement.** Reads server and storage tenders on Bidzaar, extracts requirements from tender documents and Federal Tax Service financial filings, verifies every phone number in code against the read source text, and sends a ready-to-call card to Telegram. It has processed procurement notices from hundreds of companies; 726 automated tests.

[![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/ai-tender-radar/quality.yml?branch=main&style=flat-square&label=CI&labelColor=eef2f7)](https://github.com/pavel-logachev/ai-tender-radar/actions/workflows/quality.yml) [![License](https://img.shields.io/github/license/pavel-logachev/ai-tender-radar?style=flat-square&label=license&labelColor=eef2f7&color=52627a)](https://github.com/pavel-logachev/ai-tender-radar/blob/main/LICENSE)

**Inspect:** [contact grounding in code](https://github.com/pavel-logachev/ai-tender-radar/blob/main/agent_radar/lead_agent/grounding.py) · [architecture](https://github.com/pavel-logachev/ai-tender-radar/blob/main/docs/ARCHITECTURE.md) · [verification protocol](https://github.com/pavel-logachev/ai-tender-radar/blob/main/docs/VERIFICATION.md) · [publication boundary](https://github.com/pavel-logachev/ai-tender-radar/blob/main/docs/PUBLICATION_BOUNDARY.md) · [1-min interactive demo](https://logachev.net/ai/tendery/#demo)

---

<a href="https://github.com/pavel-logachev/dsh-mobile"><picture><source media="(max-width: 767px)" srcset="assets/card-dsh-mobile-mobile.png"><img src="assets/card-dsh-mobile.png" alt="DSH Mobile 1.1.0 – Control PC coding agents from your Android phone with offline tinyasr voice dictation, per-chat model/effort picker and chat statistics. Android 8+, Kotlin, Jetpack Compose, 1,030 tests, GPL-3.0."></picture></a>

**[DSH Mobile](https://github.com/pavel-logachev/dsh-mobile) – control PC coding agents from your phone (`v1.1.0`, published on [RuStore](https://www.rustore.ru/catalog/app/dev.dshmobile.app)).** Unofficial Android client and desktop host plugin for DeepSeek Harness (`0.2.0`–`0.4.0`). Pairs via QR code over Wi-Fi or Tailscale with zero cloud relay: bundled offline `tinyasr` voice dictation (en-ru-uk), per-chat model & reasoning effort picker, chat statistics with DeepSeek peak-hours indicator, syntax-highlighted Markdown & diff replies with clickable links, interactive agent questions, pinned projects, photos/files, steer, notifications, and a one-tap offline demo mode. 612 Android unit tests, 399 host plugin tests, 19 relay tests. GNU GPL-3.0.

[![Latest Release](https://img.shields.io/github/v/release/pavel-logachev/dsh-mobile?style=flat-square&label=release&labelColor=eef2f7&color=00875a)](https://github.com/pavel-logachev/dsh-mobile/releases/latest) [![RuStore](https://img.shields.io/badge/RuStore-available-0756d8?style=flat-square&labelColor=eef2f7)](https://www.rustore.ru/catalog/app/dev.dshmobile.app) [![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/dsh-mobile/ci.yml?branch=main&style=flat-square&label=CI&labelColor=eef2f7)](https://github.com/pavel-logachev/dsh-mobile/actions/workflows/ci.yml) [![Stars](https://img.shields.io/github/stars/pavel-logachev/dsh-mobile?style=flat-square&label=stars&labelColor=eef2f7&color=5ee7ff)](https://github.com/pavel-logachev/dsh-mobile/stargazers) [![License](https://img.shields.io/github/license/pavel-logachev/dsh-mobile?style=flat-square&label=license&labelColor=eef2f7&color=52627a)](https://github.com/pavel-logachev/dsh-mobile/blob/main/LICENSE)

**Inspect:** [install on RuStore](https://www.rustore.ru/catalog/app/dev.dshmobile.app) · [architecture](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/ARCHITECTURE.md) · [protocol](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/PROTOCOL.md) · [security model](https://github.com/pavel-logachev/dsh-mobile/blob/main/docs/SECURITY.md) · [deep-dive article (Habr)](https://habr.com/ru/articles/1099110/) · [download APK](https://github.com/pavel-logachev/dsh-mobile/releases/latest)

---

<a href="https://github.com/pavel-logachev/bron"><picture><source media="(max-width: 767px)" srcset="assets/card-bron-mobile.png"><img src="assets/card-bron.png" alt="Bron – AI service booking with YooKassa prepayment and MCP server. Python, FastAPI, MCP, 331 tests, MIT."></picture></a>

**[Bron](https://github.com/pavel-logachev/bron) – AI service booking with YooKassa prepayment and an MCP server.** Built at the YooKassa MCP Hackathon (Dec 2026). A chat receptionist matches services and slots, holds bookings for 15 minutes, confirms strictly on real YooKassa payment status with 54-FZ receipts, and exposes a 10-tool MCP endpoint so external buyer AI agents can book while humans pay. 331 automated tests and zero invariant violations across 102 eval cases.

[![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/bron/ci.yml?branch=main&style=flat-square&label=CI&labelColor=eef2f7)](https://github.com/pavel-logachev/bron/actions/workflows/ci.yml) [![License](https://img.shields.io/github/license/pavel-logachev/bron?style=flat-square&label=license&labelColor=eef2f7&color=52627a)](https://github.com/pavel-logachev/bron/blob/main/LICENSE)

**Inspect:** [live sandbox](https://bron.hack.logachev.net) · [specification](https://github.com/pavel-logachev/bron/blob/main/docs/SPEC.md) · [architecture](https://github.com/pavel-logachev/bron/blob/main/docs/ARCHITECTURE.md) · [eval report](https://github.com/pavel-logachev/bron/blob/main/eval/REPORT.md) · [case overview](https://logachev.net/projects/#case-bron)

---

<a href="https://github.com/pavel-logachev/digital-mechanic"><picture><source media="(max-width: 767px)" srcset="assets/card-digital-mechanic-mobile.png"><img src="assets/card-digital-mechanic.png" alt="Digital Mechanic – Fleet engine diagnostics with PDF manual citations. Python, FastAPI, RAG, 68 tests, MIT."></picture></a>

**[Digital Mechanic](https://github.com/pavel-logachev/digital-mechanic) – AI assistant for fleet engine diagnostics.** Built at the Softline "IIkuznitsa" Hackathon (Nov 2026). Translates acoustic ML diagnostic verdicts into plain shop-floor guidance, answers voice and text questions strictly from the vehicle's engine PDF manual with clickable page citations, and drafts maintenance work orders that submit only after mechanic confirmation. 68 automated tests.

[![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/digital-mechanic/tests.yml?branch=main&style=flat-square&label=CI&labelColor=eef2f7)](https://github.com/pavel-logachev/digital-mechanic/actions/workflows/tests.yml) [![License](https://img.shields.io/github/license/pavel-logachev/digital-mechanic?style=flat-square&label=license&labelColor=eef2f7&color=52627a)](https://github.com/pavel-logachev/digital-mechanic/blob/main/LICENSE)

**Inspect:** [source code](https://github.com/pavel-logachev/digital-mechanic) · [case overview](https://logachev.net/projects/#case-digital-mechanic)

---

<a href="https://github.com/pavel-logachev/voice-input"><picture><source media="(max-width: 767px)" srcset="assets/card-voice-input-mobile.png"><img src="assets/card-voice-input.png" alt="Voice Input 1.6.0 – Global hotkey & Win+H voice dictation for Windows with Gemini verbatim, OpenAI and offline STT. Windows 10/11, .NET 10, 382 tests, MIT."></picture></a>

**[Voice Input](https://github.com/pavel-logachev/voice-input) – global hotkey & `Win + H` voice dictation for Windows (`v1.6.0`).** Hold `Ctrl + Shift + Space` or press the Windows dictation key (`Win + H`) / `Ctrl + Shift + K`, speak, and text pastes straight at the cursor without switching windows. Compact borderless overlay with smooth VSync pulse and spectrum animations, five engines: Google Gemini (`gemini-transcribe-1`, strictly verbatim mode with punctuation and zero rephrasing), OpenAI API, local offline recognition (Sber GigaAM or Telegram tinyasr), and self-hosted OpenAI-compatible servers. 382 automated tests.

[![Latest Release](https://img.shields.io/github/v/release/pavel-logachev/voice-input?style=flat-square&label=release&labelColor=eef2f7&color=00875a)](https://github.com/pavel-logachev/voice-input/releases/latest) [![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/voice-input/ci.yml?branch=main&style=flat-square&label=CI&labelColor=eef2f7)](https://github.com/pavel-logachev/voice-input/actions/workflows/ci.yml) [![License](https://img.shields.io/github/license/pavel-logachev/voice-input?style=flat-square&label=license&labelColor=eef2f7&color=52627a)](https://github.com/pavel-logachev/voice-input/blob/main/LICENSE)

**Inspect:** [architecture](https://github.com/pavel-logachev/voice-input/blob/main/docs/ARCHITECTURE.md) · [test suite](https://github.com/pavel-logachev/voice-input/tree/main/tests) · [offline model benchmarks](https://github.com/pavel-logachev/voice-input/blob/main/docs/MODEL_RESEARCH.md) · [download installer](https://github.com/pavel-logachev/voice-input/releases/latest)

---

<a href="https://github.com/pavel-logachev/pora"><picture><source media="(max-width: 767px)" srcset="assets/card-pora-mobile.png"><img src="assets/card-pora.png" alt="Pora 2.1 – Local-first Android medication reminders, native widget and stock tracking. Published on RuStore. Android 7+, React Native, SQLite, 286 tests, MIT."></picture></a>

**[Pora](https://github.com/pavel-logachev/pora) – local-first Android medication reminders and stock tracking (`v2.1.0`, published on [RuStore](https://www.rustore.ru/catalog/app/net.logachev.pora)).** Works completely offline in the RuStore Edition with zero account, ads, or cloud requests (Android Auto Backup explicitly disabled). Ships with a monochrome OLED dark / warm light UI, native "Next dose" home-screen widget with one-tap Taken & undo, Braun-inspired capsule icon, flexible schedules (daily, weekday, interval, cyclic, as-needed), exact Android alarms with fixed repeat handling and reminder health diagnostics, 12-segment stock tracking with days-left forecast, adherence calendar with doctor summary & CSV export, and an offline 23,366-drug Russian Ministry of Health (ESKLP) reference updated Dec 9, 2026. 242 app tests, 44 native Android tests, 8 backend tests, Expo Doctor 21/21.

[![RuStore](https://img.shields.io/badge/RuStore-published-0756d8?style=flat-square&labelColor=eef2f7)](https://www.rustore.ru/catalog/app/net.logachev.pora) [![Latest Release](https://img.shields.io/github/v/release/pavel-logachev/pora?style=flat-square&label=release&labelColor=eef2f7&color=00875a)](https://github.com/pavel-logachev/pora/releases/latest) [![CI](https://img.shields.io/github/actions/workflow/status/pavel-logachev/pora/ci.yml?branch=main&style=flat-square&label=CI&labelColor=eef2f7)](https://github.com/pavel-logachev/pora/actions) [![License](https://img.shields.io/github/license/pavel-logachev/pora?style=flat-square&label=license&labelColor=eef2f7&color=52627a)](https://github.com/pavel-logachev/pora/blob/main/LICENSE)

**Inspect:** [RuStore](https://www.rustore.ru/catalog/app/net.logachev.pora) · [release notes 2.1.0](https://github.com/pavel-logachev/pora/blob/main/docs/release/RELEASE_NOTES_2.1.0.md) · [architecture](https://github.com/pavel-logachev/pora/blob/main/docs/ARCHITECTURE.md) · [case overview](https://logachev.net/projects/#case-pora) · [download APK](https://github.com/pavel-logachev/pora/releases/latest)

## Engineering Principles

- **Deterministic code owns facts and money.** Phone numbers in Tender Radar are grounded against source text; prices, stock counts, and totals in Stock Configurator and Bron come from code and live APIs, never model guesses.
- **LLMs handle unstructured input and drafting.** Parsing messy tender specs, matching free-text client requests, citing technical PDFs, and drafting outreach or work orders.
- **Humans approve consequential actions.** Sales calls, refunds, proposal dispatch, and maintenance orders require explicit human confirmation.
- **2,400+ automated tests in CI.** Every flagship repository ships with automated test suites, lint checks, and explicit scope boundaries in its README.

## More Repositories & Case Studies

| Project | What it does | Stack / Status |
| --- | --- | --- |
| **[AI-Native CRM](https://logachev.net/journal/ai-native-crm-s-agentami/)** | Custom B2B command center with 15 MCP tools, human draft-approval queue, AES-256-GCM field encryption, Shift+P presentation mode, and live browser demo | FastAPI · PostgreSQL 16 · React 19 · closed source |
| **[Agent Approval Gate](https://github.com/pavel-logachev/agent-approval-gate)** | Standalone 67-line SHA-256 human approval gate for AI-agent outbound drafts extracted from the CRM (11 tests) | Python · FastAPI · MIT |
| **[5 Interactive 3D B2B Showcases](https://logachev.net/projects/)** | Fictional industrial concepts with procedural 19–32 KB Three.js / WebGL models and live calculators (gas turbine, RAL coatings, heavy-haul axle load, plate freezer, 3D euro-pallet) | Three.js · WebGL · live demos |
| **[Stock Configurator](https://github.com/pavel-logachev/stock-configurator)** | Turns a Telegram request into a draft Excel server specification from distributor inventory; code checks SKUs and totals, engineer confirms | Python · FastAPI · PostgreSQL · AGPL-3.0 |
| **[AI Proposal Builder](https://logachev.net/journal/kommercheskoe-predlozhenie-ii/)** | Builds DOCX and PDF commercial proposals from company templates; code calculates sums and VAT | Working build · closed source |
| **[Enterprise Grant Portal](https://logachev.net/projects/#case-fund-portal)** | Two-portal application registry with stages, access roles, and document generation | Pilot & prototype · closed source |
| **[Resnichki Studio](https://logachev.net/cases/resnichki/)** | Lash school launch from scratch: 26-page site, SEO, Maps, Direct ads, and instant Telegram leads | Live case study · closed source |
| **[Yandex Cloud DevOps](https://github.com/pavel-logachev/netology-devops-diploma)** | Fault-tolerant web stack with Terraform, Ansible, ALB, Prometheus, Grafana, ELK & [practice labs](https://github.com/pavel-logachev/netology-homeworks) | HCL · Ansible · Docker · SQL |

## Working Together & Credentials

I ship end-to-end commercial products (AI agent pilots in 2–4 weeks, websites, Telegram/MAX bots and Mini Apps, web services, and desktop/mobile apps), design multi-agent AI engineering workflows for teams, and am open to architectural consulting or AI Architect / Head of AI roles. Live demos, pricing, AI setup, and public MCP live on **[logachev.net](https://logachev.net/)**.

- **Connect via MCP (read-only):** `https://logachev.net/mcp` · [Architecture & JSON config](https://logachev.net/setup/#mcp)
- **Reach out:** [Telegram](https://t.me/pavel_logachev) · [pavel@logachev.net](mailto:pavel@logachev.net) · [LinkedIn](https://www.linkedin.com/in/pavel-logachev/) · [Habr](https://habr.com/ru/users/pavel-logachev/)
- **Credentials (Nov 2026):** Harvard [CS50P](https://cs50.harvard.edu/certificates/0d190f08-a16f-459b-a193-17d1925ad103) (Python) · Harvard [CS50AI](https://cs50.harvard.edu/certificates/d9e58d37-88c4-44ed-8af4-91d687e829b3) (Artificial Intelligence) · Harvard [CS50 SQL](https://cs50.harvard.edu/certificates/52838d96-925d-4ce2-8ff1-4610fe8f51a1) (Databases) · University of Helsinki [Elements of AI](https://certificates.mooc.fi/validate/5bdkbulf8vh)
