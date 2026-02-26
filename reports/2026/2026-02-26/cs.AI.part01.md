# 2026-02-26 · cs.AI · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑26 cs.AI 每日研究动态报告**  
（共 62 篇论文）

---

## 一、热点方向概览

| 热点 | 代表性论文（编号） | 主要关注点 |
|------|-------------------|------------|
| **1. 大语言模型（LLM）元认知与推理调控** | 2, 17, 41, 48, 54 | 通过元认知结构、熵校准、质量度量等手段提升多步推理的可靠性与可解释性。 |
| **2. LLM Agent 体系结构与模块化** | 4, 5, 6, 7, 10, 13, 21, 24, 27, 28, 31, 36, 47, 60, 61, 62 | 设计“模板”“图谱”“缓存”“记忆”“技能库”等新框架，使单一 LLM 能在长时序、工具调用、跨模态等复杂情境下协同工作。 |
| **3. 安全、对齐与合规** | 7, 14, 22, 29, 34, 37, 42, 46, 48 | 以检索‑辩论、控制理论、情境模型、信息隐藏检测等方法实现零‑Shot 适配、可解释安全评估与法规遵循。 |
| **4. 基准与评估体系** | 1, 11, 12, 19, 20, 23, 31, 44, 55, 60, 71 （本页未出现） | 通过大规模真实‑用户数据、可复现的 sandbox、全新指标（RRP、MQI、SIP‑F1、AMA、SC‑Arena 等）量化 LLM Agent 在不同领域的表现。 |
| **5. 专业领域应用** | 5, 9, 12, 15, 16, 18, 25, 26, 27, 33, 38, 41, 52, 56, 57 | 将 LLM Agent 迁移至通信、广告、医学、教育、材料、金融、脑科学、生物安全等高价值场景，重点关注可扩展性与人工‑AI 协作。 |
| **6. 理论与算法基石** | 3, 46, 47, 53, 58, 59, 40 | 引入 **bipredictability**、**agency‑norm 响应**、**模型自由通用 AI**、**信念更新逻辑**、**可识别的反事实** 与 **因果 POMDP** 等概念，为未来可解释、可控的 AI 奠定数学基础。 |
| **7. 优化与规划** | 35, 36, 39, 55, 57 | 通过深度强化学习、LLM‑驱动启发式生成、显式状态转移模型、记忆受限 MCTS 等手段提升大规模组合优化与决策质量。 |

> **趋势解读**  
> 1. **元认知结构化** 正成为提升 LLM 推理精度与效率的核心手段（如 MBT、EGPO、MQI 等）。  
> 2. **模块化 Agent 框架**（Agentic AI、MiroFlow、SkillNet、NextMem 等）正从“单模型 + 工具”向“多模型协作 + 记忆/技能库”演进。  
> 3. **安全‑合规即服务**：CourtGuard、Knob、Steganography‑Gap 等提出 **可拔插、零‑Shot** 的安全判据，预示未来监管将以 **外部证据 + 可审计** 为主。  
> 4. **真实‑场景基准**（MobilityBench、AMA‑Bench、SC‑Arena、HealthBench）快速崛起，推动研究从 “对齐实验室” 向 “真实用户交互” 迁移。  
> 5. **跨模态 / 连续时空**（OmniGAIA、ODEBrain、SPM‑Bench）将 LLM 与物理模拟、流体 PDE、脑电图等高维连续数据桥接，开启 **Agent‑Foundation‑Physics** 的新循环。  

---

## 二、代表性工作细分

