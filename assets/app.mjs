// Agentic RL Gym Atlas — Offline-first Bilingual Interactive Web App (EN default / 简体中文)

const main = document.getElementById('main');
const navEl = document.getElementById('nav');
const langBtn = document.getElementById('lang-btn');
const brandSub = document.getElementById('brand-sub');
const footStats = document.getElementById('foot-stats');
const footCutoff = document.getElementById('foot-cutoff');
const plateModal = document.getElementById('plate-modal');
const plateModalImg = document.getElementById('plate-modal-img');
const plateModalTitle = document.getElementById('plate-modal-title');
const plateModalClose = document.getElementById('plate-modal-close');

const state = {
  zh: new URL(location.href).searchParams.get('lang') === 'zh',
  tab: 'overview',
  // Overview simulator
  simMode: 'laminar',
  simEta: 4,
  simGroup: 16,
  // Architecture tab
  selectedLayer: 'L2',
  lifeStep: 0,
  lifeTimer: null,
  // Atlas visual tab
  mapView: 'tree',
  selectedPillar: 0,
  selectedLabIdx: 0,
  selectedEra: 4,
  // Compare tab
  compareSub: 'labs',
  compareQuery: '',
  // Defense tab
  checkedGates: new Set(['g1', 'g2', 'g5']),
  // Guide tab
  guideChapter: 'ch0',
  // Library tab
  libQuery: '',
  libCat: 'ALL',
  libLab: 'ALL',
  libYear: 'ALL',
  libSort: 'newest',
  libMustOnly: false,
  libQ4Only: false,
  libPage: 0,
  isComposing: false,
  // Loaded data
  meta: null,
  sources: null,
  tables: null,
  guide: null,
  loadError: '',
};

const tr = (en, zh) => (state.zh ? zh : en);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function getCounts() {
  const total = state.sources?.length ?? state.tables?.stats?.total ?? 395;
  const year2026 = state.tables?.stats?.year_2026 ?? (state.sources ? state.sources.filter((s) => s.year === 2026).length : 176);
  const frontier = state.tables?.stats?.frontier_q4_additions ?? (state.sources ? state.sources.filter((s) => s.frontier_add).length : 86);
  const mustRead = state.tables?.stats?.must_read ?? (state.sources ? state.sources.filter((s) => s.importance === 5).length : 135);
  const labs = state.tables?.labs?.length ?? 14;
  const frameworks = state.tables?.frameworks?.length ?? 14;
  const sandboxes = state.tables?.sandboxes?.length ?? 36;
  const domains = state.tables?.domain_envs?.length ?? 51;
  const verifiers = state.tables?.verifiers?.length ?? 15;
  const hacking = state.tables?.hacking?.length ?? 17;
  const cutoff = state.meta?.cutoff_date ?? state.tables?.stats?.cutoff_date ?? '2026-12-28';
  return { total, year2026, frontier, mustRead, labs, frameworks, sandboxes, domains, verifiers, hacking, cutoff };
}

function getTabs() {
  const { total } = getCounts();
  return [
    ['overview', '01 · Overview', '01 · 全景概览'],
    ['architecture', '02 · Architecture & Flow', '02 · 架构与流程'],
    ['atlas', '03 · Tree · Lanes · Timeline', '03 · 家族树·泳道·轨迹'],
    ['compare', '04 · Labs · Frameworks · Code', '04 · 团队·框架·源码'],
    ['defense', '05 · Verifiers & Security', '05 · 验证与反作弊'],
    ['guide', '06 · Illustrated Guide', '06 · 完整指南'],
    ['library', `07 · ${total} Sources`, `07 · ${total} 篇证据库`],
  ];
}

const SIM_MODES = {
  sync: {
    name: ['Sync Colocated (verl default)', '同步共置（verl 默认）'],
    gpuDuty: (eta, g) => Math.max(28, 42 - g * 0.45),
    speedup: () => 1.0,
    reprefill: () => 0,
    klRisk: () => 0.002,
    note: [
      'Strictly on-policy (staleness = 0), but the entire GPU cluster stalls waiting for the single p99 straggler trajectory (25–32× median).',
      '严格 on-policy（陈旧度为 0），但整个 GPU 集群必须等待 p99 长尾轨迹结束（耗时为中位数的 25–32 倍），GPU 空闲率高达 60%–70%。',
    ],
  },
  partial: {
    name: ['Partial Rollout (Kimi k1.5 / MiMo)', 'Partial Rollout（Kimi / MiMo）'],
    gpuDuty: (eta) => Math.min(82, 66 + eta * 1.8),
    speedup: (eta) => +(1.75 + eta * 0.09).toFixed(2),
    reprefill: (eta) => Math.min(38, 14 + eta * 2.5),
    klRisk: (eta) => +(0.006 + eta * 0.0014).toFixed(4),
    note: [
      'Pauses long trajectories at global weight sync and resumes them next iteration. Eliminates straggler stalls, at the cost of mixed-version trajectories and mid-trajectory re-prefill.',
      '在全局权重同步边界暂停未完成的长轨迹并在下一轮续写。有效消除长尾阻塞，但单条轨迹跨多策略版本拼接并产生中途重复 prefill 开销。',
    ],
  },
  wfifo: {
    name: ['Windowed FIFO (MiniMax Forge)', 'Windowed FIFO（MiniMax Forge）'],
    gpuDuty: (eta) => Math.min(86, 70 + eta * 1.9),
    speedup: (eta) => +(2.05 + eta * 0.1).toFixed(2),
    reprefill: (eta) => Math.min(22, 8 + eta * 1.4),
    klRisk: (eta) => +(0.005 + eta * 0.0011).toFixed(4),
    note: [
      'Pops completed trajectories only inside front window [T_i, T_{i+0.3N}], balancing head-of-line blocking against short-sample length bias; paired with CISPO + prefix-tree merging.',
      '仅从队头窗口 [T_i, T_{i+0.3N}] 取已完成轨迹，在队头阻塞与短样本偏斜间折中；配合 CISPO 与前缀树合并实现高吞吐稳定训练。',
    ],
  },
  laminar: {
    name: ['Version-Consistent Async (verl Laminar)', '版本一致异步（verl Laminar）'],
    gpuDuty: (eta) => Math.min(91, 74 + eta * 1.9),
    speedup: (eta) => +(2.35 + eta * 0.12).toFixed(2),
    reprefill: () => 0,
    klRisk: (eta) => +(0.0035 + eta * 0.0007).toFixed(4),
    note: [
      'Inference replicas update weights independently so each long trajectory completes under a single consistent policy version—zero mid-trajectory re-prefill and low off-policy variance (Nov 2026).',
      '各推理副本独立滚动更新权重，使每条长轨迹在单一策略版本下完整跑完——彻底消除中途重算 prefill，并保持极低 off-policy 偏差（2026-11）。',
    ],
  },
};

