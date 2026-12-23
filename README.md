<p align="center"><b>English</b> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/">
    <img src="assets/mark.svg" width="76" height="76" alt="Agentic RL Gym Atlas mark">
  </a>
</p>

<h1 align="center">Agentic RL Gym Atlas</h1>

<p align="center">
  <strong>From stateless verifiers to million-sandbox training worlds — a bilingual, evidence-grounded field guide to frontier Agentic RL training gyms, infrastructure, and 2026 trends.</strong>
</p>

<p align="center">
  <a href="https://github.com/hyfine/agentic-rl-gym-atlas/actions/workflows/validate.yml"><img src="https://github.com/hyfine/agentic-rl-gym-atlas/actions/workflows/validate.yml/badge.svg" alt="Validate Atlas"></a>
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/"><img src="https://img.shields.io/badge/Web%20Atlas-Live%20Interactive-2ee6b8?style=flat" alt="Live Interactive Web Atlas"></a>
  <a href="data/sources.json"><img src="https://img.shields.io/badge/Primary%20Sources-366%20Curated-58b4ff?style=flat" alt="366 Curated Sources"></a>
  <a href="EVIDENCE.md"><img src="https://img.shields.io/badge/Cutoff-2026--12--23-f5b041?style=flat" alt="Cutoff 2026-12-23"></a>
  <a href=".github/skills/atlas-maintain/SKILL.md"><img src="https://img.shields.io/badge/AI%20Skill-atlas--maintain-b18cff?style=flat" alt="AI Auto-Update Skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT%20%2F%20CC--BY--4.0-9be564?style=flat" alt="License MIT / CC-BY-4.0"></a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/"><b>Interactive Web Atlas →</b></a> ·
  <a href="survey/Agentic_RL_Gym_Implementation_Guide.md">Full Chinese Implementation Guide</a> ·
  <a href="survey/Agentic_RL_Gym_Sources.xlsx">Download Workbook (366 Sources)</a> ·
  <a href="docs/guide.en.md">15-Min Field Guide</a> ·
  <a href="docs/frontier-trends.en.md">2026–2027 Trends</a> ·
  <a href="#autonomous-daily-update--refactor-skill-atlas-maintain">AI Auto-Update Skill</a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/">
    <img src="assets/rollout-pulse.gif" alt="Live asynchronous Agentic RL Gym loop: Task Supply -> Sandbox Fork -> Harness + TITO Gateway -> Isolated Verifier -> Async Trainer + RDMA Weight Sync">
  </a>
</p>

