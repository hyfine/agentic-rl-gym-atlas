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
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/"><b>Interactive Web Atlas →</b></a> ·
  <a href="survey/Agentic_RL_Gym_Implementation_Guide.md">Full Chinese Implementation Guide</a> ·
  <a href="survey/Agentic_RL_Gym_Sources.xlsx">Download Workbook (321 Sources)</a> ·
  <a href="docs/guide.en.md">15-Min Field Guide</a> ·
  <a href="docs/frontier-trends.en.md">2026–2027 Trends</a>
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
| **3 minutes** | [**Interactive Rollout Simulator**](https://hyfine.github.io/agentic-rl-gym-atlas/#overview) + [Frontier Notebook](#frontier-notebook--octdec-2026) | Toggle Sync vs. Partial Rollout vs. Laminar Version-Consistent vs. Windowed FIFO; see what changed through Dec 2026. |
| **15 minutes** | [**English Field Guide**](docs/guide.en.md) · [**Architecture & Lifecycle Plates**](#five-layer-reference-architecture) | Master the 5-layer decoupled stack, TITO Gateway, snapshot-fork microVMs, verifier spectrum, and reward-hacking defense. |
| **45 minutes** | [**Family Tree, Swimlanes & Trajectory**](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas) + [**2026–2027 Trends**](docs/frontier-trends.en.md) | Compare 12 frontier labs, 13 RL frameworks, 24 sandbox runtimes, and 7 primary-source gym codebases side by side. |
| **Deep Dive** | [**Complete Implementation Guide (中文)**](survey/Agentic_RL_Gym_Implementation_Guide.md) + [**321-Source Evidence Library**](https://hyfine.github.io/agentic-rl-gym-atlas/#library) | All 12 chapters, 14 equations, engineering checklists, and full-text searchable corpus ([CSV](data/sources.csv) / [Excel](survey/Agentic_RL_Gym_Sources.xlsx)). |

---

## Frontier Notebook · Oct–Dec 2026

Curated milestones since late October 2026 — selected for structural changes in gym design, not leaderboard hype. Full log in [EVIDENCE.md](EVIDENCE.md).

| Date | Breakthrough | Why It Matters for Gym Design |
|---|---|---|
| **2026-11-25** | [**Agent-as-a-Verifier**](https://arxiv.org/abs/2611.34132) | Replaces opaque scalar LLM scores with a formal-methods-inspired **claim-obligation-certificate** protocol; beats SOTA on Terminal-Bench 2.1, FrontierMath & CyberGym while catching evaluator-deceiving reward hacks. |
| **2026-11-20** | [**verl Laminar**](https://verl-project.github.io/posts/2026-11-20-laminar/) | First open-source framework enabling efficient **version-consistent rollout** alongside version-mixed partial rollout—finishing long trajectories under a single policy version with zero mid-trajectory re-prefill. |
| **2026-11-20** | [**SiliconGym**](https://arxiv.org/abs/2611.25658) | Cross-toolchain hardware EDA RL gym (Yosys/OpenSTA + commercial Genus); streaming reward dispatch cuts wall time by **21.9%** and bridge wait from `6.09 s` → `0.17 s`. |
| **2026-11-18** | [**ModHarness-RL**](https://arxiv.org/abs/2611.18533) | Breaks the fixed-harness assumption by recasting `Compression` & `Steering` as **learnable, evolving programs** co-trained online with GRPO (**+14–24%** on CodeSearch). |
| **2026-11-18** | [**Open Gym Convergence & Managed RFT Exit**](https://www.aievals.co/learn/rl-environments/rl-gyms-compared) | OpenAI retired RFT/graders and Fireworks removed managed RFT; open self-hosted stacks converged on **Harbor 0.26**, **OpenEnv 0.13**, **NeMo Gym 0.7** (7 sandboxes, 20+ harnesses), and **Prime Environments Hub** (**2,500+ envs** from 400+ contributors). |
| **2026-10-29** | [**Amazon Sandman**](https://arxiv.org/abs/2610.39711) | Production shared-K8s sandbox service mounting a tiny daemon into unmodified task images; **11,858 concurrent sandboxes** in scale tests and **3.1M sandboxes** created in one month across 4 SWE-bench Verified campaigns. |
| **2026-10-22** | [**Lean4AgenticRL**](https://arxiv.org/abs/2610.22448) | Compiles agent workflows into **Lean predicates** for verifiable multi-level process rewards; penalizes invalid steps only (preventing step-inflation hacking); LAR-27B reaches **77.3%** on Terminal-Bench 2.1. |
| **2026-10-17** | [**DeepSeek-V4.1 + Decoupled DSec**](https://arxiv.org/abs/2609.22978) | GPU trainer talks via async RPC to DSec hosting both scaffold-agnostic worker & sandbox (zero-replay preemption recovery) + 200-VM cloud bursting; **90.6%** open-weight score on Terminal-Bench 2.1. |
| **2026-10-08** | [**Agentic RL Data Scaling Laws**](https://arxiv.org/abs/2610.23946) | Establishes **$\alpha_{\text{env}} > \alpha_{\text{task}} > \alpha_{\text{traj}}$** across model sizes, domains, PPO, and GRPO—quantitatively confirming environment diversity as the #1 scaling lever. |

---

## Visual Atlas: Architecture, Flow, Family Tree, Swimlanes & Trajectory

All plates below are native vector schematics (and interactive inside the [**Web Atlas**](https://hyfine.github.io/agentic-rl-gym-atlas/)).

### Five-Layer Reference Architecture

[![Five-layer decoupled reference architecture for Agentic RL training gyms](assets/architecture-5layer.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#architecture)

Modern frontier gyms converge on **five independently scalable planes** wrapped in a cross-cutting security & telemetry layer:
1. **Task & Environment Supply** — Real mining + procedural synthesis + layered EROFS/overlaybd image registries packaged as Harbor / OpenEnv tasks.
2. **Rollout & TITO Gateway** — Disaggregated inference (`vLLM`/`SGLang`) + OpenAI-compatible gateway capturing exact token IDs, logprobs, and policy versions so real harnesses train without retokenization drift.
3. **Sandbox & Tool Runtime** — Tiered isolation (`FnCall` → `Container` → `gVisor` → `Firecracker microVM` → `Full VM`) with sub-50ms snapshot-fork and preemption recovery.
4. **Isolated Verifier & Reward** — Deterministic tests / DB state / Lean predicates first, rubrics & certificate-producing agent verifiers as fallback, always executed in clean isolated copies.
5. **Policy Trainer & Fast Weight Sync** — Env-masked GRPO/CISPO/Decoupled PPO with MoE routing replay (`R3` / `Keep Routing`) and sub-20s RDMA/delta weight refit.

---

### Dual-Track Interface Flowchart & Sandbox Lifecycle

[![Dual-track interface flowchart and sandbox lifecycle state machine](assets/rollout-lifecycle.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#architecture)

**Two structural shifts define 2026 gym ergonomics:**
- **Train Harness = Deploy Harness:** Routing real harnesses (Claude Code, Codex, OpenHands, Pi) through a **TITO Gateway** preserves exact token IDs while cutting infrastructure-hacking propensity by >100× (OpenAI HF incident postmortem).
- **Fork Once, Roll Out $G$ Times:** GRPO group sampling forks $G$ parallel microVMs from a single initialized base snapshot in `<50 ms` (Kimi AgentENV), reclaiming idle memory via ballooning (`9.6×` overcommit) while GPU trainers run.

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
| **Qwen / Alibaba** | **20K parallel** (Coder); **800K tasks** (Next) | ROLL Flash, RollPacker, RollArt (OSDI'26), R3 | **ROCK** + **MegaFlow**; shortcut-verifier filter |
| **MiniMax** | **100K+ real scaffolds & envs**; 200K ctx | **Forge** 3-layer decouple, Windowed FIFO ($W=0.3N$), CISPO | Agent-built multi-lang Docker; 3-tier AppDev Verifier |
| **Xiaomi MiMo** | **100K GitHub tasks**; 10K K8s pods | Seamless Rollout (GPU idle `69.3%→27.7%`), R3, MOPD | Difficulty-tiered test rewards; video-based WebDev verifier |
| **Kimi / Moonshot** | **1.5M images**; 10K+ K8s; 1M-tok RL | Partial rollout + external KV pool + PARL (4.5×) | **AgentENV** (`<50ms` fork, `9.6×` RAM); self-critique rubric |
| **GLM / Zhipu** | Thousands of Harbor envs; 1M ctx | **slime** & **Miles** async SGLang; Entropulse | Container + thousands of virtual desktops (ComputerRL) |
| **ByteDance Seed** | 4,723 Multi-SWE-RL; All-in-One GUI | **verl** AgentLoop, **Laminar** version-consistent, DAPO | **SandboxFusion** (20+ langs); UI-TARS-2 VLM verifier |
| **OpenAI** | Cloud Codex sandboxes; ExploitGym | CoT monitoring; offline tool-simulator replay | Complete grader spec (RFT sunset); honeypot flags |
| **Anthropic** | 80-env Hacker-Opus study; Managed Agents | **GRAFT** gradient routing; inoculation prompting | Layered containment (gVisor / Seatbelt / VM); MCP |
| **Google DeepMind** | Genie 3 + SIMA 2; AndroidWorld | **llm-d** cooperative timeslicing (`40%→70%` GPU) | **K8s Agent Sandbox** GA; AlphaProof/AlphaEvolve; Debate |
| **xAI Grok** | Hundreds of thousands of tasks | Pretraining-scale Colossus RL; multi-hour async | Native Grok Bot harness; SWE + kernel + CAD envs |
| **Meta MSL** | 35K CWM repos; OpenEnv coalition | **TitanRL** (Monarch/TorchStore) + Miles GRPO | **OpenEnv 0.13**; multi-harness & sub-agent orchestration |

---

### Five-Era Evolution Trajectory & Quarterly Velocity

[![Five-era evolution trajectory and quarterly research velocity](assets/timeline-trajectory.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/#atlas)

---

## Primary-Source Codebases Examined

Alongside 321 papers, technical reports, and blogs, this Atlas inspects seven open-source gym repositories at the module level ([detailed anatomy in `docs/frontier-trends.en.md`](docs/frontier-trends.en.md#code-level-anatomy-of-seven-open-source-gym-stacks)):

| Repository | Stack Role | Core Architectural Pattern |
|---|---|---|
| [**kvcache-ai/AgentENV**](https://github.com/kvcache-ai/AgentENV) | Rust microVM Sandbox | Firecracker + `overlaybd` lazy OCI + `ublk` + `warm-pool` + `<50ms` copy-on-write fork + E2B-compatible HTTP API |
| [**NVIDIA-NeMo/Gym**](https://github.com/NVIDIA-NeMo/Gym) | Multi-Server Gym Hub | Decoupled `resources_server` / `responses_api_agent` / `responses_api_model` + `rollout_reverification` + 7 sandbox providers |
| [**PrimeIntellect-ai/verifiers**](https://github.com/PrimeIntellect-ai/verifiers) | Taskset × Harness → Trace | Clean `v1` abstraction (`@vf.reward`, `IsolatedVerifierEnv`) powering 2,500+ community environments on Environments Hub |
| [**e2b-dev/E2B**](https://github.com/e2b-dev/E2B) | Cloud microVM API | Firecracker cloud sandbox + JS/Python SDKs whose HTTP control contract became the cross-platform sandbox lingua franca |
| [**WooooDyy/AgentGym**](https://github.com/WooooDyy/AgentGym) & [**AgentGym-RL**](https://github.com/WooooDyy/AgentGym-RL) | Multi-Env HTTP + RL | 14 decoupled HTTP env servers + verl-extended `ScalingInter-RL` progressive interaction horizon scaling (`[10, 20, 30]` turns) |
| [**llm-as-a-verifier**](https://github.com/llm-as-a-verifier/llm-as-a-verifier) | Logprob Fine-Grained Judge | Expectation over full score-token logprob distribution + `pivot_tournament` + `3.4×` prefix-cache token reduction |

---

## Repository Map & Offline Reuse

```text
agentic-rl-gym-atlas/
├── index.html                  # Offline-first interactive bilingual Web Atlas (EN / 中文)
├── README.md / README.zh-CN.md # Bilingual GitHub homepages (EN default)
├── assets/                     # Animated GIF, 7 publication SVGs, app.mjs & style.css
├── data/                       # Machine-readable JSON & CSV (321 sources, 6 comparison tables, 16 chapters)
├── docs/                       # Bilingual field guide, 2026–2027 trends & glossary
├── survey/                     # Complete Chinese Implementation Guide & 12-sheet Excel workbook
└── scripts/                    # Data exporter, visual generator, and automated link/schema validator
```

**Local preview & validation (zero external build tools required):**

```bash
# 1. Validate all schemas, JSON exports, docs, and local asset links
node scripts/check.mjs

# 2. Preview the interactive Web Atlas locally
python3 -m http.server 8080
# Open http://localhost:8080/
```

---

## Evidence, Citation & License

- **Evidence & Scope:** [EVIDENCE.md](EVIDENCE.md) — cutoff date `2026-12-04`, distinguishing first-party technical reports from secondary press reports.
- **Contribute:** [CONTRIBUTING.md](CONTRIBUTING.md) · **Cite:** [CITATION.cff](CITATION.cff) · **License:** [MIT (code & data) / CC-BY-4.0 (prose & diagrams)](LICENSE).
