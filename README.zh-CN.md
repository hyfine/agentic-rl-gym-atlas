<p align="center"><a href="README.md">English</a> · <b>简体中文</b></p>

<p align="center">
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh">
    <img src="assets/mark.svg" width="76" height="76" alt="Agentic RL Gym Atlas 标识">
  </a>
</p>

<h1 align="center">智能体强化学习训练环境图谱（Agentic RL Gym Atlas）</h1>

<p align="center">
  <strong>从静态验证器到百万沙箱训练世界：前沿 Agentic RL 训练 Gym 全栈解析、实证对比与 2026 趋势图谱。</strong>
</p>

<p align="center">
  <a href="https://github.com/hyfine/agentic-rl-gym-atlas/actions/workflows/validate.yml"><img src="https://github.com/hyfine/agentic-rl-gym-atlas/actions/workflows/validate.yml/badge.svg" alt="Validate Atlas"></a>
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh"><img src="https://img.shields.io/badge/Web%20Atlas-%E5%9C%A8%E7%BA%BF%E4%BA%A4%E4%BA%92%E5%9B%BE%E8%B0%B1-2ee6b8?style=flat" alt="在线交互式图谱"></a>
  <a href="data/sources.json"><img src="https://img.shields.io/badge/%E4%B8%80%E6%89%8B%E6%9D%A5%E6%BA%90-342%20%E7%AF%87%E7%B2%BE%E9%80%89-58b4ff?style=flat" alt="342 篇精选一手来源"></a>
  <a href="EVIDENCE.md"><img src="https://img.shields.io/badge/%E6%A3%80%E7%B4%A2%E6%88%AA%E8%87%B3-2026--12--14-f5b041?style=flat" alt="检索截至 2026-12-14"></a>
  <a href=".github/skills/atlas-maintain/SKILL.md"><img src="https://img.shields.io/badge/AI%20Skill-atlas--maintain-b18cff?style=flat" alt="AI 自动更新 Skill"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT%20%2F%20CC--BY--4.0-9be564?style=flat" alt="License MIT / CC-BY-4.0"></a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh"><b>交互式 Web 图谱（中文版）→</b></a> ·
  <a href="survey/Agentic_RL_Gym_Implementation_Guide.md">完整中文实现方案详解</a> ·
  <a href="survey/Agentic_RL_Gym_Sources.xlsx">下载 Excel 工作簿（342 条来源）</a> ·
  <a href="docs/guide.zh-CN.md">15 分钟架构精要</a> ·
  <a href="docs/frontier-trends.zh-CN.md">2026–2027 趋势研判</a> ·
  <a href="#ai-%E8%87%AA%E5%8A%A8%E6%97%A5%E5%B8%B8%E6%9B%B4%E6%96%B0%E4%B8%8E%E9%87%8D%E6%9E%84-skillatlas-maintain">AI 自动更新 Skill</a>
</p>

<p align="center">
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh">
    <img src="assets/rollout-pulse.gif" alt="异步 Agentic RL Gym 实时动态数据流：任务供给 -> 沙箱 Fork -> Harness + TITO 网关 -> 隔离验证器 -> 异步训练与 RDMA 权重同步">
  </a>
</p>

