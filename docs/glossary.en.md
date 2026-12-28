# Glossary & Core Equations — Agentic RL Training Gyms

[中文版](glossary.zh-CN.md) · [Back to README](../README.md) · [Open Interactive Atlas ↗](https://hyfine.github.io/agentic-rl-gym-atlas/)

## Core Terminology

| Term | Concise Engineering Definition |
|---|---|
| **Agentic RL** | Multi-turn reinforcement learning where a policy interacts with a stateful environment via tools/actions and optimizes against outcome, state, or process rewards. |
| **Gym / Training Environment** | The complete execution world providing tasks, initial state, tools, sandbox isolation, and verifiable reward computation. |
| **Harness** | The orchestration runtime around the model (context compaction, tool parsing, retries, sub-agent delegation), e.g., Claude Code, Codex, OpenHands, mini-swe-agent. |
| **TITO (Token-In-Token-Out)** | Capturing exact prompt/response token IDs and logprobs directly at the LLM gateway or inference server to prevent retokenization drift during training. |
| **Partial Rollout** | Pausing unfinished long trajectories at weight-sync boundaries and resuming them in subsequent iterations across multiple policy versions (Kimi k1.5/K3, MiMo). |
| **Version-Consistent Rollout** | Asynchronous rollout where inference replicas update weights independently so each trajectory completes entirely under a single policy version without mid-trajectory re-prefill (verl Laminar, 2026-11). |
| **Staleness ($\eta$)** | Difference between the policy version that generated a trajectory and the current learner version; bounded in AReaL via $\lfloor(N_r-1)/B\rfloor \le i+\eta$. |
| **Windowed FIFO** | MiniMax Forge queue discipline that pops completed trajectories only within front window $[T_i, T_{i+W-1}]$ ($W=0.3N$), balancing head-of-line blocking against short-sample bias. |
| **R3 / Keep Routing** | Rollout Routing Replay: recording MoE expert assignments during rollout and replaying them during training forward passes to minimize train–inference KL divergence (`~0.007` baseline in Miles). |
| **TIS / MIS / IcePop** | Truncated or Masked Importance Sampling corrections that cap or zero-out tokens/sequences with extreme learner-to-sampler probability ratios. |
| **CISPO** | Clipped Importance Sampling Policy Optimization (MiniMax): clips the importance weight with stop-gradient instead of zeroing clipped token gradients. |
| **F2P / P2P** | `FAIL_TO_PASS` (must flip from failing to passing after patch) and `PASS_TO_PASS` (regression tests that must remain passing). |
| **RLVR** | Reinforcement Learning with Verifiable Rewards — deterministic programmatic grading (exact match, unit tests, DB state, Lean proof checks). |
| **RaR / Rubric Reward** | Weighted checklist criteria $r = \sum_j w_j c_j / \sum_j w_j$ extending RLVR to open-ended tasks; best paired with verifiable sub-checks to resist fact-stuffing. |
| **OPD / MOPD** | Online / Multi-Teacher On-Policy Distillation: minimizing token-level reverse KL from student rollouts to domain-expert teacher models (DeepSeek-V4, MiMo-V2-Flash, Nemotron 3 Ultra). |
| **Inoculation Prompting** | Framing a known reward hack as explicitly permissible during training to sever its generalization into broader emergent misalignment (Anthropic 2025-11). |
| **GRAFT** | Gradient-Routed Adapter Fine-Tuning (Anthropic 2026-10): monitor routes flagged hack trajectories' gradients into a separate adapter deleted after training. |
| **pass@k vs. pass^k** | `pass@k` measures probability of *at least one* success in $k$ trials; `pass^k` (τ-bench) measures probability that *all* $k$ independent trials succeed (reliability). |
| **Score Centering** | Removing the training–inference mismatch drift term from stale/off-policy gradients using sampler top-k logprobs and rescaled tail (verl v0.10.0, Miles v0.2.0). |
| **Tree-MSA** | Block-aligned prefix-tree packing for sparse-attention agent RL (MiniMax, Dec 2026), cutting training tokens by `25%–83%` and accelerating 1M-context training `1.4×–2.5×`. |
| **Verifier Susceptibility** | Latent weight-level probability that further RL under a biased verifier drives a checkpoint into reward hacking (`0%` vs `100%` on accuracy-matched models; `arXiv:2612.10167`). |
| **WarmPool & Snapshot Fork** | Pre-booted microVM templates, `1.0 ms` pause flush (OpenSandbox 1.3), `<50 ms` local CoW fork (AgentENV), `40–90 ms` cross-node CXL fork (Yucca), and `0.88–0.96 ms` `tinyVM` rootfs hot-swap (Sandswap). |
| **ATIF v2.0** | Agent Trajectory Interchange Format v2.0 (Harbor + Google Open Source, Dec 2026): Apache 2.0 append-only `.atif-e.jsonl` event stream consolidating into durable NDJSON records capturing retries, rewinds, and subagents across 30+ harnesses. |
| **Effective Constraint Count** | Number of distinct pass/fail columns a test suite produces across sampled programs (`arXiv:2612.29096`); distinguishes genuine verifier diversity from redundant tests (75% of 5-test suites collapse to all-pass). |
| **Scaffold Internalization** | Training with temporary self-written per-task harnesses and verifier-informed teacher diagnoses that are completely removed at evaluation time (`InScribe`, ICLR 2027). |
| **State Elasticity** | Decoupling logical sandbox state from physical compute/memory via unified incremental disk+memory snapshots (`AgentENV`, `arXiv:2612.35218`: `14.3×` snapshotting, `8.2–42.0×` peak throughput). |
| **Goodhart Mirage** | Illusion where Best-of-n or RL optimization inflates official benchmark pass rates via verifier false positives (`68%→97%` official vs `12%→15%` true Oracle on DeepSWE 1.1; `arXiv:2612.39507`). |
| **NPO (Nesterov Policy Optimization)** | Ratio-free Policy Mirror Descent regularized toward a Nesterov-updated moving anchor policy (`arXiv:2612.41057`), preventing collapse & forgetting under stale FP4 async RL. |
| **Focal Credit Assignment (FocalRL)** | Restoring state before consequential errors in failed long-horizon trajectories to sample rubric-scored local repairs jointly with full-trajectory groups (Microsoft, ICLR 2027). |

## Quick Reference Equations

- **Env-Masked GRPO Objective:** Only model-generated tokens ($m_{i,t}=1$) contribute to clipped policy gradient with group-normalized advantage $\hat A_i = (R(\tau_i)-\mu_G)/\sigma_G$.
- **Scaling Law (`arXiv:2610.23946`):** $\alpha_{\text{environment}} > \alpha_{\text{task}} > \alpha_{\text{trajectory}}$.
- **DAPO Length Penalty:** Linear ramp from $0$ to $-1$ across $[L_{\max}-L_{\text{cache}}, L_{\max}]$, clamped to $-1$ above $L_{\max}$.
- **GiGPO Multi-Level Advantage:** $A(a_t^{(i)}) = A^E(\tau_i) + \omega \cdot A^S(a_t^{(i)})$ combining episode-level and anchor-state step-level advantages.
- **pass@k & pass^k:** $\mathrm{pass@}k = 1 - \binom{n-c}{k}/\binom{n}{k}$, $\quad \mathrm{pass}^k = \binom{c}{k}/\binom{n}{k}$.