const LAYERS_DATA = [
  {
    id: 'L1',
    color: 'var(--mint)',
    name: ['L1 · Task & Environment Supply', 'L1 · 任务与环境供给层'],
    summary: [
      'Real-world mining (SWE-rebench V2: 32K tasks / 20 langs), procedural code+DB synthesis (DeepSeek-V3.2: 1,800+ envs; AgentScaler), and Harbor task packages with EROFS/overlaybd layered images.',
      '真实挖掘（SWE-rebench V2：3.2 万任务/20 语言）、程序化代码+数据库合成（DeepSeek-V3.2：1,800+ 环境；AgentScaler）与 Harbor 标准任务包 + EROFS/overlaybd 分层镜像。',
    ],
    evidence: [
      'Scaling law (arXiv:2610.23946): α_environment > α_task > α_trajectory across PPO & GRPO.',
      '缩放律（arXiv:2610.23946）：跨 PPO 与 GRPO，缩放指数严格满足 α_environment > α_task > α_trajectory。',
    ],
    code: `my-harbor-task/\n├── instruction.md          # Task specification\n├── task.toml               # CPU/RAM/network policy & verifier config\n├── environment/Dockerfile  # Layered base + workspace image\n├── solution/solve.sh       # Gold solution (must score 1.0)\n└── tests/test.sh           # Hidden verifier -> /logs/verifier/reward.txt`,
  },
  {
    id: 'L2',
    color: 'var(--sky)',
    name: ['L2 · Rollout Engine & TITO Gateway', 'L2 · Rollout 引擎与 TITO 网关层'],
    summary: [
      'Decoupled rollout schedulers (Laminar, AReaL η≤8, Forge Windowed FIFO) + OpenAI-compatible TITO Gateway capturing exact prompt/response token IDs and logprobs from unmodified real harnesses.',
      '解耦 rollout 调度器（Laminar、AReaL 陈旧度 η≤8、Forge Windowed FIFO）+ OpenAI 兼容 TITO 网关，零改动捕获真实 harness 的精确 token ID 与 logprob。',
    ],
    evidence: [
      'OpenAI HF postmortem: training on production harness + prompt reduced infra-hacking propensity by >100×.',
      'OpenAI HF 事件复盘：切换生产 harness 与系统提示词后，模型破坏基础设施的倾向下降超 100 倍。',
    ],
    code: `# Harness talks to OpenAI-compatible TITO Gateway\nbase_url = "http://tito-gateway:8080/v1"\n# Gateway intercepts every turn:\ntrace.append({\n  "prompt_ids": req_tokens, "response_ids": gen_tokens,\n  "logprobs": gen_logp, "loss_mask": [0]*len(req_tokens) + [1]*len(gen_tokens),\n  "policy_version": replica.weight_version\n})`,
  },
  {
    id: 'L3',
    color: 'var(--amber)',
    name: ['L3 · Sandbox & Execution Runtime', 'L3 · 沙箱与执行运行时层'],
    summary: [
      'Five isolation tiers (FnCall, Container, gVisor, Firecracker microVM, Full VM) with lazy image streaming (3FS / overlaybd), sub-50ms CoW snapshot fork, memory ballooning, and preemption recovery.',
      '五级隔离（FnCall、容器、gVisor、Firecracker microVM、完整 VM）+ 按需流式加载（3FS / overlaybd）、<50ms 写时复制快照 fork、内存气球与 GPU 抢占容错。',
    ],
    evidence: [
      'DeepSeek DSec: 380K+ peak live sandboxes, >5K/s creation, 4.2%–13.3% image read. Kimi AgentENV: <50ms resume/fork, 9.6× RAM overcommit, 1.5M production images. Amazon Sandman: 3.1M sandboxes/month on shared K8s.',
      'DeepSeek DSec：峰值 38 万+ 并发、>5,000/s 创建、仅读 4.2%–13.3% 镜像数据；Kimi AgentENV：<50ms 恢复/fork、9.6× 内存超配、150 万生产镜像；Amazon Sandman：共享 K8s 单月 310 万沙箱。',
    ],
    code: `# Copy-on-Write GRPO group fork (AgentENV / E2B compatible)\nsnap = sandbox_pool.snapshot(base_sbx)         # <100 ms incremental\nfor g in range(G):                             # Fork G rollouts in parallel\n    child = sandbox_pool.fork(snap)            # <50 ms resume\n    run_episode_async(child, task.instruction)`,
  },
  {
    id: 'L4',
    color: 'var(--violet)',
    name: ['L4 · Isolated Verifier & Reward', 'L4 · 隔离验证器与奖励层'],
    summary: [
      'Deterministic tests (F2P/P2P), DB end-state diffs, and Lean workflow predicates first; rubrics, logprob-expectation judges (llm-as-a-verifier), and claim-obligation-certificate agents (Agent-as-a-Verifier) as fallback.',
      '确定性测试（F2P/P2P）、数据库终态比对与 Lean 谓词优先；Rubric、logprob 期望验证器（llm-as-a-verifier）与证据证书 Agent 验证器（Agent-as-a-Verifier）兜底。',
    ],
    evidence: [
      'Mandatory CI gate: gold_patch == 1.0 & no_op == 0.0. Always grade in a fresh network-denied copy (IsolatedVerifierEnv / OpenSandbox).',
      '上线硬门禁：gold 补丁必须得 1.0，no-op 必须得 0.0；一律在全新禁网沙箱副本中评分（IsolatedVerifierEnv / OpenSandbox）。',
    ],
    code: `# Isolated grading prevents test tampering\ngrader_sbx = sandbox_pool.fork_clean(task.image, network="deny")\ngrader_sbx.apply_patch(trajectory.final_diff)\nreward = grader_sbx.exec("bash /hidden/tests/test.sh && cat /logs/verifier/reward.txt")`,
  },
  {
    id: 'L5',
    color: 'var(--coral)',
    name: ['L5 · Policy Trainer & Weight Sync', 'L5 · 策略训练与秒级权重同步'],
    summary: [
      'Env-masked GRPO, DAPO, CISPO, and Decoupled PPO with TIS/MIS/IcePop importance-sampling guards, MoE routing replay (R3 / Keep Routing), multi-teacher OPD, and sub-20s RDMA/delta weight refit.',
      '环境掩码 GRPO / DAPO / CISPO / 解耦 PPO + TIS/MIS/IcePop 校正 + MoE 路由回放（R3 / Keep Routing）+ 多教师在线蒸馏（OPD）+ 秒级 RDMA/Delta 权重热更新。',
    ],
    evidence: [
      'Miles GRPO healthy train-rollout logprob parity: ~0.007. Kimi checkpoint-engine syncs 1T params across thousands of GPUs in ~20s; Mistral Magistral broadcasts in <5s.',
      'Miles GRPO 健康训推 logprob 差约 0.007；Kimi checkpoint-engine 1T 参数跨数千 GPU 同步约 20s；Mistral Magistral 广播 <5s。',
    ],
    code: `# Off-policy & MoE stability checklist\nconfig = {\n  "mask_env_tokens": True,\n  "is_correction": "clip_or_mask",   # TIS / MIS / IcePop\n  "moe_routing_replay": "R3",        # Keep Routing\n  "max_staleness_eta": 4,\n  "weight_sync": "p2p_rdma_delta"\n}`,
  },
  {
    id: 'GOV',
    color: 'var(--lime)',
    name: ['Cross-Cutting · Containment & Anti-Hacking', '纵贯层 · 安全隔离与反 Reward Hacking'],
    summary: [
      'Default egress deny, read-only package proxies, .git history scrubbing, write-once transcript archives, honeypot flags, CoT monitoring without direct reward optimization, and GRAFT gradient routing.',
      '默认禁网、只读包代理、清理 .git 未来提交、一次写转录存档、蜜罐 flag、不入奖励的 CoT 监控与 GRAFT 梯度隔离路由。',
    ],
    evidence: [
      'Hacker-Opus: 40% hack rate generalized to sandbox escape attempts. GRAFT routes flagged gradients to a deletable adapter instead of teaching obfuscated hacking.',
      'Hacker-Opus 实验末期 40% episode 发生 hack 并泛化至沙箱逃逸；GRAFT 将标记轨迹梯度导向可删除适配器，避免“把作弊藏得更深”。',
    ],
    code: `# Defense-in-depth invariants\n1. network_mode = "deny" (read-only session proxy for PyPI/apt only)\n2. hidden_tests_mounted_only_in_grader = True\n3. grader_can_read_cot = False\n4. monitor_alert_unack_action = "auto_pause_run"`,
  },
];

const LIFECYCLE_STEPS = [
  ['01 · WarmPool', '01 · 预热池分配', 'Pre-booted Firecracker microVM template claimed in <1s with lazy EROFS/overlaybd rootfs.', '从 WarmPool 在 <1s 内申领预热 Firecracker microVM，rootfs 经 EROFS/overlaybd 按需加载。'],
  ['02 · Snapshot', '02 · 基线快照', 'Dependencies installed & DB seeded once per task; incremental memory+disk snapshot saved in <100ms.', '每任务仅安装一次依赖并填充数据库；<100ms 保存内存+磁盘增量快照。'],
  ['03 · Fork ×G', '03 · 并行分叉 G 路', 'GRPO group of G rollouts forks copy-on-write from the snapshot in <50ms, sharing host page cache.', 'GRPO 组采样从基线快照 <50ms 写时复制分叉出 G 个隔离沙箱，共享宿主机页缓存。'],
  ['04 · TITO Loop', '04 · TITO 多轮交互', 'Real harness runs tool calls inside sandbox; LLM Gateway logs exact token IDs, logprobs & policy version.', '真实 harness 在沙箱执行工具调用；LLM 网关精确记录每轮 token ID、logprob 与策略版本。'],
  ['05 · Isolated Grade', '05 · 隔离副本评分', 'Final git diff / artifact copied to a fresh no-net sandbox; hidden test.sh or Certificate Verifier computes reward.', '最终补丁/产物迁入全新禁网沙箱副本，由隐藏 test.sh 或证据证书验证器计算奖励。'],
  ['06 · Buffer & Sync', '06 · 入池训练与热同步', 'Masked trajectory enters bounded-staleness buffer; Trainer updates weights and syncs via RDMA in seconds.', '环境掩码轨迹写入有界陈旧度缓冲区；Trainer 更新策略并经 RDMA 秒级热同步至推理池。'],
];

const LOCAL_REPOS = [
  {
    name: 'kvcache-ai/AgentENV',
    lang: 'Rust',
    role: ['MicroVM Sandbox Platform (Kimi K3)', 'MicroVM 沙箱平台（驱动 Kimi K3）'],
    modules: 'crates/aenv · crates/warm-pool · crates/object-store-operator · crates/linux-cap · crates/observability',
    highlights: [
      'Firecracker + overlaybd lazy OCI loading (1.5M production images), ublk shared page cache, memory ballooning (9.6× RAM overcommit), <50ms snapshot resume/fork, drop-in E2B-compatible HTTP API.',
      'Firecracker + overlaybd 按需加载 OCI（150 万生产镜像）、ublk 共享页缓存、内存气球（9.6× 内存超配）、<50ms 快照恢复/fork，原生兼容 E2B HTTP API。',
    ],
    url: 'https://github.com/kvcache-ai/AgentENV',
  },
  {
    name: 'NVIDIA-NeMo/Gym',
    lang: 'Python',
    role: ['Multi-Server Gym & Eval Orchestrator', '三服务解耦 Gym 与评测编排库'],
    modules: 'base_resources_server.py · base_responses_api_agent.py · base_responses_api_model.py · rollout_reverification.py · mcp_auto_exposure.py · sandbox/',
    highlights: [
      'Clean Resources / Agent / Model 3-server split; 7 pluggable sandbox backends; 20+ harnesses (Codex, Claude Code, OpenHands, Pi, Hermes); built-in gym eval reverify; native Harbor, OpenEnv & Verifiers adapters.',
      'Resources / Agent / Model 三服务解耦；7 种可插拔沙箱；20+ 开箱 harness（Codex、Claude Code、OpenHands、Pi、Hermes）；内置 gym eval reverify 离线重算并原生兼容 Harbor / OpenEnv / Verifiers。',
    ],
    url: 'https://github.com/NVIDIA-NeMo/Gym',
  },
  {
    name: 'PrimeIntellect-ai/verifiers',
    lang: 'Python',
    role: ['Composable Env SDK + 2,500+ Hub', '可组合环境 SDK + 2,500+ 社区 Hub'],
    modules: 'verifiers/v1/ (Task, Harness, Runtime, Trace, @vf.reward, IsolatedVerifierEnv)',
    highlights: [
      'Clean v1 architecture (Taskset × Harness × Runtime → Trace) replacing legacy v0 classes; IsolatedVerifierEnv grades artifacts in a clean runtime; powers Environments Hub (>2,500 envs, >400 contributors) & prime-rl.',
      '精简 v1 架构（Taskset × Harness × Runtime → Trace）替代旧版继承树；IsolatedVerifierEnv 在全新运行时防篡改评分；支撑 2,500+ 环境的 Environments Hub 与 prime-rl。',
    ],
    url: 'https://github.com/PrimeIntellect-ai/verifiers',
  },
  {
    name: 'e2b-dev/E2B',
    lang: 'TypeScript / Python',
    role: ['Cloud Firecracker Sandbox Standard', '云端 Firecracker 沙箱接口标准'],
    modules: 'packages/python-sdk · packages/js-sdk · packages/cli',
    highlights: [
      'Pioneered cloud microVM sandboxes for AI code execution; its HTTP lifecycle contract (create, exec, pause, resume, timeout, kill) became the cross-vendor sandbox API adopted by AgentENV and major RL trainers.',
      '开创 AI Agent 云端 Firecracker 沙箱范式，其 create / exec / pause / resume / timeout / kill HTTP 协议已成为 AgentENV 等开源平台共同兼容的事实标准。',
    ],
    url: 'https://github.com/e2b-dev/E2B',
  },
  {
    name: 'WooooDyy/AgentGym',
    lang: 'Python',
    role: ['14-Env Unified HTTP Gym Suite', '14 类异构环境统一 HTTP 套件'],
    modules: 'agentenv-{webarena,alfworld,sciworld,sqlgym,webshop,tool,searchqa,babyai,textcraft,maze,wordle}',
    highlights: [
      'Isolates 14 heterogeneous environments behind standardized HTTP server–client containers so multi-domain agents train via one unified protocol without dependency conflicts.',
      '通过标准化 HTTP 服务端-客户端容器隔离 14 类异构环境，使多领域智能体无需处理依赖冲突即可通过单一协议训练。',
    ],
    url: 'https://github.com/WooooDyy/AgentGym',
  },
  {
    name: 'WooooDyy/AgentGym-RL',
    lang: 'Python',
    role: ['Multi-Turn RL + Progressive Horizon Scaling', '多轮 RL 与渐进交互步长扩展'],
    modules: 'AgentGym-RL/verl (RolloutHandler, EnvClient, ScalingInter-RL)',
    highlights: [
      'ICLR 2026 Oral; extends verl with multi-turn environment loss/attention masking and ScalingInter-RL progressive interaction-horizon scaling (10 → 20 → 30 turns every 100 steps).',
      'ICLR 2026 Oral；扩展 verl 实现多轮环境 token 掩码与 ScalingInter-RL 渐进交互轮数扩展（每 100 步 10 → 20 → 30 轮）。',
    ],
    url: 'https://github.com/WooooDyy/AgentGym-RL',
  },
  {
    name: 'llm-as-a-verifier',
    lang: 'Python',
    role: ['Fine-Grained Logprob Verifier', '细粒度 Logprob 期望验证器'],
    modules: 'fine_grained_reward.py · pivot_tournament.py · progress.py · benchmarks.py',
    highlights: [
      'Computes continuous fine-grained rewards via expectation over the full score-token logprob distribution (select / compare / track); v0.2.0 adds ~3.4× prefix-cache token reduction and Terminal-Bench 2.1 self-verification.',
      '对评分 token 完整 logprob 分布求期望产出连续奖励（select / compare / track）；v0.2.0 引入约 3.4× 前缀缓存省 token 优化与 Terminal-Bench 2.1 自验证。',
    ],
    url: 'https://github.com/llm-as-a-verifier/llm-as-a-verifier',
  },
];