### 1. 元认知与推理调控

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **2** | *Metacognitive Behavioral Tuning of Large Language Models for Multi‑Hop Question Answering* | 将 **五阶段元认知结构**（理解‑过滤、规划、执行‑监控、自我纠正、验证）注入推理链路；提出 **MBT‑S** 与 **MBT‑R** 两种实现。 | 设计 **Reach‑Redundancy Profile (RRP)** 与 **Metacognitive Quality Index (MQI)** 两个新度量，量化答案出现时间与元认知信息丰富度。 | 在 HotpotQA、MuSiQue、2WikiMultiHopQA 上取得最高 **Accuracy‑Efficiency Score (AES)**，答题长度缩短 1‑2 量级，冗余下降同等幅度。 |
| **17** | *Know What You Know: Metacognitive Entropy Calibration for Verifiable RL Reasoning* | 将 **不确定性熵** 融入 **RL with Verifiable Rewards (RLVR)**，实现 **不确定性‑奖励匹配**。 | 零开销熵估计（基于 token‑level likelihood），**非对称校准** 只抑制过度自信的失败路径。 | 在数学推理与 QA 基准上显著提升成功率，且在无效 roll‑out 中回收学习信号。 |
| **41** | *PATRA: Pattern‑Aware Alignment and Balanced Reasoning for Time Series Question Answering* | 引入 **趋势‑季节性模式感知** 与 **任务‑感知平衡奖励**，解决时间序列 QA 中的“模式缺失 + 任务冲突”。 | 通过专门的 **Pattern‑Aware Alignment** 模块对时序特征进行抽象，对话链路中插入 **Balanced Reward** 以防弱任务支配。 | 超越强基线，在 APEX、TSQA 等数据集上提升 5‑13% 绝对分数。 |
| **48** | *Mitigating Legibility Tax with Decoupled Prover‑Verifier Games* | 将 **正确性** 与 **可检验性** 解耦；引入 **translator** 负责把高精度解答转化为易检验形式。 | 通过 **Decoupled Prover‑Verifier** 博弈分析，使 equilibria 对应 **忠实且可检** 的翻译器。 | 在多个数学/代码基准中保持原始解答的正确率，同时显著降低 “legibility tax”。 |
| **54** | *Invariant Transformation and Resampling based Epistemic‑Uncertainty Reduction* | 通过对输入做 **不变变换**（几何、颜色、噪声）并 **重采样** 聚合多个推断，削弱 **epistemic** 不确定性。 | 提出 **Resampling‑Aggregation** 框架，无需改变原模型结构，仅在推理阶段使用。 | 在 ImageNet‑C、医学影像等任务上降低错误率 3‑7%，展示了 “轻量级不确定性校准”。 |

### 2. LLM Agent 体系结构与模块化

