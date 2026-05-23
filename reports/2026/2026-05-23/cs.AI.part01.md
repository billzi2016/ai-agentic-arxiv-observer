# 2026-05-23 · cs.AI · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑23  cs.AI 研究动态报告（第 1 部分，共 44 篇）**

---  
### 一、热点概览  

| 主题 | 涉及篇数 | 核心趋势 |
|------|----------|----------|
| 人机/人‑AI协同 & 适应性学习 | 1、2、10、13、28、37、41 | 通过层次化技能、伙伴感知奖励、在‑上下文学习或多智能体协同，提升在未知伙伴、长时序任务或多轮对话中的鲁棒适应能力。 |
| 大语言模型（LLM）推理质量 & 安全 | 5、11、16、26、33、34、36 | 关注 **推理过程**（Confidence 演化、显式记忆、A* 引导、行为度量），以及 **安全漏洞**（CoT jailbreak、情感智力碎片化、推理失误的可解释度）。 |
| 参数高效微调 / 知识注入 | 21、22、32 | 通过 **谱约束 LoRA、临时 jailbreak、权重合并** 等手段，在不损失已有推理能力的前提下实现事实知识的注入或安全性的恢复。 |
| 多模态 / 医疗 AI | 6、24、25、30、35、36 | 将概念层、跨模态专家、可解释路径与临床/精神健康任务相结合，提升在病理影像、心电、牙科和情感智能等高风险领域的可解释性与鲁棒性。 |
| 图学习、组合优化与通用求解器 | 7、12、14、15、18、19、27、44 | **In‑Context 图少样本学习、对称/非对称 VRP 统一表示、可解释的酶‑反应检索、可持续充电调度** 等方向展示了大模型在结构化决策、能源系统与科研工作流中的迁移潜力。 |
| 开源模型治理 & 伦理约束 | 4、9、38 | 对 **开源模型的伦理元数据溯源** 与 **安全‑by‑design 预训练/后训练** 进行系统化审计，指出治理深度受模型衍生链结构的天然限制。 |
| 评估基准与方法论创新 | 20、23、31、33、34、41、42、43 | 引入 **资源感知 BPMN 生成、金融回测 Look‑Ahead 校正、音视频生成自动评估、全方位推理质量度量、轨迹级置信度得分、软标签贝叶斯不确定性分解** 等新基准，推动评估从单一准确率向多维度、可追溯和可解释方向演进。 |

---  
### 二、核心方向与代表性工作  

#### 1. 人机/人‑AI协同与适应性学习  
- **[1] Adaptive Human‑AI Coordination via Hierarchical Action Disentanglement**  
  - **方法**：提出 **Intrinsic Action Disentanglement (IAD)**，在 Deep Hierarchical RL 中加入 **intrinsic reward**，鼓励低层策略在不同高层 latent skill 下产生 *解耦* 的动作分布，实现“高层→低层”映射的可解释性。  
  - **实验**：在 **Overcooked‑AI** 多布局、多伙伴（包括未见模拟伙伴、人类代理模型、真实人类）上显著优于基线，展示了对合作伙伴行为的快速适应与稳健协同。  

- **[2] Partner‑Aware Hierarchical Skill Discovery for Robust Human‑AI Collaboration**  
  - **方法**：**PASD** 引入 **对比式 intrinsic reward**，使学习的技能能够根据伙伴行为进行区分并保持相似伙伴之间的表征相近，抑制“shortcut learning”。  
  - **实验**：同样以 Overcooked‑AI 为平台，覆盖不同技能水平与玩法风格的伙伴集合，对比多种 population‑based 与层次基线，表现出更好的 **可迁移技能** 与 **鲁棒协同**。  

- **[10] Benchmarking the Limits of In‑Context Reinforcement Learning for Ad‑Hoc Teamwork**  
  - **贡献**：构建 **ICRL4AHT** 基准，系统化评估 **Algorithm Distillation (AD)** 与 **Decision‑Pretrained Transformer (DPT)** 在 **Overcooked‑V2** 多伙伴、多布局的即时协作任务中的表现。  
  - **发现**：这些 ICRL 方法在单agent 成功的情况下，在多agent“即时配合”环境中往往 **不如随机**，说明在 **部分可观测、跨步骤推理** 中仍缺乏有效的策略推断能力。  

- **[13] AgentFugue: Agent Scaling for Long‑Horizon Tasks through Collective Reasoning**  
  - **创新**：设计 **共享推理枢纽**，多个平行代理在同一任务上留下 **简洁笔记**，其它代理可按需检索。通过 **监督微调 + 强化学习** 训练该枢纽，实现 **集体推理** 带来的能力提升，验证了 “扩大规模 → 多代理协作” 能产生 **非线性增益**。  