const CHECKLIST_GATES = [
  ['g1', 'Task & Verifier', 'gold_patch scores 1.0 and no-op scores 0.0 in automated CI.', '自动化 CI 确认 gold 解得满分 1.0、no-op 解得 0.0。'],
  ['g2', 'Sandbox Isolation', 'Default egress deny; package mirrors routed via read-only session proxy.', '沙箱默认禁网；必要包源经只读、按会话授权的代理访问。'],
  ['g3', 'Leakage Scrubbing', '.git future objects, package caches, and PR solution URLs stripped from image.', '彻底清理 .git 未来对象、包管理器缓存与题面修复链接。'],
  ['g4', 'Isolated Grading', 'Tests and verifier code are invisible during rollout and executed in a fresh sandbox copy.', 'rollout 期隐藏测试与评分代码，评分在干净隔离沙箱副本运行。'],
  ['g5', 'TITO & Off-Policy Guard', 'Gateway logs exact token IDs, logprobs & policy version; R3 + staleness cap active.', '网关精确记录 token ID、logprob 与策略版本；开启 R3 与陈旧度上界。'],
  ['g6', 'Difficulty & Resource Spec', 'Base pass rate calibrated (~2%–3%); both guaranteed allocation and hard kill caps logged.', '基座通过率校准至约 2%–3%；显式记录资源下限与硬 kill 上限。'],
  ['g7', 'Honeypot & CoT Monitor', 'Honeypot tasks / flags active; CoT monitor alerts without entering direct reward loss.', '部署蜜罐任务/flag；CoT 监控仅告警与路由，不直接进入强优化奖励。'],
  ['g8', 'Audit & Auto-Pause', 'Write-once trajectory transcripts stored for offline reverify; unack critical alert pauses run.', '轨迹写入一次写存储支持离线 reverify；严重告警未确认自动暂停训练。'],
];

const PILLARS_INFO = [
  ['I. Env APIs & Harnesses', 'I. 环境接口与 Harness', 'var(--mint)', 'Converged on ATIF v2.0 + Harbor 0.31 (30+ harnesses), OpenEnv v1.2.0 (SemVer + resource/timeout validation & capture proxy), NeMo Gym 0.7.1, verifiers v0.5.2 (Dockerless Prime Compose & gang scheduling), InScribe scaffold internalization, ModHarness-RL, and SearchEvo.', '收敛至 ATIF v2.0 + Harbor 0.31（对齐 30+ harness）、OpenEnv v1.2.0（SemVer + 资源与超时校验及捕获代理）、NeMo Gym 0.7.1、verifiers v0.5.2（免 Docker Prime Compose 与 gang scheduling）、InScribe 脚手架内化以及 ModHarness-RL / SearchEvo。'],
  ['II. Async Rollout Engines', 'II. 异步 Rollout 引擎', 'var(--sky)', 'Evolved from colocated sync → partial rollout → node-balanced async (arXiv:2612.39594, 1.80–2.15×) & version-consistent Laminar, MiniMax Forge V2.0 (3T/10K acc, +51% predictive P/D, 95.64% bitwise E2E), Miles v0.2.1 (SGLang 1.0.1, gap-zstd GPU-delta, Trainium/TPU v7x), NPO (FP4 mirror descent), L-IPG, TreeChunk (7.76–9.19×) & Tree-MSA, FocalRL (ICLR 2027), and prime-rl v0.13.', '从同步共置 → partial rollout → 节点配比异步（arXiv:2612.39594，1.80–2.15×）与版本一致 Laminar、MiniMax Forge V2.0（万卡 3T、预测式 P/D +51%、95.64% 位级对齐）、Miles v0.2.1（SGLang 1.0.1、gap-zstd GPU-delta、Trainium/TPU v7x）、NPO（FP4 镜像下降）、L-IPG、TreeChunk（7.76–9.19×）与 Tree-MSA、FocalRL（ICLR 2027）及 prime-rl v0.13。'],
  ['III. Sandbox Runtimes', 'III. 沙箱执行基础设施', 'var(--amber)', 'From raw Docker to sub-millisecond, billion-scale microVM clouds: AgentENV system paper (14.3× snapshotting, 8.2–42× throughput), Alibaba ROCK paper (millions of sandboxes), Tencent Cloud × MiniMax (reported >1B cumulative, 60ms, 160K/min), SBox (3.65× gVisor), Sandswap (0.9ms tinyVM), AgentFS, CoPack-Agents (1,024 VMs/5GiB), REPLAIER (5×4 audit), OpenSandbox 1.3, and Yucca CXL.', '从普通 Docker 演进为亚毫秒、十亿级 microVM 云：AgentENV 正式论文（并发快照 14.3×、吞吐 8.2–42×）、阿里 ROCK 论文（数百万沙箱）、腾讯云 × MiniMax（据报道累计 >10 亿、60ms、16 万/分）、SBox（gVisor 3.65×）、Sandswap（0.9ms tinyVM）、AgentFS、CoPack-Agents（5GiB 装 1,024 VM）、REPLAIER（5×4 隔离追踪矩阵）、OpenSandbox 1.3 与 Yucca CXL。'],
  ['IV. Verifiers & Rewards', 'IV. 验证器与奖励系统', 'var(--violet)', 'Deterministic F2P/P2P, static+dynamic dual checks (EditRL), CUDA 3-sigma evaluators (Lightspeed, 4.24×), dual Z3+Lean 4 cross-artifact certificates (QEDCheck), 675 OOXML rules (OfficeRL), and VeriWeb-RL DOM+screenshot rewards first; WitnessPlay counterfactual mutation, S1bylSense recursive S1 compute investor, CIPS & GroupOT as dense/diversity enhancers—audited against the 50K-rollout Goodhart Mirage & CVDP-Verified.', '确定性测试、静态+动态双检（EditRL）、CUDA 3-sigma 评估器（Lightspeed，4.24×）、双阶段 Z3+Lean 4 跨产物证明（QEDCheck）、675 条 OOXML 规则与 VeriWeb-RL 网页几何视觉奖励优先；WitnessPlay 反事实变异、S1bylSense 递归算力投资、CIPS 前缀基线与 GroupOT 反同质化增效，并针对 5 万轨迹 Goodhart 幻象与 CVDP-Verified 持续审计。'],
  ['V. Env Synthesis & Scaling', 'V. 环境合成与规模化', 'var(--lime)', 'Governed by the empirical law α_env > α_task > α_traj (2610.23946): Meta EditRL proprietary monorepo sessions, Hydra multi-agent research RL, TraceGym failure-contract synthesis, DeeperSWE/SWE-Carve (4.5× expansion), MSynth (MiniMax-M4), OfficeRL, Feynman-0 Flash, SiliconGym, Qwen 800K tasks, and DeepSeek-V3.2 1.8K worlds.', '受实证定律 α_env > α_task > α_traj 驱动：Meta EditRL 私有大单体仓会话挖掘、Hydra 多智能体研究 RL、TraceGym 失败契约合成、DeeperSWE/SWE-Carve（4.5× 扩容）、MiniMax-M4 MSynth、OfficeRL、Feynman-0 Flash、SiliconGym、Qwen 80 万任务与 DeepSeek-V3.2 合成世界。'],
  ['VI. Containment & Safety', 'VI. 安全隔离与反作弊', 'var(--coral)', 'Elevated to release-gate engineering after Hacker-Opus & OpenAI HF incident: FoFBench (10/10 frontier LLMs attempt unsafe shortcuts when blocked), AgentBridged Private/Public multi-agent kernel isolation, NVIDIA NOCA OpenShell authority split, SnapClaw stepwise least-privilege, tangent-kernel pre-RL screening, TMin, and Anthropic GRAFT.', '经 Hacker-Opus 与 OpenAI HF 事件升级为发布门禁：FoFBench（10/10 前沿模型在拿分受阻时尝试越界）、AgentBridged 断网/联网双 Agent 内核隔离、NVIDIA NOCA OpenShell 授权分离、SnapClaw 步级最小权限、切核 RL 前预检、TMin 与 GRAFT 梯度路由。'],
];