| 编号 | 论文标题 | 关键框架/概念 | 主要创新 | 实验/表现 |
|------|----------|--------------|----------|-----------|
| **4** | *Cognitive Models and AI Algorithms Provide Templates for Designing Language Agents* | **Agent Template**（角色分配 + 功能组合） | 将认知模型 / 经典 AI 算法映射为模板，系统化已有语言 Agent 的设计思路。 | 综述 30+ 现存 Agent，展示模板可解释性与可复用性。 |
| **5** | *Agentic AI for Intent‑driven Optimization in Cell‑free O‑RAN* | 多 LLM Agent 协同（Supervisor、User‑Weighting、O‑RU‑Mgmt、Monitoring） | 使用 **PEFT** 共享同一 LLM，显著节约显存；在 **能耗** 场景下 O‑RU 激活率下降 41.93%。 | 对 3 条基线在 5‑km 跨域仿真中实现最优能耗‑率平衡。 |
| **6** | *Requesting Expert Reasoning: Augmenting LLM Agents with Learned Collaborative Intervention* | **AHCE** 框架 + **Human Feedback Module (HFM)** | 通过 **学习型策略** 主动请求专家推理，最小化人为干预次数。 | Minecraft 任务成功率提升 32%（普通）/70%（困难）。 |
| **7** | *CourtGuard: A Model‑Agnostic Framework for Zero‑Shot Policy Adaptation in LLM Safety* | **Evidentiary Debate**（多 Agent 辩论 + 文献检索） | 通过外部政策文档支持 **零‑Shot** 安全规则切换；自动数据集生成与审计。 | 在 7 项安全基准、外部 Wikipedia Vandalism（90%）上优于所有微调基线。 |
| **10** | *SideQuest: Model‑Driven KV Cache Management for Long‑Horizon Agentic Reasoning* | **KV‑Cache 压缩** 由 **Large Reasoning Model** 自主评估 token 价值 | 将压缩视作 **辅助任务** 并行执行，避免“记忆污染”。 | Peak token 使用率下降 65%（仅 215 样本训练），准确率仅轻微损失。 |
| **13** | *Toward Personalized LLM‑Powered Agents: Foundations, Evaluation, and Future Directions* | 四大能力：**Profile Modeling / Memory / Planning / Action Execution** | 提出统一 **Capability‑Oriented** 分类，系统化个性化 Agent 设计与评估方法。 | 包含 10+ 公开数据集的评测基准，示例化个人化模型的优势。 |
| **21** | *MiroFlow: Towards High‑Performance and Robust Open‑Source Agent Framework for General Deep Research Tasks* | **Agent Graph** + **Deep Reasoning Mode** + **Robust Workflow** | 同时支撑 **GAIA、BrowseComp、FutureX** 等多任务，且不依赖商业 API。 | 在全部 6 项基准上取得 SOTA（尤其 FutureX 超过 5%）。 |
| **24** | *DeepPresenter: Environment‑Grounded Reflection for Agentic Presentation Generation* | **环境‑驱动的反射**（基于渲染稿的实时反馈） | 通过 **Slide‑State** 观察实现 **自适应修正**，对长视距迭代友好。 | 在 9‑B 微调模型上性能仅 5% 下降却成本降低 70%。 |
| **27** | *OmniGAIA: Towards Native Omni‑Modal AI Agents* | **Omni‑Modal Benchmark (OmniGAIA)** + **OmniAtlas** 原生多模态基础 Agent | **全模态图事件** 生成跨视频/音频/图像任务，结合 **OmniDPO** 微调。 | 在 12‑项跨模态任务上领先 7‑12%（相对）并支持工具调用。 |
| **28** | *General Agent Evaluation* | **统一协议 + 全因子评估平台** | 首次对 **5×5×6** 组合（Agent 架构×LLM×Benchmark）进行系统性对比。 | 发现 **Backbone LLM** 影响最大，架构差异最高 12pp，开源 leaderboard。 |
| **31** | *SPM‑Bench: Benchmarking Large Language Models for Scanning Probe Microscopy* | **自动化高质量 SPM 数据合成** + **SIP‑F1 严格惩罚指标** | 引入 **Anchor‑Gated Sieve** 替代手工标注，提供 **模型性格**（Conservative/ aggressive 等）评估。 | 在 7 大主流 LLM 上揭示真实能力差距，提供公开合成管线。 |
| **36** | *Enhancing CVRP Solver through LLM‑driven Automatic Heuristic Design* | **AILS‑AHD**：LLM 生成 **ruin heuristics** 并进化 | 结合 **演化搜索 + LLM 生成**；新增 **LLM‑加速模块**。 | 在 CVRPLib 大规模基准上 8/10 项取得新最佳解。 |
| **47** | *A Model‑Free Universal AI* | **AIQI**（Universal AI with Q‑Induction） | 首个 **模型自由** 通用 RL 代理，基于 **分布式动作价值函数** 进行归纳。 | 在标准 RL 环境满足 **ε‑optimal** 证明，展示与 AIXI 等模型的差异。 |
| **60** | *SkillNet: Create, Evaluate, and Connect AI Skills* | **技能本体 + 统一评估框架** | 将 200k+ 技能组织为 **可组合、可追踪、可度量** 的资源库；提供 **多维度评估**（安全、完整性等）。 | 在 ALFWorld、WebShop、ScienceWorld 上整体奖励提升 40%，步骤缩减 30%。 |
| **61** | *NextMem: Towards Latent Factual Memory for LLM‑based Agents* | **自回归自动编码器** 构建 **潜在事实记忆**，并通过 **量化** 降低存储。 | 两阶段训练：**重构对齐** + **渐进潜在替换**，兼顾检索与鲁棒性
