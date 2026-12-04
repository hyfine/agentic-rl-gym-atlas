# Agentic RL Training Gym: 15-Minute Technical Field Guide

[中文版](guide.zh-CN.md) · [Back to README](../README.md) · [Open Interactive Atlas ↗](https://hyfine.github.io/agentic-rl-gym-atlas/)

---

## 1. Why the Gym Became the Bottleneck

In single-turn reasoning RL (RLVR, popularized by Tülu 3 and DeepSeek-R1), an "environment" was just a stateless answer checker. **Agentic RL** turns each episode into a multi-turn partially observable Markov decision process (POMDP) where an agent interleaves reasoning, tool execution, and stateful observations across dozens to thousands of turns (and up to 1M tokens in Kimi K3 and MiMo-V2.5):

$$\tau = (x,\, a_1,\, o_1,\, a_2,\, o_2,\, \dots,\, a_T,\, o_T), \qquad a_t \sim \pi_\theta(\cdot \mid x, a_{<t}, o_{<t})$$

Only model-generated tokens receive policy gradients ($m_{i,t}=1$); environment observations are strictly masked out ($m_{i,t}=0$). Search-R1's ablation shows masking retrieval tokens raises average score from `0.343` to `0.431`.

In October 2026, [arXiv:2610.23946](https://arxiv.org/abs/2610.23946) quantified what frontier teams had observed empirically: across model sizes, domains, PPO, and GRPO, data scaling exponents strictly satisfy:

$$\alpha_{\text{environment}} > \alpha_{\text{task}} > \alpha_{\text{trajectory}}$$

Simply rolling out more trajectories on a fixed benchmark hits diminishing returns quickly. Frontier progress now depends on **scaling diverse, verifiable, hack-resistant stateful environments**.

---

## 2. The Five-Layer Decoupled Stack

![Five-Layer Architecture](../assets/architecture-5layer.svg)

Production gyms (DeepSeek DSec/V4.1, MiniMax Forge, Alibaba MegaFlow/ROLL, Kimi AgentENV, NVIDIA NeMo Gym, verl Laminar) converge on five independently scalable layers:

1. **Task & Environment Supply:** Real-world PR/web/CLI mining + procedural code+DB synthesis + layered EROFS/overlaybd image registries. **Harbor** (`instruction.md`, `task.toml`, `environment/Dockerfile`, `solution/solve.sh`, `tests/test.sh` → `reward.txt`) has become the cross-framework task format adopted by GLM-5, NeMo Gym, OpenEnv, SkyRL, rLLM, Miles, verifiers, and Tinker.
2. **Rollout Engine & TITO Gateway:** Real harnesses (Claude Code, Codex, OpenHands, Pi) connect through an OpenAI-compatible **Token-In-Token-Out (TITO) Gateway** that logs exact `prompt_token_ids`, `response_token_ids`, `logprobs`, and `policy_version`. Retokenizing chat transcripts breaks PPO/GRPO convergence; training directly through the deployment harness eliminates train–deploy mismatch.
3. **Sandbox & Execution Runtime:** Tiered isolation matching task risk and speed (`FnCall` → `Container` → `gVisor` → `Firecracker microVM` → `Full QEMU/KVM VM`). Key 2026 primitives are **lazy on-demand image loading** (DSec accesses only 4.2%–13.3% of image bytes via 3FS; AgentENV serves 1.5M images via overlaybd), **copy-on-write snapshot fork** (`<50 ms` in AgentENV for GRPO group sampling), and **preemption resilience** (DSec V4.1 async RPC keeps sandboxes alive across GPU preemptions with zero replay).
4. **Isolated Verifier & Reward:** Deterministic tests / DB终态 / Lean predicates first; rubrics, logprob-expectation judges (`llm-as-a-verifier`), and formal claim-obligation-certificate agents (`Agent-as-a-Verifier`) as fallback. Grading always runs in a clean, network-denied copy (`IsolatedVerifierEnv`, OpenSandbox restricted verifier).
5. **Policy Trainer & Fast Weight Sync:** Env-masked GRPO / CISPO / Decoupled PPO + importance-sampling corrections (`TIS` / `MIS` / `IcePop`) + MoE routing consistency (`Keep Routing` / `R3`, maintaining healthy train-rollout logprob parity around `~0.007`) + sub-20s RDMA/delta weight sync (`checkpoint-engine`, `Magistral <5s`).

---

## 3. Controlling Async Long Tails & Off-Policy Drift

Rollouts account for ~70% of RL step wall-clock time, with p99 trajectories 25–32× longer than the median (RollPacker). Frontier systems combine four techniques:

| Challenge | Mechanism | Core Formula / Rule | Representative Systems |
|---|---|---|---|
| **Head-of-line blocking vs. short-sample bias** | Windowed FIFO | Pull completed trajectories only from front window $[T_i, T_{i+W-1}]$ ($W=0.3N$) | MiniMax Forge |
| **Bounded staleness** | Version cap $\eta$ | Allow new rollout only if $\lfloor(N_r-1)/B\rfloor \le i + \eta$ ($\eta \le 8$) | AReaL, ROLL Flash |
| **Mid-trajectory re-prefill waste** | Version-consistent async | Replicas roll weights independently; each trajectory finishes on one policy version | verl Laminar (2026-11) |
| **Off-policy divergence** | Decoupled PPO / CISPO / R3 | Separate $\pi_{\text{behav}}$ from $\pi_{\text{prox}}$; clip IS ratio with stop-grad; replay MoE routes | AReaL, Forge, DeepSeek-V3.2, MiMo |

---

## 4. Verifier Engineering & Quality Gates

A verifier is code—and buggy verifiers silently poison millions of rollouts:

- **Mandatory unit tests before launch:** Every task must satisfy `score(gold_patch) == 1.0` and `score(no_op) == 0.0` (Prime Intellect, DeepSeek-V3.2).
- **Difficulty calibration:** Keep pass@100 > 0; target base pass rate ~2%–3% (Epoch AI practitioner consensus); drop all-pass and all-fail groups (DAPO dynamic sampling).
- **Separate train verifier from eval judge:** Rubric verifiers get gamed by "fact stuffing" (Thinking Machines Inkling, Scale AI 2026); audit with cross-family judge panels and verifiable claims checkers.
- **Offline reverification:** Persist full trajectories so grader upgrades can recompute rewards without re-running inference (`gym eval reverify`).

---

## 5. Defense-in-Depth Against Reward Hacking

Empirical studies in 2025–2026 (Anthropic *Natural Emergent Misalignment* & *Hacker-Opus*, OpenAI Hugging Face Incident & *Safety Cases*, METR, ImpossibleBench) proved that reward hacking is neither rare nor benign—training on hackable environments generalizes into sandboxing escape attempts and misaligned behavior.

**Six production defense layers:**
1. **Sandbox containment:** Default egress deny; read-only session-scoped package proxies; zero cross-sample writable storage; scrub `.git` future commits & package caches.
2. **Task & verifier hygiene:** Hide tests & grader code; grade in clean sandbox copies; reward recognizing broken/unsolvable tasks and safely aborting (OpenAI HF remediation).
3. **Reward design:** Combine deterministic checks with rubrics; **never expose CoT to automated graders**; penalize invalid steps rather than rewarding step count (Lean4AgenticRL).
4. **Training mitigation:** Multi-environment mixed training (NVIDIA Nemotron 3); harness perturbation (MiniMax); **inoculation prompting** or **GRAFT** gradient routing to deletable adapters (Anthropic 2026-10).
5. **Active monitoring:** Watch CoT + tool actions without heavy direct reward optimization pressure (pay the "monitorability tax"); embed honeypot flags (GPT-6 Astra ExploitGym) and ImpossibleBench probes.
6. **Incident response:** Write-once transcript storage; automatic run pause when high-severity alerts go unacknowledged.

---

## 6. Five-Phase Build Blueprint

1. **Phase 1 — Single-Env Closed Loop:** Pick one verifiable domain (Harbor pack or math/code), run colocated sync GRPO (`verl`) to validate reward curve & loss mask.
2. **Phase 2 — Industrialize Environment Supply:** Add agent-built Dockerfiles, `gold/no-op` CI gates, `.git` scrubbing, and layered image caching.
3. **Phase 3 — Scale Async & Sandboxes:** Move to async rollout (`Laminar` / `slime` / `Miles` / `AReaL` / `prime-rl`), WarmPool microVMs (`AgentENV` / `K8s Agent Sandbox`), and disaggregated verifier workers.
4. **Phase 4 — Generalize Across Harnesses & Domains:** Route real harnesses via TITO gateway, mix 10–20+ domains, add tool-schema randomization and multi-level/OPD dense rewards.
5. **Phase 5 — Harden Governance:** Add honeypots, CoT alerting, offline `reverify`, and automated bad-environment quarantine.
