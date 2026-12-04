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
  <a href="https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh"><b>交互式 Web 图谱（中文版）→</b></a> ·
  <a href="survey/Agentic_RL_Gym_Implementation_Guide.md">完整中文实现方案详解</a> ·
  <a href="survey/Agentic_RL_Gym_Sources.xlsx">下载 Excel 工作簿（321 条来源）</a> ·
  <a href="docs/guide.zh-CN.md">15 分钟架构精要</a> ·
  <a href="docs/frontier-trends.zh-CN.md">2026–2027 趋势研判</a>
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
| **3 分钟** | [**交互式 Rollout 模拟器**](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#overview) + [2026 Q4 前沿手记](#2026-q4-前沿手记1012-月) | 切换同步 / Partial Rollout / Laminar 版本一致 / Windowed FIFO，直观理解异步调度与 2026 年底最新变化。 |
| **15 分钟** | [**15 分钟中文架构精要**](docs/guide.zh-CN.md) · [**架构与生命周期图版**](#五层解耦参考架构) | 掌握五层解耦架构、TITO 网关、microVM 快照分叉、Verifier 谱系与 Reward Hacking 纵深防御。 |
| **45 分钟** | [**家族树 · 泳道图 · 时间轨迹**](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#atlas) + [**趋势与代码拆解**](docs/frontier-trends.zh-CN.md) | 横向对比 12 家前沿基模团队、13 个开源 RL 框架、24 套沙箱基础设施与 7 个核心开源仓库源码结构。 |
| **系统精读** | [**《前沿 Agentic RL 训练环境实现方案详解》**](survey/Agentic_RL_Gym_Implementation_Guide.md) + [**321 条来源检索库**](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#library) | 12 章完整工程蓝图、14 个核心公式、上线检查清单与可检索证据库（[CSV](data/sources.csv) / [Excel](survey/Agentic_RL_Gym_Sources.xlsx)）。 |

---

## 2026 Q4 前沿手记（10–12 月）

精选 2026 年 10 月下旬至 12 月 4 日真正改写 Gym 设计范式的最新进展（非榜单刷分汇总），完整来源与核查标准见 [EVIDENCE.md](EVIDENCE.md)。

| 日期 | 前沿进展 | 对 Gym 架构的核心意义 |
|---|---|---|
| **2026-11-25** | [**Agent-as-a-Verifier**](https://arxiv.org/abs/2611.34132) | 用受形式化方法启发的 **claim-obligation-certificate** 角色分离协议替代不透明标量打分；在 Terminal-Bench 2.1、FrontierMath 与 CyberGym 刷新精度，并检出欺骗基准评估器的 reward hack 解法。 |
| **2026-11-20** | [**verl Laminar**](https://verl-project.github.io/posts/2026-11-20-laminar/) | 首个同时支持**高效版本一致 rollout**与版本混合 partial rollout 的开源框架——单条长轨迹在同一策略版本下跑完，消除全局权重同步打断与重复 prefill。 |
| **2026-11-20** | [**SiliconGym**](https://arxiv.org/abs/2611.25658) | 面向硬件 EDA（Yosys/OpenSTA + 商业 Genus）的跨工具链 RL Gym；流式奖励分发将端到端耗时降低 **21.9%**，单样本等待从 `6.09 s` 降至 `0.17 s`。 |
| **2026-11-18** | [**ModHarness-RL**](https://arxiv.org/abs/2611.18533) | 打破“固定 harness”范式，将上下文压缩（`Compression`）与策略引导（`Steering`）建模为可演化程序，在 GRPO 在线训练中与模型协同优化（CodeSearch **+14%–24%**）。 |
| **2026-11-18** | [**开源 Gym 收敛与托管 RFT 退潮**](https://www.aievals.co/learn/rl-environments/rl-gyms-compared) | OpenAI 停列 RFT/graders、Fireworks 下线托管 RFT；开源自托管生态高度收敛至 **Harbor 0.26**、**OpenEnv 0.13**、**NeMo Gym 0.7**（7 种沙箱、20+ harness）与 **Prime Environments Hub**（**2,500+ 环境**、400+ 贡献者）。 |
| **2026-10-29** | [**Amazon Sandman**](https://arxiv.org/abs/2610.39711) | 共享 Kubernetes 生产级 RL 沙箱服务：将轻量守护进程挂载进未修改任务镜像；压测 **11,858 并发沙箱**，单月 4 次 SWE-bench Verified 训练创建 **310 万**沙箱。 |
| **2026-10-22** | [**Lean4AgenticRL**](https://arxiv.org/abs/2610.22448) | 将工作流阶段与工具调用编译为 **Lean 谓词**提供可形式化验证的多级过程奖励，仅惩罚无效步数防止刷步作弊；LAR-27B 在 Terminal-Bench 2.1 达 **77.3%**。 |
| **2026-10-17** | [**DeepSeek-V4.1 + 全解耦 DSec**](https://arxiv.org/abs/2609.22978) | GPU 训练器经异步 RPC 对接 DSec 托管的 worker 容器与沙箱（GPU 抢占**零重放**直连恢复），超过 80% 负载向 200 台云 VM 溢出；Terminal-Bench 2.1 开源最高 **90.6%**。 |
| **2026-10-08** | [**Agentic RL 数据缩放律**](https://arxiv.org/abs/2610.23946) | 跨模型尺寸、领域及 PPO/GRPO 验证 **$\alpha_{\text{env}} > \alpha_{\text{task}} > \alpha_{\text{traj}}$**，为“环境多样性是第一杠杆”提供定量定律。 |

---

## 全景图谱：架构图 · 流程图 · 家族树 · 泳道图 · 时间轨迹

以下所有矢量图版均可在 [**交互式 Web 图谱**](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh) 中点击检索、切换视角与双语对照。

### 五层解耦参考架构

[![前沿 Agentic RL 训练 Gym 五层解耦参考架构](assets/architecture-5layer.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#architecture)

前沿团队的训练 Gym 已收敛为**五层独立扩缩架构 + 纵贯全链的安全治理层**：
1. **任务与环境供给层**：真实挖掘 + 程序化合成 + 分层 EROFS/overlaybd 镜像仓库，统一封装为 Harbor / OpenEnv 任务包。
2. **Rollout 与 TITO 网关层**：PD 分离推理池（vLLM / SGLang）+ OpenAI 兼容网关无损捕获精确 token ID、logprob 与策略版本号。
3. **沙箱与工具执行层**：五级隔离（FnCall → 容器 → gVisor → Firecracker microVM → 完整 VM）+ `<50 ms` 快照分叉与抢占恢复。
4. **隔离验证器与奖励层**：确定性测试 / DB 终态 / Lean 谓词优先，Rubric 与证据证书 Agent 验证器兜底，强制在干净隔离副本中评分。
5. **策略训练与权重同步层**：环境 token 掩码置零的 GRPO / CISPO / 解耦 PPO + MoE 路由回放（R3 / Keep Routing）+ 秒级 RDMA / Delta 权重同步。

---

### 双轨接口流程图与沙箱生命周期

[![双轨接口流程图与沙箱生命周期状态机](assets/rollout-lifecycle.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#architecture)

---

### 六大支柱技术家族树

[![Agentic RL Gym 六大支柱技术家族树（2016–2026.12）](assets/family-tree.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#atlas)

---

### 12 家前沿基模团队演进泳道图（2025 Q1 → 2026 Q4）

[![12 家前沿基模团队 Agentic RL Gym 演进泳道图](assets/swimlanes-labs.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#atlas)

---

### 五阶段时间轨迹与季度研究增速

[![Agentic RL Gym 五阶段演进时间轨迹与 321 条文献季度增速](assets/timeline-trajectory.svg)](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh#atlas)

---

## 本地运行与自动化校验

```bash
# 1. 校验数据结构、本地链接、文档与脚本语法
node scripts/check.mjs

# 2. 本地离线预览交互式双语 Web 图谱（零外部构建依赖）
python3 -m http.server 8080
# 浏览器打开 http://localhost:8080/?lang=zh
```

---

## 证据边界、引用与许可

- **证据与口径**：[EVIDENCE.md](EVIDENCE.md)（检索截至 `2026-12-04`，严格区分一手论文/官博与二手报道）。
- **贡献指南**：[CONTRIBUTING.md](CONTRIBUTING.md) · **引用信息**：[CITATION.cff](CITATION.cff) · **开源协议**：[MIT（代码与数据）/ CC-BY-4.0（文本与图版）](LICENSE)。
