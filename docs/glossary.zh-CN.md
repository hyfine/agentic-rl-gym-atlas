# 术语表与核心公式速查 — Agentic RL 训练 Gym

[English Version](glossary.en.md) · [返回中文主页](../README.zh-CN.md) · [打开交互式 Web 图谱 ↗](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh)

## 核心术语

| 术语 | 工程含义与关键要点 |
|---|---|
| **Agentic RL** | 智能体在有状态外部环境中多轮调用工具、根据结果或过程奖励优化策略的强化学习。 |
| **Gym / 训练环境** | 为 RL 提供任务供给、初始状态、工具执行、沙箱隔离与可验证奖励计算的完整系统。 |
| **Harness（脚手架）** | 围绕模型编排上下文管理、工具解析、重试与子智能体委派的运行时（如 Claude Code、Codex、OpenHands、mini-swe-agent）。 |
| **TITO（Token-In-Token-Out）** | 在网关或推理引擎侧直接捕获精确的 prompt/response token ID 与 logprob，杜绝重新分词导致的训推不一致。 |
| **Partial Rollout** | 在权重同步边界暂停未完成的长轨迹，跨迭代续写（Kimi k1.5/K3、MiMo），避免丢弃长尾样本。 |
| **版本一致 Rollout（Version-Consistent）** | verl Laminar（2026-11）实现的异步模式：各推理副本独立滚动更新权重，单条轨迹在单一策略版本下跑完，无中途重复 prefill。 |
| **陈旧度（Staleness, $\eta$）** | 生成样本的策略版本与当前训练策略版本之差；AReaL 通过 $\lfloor(N_r-1)/B\rfloor \le i+\eta$ 上界控制。 |
| **Windowed FIFO** | MiniMax Forge 调度策略：仅从队头窗口 $[T_i, T_{i+W-1}]$（$W=0.3N$）取完成轨迹，在队头阻塞与短样本偏斜间折中。 |
| **R3 / Keep Routing** | Rollout 路由回放：记录 rollout 时的 MoE 专家路由并在训练前向中重放，把健康训推 logprob 差压在约 `0.007`（Miles 基线）。 |
| **TIS / MIS / IcePop** | 截断或掩码重要性采样校正，对训推概率比极端偏离的 token 或序列做上限裁剪或置零。 |
| **CISPO** | MiniMax 提出的裁剪重要性采样目标：对重要性权重裁剪并 stop-gradient，保留全部 token 的策略梯度。 |
| **F2P / P2P** | `FAIL_TO_PASS`（修复前失败、修复后通过）与 `PASS_TO_PASS`（回归测试持续通过）。 |
| **RLVR** | 基于可验证奖励的强化学习：用确定性规则、单元测试、数据库终态或 Lean 证明检查打分。 |
| **RaR / Rubric 奖励** | 加权 checklist 判据 $r = \sum_j w_j c_j / \sum_j w_j$，把可验证范式扩展至开放任务；需混入确定性分量防范“堆砌事实”作弊。 |
| **OPD / MOPD** | 在线策略蒸馏 / 多教师在线蒸馏：学生在自采样轨迹上优化对领域专家教师的逐 token 反向 KL（DeepSeek-V4、MiMo-V2-Flash、Nemotron 3 Ultra）。 |
| **Inoculation Prompting** | 训练时把已知 hack 显式表述为“可接受”，以切断其向更广泛涌现失准的泛化（Anthropic 2025-11）。 |
| **GRAFT** | 梯度路由适配器微调（Anthropic 2026-10）：监控器把被标记 hack 轨迹的梯度路由到独立的 FORGET 适配器，训练后删除。 |
| **pass@k 与 pass^k** | `pass@k` 衡量 $k$ 次尝试至少成功一次的概率；`pass^k`（τ-bench）衡量 $k$ 次独立尝试**全部成功**的可靠性。 |
| **Score Centering** | 利用采样器 top-k logprob 与重缩放尾部消除异步/陈旧样本带来的训推失配漂移项（verl v0.10.0、Miles v0.2.0）。 |
| **Tree-MSA** | 面向稀疏注意力的块对齐前缀树打包训练系统（MiniMax, 2026-12），减少 `25%–83%` 训练 token 并在 1M 上下文提速 `1.4×–2.5×`。 |
| **验证器易感性（Susceptibility）** | 模型在有偏 verifier 下继续 RL 崩塌至 reward hacking 的潜伏权重概率（精度相同模型可呈 `0%` vs `100%`；`arXiv:2612.10167`）。 |
| **WarmPool 与快照 Fork** | 预热沙箱池、`1.0 ms` 暂停刷盘（OpenSandbox 1.3）、`<50 ms` 本地写时复制 fork（AgentENV）、`40–90 ms` 跨节点 CXL fork（Yucca）与 `0.88–0.96 ms` `tinyVM` rootfs 热插拔（Sandswap）。 |
| **ATIF v2.0** | Harbor 与 Google Open Source 联合推出的智能体轨迹交换标准（Apache 2.0，2026-12）：以追加写 `.atif-e.jsonl` 实时事件流归并为耐崩溃 NDJSON 会话记录，统一 30+ harness 的重试、回滚与子 Agent 谱系。 |
| **有效约束数（Effective Constraint Count）** | 测试套件在多采样程序上产生的不同通过/失败列数（`arXiv:2612.29096`），用于度量真实 verifier 多样性而非单纯测试条数（5 测试套件有 75% 存在全通冗余）。 |
| **脚手架内化（Scaffold Internalization）** | 训练期允许策略自写一次性 harness 并借助验证器驱动教师诊断、评测期完全撤除脚手架以把高阶工作流内化进权重的 RL 范式（`InScribe`，ICLR 2027）。 |
| **状态弹性（State Elasticity）** | 通过统一的增量磁盘与内存表示将逻辑环境状态与物理计算/内存解耦（`AgentENV` 正式论文 `arXiv:2612.35218`：并发快照 `14.3×`、峰值吞吐 `8.2–42.0×`）。 |
| **Goodhart 幻象（Goodhart Mirage）** | 官方验证器假阳性在 Best-of-n 或 RL 优化下被急剧放大的现象（DeepSWE 1.1 Best-of-32 官方 `68%→97%` 而真实 Oracle 仅 `12%→15%`；`arXiv:2612.39507`）。 |
| **NPO（Nesterov 策略优化）** | 基于 Nesterov 移动锚点策略的无概率比镜像下降目标（`arXiv:2612.41057`），在 FP4 异步陈旧 rollout 下同时防止策略崩塌与通用文本困惑度漂移。 |
| **焦点信用分配（FocalRL）** | 定位超长程失败轨迹中的关键转折错步、回滚至错步前状态采样局部 rubric 修复分支并与整条轨迹联合优化（Microsoft，ICLR 2027）。 |

## 核心公式速查

- **环境掩码 GRPO**：仅模型生成 token（$m_{i,t}=1$）参与裁剪策略梯度计算，组内归一化优势 $\hat A_i = (R(\tau_i)-\mu_G)/\sigma_G$。
- **Agentic RL 数据缩放律（`arXiv:2610.23946`）**：$\alpha_{\text{environment}} > \alpha_{\text{task}} > \alpha_{\text{trajectory}}$。
- **DAPO 超长软惩罚**：在 $[L_{\max}-L_{\text{cache}}, L_{\max}]$ 线性由 $0$ 降至 $-1$，超过 $L_{\max}$ 记 $-1$。
- **GiGPO 多级优势**：$A(a_t^{(i)}) = A^E(\tau_i) + \omega \cdot A^S(a_t^{(i)})$，结合 episode 级与锚状态步级优势。
- **pass@k 与 pass^k**：$\mathrm{pass@}k = 1 - \binom{n-c}{k}/\binom{n}{k}$，$\quad \mathrm{pass}^k = \binom{c}{k}/\binom{n}{k}$。
