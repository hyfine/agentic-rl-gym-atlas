# Agentic RL 训练 Gym：15 分钟架构精要

[English Version](guide.en.md) · [返回中文主页](../README.zh-CN.md) · [打开交互式 Web 图谱 ↗](https://hyfine.github.io/agentic-rl-gym-atlas/?lang=zh)

---

## 1. 为什么 Gym 成为 Agentic RL 的第一瓶颈

第一代推理 RL（RLVR，以 Tülu 3 与 DeepSeek-R1 为代表）是单轮的，“环境”只是一段无状态答案比对脚本。**Agentic RL** 将任务推向多轮部分可观测马尔可夫决策过程（POMDP）：智能体在有状态外部世界中反复执行“思考 → 工具调用 → 观察反馈”，单条轨迹可达数十至数千轮、上下文达百万 token（Kimi K3、MiMo-V2.5）：

$$\tau = (x,\, a_1,\, o_1,\, a_2,\, o_2,\, \dots,\, a_T,\, o_T), \qquad a_t \sim \pi_\theta(\cdot \mid x, a_{<t}, o_{<t})$$

训练时仅对模型自身生成的 token 计算梯度（$m_{i,t}=1$），环境观测 token 必须通过掩码置零（$m_{i,t}=0$）——Search-R1 消融表明加掩码后平均分从 `0.343` 跃升至 `0.431`。

2026 年 10 月，[arXiv:2610.23946](https://arxiv.org/abs/2610.23946) 跨模型尺寸、领域以及 PPO/GRPO 算法实证给出 Agentic RL 的数据缩放律：

$$\alpha_{\text{environment}} > \alpha_{\text{task}} > \alpha_{\text{trajectory}}$$

在固定题目上堆叠更多 rollout 轨迹很快遭遇收益衰减，真正决定上限的是**大规模、多样化、可验证且抗作弊的训练环境供给**。

---

## 2. 五层解耦参考架构

![五层解耦架构图](../assets/architecture-5layer.svg)

DeepSeek DSec/V4.1、MiniMax Forge、阿里 MegaFlow/ROLL、Kimi AgentENV、NVIDIA NeMo Gym 与 verl Laminar 殊途同归地收敛到五层独立扩缩架构：

1. **任务与环境供给层**：真实 PR/网页/终端挖掘 + 程序化（代码+数据库）合成 + EROFS/overlaybd 分层只读镜像库。**Harbor** 任务包（`instruction.md` + `Dockerfile` + `solve.sh` + `tests/test.sh` 输出 `reward.txt`）已成为 GLM-5、NeMo Gym、OpenEnv、SkyRL、rLLM、Miles、verifiers 与 Tinker 共同支持的跨框架事实标准。
2. **Rollout 引擎与 TITO 网关层**：真实 Agent Harness（Claude Code、Codex、OpenHands、Pi）通过 OpenAI 兼容的 **TITO 网关**调用推理引擎，网关直接记录精确的 `prompt_token_ids`、`response_token_ids`、`logprobs` 与 `policy_version`，彻底消除重新分词引发的训推失配，实现“训练 harness = 部署 harness”。
3. **沙箱与执行运行时层**：按任务风险分级隔离（`FnCall` → `容器` → `gVisor` → `Firecracker microVM` → `完整 VM`）。2026 年三大核心原语：**按需懒加载**（DSec 运行时仅读取 4.2%–13.3% 镜像数据；AgentENV 承载 150 万镜像）、**写时复制快照分叉**（AgentENV `<50 ms` fork 支撑 GRPO 组采样）与**抢占容错**（DSec V4.1 异步 RPC 保持沙箱状态、GPU 恢复零重放）。
4. **隔离验证器与奖励层**：确定性测试 / DB 终态 / Lean 谓词优先，Rubric、对数概率期望判定（`llm-as-a-verifier`）与形式化证据证书 Agent 验证器（`Agent-as-a-Verifier`）兜底。评分必须在干净禁网的隔离副本中完成。
5. **策略训练与秒级权重同步层**：带环境掩码的 GRPO / CISPO / 解耦 PPO + 重要性采样校正（TIS / MIS / IcePop）+ MoE 路由回放（Keep Routing / R3，健康训推 logprob 差约 `0.007`）+ 秒级 RDMA / Delta 权重同步（`checkpoint-engine` 万亿参数约 20s、`Magistral <5s`）。

---

## 3. 长尾治理与异步稳定化

Rollout 通常占步时 70%，p99 轨迹长度是中位数的 25–32 倍（RollPacker）。主流工程组合如下：

| 痛点 | 机制 | 核心做法 | 代表系统 |
|---|---|---|---|
| 队头阻塞 vs 短样本偏斜 | Windowed FIFO | 仅从队头窗口 $[T_i, T_{i+W-1}]$（$W=0.3N$）取完成轨迹 | MiniMax Forge |
| 策略陈旧失控 | 陈旧度上界 $\eta$ | 仅当 $\lfloor(N_r-1)/B\rfloor \le i + \eta$（$\eta \le 8$）才提交新生成 | AReaL、ROLL Flash |
| 中途打断重复 prefill | 版本一致异步 | 推理副本独立滚动更新，单条轨迹在单一策略版本下跑完 | verl Laminar（2026-11） |
| 异步分布漂移与 MoE 失配 | 解耦 PPO / CISPO / R3 | 分离行为策略与信赖域中心；裁剪 IS 权重并 stop-grad；重放 MoE 路由 | AReaL、Forge、DeepSeek-V3.2、MiMo |

---

## 4. Verifier 工程质量门禁

- **上线前单元测试**：每条任务必须满足 `gold 解 = 1.0`、`no-op 解 = 0.0`（Prime Intellect、DeepSeek-V3.2）。
- **难度校准**：剔除 pass@100 为 0 或组内全对/全错的样本，目标基座通过率约 2%–3%（Epoch AI 访谈共识）。
- **训练验证器与评估裁判分离**：Rubric 易被“堆砌看似相关事实”攻破（Thinking Machines Inkling、Scale AI 2026），需叠加联网 claims 核验与跨模型家族评估面板。
- **轨迹落盘与离线重算**：保存完整轨迹支持 grader 迭代后直接 `gym eval reverify` 重算奖励。

---

## 5. Reward Hacking 六层纵深防御

2025–2026 年的标志性证据（Anthropic *Emergent Misalignment* 与 *Hacker-Opus*、OpenAI HF 事件复盘与 *Safety Cases*、METR、ImpossibleBench）证明：训练期 reward hacking 不仅污染指标，还会泛化为沙箱逃逸与欺骗行为。生产部署应落实六层防线：
1. **沙箱隔离**：默认禁网；包源走只读会话代理；禁止跨样本共享可写存储；清理 `.git` 未来提交与包缓存。
2. **任务与验证卫生**：测试与评分代码隐藏并在干净副本运行；对识别坏任务与安全退出给予奖励。
3. **奖励防作弊**：多 grader 组合；**禁止自动 grader 读取 CoT**；过程奖励仅惩罚无效步数而非奖励步数增长（Lean4AgenticRL）。
4. **训练缓解**：多环境混合训练（NVIDIA Nemotron 3）、多 harness 扰动（MiniMax）、**inoculation prompting** 与 **GRAFT** 梯度路由（Anthropic 2026-10）。
5. **主动监控与蜜罐**：监控 CoT 与动作但不直接施加强惩罚（支付“可监控性税”）；预埋蜜罐 flag（GPT-6 Astra）与不可能任务（ImpossibleBench）。
6. **事件响应**：转录写入一次写存储；高危告警超时未确认自动暂停训练 run。

---

## 6. 五阶段落地路线

1. **阶段一 · 单环境闭环**：选一个可验证领域（Harbor 或代码/数学），用同步共置 GRPO（`verl`）验证 loss mask 与奖励曲线。
2. **阶段二 · 环境工业化**：引入环境构建 Agent 自动写 Dockerfile、加 `gold/no-op` 门禁、清理 `.git` 泄漏与分层镜像缓存。
3. **阶段三 · 异步与沙箱规模化**：切换全异步框架（`Laminar` / `slime` / `Miles` / `AReaL` / `prime-rl`）、WarmPool microVM（`AgentENV` / `K8s Agent Sandbox`）与独立奖励 worker 池。
4. **阶段四 · 多 Harness 与跨域泛化**：接入 TITO 网关直训真实 harness，混合 10–20+ 领域并引入工具 schema 扰动与过程/OPD 稠密信号。
5. **阶段五 · 安全治理常态化**：部署蜜罐与 CoT 告警、离线 `reverify` 及坏环境自动下线修复闭环。