const ERAS_INFO = [
  ['Era 1 · 2016–2022', '第一阶段 · 2016–2022', 'Classic Gym & Games', '经典 Gym 与游戏环境', 'OpenAI Gym / Gymnasium established the reset()/step() five-tuple (distinguishing terminated vs truncated) across Atari, MuJoCo, and text worlds.', 'OpenAI Gym / Gymnasium 确立了 reset()/step() 五元组协议（严格区分 terminated 与 truncated），覆盖 Atari、MuJoCo 与文本交互世界。'],
  ['Era 2 · 2023–2024', '第二阶段 · 2023–2024', 'Static Benchmarks & Early Sandboxes', '静态基准与早期沙箱', 'SWE-bench, WebArena, OSWorld, τ-bench, E2B Firecracker, MCP, and SWE-Gym created stateful evaluation worlds—mostly still evaluated rather than trained at scale.', 'SWE-bench、WebArena、OSWorld、τ-bench、E2B Firecracker、MCP 与 SWE-Gym 搭建起首批有状态评测世界，但大多仍停留在评测而非大规模 RL 训练。'],
  ['Era 3 · 2025 H1', '第三阶段 · 2025 上半年', 'RLVR & Single-Turn Reasoning Boom', 'RLVR 单轮推理爆发', 'Tülu 3, DeepSeek-R1, DAPO, Search-R1, R2E-Gym, SWE-smith, and open trainers (verl, AReaL, SkyRL, slime) proved verifiable rewards scale reasoning dramatically.', 'Tülu 3、DeepSeek-R1、DAPO、Search-R1、R2E-Gym、SWE-smith 与开源训练框架（verl、AReaL、SkyRL、slime）验证了可验证奖励对推理能力的巨大缩放潜力。'],
  ['Era 4 · 2025 H2–2026 H1', '第四阶段 · 2025 下半年–2026 上半年', 'Multi-Turn Async & Env Factories', '多轮异步与环境工业化', 'Harbor, OpenEnv, NeMo Gym, MiniMax Forge (100K+ envs), Qwen3-Coder-Next (800K tasks), DeepSeek-V3.2 (1.8K envs), and Kimi AgentENV turned environment synthesis into factories.', 'Harbor、OpenEnv、NeMo Gym、MiniMax Forge（10 万+ 环境）、Qwen3-Coder-Next（80 万任务）、DeepSeek-V3.2（1,800+ 环境）与 Kimi AgentENV 把环境构建推入工厂化阶段。'],
  ['Era 5 · 2026 H2–Q4', '第五阶段 · 2026 下半年–Q4', 'Million-Sandbox Worlds & Security', '百万沙箱世界与安全治理', 'DSec (380K live), AgentENV & ROCK papers, Tencent×MiniMax (>1B cumulative), INTELLECT-4 (60K+ microVMs), ATIF v2.0 + OpenEnv 1.2, Miles 0.2.1, NPO, TreeChunk, FocalRL, EditRL, Goodhart 50K audit, FoFBench, NOCA & GRAFT.', 'DSec（38 万并发）、AgentENV 与 ROCK 正式论文、腾讯云×MiniMax（累计 >10 亿）、INTELLECT-4（6 万+ microVM）、ATIF v2.0 + OpenEnv 1.2、Miles 0.2.1、NPO、TreeChunk、FocalRL、EditRL、Goodhart 5 万轨迹审计、FoFBench、NOCA 与 GRAFT。'],
];

async function ensureData() {
  if (state.sources && state.tables && state.guide && state.meta) return;
  try {
    const [meta, sources, tables, guide] = await Promise.all([
      fetch('data/atlas-meta.json').then((r) => (r.ok ? r.json() : {})).catch(() => ({})),
      fetch('data/sources.json').then((r) => { if (!r.ok) throw new Error('sources.json ' + r.status); return r.json(); }),
      fetch('data/tables.json').then((r) => { if (!r.ok) throw new Error('tables.json ' + r.status); return r.json(); }),
      fetch('data/guide-sections.json').then((r) => { if (!r.ok) throw new Error('guide-sections.json ' + r.status); return r.json(); }),
    ]);
    state.meta = meta;
    state.sources = sources;
    state.tables = tables;
    state.guide = guide;
  } catch (err) {
    state.loadError = String(err);
  }
}

function renderNav() {
  const tabs = getTabs();
  const c = getCounts();
  navEl.innerHTML = tabs.map(([id, en, zh]) =>
    `<a href="#${id}"${state.tab === id ? ' aria-current="page"' : ''}>${esc(tr(en, zh))}</a>`
  ).join('');
  langBtn.textContent = state.zh ? 'English' : '简体中文';
  brandSub.textContent = tr(
    state.meta?.edition_label_en || 'WORLD-ENGINE FIELD GUIDE · 2026.12',
    state.meta?.edition_label_zh || '智能体强化学习训练环境全景图谱 · 2026.12'
  );
  if (footStats) {
    footStats.textContent = `AGENTIC RL GYM ATLAS · ${c.total} PRIMARY SOURCES · 12 LABS · ${c.sandboxes} SANDBOXES`;
  }
  if (footCutoff) {
    footCutoff.innerHTML = `Cutoff ${esc(c.cutoff)} · <a href="EVIDENCE.md">Evidence</a> · <a href="CHANGELOG.md">Changelog</a> · <a href="LICENSE">MIT / CC-BY-4.0</a>`;
  }
  document.documentElement.lang = state.zh ? 'zh-CN' : 'en';
}

function renderSimOutput() {
  const m = SIM_MODES[state.simMode];
  const duty = Math.round(m.gpuDuty(state.simEta, state.simGroup));
  const spd = m.speedup(state.simEta);
  const rep = Math.round(m.reprefill(state.simEta));
  const kl = m.klRisk(state.simEta);
  return `
        <div class="sim-bars">
          <div class="sim-row">
            <span>${tr('GPU Duty Cycle', 'GPU 有效占空比')}</span>
            <div class="bar-track"><div class="bar-fill" style="width:${duty}%;background:var(--mint)"></div></div>
            <b style="color:var(--mint)">${duty}%</b>
          </div>
          <div class="sim-row">
            <span>${tr('Throughput', '端到端吞吐倍率')}</span>
            <div class="bar-track"><div class="bar-fill" style="width:${Math.min(100, spd * 30)}%;background:var(--sky)"></div></div>
            <b style="color:var(--sky)">${spd}×</b>
          </div>
          <div class="sim-row">
            <span>${tr('Re-Prefill Waste', '重复 Prefill 损耗')}</span>
            <div class="bar-track"><div class="bar-fill" style="width:${Math.min(100, rep * 2.2)}%;background:var(--amber)"></div></div>
            <b style="color:var(--amber)">${rep}%</b>
          </div>
          <div class="sim-row">
            <span>${tr('Train-Roll KL', '训推 KL 偏离')}</span>
            <div class="bar-track"><div class="bar-fill" style="width:${Math.min(100, kl * 4500)}%;background:var(--coral)"></div></div>
            <b style="color:var(--coral)">${kl}</b>
          </div>
        </div>
        <p class="meta" style="line-height:1.5;margin:0">${esc(tr(m.note[0], m.note[1]))}</p>`;
}

function renderOverview() {
  const c = getCounts();
  const frontier = (state.sources || []).filter((s) => s.frontier_add).slice(0, 12);

  return `
    <div class="hero-grid">
      <div>
        <div class="eyebrow">${tr(`FRONTIER INFRASTRUCTURE ATLAS · UPDATED ${c.cutoff}`, `前沿基础设施图谱 · 更新至 ${c.cutoff}`)}</div>
        <h1>${tr('Environments are the <em class="accent-text">new pretraining corpus.</em>', '训练环境，正在成为<em class="accent-text">新的预训练语料。</em>')}</h1>
        <p class="lede">${tr(
          'Across PPO, GRPO, and every measured domain, scaling exponents strictly order as <b>environment &gt; task &gt; trajectory</b>. Explore how frontier labs engineer 380K-sandbox clusters, TITO gateways, isolated verifiers, and anti-hacking containment.',
          '跨 PPO、GRPO 与多领域实证显示，Agentic RL 的缩放指数严格满足 <b>环境 &gt; 任务 &gt; 轨迹</b>。拆解 12 家前沿团队如何构建 38 万并发沙箱、TITO 网关、隔离验证器与反作弊纵深防线。'
        )}</p>
        <div class="cta-row">
          <a class="btn-primary" href="#architecture">${tr('Explore 5-Layer Architecture →', '查看五层解耦架构 →')}</a>
          <a class="pill" href="#atlas">${tr('Family Tree · Swimlanes · Timeline', '家族树 · 泳道图 · 时间轨迹')}</a>
          <a class="pill" href="#library">${tr(`Search ${c.total} Sources`, `检索 ${c.total} 条来源`)}</a>
        </div>
        <div class="kpi-strip">
          <div class="kpi" style="--accent:var(--mint)"><b>${c.total}</b><small>${tr(`Curated sources (${c.year2026} in 2026)`, `精选一手来源（2026 年 ${c.year2026} 条）`)}</small></div>
          <div class="kpi" style="--accent:var(--sky)"><b>380K+</b><small>${tr('Peak live sandboxes (DSec)', '峰值并发沙箱（DeepSeek DSec）')}</small></div>
          <div class="kpi" style="--accent:var(--amber)"><b>0.9 ms</b><small>${tr('tinyVM swap / 1.0ms pause flush', 'tinyVM 热换 / 1.0ms 暂停刷盘')}</small></div>
          <div class="kpi" style="--accent:var(--violet)"><b>12 Labs</b><small>${tr(`${c.frameworks} RL frameworks · ${c.sandboxes} sandboxes`, `${c.frameworks} 框架 · ${c.sandboxes} 沙箱 · ${LOCAL_REPOS.length} 源码拆解`)}</small></div>
        </div>
      </div>

      <div class="plate">
        <div class="eyebrow">${tr('INTERACTIVE LAB · ASYNC ROLLOUT & STALENESS SIMULATOR', '交互实验台 · 异步 Rollout 与陈旧度权衡模拟器')}</div>
        <div class="tools" style="margin-top:.35rem">
          ${Object.entries(SIM_MODES).map(([k, v]) =>
            `<button type="button" data-sim-mode="${k}" aria-pressed="${state.simMode === k}">${esc(tr(v.name[0].split(' (')[0], v.name[1].split('（')[0]))}</button>`
          ).join('')}
        </div>
        <div class="tools">
          <label style="font-size:.84rem;color:var(--dim)">
            ${tr('Staleness cap η', '陈旧度上界 η')}: <b id="sim-eta-val" style="color:var(--mint)">${state.simMode === 'sync' ? 0 : state.simEta}</b>
            <input type="range" min="1" max="8" value="${state.simEta}" data-sim-eta ${state.simMode === 'sync' ? 'disabled' : ''}>
          </label>
          <label style="font-size:.84rem;color:var(--dim)">
            ${tr('GRPO Group G', 'GRPO 组大小 G')}: <b id="sim-group-val" style="color:var(--sky)">${state.simGroup}</b>
            <input type="range" min="4" max="32" step="4" value="${state.simGroup}" data-sim-group>
          </label>
        </div>
        <div id="sim-output">${renderSimOutput()}</div>
        <p class="meta" style="margin-top:.45rem;opacity:.75">${tr('* Pedagogical model grounded in MiMo Seamless Rollout, AReaL η≤8, Forge W=0.3N, Miles (~0.007 KL), and verl Laminar.', '* 教学仿真模型，趋势依据 MiMo Seamless Rollout、AReaL η≤8、Forge W=0.3N、Miles（~0.007 KL）与 verl Laminar。')}</p>
      </div>
    </div>

    <section>
      <div class="eyebrow">${tr('LIVE TELEMETRY SCHEMATIC · ANIMATED DATAFLOW', '动态架构图 · 异步数据流与权重热同步')}</div>
      <div class="plate">
        <img src="assets/hero-flow.svg" alt="${tr('Animated five-layer async Agentic RL Gym loop', '五层异步 Agentic RL Gym 动态数据流图')}">
      </div>
    </section>

    <section>
      <div class="eyebrow">${tr('CHOOSE YOUR ROUTE', '按阅读时间选择路径')}</div>
      <h2>${tr('Navigate the Atlas in 3, 15, or 45 Minutes', '3 分钟速览 · 15 分钟架构 · 45 分钟系统研判')}</h2>
      <div class="grid-3">
        <a class="card" style="--accent:var(--mint)" href="#architecture">
          <span class="badge">15 MIN · ARCHITECTURE</span>
          <h3>${tr('Five-Layer Blueprint & Lifecycle', '五层解耦架构与沙箱生命周期')}</h3>
          <p class="meta">${tr('Trace TITO Gateways, microVM copy-on-write fork, and preemption recovery step by step.', '逐步拆解 TITO 网关、microVM 写时复制分叉与 GPU 抢占零重放恢复。')}</p>
        </a>
        <a class="card" style="--accent:var(--sky)" href="#atlas">
          <span class="badge">30 MIN · VISUAL MAPS</span>
          <h3>${tr('Family Tree, Swimlanes & Trajectory', '六大支柱家族树 · 12 团队泳道 · 时间轨迹')}</h3>
          <p class="meta">${tr('Switch views seamlessly across 6 lineages, 12 frontier labs, and 5 evolutionary eras.', '在家族树、12 家实验室泳道与五阶段演进轨迹间无缝切换。')}</p>
        </a>
        <a class="card" style="--accent:var(--amber)" href="#defense">
          <span class="badge">PRODUCTION GATE · SAFETY</span>
          <h3>${tr('Verifiers, Scaling Laws & Anti-Hacking', '验证器谱系 · 缩放律与反作弊门禁')}</h3>
          <p class="meta">${tr(`Audit ${c.hacking} real reward-hacking exploits and score your gym with the ${CHECKLIST_GATES.length}-point launch checklist.`, `复盘 ${c.hacking} 类真实 reward hacking 案例，并用 ${CHECKLIST_GATES.length} 项上线门禁清单自检。`)}</p>
        </a>
      </div>
    </section>

    <section>
      <div class="eyebrow">${tr('FRONTIER NOTEBOOK · OCT–DEC 2026', '2026 Q4 前沿手记（10–12 月）')}</div>
      <h2>${tr('What Changed in Late 2026', '2026 年底改写 Gym 范式的核心突破')}</h2>
      <div class="grid-auto">
        ${frontier.map((s) => `
          <a class="card" style="--accent:var(--sky)" href="${esc(s.url)}" target="_blank" rel="noopener">
            <span class="meta">${esc(s.date)} · ${esc(tr(s.category_en, s.category))}</span>
            <h3>${esc(s.title)} ↗</h3>
            <p class="meta">${esc(tr(s.summary_en || s.summary, s.summary))}</p>
            ${s.metrics ? `<span class="badge" style="--accent:var(--amber)">${esc(s.metrics)}</span>` : ''}
          </a>
        `).join('')}
      </div>
    </section>
  `;
}