> **The core thesis in one inequality:** Across model sizes, domains, and RL algorithms (PPO & GRPO), empirical scaling exponents strictly order as **$\alpha_{\text{environment}} > \alpha_{\text{task}} > \alpha_{\text{trajectory}}$** ([arXiv:2610.23946](https://arxiv.org/abs/2610.23946)). In first-generation reasoning RL (RLVR), the "environment" was a stateless answer matcher. In frontier **Agentic RL**, the gym is a stateful world engine—running hundreds of thousands of isolated microVMs, preserving exact token-level traces across real agent harnesses, grading in clean copies, and defending against emergent reward hacking.

---

## Choose Your Reading Depth

| Time Budget | Route | What You Will Take Away |
|---|---|---|
| **3 minutes** | [**Interactive Rollout Simulator**](https://hyfine.github.io/agentic-rl-gym-atlas/#overview) + [Frontier Notebook](#frontier-notebook--octdec-2026) | Toggle Sync vs. Partial Rollout vs. Laminar Version-Consistent vs. Windowed FIFO; see what changed through **2026-12-23**. |
| **15 minutes** | [**English Field Guide**](docs/guide.en.md) · [**Architecture & Lifecycle Plates**](#five-layer-reference-architecture) | Master the 5-layer decoupled stack, TITO Gateway, snapshot-fork microVMs, verifier spectrum, and reward-hacking defense. |
| **45 minutes** | [**Family Tree, Swimlanes & Trajectory**](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas) + [**2026–2027 Trends**](docs/frontier-trends.en.md) | Compare 12 frontier labs, 14 RL frameworks, 32 sandbox runtimes, 47 domain envs, and 7 primary-source gym codebases side by side. |
| **Deep Dive** | [**Complete Implementation Guide (中文)**](survey/Agentic_RL_Gym_Implementation_Guide.md) + [**366-Source Evidence Library**](https://hyfine.github.io/agentic-rl-gym-atlas/#library) | All 12 chapters, 14 equations, engineering checklists, and full-text searchable corpus ([CSV](data/sources.csv) / [Excel](survey/Agentic_RL_Gym_Sources.xlsx)). |

---

## Frontier Notebook · Oct–Dec 2026

Curated structural breakthroughs through **`2026-12-23`** (`57` Q4 additions in `S310–S366`) — selected for concrete shifts in gym engineering, not leaderboard hype. Full catalog in [EVIDENCE.md](EVIDENCE.md) & [CHANGELOG.md](CHANGELOG.md).

| Date | Breakthrough | Why It Matters for Gym Design |
|---|---|---|
| **2026-12-21** | [**prime-rl v0.13.0**](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.13.0) & [**verifiers v0.5.2**](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.5.2) | Strict `max_staleness=16` & pass-rate curriculum by default; S3 streaming 397B load (`2h26m → 88s`, 0 extra disk), Muon full offload (`91.5s → 43.5s`), **`3.37×`** tok/GPU; Dockerless Prime Compose & GPU/CPU gang scheduling. |
| **2026-12-21** | [**Hydra (Multi-Agent Research RL)**](https://arxiv.org/abs/2612.35149) | 321B GLM-5.3-Flash async multi-agent RL with web search, code sandboxes, direct peer messaging & source verification (`#1` open-weight Legal Research Bench v2); joint latency/tool penalties induce emergent team organization. |
| **2026-12-20** | [**Small GRPO Judge Phase Diagram**](https://arxiv.org/abs/2612.33182) & [**Gradient-Geometry Hacking Prediction**](https://arxiv.org/abs/2612.24033) | Maps 4 calibration regimes for 0.8B–2B judges (128–1K labels trigger a **`12%–18%` hacking trap**; 2K–4K LoRA cuts hacking to `4%–6%` and trains a 9B policy within oracle CI); proves Youden's index cannot screen systematic verifier bias without tangent-kernel geometry. |
| **2026-12-18** | [**INTELLECT-4 (Prime Intellect)**](https://www.primeintellect.ai/blog/intellect-4) | 284B/13B native Recursive Language Model (RLM) co-designed with `Prime Agent` (`~23.3K` stars); trained across **`>60,000` peak Prime Sandboxes microVMs**, 48h max rollout, 456 B200 GPUs, `>5M` rollouts (DeepSWE `38.0% → 56.6%`). |
| **2026-12-18** | [**ATIF v2.0 & Harbor v0.29–v0.31**](https://atif.harborframework.com/) · [**OpenEnv v1.1.0**](https://github.com/meta-pytorch/OpenEnv/releases/tag/v1.1.0) | Google Open Source & Harbor ship Apache 2.0 append-only NDJSON trajectory interchange across **30+ harnesses** & NeMo Relay; OpenEnv 1.1 adds capture-proxy top-k logprobs & multi-server `harbor_env` scheduling. |
| **2026-12-14–18** | [**AgentFS**](https://arxiv.org/abs/2612.33321) · [**SnapWeave**](https://arxiv.org/abs/2612.30388) · [**Sandswap**](https://arxiv.org/abs/2612.29884) · [**PruneFS**](https://arxiv.org/abs/2612.26545) | Four OS-level microVM breakthroughs: **AgentFS** (`1.59–1,380×` 100K admission, `1.9–13.1×` less GRPO state overhead), **SnapWeave** (`-9.9–30.6%` concurrent VM RAM), **Sandswap** `tinyVM` (`0.88–0.96 ms` warm P95), **PruneFS** (`-77.1%` checkpoint storage). |
| **2026-12-18** | [**InScribe (ICLR 2027)**](https://arxiv.org/abs/2612.30546) & [**DeeperSWE / SWE-Carve**](https://arxiv.org/abs/2612.30583) | **InScribe** internalizes self-written harnesses & teacher hints into weights (`+7.49 pp` TB 2.0, `+6.74 pp` SWE-V under stock harnesses); **SWE-Carve** deterministically expands seeds **`4.5×`** (`20,433` instances, **`+102%`** nonzero-variance RL seeds). |
| **2026-12-17** | [**NVIDIA-Labs NOCA**](https://arxiv.org/abs/2612.29645) & [**TwinEnv-Bench**](https://arxiv.org/abs/2612.28863) | **NOCA** separates proposal from authority in OpenShell (`90.8%` OSWorld 1.0, `#1` OSWorld 2.1 `83.0%`); **TwinEnv-Bench** shows frontier agents collapse **`99.0% → 48.3%`** outside uniform greenhouse containers. |
| **2026-12-17–19** | [**WitnessPlay**](https://arxiv.org/abs/2612.32032) · [**Effective Constraints**](https://arxiv.org/abs/2612.29096) · [**CVDP-Verified**](https://arxiv.org/abs/2612.29579) | Counterfactual verifier mutation beats frontier judges (`69.2% → 81.5%` across 185 policies); constraint-diverse 3-test selection lifts pass@1 (`9.5% → 11.0%`); AST audit finds **`8.1%` silent-pass** & `32.8%` grading bugs in 872 CVDP tasks. |
| **2026-12-14** | [**OpenSandbox v1.3.1**](https://github.com/alibaba/OpenSandbox/releases/tag/release-1.3.1) · [**Yucca CXL**](https://arxiv.org/abs/2612.14394) · [**Uvac**](https://arxiv.org/abs/2612.13915) · [**SandWeaver**](https://arxiv.org/abs/2612.11230) | `1.0 ms` 4 GiB pause flush (`18.6K` stars); `40–90 ms` cross-node CXL fork (`4.69×`); predictive zero-OOM packing (`+43%`); decoupled interactive/verify scheduling (`+34%/$`). |
| **2026-12-03–10** | [**MiniMax-M4 + Tree-MSA**](https://arxiv.org/abs/2612.16864) · [**verl v0.10 NVFP4 QAT**](https://github.com/verl-project/verl/releases/tag/v0.10.0) · [**Gemini 4 Carbon**](https://www.youtube.com/watch?v=RxhG9QCs7bI) | Tree-MSA saves `25%–83%` tokens (`1.4×–2.5×` at 1M ctx); verl NVFP4 QAT drops `k3_kl` `0.060 → 0.0033` + Score Centering; DeepMind 100K-eng Antigravity `/swarm` & mergeability graders. |
| **2026-10–11** | [**Scaling Laws**](https://arxiv.org/abs/2610.23946) · [**verl Laminar**](https://verl-project.github.io/posts/2026-11-20-laminar/) · [**Agent-as-a-Verifier**](https://arxiv.org/abs/2611.34132) · [**GRAFT**](https://alignment.anthropic.com/2026/graft/) | Established **$\alpha_{\text{env}} > \alpha_{\text{task}} > \alpha_{\text{traj}}$**, version-consistent async rollouts, claim-obligation-certificate verification, and gradient-routed anti-hacking containment. |

---

## Visual Atlas: Architecture, Flow, Family Tree, Swimlanes & Trajectory

All plates below are native vector schematics (and click-to-zoom interactive inside the [**Web Atlas**](https://hyfine.github.io/agentic-rl-gym-atlas/)).

### Five-Layer Reference Architecture

[![Five-layer decoupled reference architecture for Agentic RL training gyms](assets/architecture-5layer.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#architecture)

Modern frontier gyms converge on **five independently scalable planes** wrapped in a cross-cutting security & telemetry layer:
1. **Task & Environment Supply** — Real mining + procedural synthesis (`MSynth`, `OfficeRL`) + layered EROFS/overlaybd image registries packaged as `Harbor 0.28` / `OpenEnv 1.0` tasks.
2. **Rollout & TITO Gateway** — Disaggregated inference (`vLLM`/`SGLang`) + OpenAI-compatible gateway capturing exact token IDs, logprobs, and policy versions (`Laminar`, `Tree-MSA`, `CARAT`).
3. **Sandbox & Tool Runtime** — Tiered isolation (`FnCall` → `Container` → `gVisor` → `Firecracker microVM` → `Full VM`) with `1.0 ms` pause flush (`OpenSandbox 1.3`), `<50 ms` local fork (`AgentENV`), `40–90 ms` CXL cross-node fork (`Yucca`), and workload-aware packing (`SandWeaver`, `Uvac`).
4. **Isolated Verifier & Reward** — Deterministic tests / DB state / OOXML rules / Lean predicates first, rubrics & certificate-producing agent verifiers as fallback, always executed in clean isolated copies and audited for latent susceptibility.
5. **Policy Trainer & Fast Weight Sync** — Env-masked GRPO/CISPO/Decoupled PPO with MoE routing replay (`R3` / `Keep Routing`), **Score Centering**, unified NVFP4 QAT (`verl 0.10`), and sub-20s RDMA/delta weight refit.

---

### Dual-Track Interface Flowchart & Sandbox Lifecycle

[![Dual-track interface flowchart and sandbox lifecycle state machine](assets/rollout-lifecycle.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#architecture)

**Two structural shifts define 2026 gym ergonomics:**
- **Train Harness = Deploy Harness (and beyond):** Routing real harnesses (Claude Code, Codex, OpenHands, Pi) through a **TITO Gateway** preserves exact token IDs while cutting infrastructure-hacking propensity by >100× (OpenAI HF incident postmortem); `ModHarness-RL` and `SearchEvo` now evolve harness layers themselves.
- **Fork Once, Roll Out $G$ Times:** GRPO group sampling forks $G$ parallel microVMs from a single initialized base snapshot in `<50 ms` locally (`AgentENV`) or `40–90 ms` across rack nodes over CXL (`Yucca`), reclaiming idle memory between turns (`9.6×` overcommit; `Uvac +43%` throughput with 0 OOM).

---

### Six-Pillar Family Tree

[![Six-pillar Agentic RL Gym family tree from 2016 to December 2026](assets/family-tree.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas)

Rooted in `POMDP` and `Gymnasium`'s `reset/step` five-tuple, the field branched into six distinct engineering pillars—[**explore every node interactively in the Family Tree view →**](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas).

---

### Twelve Frontier Labs Swimlanes (2025 Q1 → 2026 Q4)

[![Twelve frontier labs swimlane diagram across 2025 to December 2026](assets/swimlanes-labs.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas)

| Lab | Public Env / Sandbox Scale | Signature Rollout & Algorithm | Signature Sandbox / Verifier |
|---|---|---|---|
| **DeepSeek** | 1,800+ synth envs; **380K live DSec**; >5K/s | V4 token WAL + V4.1 zero-replay RPC; Keep Routing; OPD | **DSec** (4 backends + 3FS EROFS); GRM/SPCT |
| **Qwen / Alibaba** | **20K parallel** (Coder); **800K tasks** (Next) | ROLL Flash, RollPacker, RollArt (OSDI'26), R3 | **ROCK**, **MegaFlow**, **OpenSandbox 1.3** (`1.0ms` flush) |
| **MiniMax** | **100K+ real scaffolds**; **MSynth** (M4, 1M ctx) | **Forge**, Windowed FIFO, **Tree-MSA** (`1.4–2.5×`), CISPO, MOPD | Agent-built multi-lang Docker; 3-tier AppDev Verifier |
| **Xiaomi MiMo** | **100K GitHub tasks**; 10K K8s pods | Seamless Rollout (GPU idle `69.3%→27.7%`), R3, MOPD | Difficulty-tiered test rewards; video-based WebDev verifier |
| **Kimi / Moonshot** | **1.5M images**; 10K+ K8s; 1M-tok RL | Partial rollout + external KV pool + PARL (4.5×) | **AgentENV** (`<50ms` fork, `9.6×` RAM); self-critique rubric |
| **GLM / Zhipu** | Thousands of Harbor envs; 1M ctx (GLM-5.4) | **slime** & **Miles 0.2** (TorchTitan, Score Centering); Entropulse | Container + thousands of virtual desktops (ComputerRL) |
| **ByteDance Seed** | 4,723 Multi-SWE-RL; All-in-One GUI | **verl v0.10** (NVFP4 QAT `0.0033` KL), **Laminar**, DAPO | **SandboxFusion** (20+ langs); UI-TARS-2 VLM verifier |
| **OpenAI** | Cloud Codex sandboxes; ExploitGym | CoT monitoring; offline tool-simulator replay | Complete grader spec (RFT sunset); honeypot flags |
| **Anthropic** | 80-env Hacker-Opus study; Managed Agents | **GRAFT** gradient routing; inoculation prompting | Layered containment (gVisor / Seatbelt / VM); MCP |
| **Google DeepMind** | **100K-eng Antigravity**; Genie 3 + SIMA 2; Kaggle 1K–10K | **llm-d** timeslicing; exploration self-calibration; `/swarm` | **Borg/K8s Agent Sandbox** GA; mergeability & adversarial verifiers; **Gemini Decisions** |
| **xAI Grok** | Hundreds of thousands of tasks | Pretraining-scale Colossus RL; multi-hour async | Native Grok Bot harness; SWE + kernel + CAD envs |
| **Meta MSL** | 35K CWM repos; OpenEnv coalition | **TitanRL** (Monarch/TorchStore) + Miles GRPO | **OpenEnv v1.0.0** (SemVer + OCI/Kaniko); multi-harness |

---

### Five-Era Evolution Trajectory & Quarterly Velocity

[![Five-era evolution trajectory and quarterly research velocity](assets/timeline-trajectory.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas)

---

## Primary-Source Codebases Examined

Alongside 366 papers, technical reports, releases, and blogs, this Atlas inspects seven open-source gym repositories at the module level ([detailed anatomy in `docs/frontier-trends.en.md`](docs/frontier-trends.en.md#part-iii--code-level-anatomy-of-seven-open-source-gym-stacks)):

| Repository | Stack Role | Core Architectural Pattern |
|---|---|---|
| [**kvcache-ai/AgentENV**](https://github.com/kvcache-ai/AgentENV) | Rust microVM Sandbox | Firecracker + `overlaybd` lazy OCI + `ublk` + `warm-pool` + `<50ms` copy-on-write fork + E2B-compatible HTTP API (`~3.9K` stars) |
| [**NVIDIA-NeMo/Gym**](https://github.com/NVIDIA-NeMo/Gym) | Multi-Server Gym Hub | Decoupled `resources_server` / `responses_api_agent` / `responses_api_model` + `rollout_reverification` + 7 sandbox providers (`v0.7.1`, `~1.4K` stars) |
| [**PrimeIntellect-ai/verifiers**](https://github.com/PrimeIntellect-ai/verifiers) | Taskset × Harness → Trace | Clean `v1` abstraction + `v0.5.2` Dockerless Prime Compose, service networks + gang scheduling & snapshot checkpointing powering 2,500+ Environments Hub envs (`~4.9K` stars) |
| [**e2b-dev/E2B**](https://github.com/e2b-dev/E2B) | Cloud microVM API | Firecracker cloud sandbox + JS/Python SDKs whose HTTP control contract became the cross-platform sandbox lingua franca (`~15.3K` stars) |
| [**WooooDyy/AgentGym**](https://github.com/WooooDyy/AgentGym) & [**AgentGym-RL**](https://github.com/WooooDyy/AgentGym-RL) | Multi-Env HTTP + RL | 14 decoupled HTTP env servers + verl-extended `ScalingInter-RL` progressive interaction horizon scaling (`[10, 20, 30]` turns) |
| [**llm-as-a-verifier**](https://github.com/llm-as-a-verifier/llm-as-a-verifier) | Logprob Fine-Grained Judge | Expectation over full score-token logprob distribution + `pivot_tournament` + `3.4×` prefix-cache token reduction (`~3.4K` stars) |

---

## Autonomous Daily Update & Refactor Skill (`atlas-maintain`)

This repository ships a ready-to-use **AI maintenance skill** at [`.github/skills/atlas-maintain/SKILL.md`](.github/skills/atlas-maintain/SKILL.md) (with canonical schema reference in [`references/source-schema.md`](.github/skills/atlas-maintain/references/source-schema.md)) so any AI coding agent can autonomously keep the Atlas fresh and well-refactored.

### What the Skill Does End-to-End
1. **Reads current baseline** (`data/atlas-meta.json` cutoff date & `watched_repos`).
2. **Searches three live channels** strictly after `cutoff_date`:
   - **arXiv API** (`export.arxiv.org/api/query`) for new Agentic RL gym, sandbox, rollout, verifier, and reward-hacking papers (fetching full abstracts to guarantee zero hallucination).
   - **GitHub Releases API** (`gh api`) across all 17 watched open-source repos (`OpenEnv`, `OpenSandbox`, `verl`, `verifiers`, `Harbor`, `NeMo/Gym`, `AgentENV`, `slime`, `Miles`, `AReaL`, `SkyRL`, `prime-rl`, `prime-agent`, `E2B`, `agent-lightning`, etc.).
   - **Web search** across all 12 frontier labs.
3. **Validates & deduplicates** new entries via `scripts/add_source.py`, updates `data/tables.json`, `survey/Agentic_RL_Gym_Implementation_Guide.md`, bilingual `docs/*`, `README*.md`, `EVIDENCE.md`, `CITATION.cff`, and `CHANGELOG.md`.
4. **Rebuilds all derived artifacts** idempotently (`python3 scripts/export_data.py` + `python3 scripts/generate_visuals.py` → CSV, 12-sheet Excel with resized table ranges, chapter JSON, 7 SVGs & animated GIF).
5. **Audits & refactors** across 6 dimensions (portability, SSOT drift, Web Atlas UX/IME/accessibility, bilingual parity, visual legibility, CI/GitHub hygiene).
6. **Runs full verification & pushes to GitHub** (`py_compile`, `node scripts/check.mjs`, `node scripts/check.mjs --check-urls --frontier-only`, then `git commit` + `git push`).

### How to Invoke It Next Time

#### Option A · GitHub Copilot CLI / VS Code Copilot (Auto-Discovered)
Because the skill lives at `.github/skills/atlas-maintain/SKILL.md`, Copilot discovers it automatically whenever you open this repository. Simply prompt:

```text
Use the atlas-maintain skill to perform a daily update and repository refactor pass.
```
or in Chinese:
```text
请使用 atlas-maintain skill 对本仓库执行一次日常前沿更新与全局审视 refactor。
```

#### Option B · Install Globally (Use From Any Workspace)
Symlink the skill into your personal Copilot or Claude Code skills directory:

```bash
# For GitHub Copilot CLI / VS Code
mkdir -p ~/.copilot/skills
ln -sfn "$(pwd)/.github/skills/atlas-maintain" ~/.copilot/skills/agentic-rl-gym-atlas-maintain

# For Claude Code / Codex
mkdir -p ~/.claude/skills
ln -sfn "$(pwd)/.github/skills/atlas-maintain" ~/.claude/skills/agentic-rl-gym-atlas-maintain
```

#### Option C · Any AI Coding Agent (Cursor, Windsurf, OpenCode, Codex)
Point the agent directly at the skill file:

```text
Read .github/skills/atlas-maintain/SKILL.md and follow its complete 7-step workflow to update Agentic RL Gym Atlas with the latest papers and repos, refactor any weak spots, and verify all checks.
```

---

## Repository Map & Offline Reuse

```text
agentic-rl-gym-atlas/
├── index.html                  # Offline-first interactive bilingual Web Atlas (EN / 中文)
├── README.md / README.zh-CN.md # Bilingual GitHub homepages (EN default)
├── CHANGELOG.md / EVIDENCE.md  # Edition changelog & evidence tiers
├── .github/
│   ├── skills/atlas-maintain/  # Autonomous daily update & refactor AI skill
│   ├── workflows/              # CI validation (validate.yml) + GitHub Pages deploy (pages.yml)
│   └── ISSUE_TEMPLATE/         # Structured source submission & bug report forms
├── assets/                     # Animated GIF, 7 publication SVGs, app.mjs & style.css
├── data/                       # SSOT: atlas-meta.json, sources.json/csv, tables.json, guide-sections.json
├── docs/                       # Bilingual field guide, 2026–2027 trends & glossary
├── survey/                     # Complete Chinese Implementation Guide & 12-sheet Excel workbook
└── scripts/                    # add_source.py, export_data.py, generate_visuals.py, check.mjs
```

**Local build, preview & validation (100% self-contained, zero external frontend build tools):**

```bash
# 1. Add validated new sources & rebuild CSV, Excel, JSON & visual plates
python3 scripts/add_source.py --json-file new_sources.json --rebuild
# Or rebuild directly after editing data/sources.json or data/tables.json:
python3 scripts/export_data.py && python3 scripts/generate_visuals.py

# 2. Validate schemas, SSOT sync, portability, skill frontmatter & local links
node scripts/check.mjs
# Optional: verify live HTTP status of frontier URLs
node scripts/check.mjs --check-urls --frontier-only

# 3. Preview the interactive Web Atlas locally
python3 -m http.server 8080
# Open http://localhost:8080/
```

---

## Evidence, Citation & License

- **Evidence & Scope:** [EVIDENCE.md](EVIDENCE.md) — cutoff date `2026-12-23` (`366` curated sources), distinguishing first-party technical reports from secondary press reports.
- **Changelog:** [CHANGELOG.md](CHANGELOG.md) · **Contribute:** [CONTRIBUTING.md](CONTRIBUTING.md) · **Cite:** [CITATION.cff](CITATION.cff) · **License:** [MIT (code & data) / CC-BY-4.0 (prose & diagrams)](LICENSE).