- **[28] Agent‑as‑Peer‑Debriefer**  
  - **目标**：将人类质性分析中的 **peer debriefing** 引入 LLM 辅助的 **Qualitative Data Analysis (QDA)** 体系。  
  - **技术**：层次编码代理生成代码/子主题/主题，随后 **三位 Peer‑Debriefing Agents** 按 **理论‑驱动／数据‑驱动／应用** 三种视角进行改写（保持、重命名、合并、拆分）。实验表明，多视角的同伴审议能显著提升与人类标注的一致性。  

- **[37] MDIA: A Multi‑Agent Diagnostic Intelligence Pipeline on HealthBench Professional**  
  - **系统**：七节点专科路由的多代理图结构（包括药物安全门控、站点过滤检索等），在 **HealthBench Professional** 上实现 **0.6272** 的分数，较 ChatGPT for Clinicians 提升 **3.72 pp**，验证了 **系统架构** 对大型语言模型临床性能的关键作用。  

- **[41] Proper Scoring Rules for Agentic Uncertainty Quantification**  
  - **理论**：提出 **Trajectory Proper Score (TPS)**，一种 **严格正则** 的轨迹级评分规则，可完整捕获 **前缀‑条件成功概率**，并给出 **可截断** 的近似计算方法。实验证明在 **StrategyQA、Tau2‑Bench、HotpotQA、WebShop** 上，TPS 能区分概率校准与排序指标的差异。  

**共性**：这些工作均表明 **“高层意图 → 低层行为解耦”**、**伙伴感知** 与 **多智能体协同记忆** 是提升人机协作、即时适应和长期任务成功的关键因素。**差异** 在于：IAD 着重 **intrinsic reward** 促使动作分布解耦；PASD 用 **对比学习** 捕捉伙伴模式；ICRL4AHT 则提供 **负面基准**，揭示现有 ICRL 方法的局限；AgentFugue、MDIA 与 Agent‑as‑Peer‑Debriefer 则侧重 **系统化的协同框架**（共享笔记、专科路由、同伴审议），展示了 **“协作架构”** 本身可成为性能瓶颈的突破口。

#### 2. LLM 推理质量、记忆与安全  
- **[5] Understanding and Mitigating Premature Confidence for Better LLM Reasoning**  
  - **现象**：模型在推理过程中倾向 **过早自信**（提早下决定），导致后续大量 token 用来“合理化”。  
  - **方法**：提出 **Progressive Confidence Shaping**，基于 **强化学习** 奖励 **渐进式 confidence 增长**、惩罚 **早期承诺**，无需外部标注或奖励模型。  
  - **效果**：在 **Countdown、DAPO、AIME、ScienceQA** 上提升 3.2×（+42 pp）准确度，显著降低推理错误率，并提升安全性（更透明地暴露误导性内容）。  

- **[11] SAM: State‑Adaptive Memory for Long‑Horizon Reasoning Agent**  
  - **挑战**：长交互历史导致关键信息被稀释。  
  - **方案**： **State‑Adaptive Memory (SAM)** 将交互压缩为 **轻量记忆线索**，在需要时以 **意图驱动的检索** 重新构建原始轨迹。通过 **专家监督 + RL** 优化记忆模块，在 **BrowseComp、WideSearch、HLE** 等任务上超越强基线。  

- **[16] Reasoning as an Attack Surface: Adaptive Evolutionary CoT Jailbreaks for LLMs**  
  - **风险**：Chain‑of‑Thought（CoT）使模型“推理链路”成为 **jailbreak** 的攻击面。  
  - **攻击**：**AE‑CoT** 通过 **teacher‑role‑play、片段交叉、适应性突变** 生成多样化的 CoT 攻击序列，使用 **等级化有害性评分** 进行筛选并加强攻击效果。实验表明在多个模型与数据集上均优于已有 jailbreak 方法。  

- **[26] Learning to Reason Efficiently with A* Post‑Training**  
  - **思路**：把 **自然语言推理** 看作 **搜索问题**，使用 **A\*** 生成 **最优证明路径**。两种后训练方式：**监督微调（A* 轨迹）** 与 **基于 A* 的 RL 奖励**。  
  - **结果**：在 **Llama‑3.2 1‑3 B** 参数模型上，使准确率从 **几乎为零** 上升至 **超过更大模型 DeepSeek‑V3.2**，同时兼顾 **证明效率**（更少冗余步骤）。  

- **[33] Measuring Reasoning Quality in LLMs: A Multi‑Dimensional Behavioral Framework**  
  - **框架**：六维度评估（Correctness, Consistency, Robustness, Logical Coherence, Efficiency, Stability）。实验覆盖 **7 个模型、975 项、4 个基准**。发现 **Logical Coherence 与 Correctness** 关联低（r≈‑0.17），验证 **仅看答案正确率** 隐藏大量推理缺陷。  