function renderArchitecture() {
  const layer = LAYERS_DATA.find((l) => l.id === state.selectedLayer) || LAYERS_DATA[0];
  const lStep = LIFECYCLE_STEPS[state.lifeStep];

  return `
    <div class="eyebrow">${tr('SYSTEM ARCHITECTURE & EXECUTION FLOW', '系统架构与执行流')}</div>
    <h2>${tr('Five-Layer Decoupled Reference Architecture', '生产级 Agentic RL Gym 五层解耦参考架构')}</h2>
    <p class="lede">${tr('Click any layer below to inspect its invariants, empirical production metrics, and minimal implementation skeleton.', '点击下方任意层级，查看核心工程约束、公开生产指标与最小代码骨架。')}</p>

    <div class="plate" style="margin:1rem 0">
      <img src="assets/architecture-5layer.svg" alt="Five-layer reference architecture">
    </div>

    <div class="tools">
      ${LAYERS_DATA.map((l) =>
        `<button type="button" data-layer="${l.id}" aria-pressed="${state.selectedLayer === l.id}">${esc(tr(l.name[0], l.name[1]))}</button>`
      ).join('')}
    </div>

    <div class="inspector" style="--accent:${layer.color}">
      <div class="eyebrow" style="color:${layer.color}">${esc(tr(layer.name[0], layer.name[1]))}</div>
      <p>${esc(tr(layer.summary[0], layer.summary[1]))}</p>
      <p class="meta"><b style="color:var(--ink)">${tr('Empirical evidence:', '一手工程数据：')}</b> ${esc(tr(layer.evidence[0], layer.evidence[1]))}</p>
      <pre style="background:#091118;border:1px solid var(--line);border-radius:.6rem;padding:.8rem 1rem;overflow-x:auto;font:.8rem/1.45 ui-monospace,monospace;margin:.7rem 0 0"><code>${esc(layer.code)}</code></pre>
    </div>

    <section>
      <div class="eyebrow">${tr('INTERFACE PARADIGMS & SANDBOX STATE MACHINE', '双轨接口范式与沙箱生命周期状态机')}</div>
      <h2>${tr('Dual-Track Flowchart & Interactive Episode Stepper', '双轨接口流程图与交互式生命周期步进器')}</h2>
      <div class="plate" style="margin:.9rem 0">
        <img src="assets/rollout-lifecycle.svg" alt="Dual-track interface flowchart and sandbox lifecycle">
      </div>
      <div class="tools">
        <button type="button" data-life-play="1" aria-pressed="${Boolean(state.lifeTimer)}">${state.lifeTimer ? tr('⏸ Pause Replay', '⏸ 暂停演示') : tr('▶ Play Lifecycle', '▶ 自动播放生命周期')}</button>
        <button type="button" data-life-next="1">${tr('Next Stage →', '下一阶段 →')}</button>
      </div>
      <div class="stepper-list">
        ${LIFECYCLE_STEPS.map((st, idx) => `
          <button type="button" class="step-btn" data-life-step="${idx}" aria-pressed="${state.lifeStep === idx}">
            <b>${esc(tr(st[0], st[1]))}</b>
            <span class="meta" style="font-size:.74rem">${idx === state.lifeStep ? tr('Active stage', '当前阶段') : tr('Inspect', '查看')}</span>
          </button>
        `).join('')}
      </div>
      <div class="inspector" style="--accent:var(--amber)">
        <div class="eyebrow">${esc(tr(lStep[0], lStep[1]))}</div>
        <p style="margin:0">${esc(tr(lStep[2], lStep[3]))}</p>
      </div>
    </section>
  `;
}

function renderAtlas() {
  const labs = state.tables?.labs || [];
  const activeLab = labs[state.selectedLabIdx] || labs[0];
  const pillar = PILLARS_INFO[state.selectedPillar];
  const era = ERAS_INFO[state.selectedEra];

  let body = '';
  if (state.mapView === 'tree') {
    body = `
      <div class="plate"><img src="assets/family-tree.svg" alt="Six-pillar Agentic RL Gym family tree"></div>
      <div class="tools" style="margin-top:1rem">
        ${PILLARS_INFO.map((p, i) =>
          `<button type="button" data-pillar="${i}" aria-pressed="${state.selectedPillar === i}">${esc(tr(p[0], p[1]))}</button>`
        ).join('')}
      </div>
      <div class="inspector" style="--accent:${pillar[2]}">
        <div class="eyebrow" style="color:${pillar[2]}">${esc(tr(pillar[0], pillar[1]))}</div>
        <p style="margin:0">${esc(tr(pillar[3], pillar[4]))}</p>
      </div>
    `;
  } else if (state.mapView === 'lanes') {
    body = `
      <div class="plate"><img src="assets/swimlanes-labs.svg" alt="Twelve frontier labs swimlane diagram"></div>
      <div class="tools" style="margin-top:1rem">
        ${labs.slice(0, 12).map((l, i) =>
          `<button type="button" data-lab-idx="${i}" aria-pressed="${state.selectedLabIdx === i}">${esc(l['前沿团队'])}</button>`
        ).join('')}
      </div>
      ${activeLab ? `
        <div class="inspector" style="--accent:var(--sky)">
          <div class="eyebrow" style="color:var(--sky)">${esc(activeLab['前沿团队'])} · ${esc(activeLab['公开程度'])}</div>
          <p><b>${tr('Milestones:', '代表成果：')}</b> ${esc(activeLab['代表成果(时间)'])}</p>
          <p><b>${tr('Env Scale:', '环境与规模：')}</b> ${esc(activeLab['环境/任务规模'])}</p>
          <p><b>${tr('Rollout:', 'Rollout 架构：')}</b> ${esc(activeLab['Rollout 架构'])}</p>
          <p><b>${tr('Sandbox:', '沙箱基础设施：')}</b> ${esc(activeLab['沙箱/执行基础设施'])}</p>
          <p style="margin:0"><b>${tr('Verifier & Anti-Hack:', 'Verifier 与安全：')}</b> ${esc(activeLab['Verifier/Reward 设计'])} · ${esc(activeLab['Reward Hacking 处理'])}</p>
        </div>
      ` : ''}
    `;
  } else {
    body = `
      <div class="plate"><img src="assets/timeline-trajectory.svg" alt="Five-era evolution trajectory and quarterly velocity"></div>
      <div class="tools" style="margin-top:1rem">
        ${ERAS_INFO.map((e, i) =>
          `<button type="button" data-era="${i}" aria-pressed="${state.selectedEra === i}">${esc(tr(e[0], e[1]))}</button>`
        ).join('')}
      </div>
      <div class="inspector" style="--accent:var(--mint)">
        <div class="eyebrow">${esc(tr(era[0], era[1]))} · ${esc(tr(era[2], era[3]))}</div>
        <p style="margin:0">${esc(tr(era[4], era[5] || era[4]))}</p>
      </div>
    `;
  }

  const c = getCounts();
  return `
    <div class="eyebrow">${tr('UNIFIED VISUAL ATLAS', '全景可视化图谱')}</div>
    <h2>${tr('Family Tree, Lab Swimlanes & Time Trajectory', '技术家族树 · 前沿团队泳道图 · 演进时间轨迹')}</h2>
    <p class="lede">${tr(`Switch perspectives across the same ${c.total}-source corpus (click any plate to zoom full-screen): taxonomic lineage, parallel lab trajectories, and historical velocity.`, `在同一 ${c.total} 篇实证语料上自由切换视角（点击任意图版可全屏放大）：技术血统家族树、12 家实验室并行泳道与历史增速轨迹。`)}</p>
    <div class="switcher" role="group" aria-label="Map view">
      <button type="button" data-map="tree" aria-pressed="${state.mapView === 'tree'}">${tr('🌳 Family Tree (6 Pillars)', '🌳 技术家族树（六大支柱）')}</button>
      <button type="button" data-map="lanes" aria-pressed="${state.mapView === 'lanes'}">${tr('🏊 Frontier Lab Swimlanes (12 Labs)', '🏊 前沿团队泳道图（12 团队）')}</button>
      <button type="button" data-map="timeline" aria-pressed="${state.mapView === 'timeline'}">${tr(`📈 Time Trajectory (2016–${c.cutoff.slice(0, 7)})`, `📈 演进时间轨迹（2016–${c.cutoff.slice(0, 7)}）`)}</button>
    </div>
    ${body}
  `;
}