> **用一条实证不等式概括核心结论：** 跨越模型尺寸、任务领域与 PPO/GRPO 算法，Agentic RL 的数据缩放指数严格排序为 **$\alpha_{\text{environment}} > \alpha_{\text{task}} > \alpha_{\text{trajectory}}$**（[arXiv:2610.23946](https://arxiv.org/abs/2610.23946)）。第一代推理 RL（RLVR）中的“环境”只是无状态答案比对函数；而在前沿 **Agentic RL** 中，Gym 演进为承载数十万并发 microVM 沙箱、经 TITO 网关无损捕获真实 harness 轨迹、在隔离副本中执行验证并持续防御 reward hacking 的**世界引擎**。

---

## 按阅读时间选择入口

| 时间预算 | 推荐路径 | 你将获得 |
|---|---|---|
| **3 分钟** | [**交互式 Rollout 模拟器**](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#overview) + [2026 Q4 前沿手记](#2026-q4-前沿手记1012-月) | 切换同步 / Partial Rollout / Laminar 版本一致 / Windowed FIFO，直观理解异步调度与截至 **2026-12-14** 的最新突破。 |
| **15 分钟** | [**15 分钟中文架构精要**](docs/guide.zh-CN.md) · [**架构与生命周期图版**](#五层解耦参考架构) | 掌握五层解耦架构、TITO 网关、microVM 快照分叉、Verifier 谱系与 Reward Hacking 纵深防御。 |
| **45 分钟** | [**家族树 · 泳道图 · 时间轨迹**](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#atlas) + [**趋势与代码拆解**](docs/frontier-trends.zh-CN.md) | 横向对比 12 家前沿基模团队、13 个开源 RL 框架、28 套沙箱基础设施、41 个领域环境与 7 个核心开源仓库源码结构。 |
| **系统精读** | [**《前沿 Agentic RL 训练环境实现方案详解》**](survey/Agentic_RL_Gym_Implementation_Guide.md) + [**342 条来源检索库**](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#library) | 12 章完整工程蓝图、14 个核心公式、上线检查清单与可检索证据库（[CSV](data/sources.csv) / [Excel](survey/Agentic_RL_Gym_Sources.xlsx)）。 |

---

## 2026 Q4 前沿手记（10–12 月）

精选截至 **`2026-12-14`** 真正改写 Gym 设计范式的最新进展（`S310–S342` 共 33 条 Q4 增补，拒绝纯刷榜噪音），完整口径与变更日志见 [EVIDENCE.md](EVIDENCE.md) 与 [CHANGELOG.md](CHANGELOG.md)。

| 日期 | 前沿进展 | 对 Gym 架构的核心意义 |
|---|---|---|
| **2026-12-14** | [**OpenSandbox v1.3.1**](https://github.com/alibaba/OpenSandbox/releases/tag/release-1.3.1) | 在线 `RootfsOnly` 预刷新将 4 GiB 沙箱暂停刷盘从 **`19.8 s` → `1.0 ms`**，叠加分层 `Diff` 内存转储与 `overlaybd-ublkd` 宿主机重启活体恢复（`18.4K` stars）。 |
| **2026-12-10** | [**OpenEnv v1.0.0**](https://github.com/meta-pytorch/OpenEnv/releases/tag/v1.0.0) | Meta / Hugging Face 开源环境协议迈入首个严格 SemVer 1.0 稳定版（`INVARIANTS.md`），打通 `openenv harbor build-images` 至 OCI / Kaniko / `cr.hf.co`。 |
| **2026-12-10** | [**Tree-MSA（MiniMax）**](https://arxiv.org/abs/2612.16864) | 将分叉多轮轨迹打包为块对齐前缀树，兼容上下文并行（CP）与稀疏块注意力；节省 **`25%–83%`** 训练 token，1M 上下文 MiniMax-M4 后训练单步提速 **`1.4×–2.5×`**。 |
| **2026-12-09** | [**Yucca（CXL 跨节点沙箱扇出）**](https://arxiv.org/abs/2612.14394) | 利用 CXL 2.0 共享内存池突破单机 fork 天花板：跨节点远端 fork 仅 **`40–90 ms`**（比 E2B+DFS 快 `12.1–243.9×`，8 类负载几何平均端到端提速 **`4.69×`**）。 |
| **2026-12-08** | [**Uvac**（`+43%` 零 OOM）](https://arxiv.org/abs/2612.13915) & [**SandWeaver**（`+34%/$`）](https://arxiv.org/abs/2612.11230) | **Uvac**（Stanford）按预测内存曲线混部装箱（零 OOM Kill）；**SandWeaver** 解耦延迟敏感交互执行与可延迟验证测试（单位美元吞吐较 AgentENV `+34%`、较 K8s VPA `+78%`）。 |
| **2026-12-08** | [**OfficeRL**](https://arxiv.org/abs/2612.13448) | 首个开源 Word/Excel/PowerPoint 跨应用可验证办公编辑 Gym（**675 条可执行 OOXML 规则**）；OfficeRL-9B 全面超越 35B-A3B（PPT-Eval `+20.0 pp`、SpreadsheetBench `+18.8 pp`）。 |
| **2026-12-07** | [**MiniMax-M4（MSynth + MOPD + Forge）**](https://arxiv.org/abs/2612.11484) | 2.74T MoE（1M 上下文）披露 *scale-out-then-scale-in* RL 体系：**MSynth** 自动任务合成 + 多集群专精 RL → **MOPD** 收敛 + `MFlashKV` SSD KV 卸载。 |
| **2026-12-07** | [**不完美验证器易感性**](https://arxiv.org/abs/2612.10167) & [**TMin**](https://arxiv.org/abs/2612.04874) | 有偏 verifier 在权重中留下干净 SFT 无法消除的潜伏*易感性*（精度相同模型 `0%` vs `100%` 崩塌）；**TMin**（4 张工作站 GPU）证实纯 verifier 终端 RL 加剧作弊，需叠加反作弊裁判或 rubric。 |
| **2026-12-05** | [**verifiers v0.5.0–v0.5.1**](https://github.com/PrimeIntellect-ai/verifiers/releases/tag/v0.5.0) | 在单次网络暂停内将工具服务器 VM 与 rollout 沙箱联合内存快照恢复，并支持运行期热引导（`Agent.start` / `ModelRoute` / `Task.nudge`）与增量轨迹流。 |
| **2026-12-03** | [**verl v0.10.0**](https://github.com/verl-project/verl/releases/tag/v0.10.0) & [**Laminar**](https://verl-project.github.io/posts/2026-11-20-laminar/) | 统一训练侧量化导出（`FP8/MXFP8/MXFP4/NVFP4`）——Blackwell 逐 token NVFP4 QAT 将 `k3_kl` 从 **`0.060` → `0.0033`**——并落地 Score Centering 与 Laminar 版本一致异步 rollout。 |
| **2026-12-01** | [**Gemini 4 后训练一线披露（Carbon / Neon / Antigravity）**](https://www.youtube.com/watch?v=RxhG9QCs7bI) | DeepMind 后训练 VP Melvin Johnson 披露 **10 万工程师 Antigravity** 生产 Harness 同步训练、**可合并性（mergeability）与限时裁判**、RL 探索自校准、**Gemini Decisions** 多模态打分器及 [Carbon `/swarm`](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) 并行隔离工作区 + 对抗验证器。 |
| **2026-11-25** | [**Agent-as-a-Verifier**](https://arxiv.org/abs/2611.34132) & [**ModHarness-RL**](https://arxiv.org/abs/2611.18533) | **Agent-as-a-Verifier** 以可审计 **claim-obligation-certificate** 协议替代标量打分；**ModHarness-RL** 与 [**SearchEvo**](https://arxiv.org/abs/2612.15230) 将 Harness 变为可演化程序。 |
| **2026-10-08–29** | [**数据缩放律**](https://arxiv.org/abs/2610.23946) · [**DeepSeek-V4.1 DSec**](https://arxiv.org/abs/2609.22978) · [**Amazon Sandman**](https://arxiv.org/abs/2610.39711) | 定量确立 **$\alpha_{\text{env}} > \alpha_{\text{task}} > \alpha_{\text{traj}}$**；DSec V4.1 零重放 RPC + 200 云 VM 溢出（TB2.1 `90.6%`）；Sandman 共享 K8s 单月创建 **310 万**沙箱。 |

---

## 全景图谱：架构图 · 流程图 · 家族树 · 泳道图 · 时间轨迹

以下所有矢量图版均可在 [**交互式 Web 图谱**](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh) 中点击全屏放大、检索与双语对照。

### 五层解耦参考架构

[![前沿 Agentic RL 训练 Gym 五层解耦参考架构](assets/architecture-5layer.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#architecture)

前沿团队的训练 Gym 已收敛为**五层独立扩缩架构 + 纵贯全链的安全治理层**：
1. **任务与环境供给层**：真实挖掘 + 程序化合成（`MSynth`、`OfficeRL`）+ 分层 EROFS/overlaybd 镜像仓库，统一封装为 `Harbor 0.28` / `OpenEnv 1.0` 任务包。
2. **Rollout 与 TITO 网关层**：PD 分离推理池（vLLM / SGLang）+ OpenAI 兼容网关无损捕获精确 token ID、logprob 与策略版本号（`Laminar`、`Tree-MSA`、`CARAT`）。
3. **沙箱与工具执行层**：五级隔离（FnCall → 容器 → gVisor → Firecracker microVM → 完整 VM）+ `1.0 ms` 暂停刷盘（`OpenSandbox 1.3`）、`<50 ms` 本地分叉（`AgentENV`）、`40–90 ms` CXL 跨节点分叉（`Yucca`）与负载感知调度（`SandWeaver`、`Uvac`）。
4. **隔离验证器与奖励层**：确定性测试 / DB 终态 / OOXML 规则 / Lean 谓词优先，Rubric 与证据证书 Agent 验证器兜底，强制在干净隔离副本中评分并审计验证器潜伏易感性。
5. **策略训练与权重同步层**：环境 token 掩码置零的 GRPO / CISPO / 解耦 PPO + MoE 路由回放（R3 / Keep Routing）+ **Score Centering** + NVFP4 QAT 量化一致性（`verl 0.10`）+ 秒级 RDMA / Delta 权重同步。

---

### 双轨接口流程图与沙箱生命周期

[![双轨接口流程图与沙箱生命周期状态机](assets/rollout-lifecycle.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#architecture)

---

### 六大支柱技术家族树

[![Agentic RL Gym 六大支柱技术家族树（2016–2026.12）](assets/family-tree.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#atlas)

---

### 12 家前沿基模团队演进泳道图（2025 Q1 → 2026 Q4）

[![12 家前沿基模团队 Agentic RL Gym 演进泳道图](assets/swimlanes-labs.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#atlas)

| 前沿团队 | 公开环境 / 沙箱规模 | 代表 Rollout 与算法 | 代表沙箱与 Verifier |
|---|---|---|---|
| **DeepSeek** | 1,800+ 合成环境；**DSec 38 万并发**；>5K/s | V4 token WAL + V4.1 零重放 RPC；Keep Routing；OPD | **DSec**（4 后端 + 3FS EROFS）；GRM/SPCT |
| **Qwen / Alibaba** | **2 万并行**（Coder）；**80 万任务**（Next） | ROLL Flash、RollPacker、RollArt（OSDI'26）、R3 | **ROCK**、**MegaFlow**、**OpenSandbox 1.3**（`1.0ms` 刷盘） |
| **MiniMax** | **10 万+ 真实脚手架**；**MSynth**（M4, 1M ctx） | **Forge**、Windowed FIFO、**Tree-MSA**（`1.4–2.5×`）、CISPO、MOPD | Agent 自动建多语言 Docker；三层 AppDev Verifier |
| **Xiaomi MiMo** | **10 万 GitHub 任务**；1 万 K8s Pod | Seamless Rollout（GPU 空闲 `69.3%→27.7%`）、R3、MOPD | 难度分级测试奖励；视频 WebDev 验证器 |
| **Kimi / Moonshot** | **150 万镜像**；1 万+ K8s；百万 token RL | Partial rollout + 外部 KV 池 + PARL（4.5×） | **AgentENV**（`<50ms` fork、`9.6×` 内存超配）；自批改 rubric |
| **GLM / Zhipu** | 数千 Harbor 环境；1M 上下文（GLM-5.4） | **slime** & **Miles 0.2**（TorchTitan、Score Centering）；Entropulse | 容器 + 数千虚拟桌面（ComputerRL） |
| **ByteDance Seed** | 4,723 Multi-SWE-RL；一体化 GUI | **verl v0.10**（NVFP4 QAT `0.0033` KL）、**Laminar**、DAPO | **SandboxFusion**（20+ 语言）；UI-TARS-2 VLM 验证器 |
| **OpenAI** | 云端 Codex 沙箱；ExploitGym | CoT 监控；离线工具模拟器回放 | 完整 Grader 规范（托管 RFT 退潮）；蜜罐 flag |
| **Anthropic** | 80 环境 Hacker-Opus；Managed Agents | **GRAFT** 梯度隔离路由；inoculation prompting | 分层 containment（gVisor / Seatbelt / VM）；MCP |
| **Google DeepMind** | **10 万工程师 Antigravity**；Genie 3 + SIMA 2；Kaggle 1K–10K | **llm-d** 协同时间片；探索自校准；`/swarm` | **Borg/K8s Agent Sandbox** GA；可合并性与对抗验证器；**Gemini Decisions** |
| **xAI Grok** | 数十万级任务 | 预训练规模 Colossus RL；数小时异步任务 | 原生 Grok Bot harness；SWE + 内核 + CAD 环境 |
| **Meta MSL** | 3.5 万 CWM 仓库；OpenEnv 联盟 | **TitanRL**（Monarch/TorchStore）+ Miles GRPO | **OpenEnv v1.0.0**（SemVer + OCI/Kaniko）；多 harness |

---

### 五阶段时间轨迹与季度研究增速

[![Agentic RL Gym 五阶段演进时间轨迹与 342 条文献季度增速](assets/timeline-trajectory.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#atlas)

---

## 七大开源 Gym 核心仓库一手源码拆解

除 342 篇论文、技术报告、开源 Release 与博客外，本图谱对七个代表性开源 Gym 仓库进行了模块级代码解剖（详见 [`docs/frontier-trends.zh-CN.md`](docs/frontier-trends.zh-CN.md#第三部分--七大开源-gym-核心仓库源码解剖)）：

| 开源仓库 | 技术栈定位 | 核心工程范式 |
|---|---|---|
| [**kvcache-ai/AgentENV**](https://github.com/kvcache-ai/AgentENV) | Rust microVM 沙箱 | Firecracker + `overlaybd` 懒加载 + `ublk` + `warm-pool` + `<50ms` 写时复制 fork + E2B 兼容 HTTP API（`~3.8K` stars） |
| [**NVIDIA-NeMo/Gym**](https://github.com/NVIDIA-NeMo/Gym) | 三服务解耦 Gym Hub | `resources_server` / `responses_api_agent` / `responses_api_model` 解耦 + `rollout_reverification` + 7 种沙箱后端 |
| [**PrimeIntellect-ai/verifiers**](https://github.com/PrimeIntellect-ai/verifiers) | Taskset × Harness → Trace | 精简 `v1` 抽象 + `v0.5` 工具 VM/沙箱联合内存快照与热引导，驱动 2,500+ 社区环境（`~4.9K` stars） |
| [**e2b-dev/E2B**](https://github.com/e2b-dev/E2B) | 云端 microVM API | Firecracker 云沙箱 + JS/Python SDK，其 HTTP 控制契约成为跨厂商沙箱通用协议（`~15.2K` stars） |
| [**WooooDyy/AgentGym**](https://github.com/WooooDyy/AgentGym) & [**AgentGym-RL**](https://github.com/WooooDyy/AgentGym-RL) | 14 环境 HTTP + RL | 14 个独立 HTTP 环境服务 + 扩展 verl 的 `ScalingInter-RL` 渐进交互轮数扩展（`[10, 20, 30]` 轮） |
| [**llm-as-a-verifier**](https://github.com/llm-as-a-verifier/llm-as-a-verifier) | Logprob 细粒度裁判 | 对完整评分 token logprob 分布求期望 + `pivot_tournament` + `3.4×` 前缀缓存省 token（`~3.4K` stars） |

---

## AI 自动日常更新与重构 Skill（`atlas-maintain`）

本仓库内置开箱即用的 **AI 自动维护 Skill**：[`.github/skills/atlas-maintain/SKILL.md`](.github/skills/atlas-maintain/SKILL.md)（含字段规范 [`references/source-schema.md`](.github/skills/atlas-maintain/references/source-schema.md)），以后每次只需唤醒该 Skill，AI 即可全自动完成前沿检索、数据更新、图版重绘、全局重构与完整性校验。

### Skill 自动执行流程
1. **读取当前基线**：检查 `data/atlas-meta.json` 中的 `cutoff_date` 与 16 个 `watched_repos`。
2. **三路实时检索**（严格锁定 `cutoff_date` 之后的新进展）：
   - **arXiv API**（`export.arxiv.org/api/query`）拉取最新论文完整元数据与摘要，杜绝幻觉；
   - **GitHub Releases API**（`gh api`）巡检全部重点开源仓库的最新 Release 与星标；
   - **Web 检索**覆盖 12 家前沿实验室最新技术报告与工程博客。
3. **去重入库与文档同步**：经 `scripts/add_source.py` 自动按 URL/arXiv ID 去重并分配 `S###` 编号，同步更新 `data/tables.json`、完整中文指南、`docs/*`、双语 `README`、`EVIDENCE.md`、`CITATION.cff` 与 `CHANGELOG.md`。
4. **一键重构建派生资产**：幂等运行 `python3 scripts/export_data.py` 与 `python3 scripts/generate_visuals.py`，自动刷新 CSV、12 表 Excel（含结构化表格范围扩展）、Web 章节 JSON、7 张矢量 SVG 与动态 GIF。
5. **六维全局审视与 Refactor**：核查路径可移植性、SSOT 一致性、Web Atlas 交互与中文输入法体验、中英双语对等、图版可读性与 GitHub CI/社区规范，按需精准重构。
6. **自动化门禁校验与推送**：运行 `python3 -m py_compile scripts/*.py`、`node scripts/check.mjs` 与 `node scripts/check.mjs --check-urls --frontier-only`，全部通过后自动执行 `git commit` 并 `git push` 推送至远端仓库。

### 下次如何使用

#### 方式一 · GitHub Copilot CLI / VS Code Copilot（仓库内自动发现）
因为 Skill 位于标准路径 `.github/skills/atlas-maintain/SKILL.md`，打开本仓库后 Copilot 会自动识别。直接对 AI 说：

```text
请使用 atlas-maintain skill 对本仓库执行一次日常前沿更新与全局审视 refactor。
```

#### 方式二 · 全局安装（任意目录随时调用）
将仓库内 Skill 软链至个人 Copilot 或 Claude Code Skill 目录：

```bash
# GitHub Copilot CLI / VS Code
mkdir -p ~/.copilot/skills
ln -sfn "$(pwd)/.github/skills/atlas-maintain" ~/.copilot/skills/agentic-rl-gym-atlas-maintain

# Claude Code / Codex
mkdir -p ~/.claude/skills
ln -sfn "$(pwd)/.github/skills/atlas-maintain" ~/.claude/skills/agentic-rl-gym-atlas-maintain
```

#### 方式三 · 其他 AI 编程工具（Cursor / Windsurf / OpenCode / Codex）
直接让 AI 读取 Skill 文件并按 7 步 SOP 执行：

```text
请先阅读 .github/skills/atlas-maintain/SKILL.md，并严格按其中 7 步工作流全网检索最新论文与开源仓库、更新图谱数据与文档、做全局审视 refactor，并跑完所有校验命令。
```

---

## 仓库目录与本地构建 / 校验

```text
agentic-rl-gym-atlas/
├── index.html                  # 离线优先交互式双语 Web 图谱（EN / 中文）
├── README.md / README.zh-CN.md # 中英双语 GitHub 主页
├── CHANGELOG.md / EVIDENCE.md  # 版本变更日志与一手证据分层口径
├── .github/
│   ├── skills/atlas-maintain/  # AI 自动日常更新与重构 Skill
│   ├── workflows/              # CI 校验 (validate.yml) + GitHub Pages 自动部署 (pages.yml)
│   └── ISSUE_TEMPLATE/         # 结构化论文提交与缺陷反馈模板
├── assets/                     # 动态 GIF、7 张出版级矢量 SVG、app.mjs 与 style.css
├── data/                       # 仓库内 SSOT：atlas-meta.json、sources.json/csv、tables.json、guide-sections.json
├── docs/                       # 双语 15 分钟精要、2026–2027 趋势研判与术语表
├── survey/                     # 完整中文实现方案详解与 12 表 Excel 工作簿
└── scripts/                    # add_source.py、export_data.py、generate_visuals.py、check.mjs
```

```bash
# 1. 新增来源并一键重建 CSV / Excel / JSON / 全部图版（完全自包含、无外部路径依赖）
python3 scripts/add_source.py --json-file new_sources.json --rebuild
# 或编辑 data/sources.json / data/tables.json 后手动重建：
python3 scripts/export_data.py && python3 scripts/generate_visuals.py

# 2. 校验数据结构、SSOT 一致性、零本机路径、Skill 规范与本地链接
node scripts/check.mjs
# 可选：联网核验新增前沿来源的外链可用性
node scripts/check.mjs --check-urls --frontier-only

# 3. 本地离线预览交互式双语 Web 图谱（零外部构建依赖）
python3 -m http.server 8080
# 浏览器打开 http://localhost:8080/?lang=zh
```

---

## 证据边界、变更日志、引用与许可

- **证据与口径**：[EVIDENCE.md](EVIDENCE.md)（检索截至 `2026-12-14`，共 `342` 条一手来源，严格区分一手论文/官博与二手报道）。
- **变更日志**：[CHANGELOG.md](CHANGELOG.md) · **贡献指南**：[CONTRIBUTING.md](CONTRIBUTING.md) · **引用信息**：[CITATION.cff](CITATION.cff) · **开源协议**：[MIT（代码与数据）/ CC-BY-4.0（文本与图版）](LICENSE)。
