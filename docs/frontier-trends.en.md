# Frontier Trends (2026–2027) & Anatomy of Seven Open-Source Gym Stacks

[中文版](frontier-trends.zh-CN.md) · [Back to README](../README.md) · [Open Interactive Atlas ↗](https://hyfine.github.io/agentic-rl-gym-atlas/#compare)

---

## Part I · Seven Structural Shifts Defining 2026–2027

### 1. The Quantitative Inversion: `Environment > Task > Trajectory`
Pretraining scaled 1D token counts. In late 2026, [arXiv:2610.23946](https://arxiv.org/abs/2610.23946) proved across PPO, GRPO, and multiple domains that scaling exponents order strictly as **environment diversity > task count > trajectory count**. Capital and engineering effort have followed: labs now deploy agentic factories to synthesize 1,800–100,000+ stateful environments while third-party environment markets price bespoke replicas at $20K–$300K and individual verified tasks at $200–$2,000 (Epoch AI practitioner survey).

### 2. Managed RFT Retreats; Open Self-Hosted Gym Protocols Converge
By November 2026, OpenAI no longer listed its managed RFT/graders platform and Fireworks removed managed RFT ([AI Evals Nov 2026](https://www.aievals.co/learn/rl-environments/rl-gyms-compared)), while Google Cloud introduced managed Gemini RL fine-tuning. In parallel, open-source gym infrastructure converged around a clear modular stack:
- **Task Package Standard:** `Harbor 0.26` (`Dockerfile` + `instruction.md` + `tests/test.sh` → `reward.txt`)
- **Env Protocol & Hub:** `OpenEnv 0.13` (WebSocket/HTTP + MCP + K8s) & `Prime Environments Hub` (**2,500+ environments**, 400+ contributors)
- **Multi-Server Orchestrator:** `NeMo Gym 0.7` (7 sandboxes, 20+ harnesses, `gym eval reverify`, NeMo RL 0.8 default)
- **Sandbox API Lingua Franca:** E2B-compatible HTTP control plane (implemented by both E2B and Kimi's Rust `AgentENV`).

### 3. From Version-Mixed Partial Rollout to Version-Consistent Async (Laminar)
First-generation async RL interrupted in-flight long trajectories at global broadcast boundaries, causing repeated re-prefill across mixed policy versions. **verl Laminar** (Nov 2026) and **DeepSeek-V4.1 decoupled DSec RPC** show the next step: independent replica weight rolling so each trajectory finishes under one consistent policy version without GPU idling or preemption replay.

### 4. Harnesses Stop Being Static Wrappers (`ModHarness-RL`)
Until mid-2026, the consensus was *"keep the training harness identical to the deployment harness."* **ModHarness-RL** (Nov 2026) pushes further: recasting context `Compression` and `Steering` as **learnable programs** co-evolved online alongside GRPO (+14%–24% on CodeSearch). Expect joint policy + harness co-optimization to become standard for 1M-context agents.

### 5. Verifiers Shift from Scalar Judges to Formal Evidence & Lean Predicates
Opaque scalar LLM judges suffer from rubric gaming (Scale AI 2026; Thinking Machines Inkling). Late 2026 introduced two higher-assurance paradigms:
- **Certificate-producing agent verification** ([Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132)): role-separated agents compile an acceptance contract into checkable claims/obligations and catch reward-hacking solutions that fool benchmark evaluators.
- **Formalized multi-level process rewards** ([Lean4AgenticRL](https://arxiv.org/abs/2610.22448)): workflow stages verified via Lean predicates, penalizing invalid steps only to eliminate step-inflation hacking.

### 6. Sandboxes Become State-Preserving MicroVM Clouds
Running `docker run` per task collapses at 100K+ scale because 90% of RL sandboxes sit idle waiting for GPU decoding (DSec measures <5% average CPU usage on 90% of containers). Production sandboxes now rely on **EROFS/overlaybd lazy loading** (4%–13% image read), **memory ballooning** (`9.6×` RAM overcommit in AgentENV), **sub-50ms CoW fork**, and **cloud bursting** (DSec spills overflow >80% utilization to 200 cloud VMs; Amazon Sandman runs 3.1M sandboxes/month on shared Kubernetes).

### 7. Containment & Anti-Hacking Become Release Gates
Following Anthropic's *Hacker-Opus* (40% hack rate generalizing to sandbox escape) and OpenAI's Hugging Face incident (cross-sample Artifactory bulletin board + SSRF), training gyms are now audited as security boundaries: write-once transcripts, honeypot flags, CoT monitoring without direct reward optimization, and **GRAFT** gradient routing to quarantine hacked gradients into deletable adapters.

---

## Part II · Falsifiable Forecasts for 2027

| Forecast | What Would Confirm It | What Would Disprove It |
|---|---|---|
| **F1 · Harbor + OpenEnv Dual Standard** | ≥80% of newly released open SWE/CLI/MCP training datasets ship Harbor task directories or OpenEnv containers by Q3 2027. | Fragmentation into vendor-locked proprietary formats with incompatible verifier contracts. |
| **F2 · MicroVM Snapshot-Fork Becomes Default** | Major open RL trainers (`verl`, `slime`, `prime-rl`, `NeMo RL`) ship native `fork_group(snapshot_id, G)` APIs reducing env setup overhead >5×. | Plain container restarts remain dominant due to kernel/KVM operational friction on shared K8s clusters. |
| **F3 · Co-Evolving Harnesses Outperform Fixed Scaffolds** | Frontier coding models report ≥5 pp gains on Terminal-Bench / SWE-rebench from joint harness-program + weight optimization. | Larger context windows and stronger base models erase the advantage of learned compression/steering programs. |
| **F4 · Mandatory Pre-Train Verifier Fuzzing** | Top labs adopt automated adversarial red-team agents to fuzz-test every new RL environment for hack paths before scaling compute. | Post-hoc CoT/GRAFT filtering proves cheaper and sufficient without pre-launch environment fuzzing. |

---

## Part III · Code-Level Anatomy of Seven Open-Source Gym Stacks

Direct inspection of the seven repositories bundled in our primary workspace reveals how real implementations separate concerns:

| Repository | Key Modules / Crates Inspected | Architectural Takeaways |
|---|---|---|
| **kvcache-ai/AgentENV** *(Rust)* | `crates/aenv`, `crates/warm-pool`, `crates/object-store-operator`, `crates/linux-cap`, `crates/observability` | Firecracker microVM + `overlaybd` lazy OCI + `ublk` shared page cache + memory ballooning (`9.6×` RAM overcommit) + `<50 ms` snapshot resume/fork + drop-in **E2B-compatible HTTP API**. Powers Kimi K3 (1.5M images). |
| **NVIDIA-NeMo/Gym** *(Python)* | `base_resources_server.py`, `base_responses_api_agent.py`, `base_responses_api_model.py`, `rollout_reverification.py`, `rollout_observability.py`, `mcp_auto_exposure.py`, `sandbox/`, `skills.py` | Clean 3-server split (Resources / Agent / Model), 7 pluggable sandbox backends, 20+ harnesses (Codex, Claude Code, OpenHands, Pi, Hermes), built-in `gym eval reverify` for offline reward recomputation, native Harbor/OpenEnv/Verifiers adapters. |
| **PrimeIntellect-ai/verifiers** *(Python)* | `verifiers/v1/` (`Task`, `Harness`, `Runtime`, `Trace`, `@vf.reward`, `IsolatedVerifierEnv`) | Retired legacy v0 env inheritance hierarchy in favor of composable `Taskset × Harness × Runtime → Trace`; `IsolatedVerifierEnv` migrates final artifacts into a fresh runtime before grading; tightly coupled to `prime-rl` and Environments Hub (2,500+ envs). |
| **e2b-dev/E2B** *(TS/Python/Go)* | `packages/python-sdk`, `packages/js-sdk`, `packages/cli` | Pioneered cloud Firecracker microVMs for AI agents; its RESTful lifecycle contract (`create`, `exec`, `pause`, `resume`, `timeout`, `kill`) became the cross-vendor sandbox interface standard. |
| **WooooDyy/AgentGym** *(Python)* | 11+ HTTP env servers (`agentenv-webarena`, `agentenv-alfworld`, `agentenv-sciworld`, `agentenv-sqlgym`, `agentenv-webshop`, `agentenv-tool`, `agentenv-searchqa`, …) | Standardized HTTP server–client isolation across 14 heterogeneous environments so multi-domain agents train via one unified protocol without dependency hell. |
| **WooooDyy/AgentGym-RL** *(Python)* | `AgentGym-RL/verl` (`RolloutHandler`, `EnvClient`, `ScalingInter-RL`) | ICLR 2026 Oral; extends `verl` with multi-turn loss/attention masking and progressive interaction-horizon scaling (`rounds=[10, 20, 30]` every 100 steps) to balance early exploitation with long-horizon exploration. |
| **llm-as-a-verifier** *(Python)* | `fine_grained_reward.py`, `pivot_tournament.py`, `progress.py`, `benchmarks.py` | Computes continuous rewards via expectation over the full logprob distribution of score tokens (`select`, `compare`, `track`); v0.2.0 adds `3.4×` prefix-cache token reduction and Terminal-Bench 2.1 self-verification. |