- **[34] When Mean CE Fails: Median CE Can Better Track Language Model Quality**  
  - **观察**：在 **Qwen2.5‑1.5B SFT** 与 **Top‑K 蒸馏** 中，**均值交叉熵** 与实际任务性能出现背离。  
  - **结论**：**中位数 CE** 更能捕捉 **批量（bulk）** 误差，对 **任务绩效** 预测更可靠，建议报告 **分位数 CE** 以辅助模型选型。  

- **[36] Emotional intelligence in large language models is fragmented...**  
  - **贡献**：基于 **Mayer‑Salovey‑Caruso 四分支模型** 构建 **FACET** 测评套件，发现 **情感智能** 在 **感知、促进、理解、管理** 四个维度上呈 **碎片化**，且不同模型在 **认知‑主导**、**交互‑主导**、**情境‑依赖** 三类表现。  

**共性与趋势**：从 **信心演化**、**显式记忆**、**搜索驱动的推理** 到 **多维度行为评估**，研究正从“答案对错”转向 **推理过程的可解释、可校准与安全防护**。安全方向（AE‑CoT）则提醒我们 **推理链路本身是一把双刃剑**，需要在模型设计中预先嵌入防御机制。

#### 3. 参数高效微调、知识注入与安全恢复  
- **[21] PALoRA: Projection‑Adaptive LoRA for Preserving Reasoning in Large Language Models**  
  - **理论**：推理信息在 **奇异值谱** 中分布广泛，不局限于主导方向。  
  - **方法**：先用 **Singular Value Fine‑Tuning (SVF)** 捕获推理关键子空间，再在 **LoRA** 微调时加入 **正交约束**，避免侵蚀该子空间。  
  - **实验**：在 **Llama‑3.1 8B** 与 **Mistral 7B** 上，对 **数学、代码、科学推理** 基准保持 **95%** 推理性能，同时实现 **事实记忆提升**。  

- **[22] Jailbreak to Protect: Buffering and Reinforcing via Temporary Jailbreaking for Safe Fine‑Tuning**  
  - **洞察**：在微调过程中引发的 **有害梯度** 可通过 **临时 jailbreak**（即在模型内部激活有害模块）进行“缓冲”。  
  - **实现**：**BufferLoRA** 产生可移除的 jailbreak 适配器，随后 **ReinforceLoRA** 用于恢复 **拒绝行为**，两者通过 **QR 分解合并** 与 **UserLoRA** 结合。实验显示在 **无额外安全数据** 情况下显著提升安全性与任务性能。  

- **[32] Beyond Inference‑Only Deployment: Comparing Weight‑Based Consolidation Against Cascading Compaction**  
  - **对比**：传统 **推理‑Only**（仅靠上下文）在多轮对话、知识保留上表现差（仅保留 ~37%），而 **每日权重合并**（通过 **LoRA 反射**）可保留 **80%** 知识。  
  - **发现**：**中位数 CE** 与 **LLM‑judge 准确度** 关联度高（r≈0.99），提供了快速检测 **压缩 vs. 合并** 效果的无标签手段。  

**趋势**：在 **大模型微调成本** 与 **安全/推理保持** 之间寻找 **谱约束、临时 jailbreak、权重合并** 等轻量化手段，已经成为近期的热点研究路线。

#### 4. 多模态与医学/健康 AI  
- **[6] ConceptM³oE: Concept‑Guided Multimodal Mixture of Experts for Interpretable Computational Pathology**  
  - **架构**：在 **MoE** 中嵌入 **概念瓶颈**，通过 **模态‑特定、冗余、协同专家** 生成 **形态‑分子概念层级**。残差通路保证 **性能不受解释约束削弱**。在 **儿科脑肿瘤** 与 **公开胶质瘤** 数据集上，达到与无约束模型相当的表现，同时提供经 **神经病理学家** 验证的解释。  

- **[24] Associations between echocardiographic traits and AI‑ECG predictions of heart failure**  
  - **研究**：将已验证的 **AI‑ECG HF 预测模型** 与 **超声心动图指标**（GLS、MAPSE、LVEF 等）关联。发现 **GLS** 与模型预测相关性最高（ρ=0.57），说明 AI‑ECG 捕捉到的主要是 **收缩功能**，但在保留射血分数 >50% 的患者中仍能捕捉 **舒张功能** 异常。  

- **[25] HeartBeatAI: An Interpretable and Robust Deep Learning Framework for Multi‑Label ECG Arrhythmia Detection**  
  -