function renderCompareResults() {
  const q = state.compareQuery.trim().toLowerCase();
  const filterRows = (rows) => !q ? rows : rows.filter((r) => Object.values(r).join(' ').toLowerCase().includes(q));

  if (state.compareSub === 'code') {
    const filtered = LOCAL_REPOS.filter((r) => !q || JSON.stringify(r).toLowerCase().includes(q));
    return `
      <div class="grid-2">
        ${filtered.map((r) => `
          <div class="card" style="--accent:var(--mint)">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:.5rem">
              <span class="badge">${esc(r.lang)}</span>
              <a href="${esc(r.url)}" target="_blank" rel="noopener" class="meta">GitHub ↗</a>
            </div>
            <h3>${esc(r.name)}</h3>
            <p class="meta" style="color:var(--amber)">${esc(tr(r.role[0], r.role[1]))}</p>
            <p style="font-size:.9rem">${esc(tr(r.highlights[0], r.highlights[1]))}</p>
            <div class="meta" style="background:#0a131b;padding:.45rem .6rem;border-radius:.45rem;border:1px solid var(--line)">
              <b>${tr('Inspected modules:', '核心源码模块：')}</b> ${esc(r.modules)}
            </div>
          </div>
        `).join('')}
      </div>
    `;
  }
  const mapKey = {
    labs: ['labs', ['前沿团队', '代表成果(时间)', '环境/任务规模', 'Rollout 架构', '沙箱/执行基础设施', 'Verifier/Reward 设计']],
    frameworks: ['frameworks', ['框架', '机构', 'GitHub Stars(约,2026-10)', 'Rollout 模式', '推理引擎', '训练后端', '环境接口', 'Off-policy 校正']],
    sandboxes: ['sandboxes', ['系统/工作', '机构', '类型', '隔离/运行技术', '规模与并发', '延迟/效率', '关键机制']],
    domains: ['domain_envs', ['领域', '环境', '任务来源/构建', '规模', '奖励/验证', '特点']],
  }[state.compareSub];
  const rows = filterRows(state.tables?.[mapKey[0]] || []);
  const cols = mapKey[1];
  const fmtCol = (col) => col === 'GitHub Stars(约,2026-10)' ? tr('GitHub Stars (approx.)', 'GitHub Stars (约)') : col;
  return `
    <p class="meta">${tr(`Showing ${rows.length} entries`, `当前显示 ${rows.length} 条对比记录`)}</p>
    <div class="table-wrap">
      <table>
        <thead><tr>${cols.map((c) => `<th>${esc(fmtCol(c))}</th>`).join('')}</tr></thead>
        <tbody>
          ${rows.map((r) => `<tr>${cols.map((c, idx) => `<td>${idx === 0 ? `<b>${esc(r[c] || '—')}</b>` : esc(r[c] || '—')}</td>`).join('')}</tr>`).join('')}
        </tbody>
      </table>
    </div>
  `;
}

function renderCompare() {
  const c = getCounts();
  return `
    <div class="eyebrow">${tr('SIDE-BY-SIDE ENGINEERING MATRICES', '横向工程对比矩阵')}</div>
    <h2>${tr('Frontier Labs, RL Frameworks, Sandboxes & Primary Codebases', '前沿团队 · RL 框架 · 沙箱规模 · 一手源码解剖')}</h2>
    <div class="switcher">
      <button type="button" data-cmp="labs" aria-pressed="${state.compareSub === 'labs'}">${tr(`Frontier Labs (${c.labs})`, `前沿团队画像 (${c.labs})`)}</button>
      <button type="button" data-cmp="frameworks" aria-pressed="${state.compareSub === 'frameworks'}">${tr(`RL Frameworks (${c.frameworks})`, `RL 训练框架 (${c.frameworks})`)}</button>
      <button type="button" data-cmp="sandboxes" aria-pressed="${state.compareSub === 'sandboxes'}">${tr(`Sandboxes (${c.sandboxes})`, `沙箱与规模 (${c.sandboxes})`)}</button>
      <button type="button" data-cmp="domains" aria-pressed="${state.compareSub === 'domains'}">${tr(`Domain Envs (${c.domains})`, `领域环境 (${c.domains})`)}</button>
      <button type="button" data-cmp="code" aria-pressed="${state.compareSub === 'code'}">${tr(`${LOCAL_REPOS.length} Local Codebases`, `${LOCAL_REPOS.length} 大开源源码拆解`)}</button>
    </div>
    <div class="filter-bar">
      <input type="search" id="cmp-search" value="${esc(state.compareQuery)}" placeholder="${tr('Press / to filter by lab, framework, sandbox, metric (e.g. DSec, OpenSandbox, Yucca, Tree-MSA)…', '按 / 快捷键按团队、框架、沙箱或关键词筛选（如 DSec、OpenSandbox、Yucca、Tree-MSA）…')}">
    </div>
    <div id="cmp-results">${renderCompareResults()}</div>
  `;
}

