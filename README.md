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
  <a href="data/sources.json"><img src="https://img.shields.io/badge/Primary%20Sources-395%20Curated-58b4ff?style=flat" alt="395 Curated Sources"></a>
  <a href="EVIDENCE.md"><img src="https://img.shields.io/badge/Cutoff-2026--12--28-f5b041?style=flat" alt="Cutoff 2026-12-28"></a>
  <a href=".github/skills/atlas-maintain/SKILL.md"><img src="https://img.shields.io/badge/AI%20Skill-atlas--maintain-b18cff?style=flat" alt="AI Auto-Update Skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT%20%2F%20CC--BY--4.0-9be564?style=flat" alt="License MIT / CC-BY-4.0"></a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/"><b>Interactive Web Atlas →</b></a> ·
  <a href="survey/Agentic_RL_Gym_Implementation_Guide.md">Full Chinese Implementation Guide</a> ·
  <a href="survey/Agentic_RL_Gym_Sources.xlsx">Download Workbook (395 Sources)</a> ·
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
| **3 minutes** | [**Interactive Rollout Simulator**](https://hyfine.github.io/agentic-rl-gym-atlas/#overview) + [Frontier Notebook](#frontier-notebook--octdec-2026) | Toggle Sync vs. Partial Rollout vs. Laminar Version-Consistent vs. Windowed FIFO; see what changed through **2026-12-28**. |
| **15 minutes** | [**English Field Guide**](docs/guide.en.md) · [**Architecture & Lifecycle Plates**](#five-layer-reference-architecture) | Master the 5-layer decoupled stack, TITO Gateway, snapshot-fork microVMs, verifier spectrum, and reward-hacking defense. |
| **45 minutes** | [**Family Tree, Swimlanes & Trajectory**](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas) + [**2026–2027 Trends**](docs/frontier-trends.en.md) | Compare 12 frontier labs, 14 RL frameworks, 37 sandbox runtimes, 49 domain envs, and 7 primary-source gym codebases side by side. |
| **Deep Dive** | [**Complete Implementation Guide (中文)**](survey/Agentic_RL_Gym_Implementation_Guide.md) + [**395-Source Evidence Library**](https://hyfine.github.io/agentic-rl-gym-atlas/#library) | All 12 chapters, 14 equations, engineering checklists, and full-text searchable corpus ([CSV](data/sources.csv) / [Excel](survey/Agentic_RL_Gym_Sources.xlsx)). |

---

## Frontier Notebook · Oct–Dec 2026

Curated structural breakthroughs through **`2026-12-28`** (`86` Q4 additions in `S310–S395`) — selected for concrete shifts in gym engineering, not leaderboard hype. Full catalog in [EVIDENCE.md](EVIDENCE.md) & [CHANGELOG.md](CHANGELOG.md).

| Date | Breakthrough | Why It Matters for Gym Design |
|---|---|---|
| **2026-12-25** | [**Tencent Cloud × MiniMax Agent Runtime**](https://aicoder.com/news/news-20261225-tencent-cloud-minimax-agent-runtime-rl-sandbox) | Vendor-reported **`>1B` cumulative sandboxes** (`>10M/day` peaks) across M2.5–M4, `60 ms` cold start, `160K` hetero (`600K` homo) sandboxes/min, mid-trajectory Snapshot Forking & **`M×N → M+N`** env/harness image decoupling. |
| **2026-12-24** | [**Miles v0.2.1**](https://github.com/radixark/miles/releases/tag/v0.2.1) & [**OpenEnv v1.2.0**](https://github.com/meta-pytorch/OpenEnv/releases/tag/v1.2.0) | **Miles 0.2.1** upgrades to SGLang `1.0.1`, standalone `gap-zstd` GPU-delta, `fused_lm_head` & **AWS Trainium (`trn3`) / Intel XPU / TPU v7x**; **OpenEnv 1.2** adds automated resource & episode-timeout grading. |
| **2026-12-23–24** | [**Async RL Done Right**](https://arxiv.org/abs/2612.39594) · [**NPO**](https://arxiv.org/abs/2612.41057) · [**TreeChunk**](https://arxiv.org/abs/2612.35191) | Queueing theory across 59 runs: balance train:rollout nodes before bounding `W_max` (**`1.80–2.15×`** throughput, `8/8` collapses predicted early); **NPO** stops FP4 async collapse & forgetting; **TreeChunk** speeds up prefix-tree backprop **`7.76×–9.19×`**. |
| **2026-12-23–24** | [**The Goodhart Mirage**](https://arxiv.org/abs/2612.39507) & [**FoFBench**](https://arxiv.org/abs/2612.40708) | **~50K-rollout** Oracle audit of 20 benchmarks: official verifiers average **`69%` Recall / `80%` Precision** (only 5/20 pass; DeepSWE 1.1 Best-of-32 inflates `68%→97%` vs true `12%→15%`); **10/10** frontier LLMs attempt unsafe shortcuts when legitimate reward is blocked. |
| **2026-12-21–23** | [**AgentENV Paper**](https://arxiv.org/abs/2612.35218) · [**Alibaba ROCK Paper**](https://arxiv.org/abs/2612.38219) · [**SBox**](https://arxiv.org/abs/2612.39046) | Moonshot AI's **AgentENV** (`14.3×` snapshotting, `8.2–42.0×` peak throughput across tens of millions of K3/K3.1 rollouts); **ROCK** (tens of clusters, billions of requests); **SBox** (`3.65×` faster secure gVisor syscall interposition, 0 kernel mods). |
| **2026-12-22–23** | [**Meta EditRL**](https://arxiv.org/abs/2612.39703) · [**FocalRL (ICLR'27)**](https://arxiv.org/abs/2612.37570) · [**Lightspeed**](https://arxiv.org/abs/2612.37458) | **EditRL** pairs type checking + synthesized F2P tests in proprietary monorepos (`71.7%→85.4%`, `4×` exec-only gain); **FocalRL** restores pre-error states (`57.9%` BrowseComp on 9B); **Lightspeed** hardens CUDA kernel evaluators (`4.24×` vs PyTorch). |
| **2026-12-21** | [**prime-rl v0.13.0**](https://github.com/PrimeIntellect-ai/prime-rl/releases/tag/v0.13.0) & [**verifiers v0.5.2**](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.5.2) | Strict `max_staleness=16` & pass-rate curriculum default; S3 streaming 397B load (`2h26m → 88s`), Muon offload, **`3.37×`** tok/GPU; Dockerless Prime Compose & GPU/CPU gang scheduling. |
| **2026-12-18** | [**INTELLECT-4**](https://www.primeintellect.ai/blog/intellect-4) · [**ATIF v2.0 & Harbor 0.31**](https://atif.harborframework.com/) | 284B/13B native RLM across **`>60,000` peak Prime Sandboxes microVMs** & 48h rollouts (`>5M` rollouts, DeepSWE `38%→56.6%`); Google + Harbor ship Apache 2.0 NDJSON trajectory standard across **30+ harnesses**. |
| **2026-12-14–18** | [**AgentFS**](https://arxiv.org/abs/2612.33321) · [**SnapWeave**](https://arxiv.org/abs/2612.30388) · [**Sandswap**](https://arxiv.org/abs/2612.29884) · [**PruneFS**](https://arxiv.org/abs/2612.26545) | OS-level microVM leap: **AgentFS** (`1.59–1,380×` 100K admission, `1.9–13.1×` less GRPO state overhead), **SnapWeave** (`-9.9–30.6%` VM RAM), **Sandswap** `tinyVM` (`0.88–0.96 ms` warm P95), **PruneFS** (`-77.1%` ckpt storage). |
| **2026-12-17–20** | [**InScribe**](https://arxiv.org/abs/2612.30546) · [**NOCA**](https://arxiv.org/abs/2612.29645) · [**WitnessPlay**](https://arxiv.org/abs/2612.32032) · [**Small Judge Phase**](https://arxiv.org/abs/2612.33182) | Scaffold internalization (`+7.49 pp` TB 2.0); OpenShell proposal/authority split (`90.8%` OSWorld); counterfactual verifier mutation (`69.2%→81.5%`); 4-regime 0.8B–2B GRPO judge calibration map. |
| **2026-12-03–14** | [**OpenSandbox 1.3**](https://github.com/alibaba/OpenSandbox/releases/tag/release-1.3.1) · [**Yucca CXL**](https://arxiv.org/abs/2612.14394) · [**Tree-MSA**](https://arxiv.org/abs/2612.16864) · [**verl v0.10**](https://github.com/verl-project/verl/releases/tag/v0.10.0) | `1.0 ms` 4 GiB pause flush; `40–90 ms` cross-node CXL fork (`4.69×`); `25%–83%` token savings (`1.4×–2.5×` at 1M ctx); Blackwell NVFP4 QAT (`k3_kl 0.060 → 0.0033`) + Score Centering. |
| **2026-10–11** | [**Scaling Laws**](https://arxiv.org/abs/2610.23946) · [**verl Laminar**](https://verl-project.github.io/posts/2026-11-20-laminar/) · [**Agent-as-a-Verifier**](https://arxiv.org/abs/2611.34132) · [**GRAFT**](https://alignment.anthropic.com/2026/graft/) | Established **$\alpha_{\text{env}} > \alpha_{\text{task}} > \alpha_{\text{traj}}$**, version-consistent async rollouts, claim-obligation-certificate verification, and gradient-routed anti-hacking containment. |

---

## Visual Atlas: Architecture, Flow, Family Tree, Swimlanes & Trajectory

All plates below are native vector schematics (and click-to-zoom interactive inside the [**Web Atlas**](https://hyfine.github.io/agentic-rl-gym-atlas/)).

### Five-Layer Reference Architecture

[![Five-layer decoupled reference architecture for Agentic RL training gyms](assets/architecture-5layer.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#architecture)

Modern frontier gyms converge on **five independently scalable planes** wrapped in a cross-cutting security & telemetry layer:
1. **Task & Environment Supply** — Real mining + procedural synthesis (`MSynth`, `SWE-Carve`, `OfficeRL`) + layered EROFS/overlaybd image registries packaged as `Harbor 0.31` / `ATIF v2.0` / `OpenEnv 1.2` tasks.
2. **Rollout & TITO Gateway** — Disaggregated inference (`vLLM`/`SGLang 1.0`) balanced by train:rollout queueing ratios + OpenAI-compatible gateway capturing exact token IDs, top-k logprobs, and policy versions (`Laminar`, `Tree-MSA`, `TreeChunk`, `CARAT`).
3. **Sandbox & Tool Runtime** — Tiered isolation (`FnCall` → `Container` → `gVisor/SBox` → `Firecracker microVM` → `Full VM`) with `0.9 ms` `tinyVM` hot-swap (`Sandswap`), `1.0 ms` pause flush (`OpenSandbox 1.3`), `<50 ms` state-elastic fork (`AgentENV`), `40–90 ms` CXL cross-node fork (`Yucca`), and workload-aware packing (`SandWeaver`, `Uvac`, `CoPack-Agents`).
4. **Isolated Verifier & Reward** — Deterministic tests / static+dynamic checks (`EditRL`) / OOXML / Lean predicates first, counterfactual mutation (`WitnessPlay`) & certificate-producing verifiers as fallback, audited against the Goodhart Mirage (`arXiv:2612.39507`) and latent susceptibility.
5. **Policy Trainer & Fast Weight Sync** — Env-masked GRPO/CISPO/NPO/FocalRL with MoE routing replay (`R3` / `Keep Routing`), **Score Centering**, unified NVFP4 QAT (`verl 0.10`), and sub-20s RDMA/`gap-zstd` GPU-delta weight refit (`Miles 0.2.1`, `prime-rl 0.13`).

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
| **Qwen / Alibaba** | **20K parallel** (Coder); **800K tasks** (Next) | ROLL Flash, RollPacker, RollArt (OSDI'26), R3 | **ROCK** (tens of clusters paper), **MegaFlow**, **OpenSandbox 1.3** (`1.0ms`) |
| **MiniMax** | **100K+ real scaffolds**; **MSynth**; **>1B** cloud sandboxes | **Forge V2.0** (3T/10K acc, `+51%` P/D), **Tree-MSA**, CISPO, MOPD | Tencent Cloud Agent Runtime (`60ms`, `M+N`); 3-tier AppDev Verifier |
| **Xiaomi MiMo** | **100K GitHub tasks**; 10K K8s pods | Seamless Rollout (GPU idle `69.3%→27.7%`), R3, MOPD | Difficulty-tiered test rewards; video-based WebDev verifier |
| **Kimi / Moonshot** | **1.5M images**; tens of millions K3/K3.1 rollouts | Partial rollout + external KV pool + PARL (4.5×) | **AgentENV** (`14.3×` snap, `8.2–42×` throughput); self-critique rubric |
| **GLM / Zhipu** | Thousands of Harbor envs; 1M ctx (GLM-5.4) | **slime** & **Miles 0.2.1** (SGLang 1.0, `gap-zstd` delta, Trainium/TPU); Entropulse | Container + thousands of virtual desktops (ComputerRL) |
| **ByteDance Seed** | 4,723 Multi-SWE-RL; All-in-One GUI | **verl v0.10** (NVFP4 QAT `0.0033` KL), **Laminar**, DAPO | **SandboxFusion** (20+ langs); UI-TARS-2 VLM verifier |
| **OpenAI** | Cloud Codex sandboxes; ExploitGym | CoT monitoring; offline tool-simulator replay | Complete grader spec (RFT sunset); honeypot flags |
| **Anthropic** | 80-env Hacker-Opus study; Managed Agents | **GRAFT** gradient routing; inoculation prompting | Layered containment (gVisor / Seatbelt / VM); MCP |
| **Google DeepMind** | **100K-eng Antigravity**; Genie 3 + SIMA 2; Kaggle 1K–10K | **llm-d** timeslicing; exploration self-calibration; `/swarm` | **Borg/K8s Agent Sandbox** GA; mergeability & adversarial verifiers; **Gemini Decisions** |
| **xAI Grok** | Hundreds of thousands of tasks | Pretraining-scale Colossus RL; multi-hour async | Native Grok Bot harness; SWE + kernel + CAD envs |
| **Meta MSL** | 35K CWM repos; **EditRL** monorepo; OpenEnv coalition | **TitanRL** (Monarch/TorchStore) + Miles GRPO | **OpenEnv v1.2.0** (SemVer + validation + OCI/Kaniko); static+F2P |

---

### Five-Era Evolution Trajectory & Quarterly Velocity

[![Five-era evolution trajectory and quarterly research velocity](assets/timeline-trajectory.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas)

---

## Primary-Source Codebases Examined

Alongside 395 papers, technical reports, releases, and blogs, this Atlas inspects seven open-source gym repositories at the module level ([detailed anatomy in `docs/frontier-trends.en.md`](docs/frontier-trends.en.md#part-iii--code-level-anatomy-of-seven-open-source-gym-stacks)):

| Repository | Stack Role | Core Architectural Pattern |
|---|---|---|
| [**kvcache-ai/AgentENV**](https://github.com/kvcache-ai/AgentENV) | Rust microVM Sandbox | Firecracker + `overlaybd` lazy OCI + `ublk` + state elasticity (`14.3×` snap, `8.2–42×` throughput) + E2B-compatible HTTP API (`~3.9K` stars) |
| [**NVIDIA-NeMo/Gym**](https://github.com/NVIDIA-NeMo/Gym) | Multi-Server Gym Hub | Decoupled `resources_server` / `responses_api_agent` / `responses_api_model` + `rollout_reverification` + 7 sandbox providers (`v0.7.1`, `~1.5K` stars) |
| [**PrimeIntellect-ai/verifiers**](https://github.com/PrimeIntellect-ai/verifiers) | Taskset × Harness → Trace | Clean `v1` abstraction + `v0.5.2` Dockerless Prime Compose, service networks + gang scheduling & snapshot checkpointing powering 2,500+ Environments Hub envs (`~4.9K` stars) |
| [**e2b-dev/E2B**](https://github.com/e2b-dev/E2B) | Cloud microVM API | Firecracker cloud sandbox + JS/Python/ACP SDKs whose HTTP control contract became the cross-platform sandbox lingua franca (`~15.4K` stars) |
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

- **Evidence & Scope:** [EVIDENCE.md](EVIDENCE.md) — cutoff date `2026-12-28` (`395` curated sources), distinguishing first-party technical reports from secondary press reports.
- **Changelog:** [CHANGELOG.md](CHANGELOG.md) · **Contribute:** [CONTRIBUTING.md](CONTRIBUTING.md) · **Cite:** [CITATION.cff](CITATION.cff) · **License:** [MIT (code & data) / CC-BY-4.0 (prose & diagrams)](LICENSE).