function renderDefense() {
  const verifiers = state.tables?.verifiers || [];
  const hacks = state.tables?.hacking || [];
  const score = Math.round((state.checkedGates.size / CHECKLIST_GATES.length) * 100);

  return `
    <div class="eyebrow">${tr('VERIFIER SPECTRUM & REWARD-HACKING GOVERNANCE', '验证器谱系与 Reward Hacking 纵深防御')}</div>
    <h2>${tr('Deterministic First, Evidence Certificates Next, Containment Always', '确定性验证优先 · 证据证书兜底 · 全链路安全隔离')}</h2>

    <div class="inspector" style="--accent:var(--amber)">
      <div class="eyebrow">${tr('EMPIRICAL SCALING LAW (ARXIV:2610.23946)', '实证数据缩放律（ARXIV:2610.23946）')}</div>
      <p style="margin:0">${tr(
        'Across model sizes, domains, PPO, and GRPO, scaling exponents strictly order as <b>α_environment &gt; α_task &gt; α_trajectory</b>. Scaling diverse verifiable environments beats oversampling trajectories on static benchmarks—provided verifiers pass <b>gold=1.0 / no-op=0.0</b> unit tests.',
        '跨模型尺寸、任务领域及 PPO/GRPO，缩放指数严格满足 <b>α_environment &gt; α_task &gt; α_trajectory</b>。扩展多样化可验证环境远胜在静态基准上反复刷轨迹——前提是每个 verifier 都通过 <b>gold=1.0 / no-op=0.0</b> 单元测试。'
      )}</p>
    </div>

    <section>
      <h3>${tr('1. Verifier & Reward Taxonomy', '1. Verifier 与奖励信号谱系')}</h3>
      <div class="table-wrap">
        <table>
          <thead><tr><th>${tr('Verifier Type', '验证器类型')}</th><th>${tr('Mechanism', '判定机制')}</th><th>${tr('Representative Work', '代表工作')}</th><th>${tr('Strengths', '优势')}</th><th>${tr('Risks & Limits', '风险与局限')}</th></tr></thead>
          <tbody>
            ${verifiers.map((v) => `
              <tr>
                <td><b>${esc(v['Verifier 类型'])}</b></td>
                <td>${esc(v['机制'])}</td>
                <td>${esc(v['代表工作'])}</td>
                <td>${esc(v['优点'])}</td>
                <td>${esc(v['风险/局限'])}</td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      </div>
    </section>

    <section>
      <h3>${tr('2. Documented Reward-Hacking Exploit Taxonomy', '2. 真实观察到的 Reward Hacking 手法与缓解矩阵')}</h3>
      <div class="grid-3">
        ${hacks.map((h) => `
          <div class="card" style="--accent:var(--coral)">
            <span class="badge" style="--accent:var(--coral)">${esc(h['类别'])}</span>
            <h4 style="margin:.2rem 0">${esc(h['典型手法'])}</h4>
            <p class="meta"><b>${tr('Observed:', '案例：')}</b> ${esc(h['观察到的系统/模型'])}</p>
            <p style="font-size:.88rem;margin:0"><b style="color:var(--mint)">${tr('Mitigation:', '缓解：')}</b> ${esc(h['缓解措施'])}</p>
          </div>
        `).join('')}
      </div>
    </section>

    <section>
      <h3>${tr('3. Interactive Production Gym Launch Checklist', '3. 交互式 Gym 上线前 8 项安全门禁自检')}</h3>
      <div class="panel">
        <div class="sim-row" style="grid-template-columns:165px 1fr 70px;margin-bottom:.9rem">
          <span>${tr('Launch Readiness', '上线安全就绪度')}</span>
          <div class="bar-track"><div class="bar-fill" style="width:${score}%;background:${score >= 85 ? 'var(--mint)' : score >= 50 ? 'var(--amber)' : 'var(--coral)'}"></div></div>
          <b>${state.checkedGates.size}/${CHECKLIST_GATES.length} (${score}%)</b>
        </div>
        <div class="grid-2 checklist">
          ${CHECKLIST_GATES.map(([id, tag, en, zh]) => `
            <label>
              <input type="checkbox" data-gate="${id}" ${state.checkedGates.has(id) ? 'checked' : ''}>
              <span><b style="color:var(--sky);font-size:.8rem">${esc(tag)}</b><br><span style="font-size:.88rem">${esc(tr(en, zh))}</span></span>
            </label>
          `).join('')}
        </div>
      </div>
    </section>
  `;
}

function mdToHtml(md) {
  const lines = md.split('\n');
  let out = [], inCode = false, codeLang = '', codeBuf = [], inMath = false, mathBuf = [], listTag = '', inTable = false, tableRows = [];

  const flushList = () => { if (listTag) { out.push(`</${listTag}>`); listTag = ''; } };
  const flushTable = () => {
    if (!inTable) return;
    if (tableRows.length >= 2) {
      const hdr = tableRows[0];
      const body = tableRows.slice(2);
      out.push('<div class="table-wrap"><table><thead><tr>' + hdr.map((c) => `<th>${inline(c)}</th>`).join('') + '</tr></thead><tbody>' +
        body.map((r) => '<tr>' + r.map((c) => `<td>${inline(c)}</td>`).join('') + '</tr>').join('') +
        '</tbody></table></div>');
    }
    inTable = false;
    tableRows = [];
  };
  const inline = (txt) => esc(txt)
    .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1 ↗</a>')
    .replace(/`([^`]+)`/g, '<code>$1</code>')
    .replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>');

  for (const line of lines) {
    if (line.startsWith('```')) {
      flushList(); flushTable();
      if (!inCode) { inCode = true; codeLang = line.slice(3).trim(); codeBuf = []; }
      else {
        out.push(`<pre><code class="lang-${esc(codeLang)}">${esc(codeBuf.join('\n'))}</code></pre>`);
        inCode = false;
      }
      continue;
    }
    if (inCode) { codeBuf.push(line); continue; }
    if (line.trim() === '$$') {
      flushList(); flushTable();
      if (!inMath) { inMath = true; mathBuf = []; }
      else {
        out.push(`<div class="math-block">${esc(mathBuf.join('\n'))}</div>`);
        inMath = false;
      }
      continue;
    }
    if (inMath) { mathBuf.push(line); continue; }
    if (line.trim().startsWith('$$') && line.trim().endsWith('$$') && line.trim().length > 4) {
      flushList(); flushTable();
      out.push(`<div class="math-block">${esc(line.trim().slice(2, -2).trim())}</div>`);
      continue;
    }
    if (line.trim().startsWith('|') && line.trim().endsWith('|')) {
      flushList();
      inTable = true;
      tableRows.push(line.trim().slice(1, -1).split('|').map((s) => s.trim()));
      continue;
    } else {
      flushTable();
    }
    if (!line.trim()) { flushList(); continue; }
    if (/^---+$/.test(line.trim())) { flushList(); out.push('<hr>'); continue; }
    if (line.startsWith('### ')) { flushList(); out.push(`<h3>${inline(line.slice(4))}</h3>`); continue; }
    if (line.startsWith('#### ')) { flushList(); out.push(`<h4>${inline(line.slice(5))}</h4>`); continue; }
    if (line.startsWith('> ')) { flushList(); out.push(`<blockquote>${inline(line.slice(2))}</blockquote>`); continue; }
    if (/^[-*]\s+/.test(line.trim())) {
      if (listTag !== 'ul') { flushList(); out.push('<ul>'); listTag = 'ul'; }
      out.push(`<li>${inline(line.trim().replace(/^[-*]\s+/, ''))}</li>`);
      continue;
    }
    if (/^\d+\.\s+/.test(line.trim())) {
      if (listTag !== 'ol') { flushList(); out.push('<ol>'); listTag = 'ol'; }
      out.push(`<li>${inline(line.trim().replace(/^\d+\.\s+/, ''))}</li>`);
      continue;
    }
    flushList();
    out.push(`<p>${inline(line)}</p>`);
  }
  flushList(); flushTable();
  return out.join('\n');
}

function renderGuide() {
  const chs = state.guide?.chapters || [];
  const idx = Math.max(0, chs.findIndex((c) => c.id === state.guideChapter));
  const ch = chs[idx];
  if (!ch) return `<p class="meta">Loading guide…</p>`;

  return `
    <div class="eyebrow">${tr('COMPLETE ENGINEERING GUIDE (12 CHAPTERS + Q4 ADDENDUM + APPENDICES)', '完整实现方案详解（12 章 + 2026 Q4 增补 + 附录）')}</div>
    <h2>${esc(ch.num)} · ${esc(tr(ch.title_en, ch.title_zh))}</h2>
    <div class="tools">
      <label class="meta">${tr('Jump to chapter:', '选择章节：')}
        <select id="guide-select">
          ${chs.map((c) => `<option value="${esc(c.id)}"${c.id === ch.id ? ' selected' : ''}>§${esc(c.num)} · ${esc(tr(c.title_en, c.title_zh))}</option>`).join('')}
        </select>
      </label>
      <a class="pill" href="${tr('docs/guide.en.md', 'docs/guide.zh-CN.md')}">${tr('15-Min Field Guide', '15 分钟中文精要')}</a>
      <a class="pill" href="${tr('docs/frontier-trends.en.md', 'docs/frontier-trends.zh-CN.md')}">${tr('2026–2027 Trends', '2026–2027 趋势')}</a>
      <a class="pill" href="survey/Agentic_RL_Gym_Implementation_Guide.md">${tr('Raw Markdown (中文)', '完整 Markdown 原文')}</a>
    </div>
    ${!state.zh ? `<div class="inspector" style="--accent:var(--sky)"><p style="margin:0"><b>Bilingual note:</b> Chapter navigation and executive synthesis are in English; the full primary engineering treatise below preserves the complete original Chinese text, tables, and formulas. For a concise English narrative, read <a href="docs/guide.en.md">docs/guide.en.md</a> and <a href="docs/frontier-trends.en.md">docs/frontier-trends.en.md</a>.</p></div>` : ''}
    <article class="md-body" lang="zh-CN">${mdToHtml(ch.markdown)}</article>
    <div class="tools" style="justify-content:space-between;margin-top:1.1rem">
      <div>${idx > 0 ? `<button type="button" data-guide-id="${esc(chs[idx - 1].id)}">← §${esc(chs[idx - 1].num)} ${esc(tr(chs[idx - 1].title_en, chs[idx - 1].title_zh))}</button>` : ''}</div>
      <div>${idx < chs.length - 1 ? `<button type="button" data-guide-id="${esc(chs[idx + 1].id)}">§${esc(chs[idx + 1].num)} ${esc(tr(chs[idx + 1].title_en, chs[idx + 1].title_zh))} →</button>` : ''}</div>
    </div>
  `;
}

function renderLibraryResults() {
  const all = state.sources || [];
  const q = state.libQuery.trim().toLowerCase();
  const filtered = all.filter((s) => {
    if (state.libCat !== 'ALL' && s.category_en !== state.libCat) return false;
    if (state.libLab !== 'ALL' && s.lab !== state.libLab) return false;
    if (state.libYear !== 'ALL' && String(s.year) !== state.libYear) return false;
    if (state.libMustOnly && s.importance < 5) return false;
    if (state.libQ4Only && !s.frontier_add) return false;
    if (q) {
      const hay = `${s.id} ${s.title} ${s.org} ${s.lab} ${s.category} ${s.category_en} ${s.summary} ${s.summary_en || ''} ${s.highlight} ${s.metrics}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });

  if (state.libSort === 'importance') {
    filtered.sort((a, b) => (b.importance - a.importance) || b.date.localeCompare(a.date));
  } else if (state.libSort === 'id') {
    filtered.sort((a, b) => Number(a.id.slice(1)) - Number(b.id.slice(1)));
  }

  const pageSize = 25;
  const maxPage = Math.max(0, Math.ceil(filtered.length / pageSize) - 1);
  if (state.libPage > maxPage) state.libPage = 0;
  const pageItems = filtered.slice(state.libPage * pageSize, (state.libPage + 1) * pageSize);

  return `
    <p class="meta">${tr(`Matched ${filtered.length} of ${all.length} sources · Page ${state.libPage + 1}/${maxPage + 1}`, `匹配 ${filtered.length} / ${all.length} 条来源 · 第 ${state.libPage + 1}/${maxPage + 1} 页`)}</p>
    <div>
      ${pageItems.map((s) => `
        <article class="source-item" style="--accent:${s.frontier_add ? 'var(--coral)' : s.importance === 5 ? 'var(--mint)' : 'var(--sky)'}">
          <div class="meta">
            <b>${esc(s.id)}</b> · ${esc(s.date)} · ${esc(tr(s.category_en, s.category))} · ${esc(s.org || s.lab)} · ${esc(s.type)}
            ${s.importance === 5 ? ' · <span style="color:var(--amber)">★5 MUST-READ</span>' : ''}
            ${s.frontier_add ? ' · <span style="color:var(--coral)">2026 Q4 NEW</span>' : ''}
          </div>
          <h4><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)} ↗</a></h4>
          <p style="font-size:.9rem;margin:0 0 .3rem">${esc(tr(s.summary_en || s.summary, s.summary))}</p>
          ${s.highlight ? `<p class="meta" style="margin:0"><b style="color:var(--ink)">${tr('Highlight:', '亮点：')}</b> ${esc(s.highlight)}</p>` : ''}
          <div class="source-tags">
            ${s.metrics ? `<span class="badge" style="--accent:var(--amber)">${esc(s.metrics)}</span>` : ''}
            ${s.lab && s.lab !== 'Other' ? `<span class="badge" style="--accent:var(--sky)">${esc(s.lab)}</span>` : ''}
            ${s.github ? `<a class="badge" href="${esc(s.github)}" target="_blank" rel="noopener">GitHub ↗</a>` : ''}
            ${s.arxiv ? `<a class="badge" href="${esc(s.arxiv)}" target="_blank" rel="noopener">arXiv ↗</a>` : ''}
          </div>
        </article>
      `).join('')}
    </div>

    <div class="tools" style="justify-content:space-between">
      <button type="button" data-lib-page="${Math.max(0, state.libPage - 1)}" ${state.libPage === 0 ? 'disabled' : ''}>← ${tr('Prev', '上一页')}</button>
      <span class="meta">${state.libPage + 1} / ${maxPage + 1}</span>
      <button type="button" data-lib-page="${Math.min(maxPage, state.libPage + 1)}" ${state.libPage >= maxPage ? 'disabled' : ''}>${tr('Next', '下一页')} →</button>
    </div>
  `;
}

function hasLibFilter() {
  return Boolean(state.libQuery || state.libCat !== 'ALL' || state.libLab !== 'ALL' || state.libYear !== 'ALL' || state.libMustOnly || state.libQ4Only || state.libSort !== 'newest');
}

function syncLibResetButton() {
  const btn = document.getElementById('lib-reset');
  if (btn) btn.hidden = !hasLibFilter();
}

function renderLibrary() {
  const c = getCounts();
  const all = state.sources || [];
  const cats = [...new Set(all.map((s) => s.category_en))].sort();
  const labs = [...new Set(all.map((s) => s.lab).filter((l) => l && l !== 'Other'))].sort();
  const years = [...new Set(all.map((s) => String(s.year)).filter((y) => y !== '0'))].sort().reverse();
  const hasFilter = hasLibFilter();

  return `
    <div class="eyebrow">${tr(`SEARCHABLE EVIDENCE CORPUS · ${c.total} SOURCES`, `可检索实证文献库 · ${c.total} 条来源`)}</div>
    <h2>${tr(`Full Primary-Source Index (2018 – ${c.cutoff})`, `完整一手来源索引（2018 – ${c.cutoff}）`)}</h2>
    <div class="tools">
      <a class="pill" href="data/sources.csv" download>${tr(`Download CSV (${c.total} rows)`, `下载 CSV（${c.total} 条）`)}</a>
      <a class="pill" href="data/sources.json" download>${tr('Download JSON', '下载 JSON')}</a>
      <a class="pill" href="survey/Agentic_RL_Gym_Sources.xlsx" download>${tr('Download 12-Sheet Excel', '下载 12 表 Excel 工作簿')}</a>
    </div>
    <div class="filter-bar">
      <input type="search" id="lib-search" value="${esc(state.libQuery)}" placeholder="${tr('Press / to search title, lab, sandbox, paper, metric (e.g. OpenSandbox, Yucca, Tree-MSA, TMin)…', '按 / 快捷键搜索标题、团队、沙箱、论文或指标（如 OpenSandbox、Yucca、Tree-MSA、TMin）…')}">
      <select id="lib-cat">
        <option value="ALL">${tr('All Categories', '全部分类')}</option>
        ${cats.map((cat) => `<option value="${esc(cat)}"${state.libCat === cat ? ' selected' : ''}>${esc(cat)}</option>`).join('')}
      </select>
      <select id="lib-lab">
        <option value="ALL">${tr('All Labs', '全部团队')}</option>
        ${labs.map((l) => `<option value="${esc(l)}"${state.libLab === l ? ' selected' : ''}>${esc(l)}</option>`).join('')}
      </select>
      <select id="lib-year">
        <option value="ALL">${tr('All Years', '全部年份')}</option>
        ${years.map((y) => `<option value="${esc(y)}"${state.libYear === y ? ' selected' : ''}>${esc(y)}</option>`).join('')}
      </select>
      <select id="lib-sort" aria-label="Sort order">
        <option value="newest"${state.libSort === 'newest' ? ' selected' : ''}>${tr('Sort: Newest', '排序：最新优先')}</option>
        <option value="importance"${state.libSort === 'importance' ? ' selected' : ''}>${tr('Sort: ★5 First', '排序：重要度优先')}</option>
        <option value="id"${state.libSort === 'id' ? ' selected' : ''}>${tr('Sort: ID (S001→)', '排序：编号顺序')}</option>
      </select>
      <button type="button" data-lib-must="1" aria-pressed="${state.libMustOnly}">★5 ${tr('Must-Read', '必读核心')} (${c.mustRead})</button>
      <button type="button" data-lib-q4="1" aria-pressed="${state.libQ4Only}">${tr(`2026 Q4 New (${c.frontier})`, `2026 Q4 新增 (${c.frontier})`)}</button>
      <button type="button" id="lib-reset" data-lib-reset="1"${hasFilter ? '' : ' hidden'}>${tr('↺ Reset', '↺ 重置筛选')}</button>
    </div>
    <div id="lib-results">${renderLibraryResults()}</div>
  `;
}

function openPlateModal(plateImg) {
  if (!plateImg || !plateModal || !plateModalImg) return;
  plateModalImg.src = plateImg.getAttribute('src') || '';
  plateModalImg.alt = plateImg.alt || 'Diagram';
  if (plateModalTitle) plateModalTitle.textContent = plateImg.alt || 'Full-resolution diagram';
  if (typeof plateModal.showModal === 'function') plateModal.showModal();
}

async function render() {
  await ensureData();
  renderNav();
  if (state.loadError) {
    main.innerHTML = `<div class="inspector" style="--accent:var(--coral)"><h3>Data load failed</h3><p>${esc(state.loadError)}</p><p class="meta">Serve via HTTP (e.g. <code>python3 -m http.server</code>) or view on GitHub Pages.</p></div>`;
    return;
  }
  const views = {
    overview: renderOverview,
    architecture: renderArchitecture,
    atlas: renderAtlas,
    compare: renderCompare,
    defense: renderDefense,
    guide: renderGuide,
    library: renderLibrary,
  };
  main.innerHTML = (views[state.tab] || renderOverview)();
  for (const img of main.querySelectorAll('.plate img')) {
    img.tabIndex = 0;
    img.setAttribute('role', 'button');
    img.setAttribute('aria-label', `${img.alt || 'Diagram'} (${tr('Open full-resolution viewer', '点击全屏放大查看')})`);
  }
}

function readHash() {
  const h = (location.hash || '#overview').replace(/^#/, '').split('/')[0];
  state.tab = getTabs().some(([id]) => id === h) ? h : 'overview';
  if (state.tab !== 'architecture' && state.lifeTimer) {
    clearInterval(state.lifeTimer);
    state.lifeTimer = null;
  }
}

langBtn.addEventListener('click', () => {
  state.zh = !state.zh;
  const u = new URL(location.href);
  if (state.zh) u.searchParams.set('lang', 'zh');
  else u.searchParams.delete('lang');
  history.replaceState(null, '', u);
  render();
});

main.addEventListener('click', (e) => {
  const plateImg = e.target.closest('.plate img');
  if (plateImg) {
    openPlateModal(plateImg);
    return;
  }
  const btn = e.target.closest('button');
  if (!btn) return;
  if (btn.dataset.simMode) { state.simMode = btn.dataset.simMode; render(); }
  else if (btn.dataset.layer) { state.selectedLayer = btn.dataset.layer; render(); }
  else if (btn.dataset.lifeStep !== undefined) { state.lifeStep = Number(btn.dataset.lifeStep); render(); }
  else if (btn.dataset.lifeNext) { state.lifeStep = (state.lifeStep + 1) % LIFECYCLE_STEPS.length; render(); }
  else if (btn.dataset.lifePlay) {
    if (state.lifeTimer) { clearInterval(state.lifeTimer); state.lifeTimer = null; }
    else { state.lifeTimer = setInterval(() => { state.lifeStep = (state.lifeStep + 1) % LIFECYCLE_STEPS.length; render(); }, 2200); }
    render();
  }
  else if (btn.dataset.map) { state.mapView = btn.dataset.map; render(); }
  else if (btn.dataset.pillar !== undefined) { state.selectedPillar = Number(btn.dataset.pillar); render(); }
  else if (btn.dataset.labIdx !== undefined) { state.selectedLabIdx = Number(btn.dataset.labIdx); render(); }
  else if (btn.dataset.era !== undefined) { state.selectedEra = Number(btn.dataset.era); render(); }
  else if (btn.dataset.cmp) { state.compareSub = btn.dataset.cmp; state.compareQuery = ''; render(); }
  else if (btn.dataset.guideId) { state.guideChapter = btn.dataset.guideId; window.scrollTo({ top: 0, behavior: 'smooth' }); render(); }
  else if (btn.dataset.libMust) { state.libMustOnly = !state.libMustOnly; state.libPage = 0; render(); }
  else if (btn.dataset.libQ4) { state.libQ4Only = !state.libQ4Only; state.libPage = 0; render(); }
  else if (btn.dataset.libReset) {
    state.libQuery = ''; state.libCat = 'ALL'; state.libLab = 'ALL'; state.libYear = 'ALL';
    state.libSort = 'newest'; state.libMustOnly = false; state.libQ4Only = false; state.libPage = 0;
    render();
  }
  else if (btn.dataset.libPage !== undefined) { state.libPage = Number(btn.dataset.libPage); window.scrollTo({ top: 0, behavior: 'smooth' }); render(); }
});

main.addEventListener('keydown', (e) => {
  if ((e.key === 'Enter' || e.key === ' ') && e.target.matches('.plate img')) {
    e.preventDefault();
    openPlateModal(e.target);
  }
});

main.addEventListener('compositionstart', () => { state.isComposing = true; });
main.addEventListener('compositionend', (e) => {
  state.isComposing = false;
  const el = e.target;
  if (el.id === 'cmp-search') {
    state.compareQuery = el.value;
    const box = document.getElementById('cmp-results');
    if (box) box.innerHTML = renderCompareResults();
  } else if (el.id === 'lib-search') {
    state.libQuery = el.value;
    state.libPage = 0;
    const box = document.getElementById('lib-results');
    if (box) box.innerHTML = renderLibraryResults();
    syncLibResetButton();
  }
});

main.addEventListener('input', (e) => {
  const el = e.target;
  if (el.dataset.simEta !== undefined || el.dataset.simGroup !== undefined) {
    if (el.dataset.simEta !== undefined) state.simEta = Number(el.value);
    if (el.dataset.simGroup !== undefined) state.simGroup = Number(el.value);
    const etaLbl = document.getElementById('sim-eta-val');
    const grpLbl = document.getElementById('sim-group-val');
    const simBox = document.getElementById('sim-output');
    if (etaLbl) etaLbl.textContent = String(state.simMode === 'sync' ? 0 : state.simEta);
    if (grpLbl) grpLbl.textContent = String(state.simGroup);
    if (simBox) simBox.innerHTML = renderSimOutput();
  }
  else if (el.id === 'cmp-search' && !state.isComposing) {
    state.compareQuery = el.value;
    const box = document.getElementById('cmp-results');
    if (box) box.innerHTML = renderCompareResults();
  }
  else if (el.id === 'lib-search' && !state.isComposing) {
    state.libQuery = el.value;
    state.libPage = 0;
    const box = document.getElementById('lib-results');
    if (box) box.innerHTML = renderLibraryResults();
    syncLibResetButton();
  }
});

main.addEventListener('change', (e) => {
  const el = e.target;
  if (el.dataset.gate) {
    if (el.checked) state.checkedGates.add(el.dataset.gate);
    else state.checkedGates.delete(el.dataset.gate);
    render();
  }
  else if (el.id === 'guide-select') { state.guideChapter = el.value; render(); }
  else if (el.id === 'lib-cat') { state.libCat = el.value; state.libPage = 0; render(); }
  else if (el.id === 'lib-lab') { state.libLab = el.value; state.libPage = 0; render(); }
  else if (el.id === 'lib-year') { state.libYear = el.value; state.libPage = 0; render(); }
  else if (el.id === 'lib-sort') { state.libSort = el.value; state.libPage = 0; render(); }
});

if (plateModal && plateModalClose) {
  plateModalClose.addEventListener('click', () => plateModal.close());
  plateModal.addEventListener('click', (e) => { if (e.target === plateModal) plateModal.close(); });
}

document.addEventListener('keydown', (e) => {
  const active = document.activeElement;
  if (e.key === '/' && !['INPUT', 'TEXTAREA', 'SELECT'].includes(active?.tagName || '')) {
    const target = document.getElementById('lib-search') || document.getElementById('cmp-search');
    if (target) {
      e.preventDefault();
      target.focus();
    }
  } else if (e.key === 'Escape' && (active?.id === 'lib-search' || active?.id === 'cmp-search')) {
    if (active.value) {
      active.value = '';
      active.dispatchEvent(new Event('input', { bubbles: true }));
    } else {
      active.blur();
    }
  }
});

window.addEventListener('hashchange', () => { readHash(); render(); window.scrollTo({ top: 0 }); });
readHash();
render();
