# 2025-12-11 · cs.AI · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑11  cs.AI 每日研究动态报告**  
（共 43 篇论文，约 6 900 字，约 4 300 中文字符）  

---

## 一、报告概览  

本日的 cs.AI 论文呈现出 **四大核心趋势**：

| 趋势 | 代表论文 | 关键关键词 |
|------|----------|------------|
| **1. 基础模型透明化·治理与安全** | 1、8、19、29、42 | Foundation Model Transparency Index、Ten Criteria、间接 Prompt Injection、用户情境安全、低质量数据鲁棒性 |
| **2. 大语言模型（LLM）在专业/高风险领域的落地** | 2、10、30、32、37、41 | 医疗路径评估、疫情响应规划、放射报告生成、PCI 决策支持、提案评审、推理大模型训练蓝图 |
| **3. 多模态/多智能体系统与可解释/可控推理** | 5、7、12、15、20、21、31、33、38 | 逆向思考、注意力头功能、Diffusion Steering、长程 GUI 代理、双代理程序生成、几何推理、动态记忆、固定‑预算检索、节点级电路发现 |
| **4. 高效算力、硬件协同与资源约束下的模型创新** | 6、9、13、26、28、36、43、45 | 连续时间注意力、千字节协同感知、垂直联邦删除、记忆抑制、硬件感知 NAS、离线安全屏障、分布式 KV‑Cache |

下面按主题展开，对每篇论文的核心贡献、技术要点、实验设置及其在行业中的潜在影响进行逐一阐述，并在每个主题中归纳共性与差异。

---

## 二、基础模型透明化·治理与安全  

### 2.1 透明度指数与治理框架  

| 编号 | 论文 | 核心贡献 |
|------|------|-----------|
| **[1]** | *The 2025 Foundation Model Transparency Index* | 第三版年度指数，新增 **数据获取、使用数据、监控** 三类指标；首次评估 Alibaba、DeepSeek、xAI；整体分数从 58 降至 40，显示透明度倒退；IBM 以 95 成为唯一正向异常，xAI 与 Midjourney 仅 14。 |
| **[8]** | *Trustworthy Orchestration Artificial Intelligence by the Ten Criteria with Control‑Plane Governance* | 提出 **Ten Criteria** 框架，融合 **人类输入、语义一致性、审计可追溯性**，并在控制平面（Control‑Panel）中实现统一治理；对比传统只关注 AI‑to‑AI 协调的体系，提供系统级可验证、可复制的信任机制。 |
| **[19]** | *When Reject Turns into Accept: Quantifying the Vulnerability of LLM‑Based Scientific Reviewers to Indirect Prompt Injection* | 构建 **Weighted Adversarial Vulnerability Score (WAVS)**，系统化评测 15 种隐形文本注入手段对 13 种 LLM（包括 GPT‑5、DeepSeek）的 “Reject→Accept” 逆转效果；最高 86.26% 的翻转率出现在开源模型上，揭示审稿自动化的安全盲点。 |
| **[29]** | *Safe for Whom? Rethinking How We Evaluate the Safety of LLMs for Real Users* | 通过 **用户画像（脆弱/非脆弱）** 对金融/健康建议进行安全评估；实验表明 **上下文感知评审** 与仅提供 “用户情境披露” 的提示相比较，后者并未提升安全性；提出以 **多维用户背景** 为基准的安全评估模型。 |
| **[42]** | *Robustness of Probabilistic Models to Low‑Quality Data: A Multi‑Perspective Analysis* | 系统比较 **自回归语言模型、条件扩散模型、分类器** 在 50% Token‑corruption 情形下的鲁棒性；发现语言模型 NLL 仅+0.72，扩散模型图‑标一致性跌 56.81%；给出 **信息量‑条件信息** 两大理论解释。 |

#### 共性与差异  

- **共性**：所有工作均围绕 **“透明、可审计、可治理”** 三大维度，既关注技术实现（指标、框架、攻击测评），也探讨 **政策/法规的落地需求**（如 FMTI 对政策干预的呼吁、Ten Criteria 对国际标准的映射）。  
- **差异**：  
  - **[1]** 侧重**宏观索引**，提供行业横向比较；  
  - **[8]** 提出 **系统架构**（Control‑Panel），强调 **执行层面的治理**；  
  - **[19]** 与 **[29]** 更聚焦 **微观安全**（审稿/用户场景），提供 **攻击向量** 与 **评估度量**；  
  - **[42]** 则从 **模型本身的鲁棒性** 出发，用信息论解释为何不同模型在噪声数据下表现分化。  

#### 行业影响  

- 对 **AI 法规制定**（EU AI‑Act、美国 AI Blueprint）提供**实证基线**；  
- 为 **大模型供应商**（尤其是透明度低的企业）敲响 **合规警钟**；  
- 为 **AI 审计公司**、**科研评审平台**提供 **攻击防御和安全评估工具**。

---

## 三、LLM 在专业/高风险领域的落地  

| 编号 | 论文 | 任务场景 | 方法亮点 | 主要实验 |
|------|------|----------|----------|----------|
| **[2]** | *CP‑Env: Evaluating Large Language Models on Clinical Pathways in a Controllable Hospital Environment* | 医院全流程临床路径（分诊→会诊→检验→MDT） | 构建 **可控的医院仿真环境**，三层评估框架（Clinical Efficacy / Process Competency / Professional Ethics） | 评测 7 大 LLM，发现路径复杂度导致 hallucination，顶尖模型内部化工具依赖度下降 |
| **[10]** | *EpiPlanAgent: Agentic Automated Epidemic Response Planning* | 疫情应急方案自动化 | 多代理框架 **任务分解 + 知识对齐 + 模拟验证**，使用真实疫情案例进行 **专家盲测** | 计划完整性提升 32%，开发时间下降 78% |
| **[30]** | *Enhancing Radiology Report Generation and Visual Grounding using Reinforcement Learning* | 胸片报告生成 & 可视化定位 | 在 **Qwen‑3‑VL** 上进行 SFT + **GRPO**（Group Relative Policy Optimization）+ **思考（thinking）** 预训练 | RL 相比仅 SFT 在 ROUGE‑L、BLEU 上提升 3–5%，但思考模块无显著增益 |
| **[32]** | *COMPARE: Clinical Optimization with Modular Planning and Assessment via RAG‑Enhanced AI‑OCT* | OCT‑引导的 PCI 手术规划 | **RAG‑强化的 CA‑GPT**（专用大模型）对 **10⁰** 预设指标进行评估 | 与 ChatGPT‑5、初级医师相比，CA‑GPT 在 9/10 指标上显著领先（p < 0.01） |
| **[37]** | *LLMs Can Assist with Proposal Selection at Large User Facilities* | 大型科研提案评审（SNS） | **对比** 人工对比评审（O(N²)） → **LLM 排名**（pairwise） | Spearman ρ 提升至 0.5–0.8（去除 10% 异常后），成本下降 100× |
| **[41]** | *Motif‑2‑12.7B‑Reasoning: A Practitioner's Guide to RL Training Recipes* | 通用推理大模型的训练指南 | **64K‑token** 超长上下文，**两阶段 SFT + RLFT**，提供 **困难感知数据过滤** 与 **混合策略轨迹复用** | 在 **MATH、CodeXGLUE、AgentBench** 上接近 13B‑级专有模型的表现，展示**低算力可复现**的路线 |

#### 共同点与创新点  

- **多阶段训练**（SFT → RL）在 **[30]、[41]** 中被证明是提升专业对齐的关键；  
- **多代理协同**（[2]、[10]）展示了 **“模拟+评估”** 的闭环体系，可直接迁移至 **智能医院、灾难响应**；  
- **RAG（检索增强生成）** 在 **[32]** 中与医学影像深度结合，形成 **“专家知识+大模型推理”** 的混合体；  
- **人工评审替代**（[37]）凸显 LLM 在 **高并发、低成本** 场景的商业价值。  

#### 行业意义  

- 为 **AI 医疗助理**、**公共卫生应急系统**、**医学影像 AI** 提供 **可验证、可审计的评估基准**；  
- 促进 **AI‑辅助决策** 从实验室原型向 **实际投产** 迁移，尤其在 **硬件稀缺、时效要求高** 的场景（如疫情、PCI）中。  

---

## 四、LLM 与多模态/多智能体系统的可解释、可控推理  

### 4.1 逆向与缺失信息检测  

| 编号 | 论文 | 重点贡献 |
|------|------|-----------|
| **[5]** | *Reverse Thinking Enhances Missing Information Detection in Large Language Models* | 将 **逆向思考**（从结论倒推前提）用于缺失信息定位；实验在 **DROP、HotpotQA** 上相对前向 CoT/ToT 提升 **10‑15%** 准确率。 |
| **[12]** | *On the Collapse of Generative Paths: A Criterion and Correction for Diffusion Steering* | 发现 **Marginal Path Collapse**（密度非归一化）问题；提供 **ACE（Adaptive path Correction with Exponents）**，通过 **时间变指数** 保证路径合法；在 **分子柔性姿态设计** 任务上提升 **Docking Score** 12%。 |

### 4.2 视觉‑语言模型的内部结构  

| 编号 | 论文 | 关键发现 |
|------|------|-----------|
| **[7]** | *Investigating The Functional Roles of Attention Heads in Vision Language Models* | 通过 **CogVision** 数据集进行 **子问题** 划分；发现 **功能头**（functional heads）在 **视觉感知、推理、跨模态对应** 上高度稀疏；**去除** 功能头导致 **3–7%** 性能下降，**强化** 则提升 **2–4%**。 |
| **[16]** | *Boosting RL‑Based Visual Reasoning with Selective Adversarial Entropy Intervention* | **SaEI**：在 RL 采样阶段对视觉输入施加 **基于回答熵的对抗扰动**，只攻击 **关键 token**；在 **VQA‑X、NLVR2** 上提升 **5–9%** 任务成功率。 |
| **[26]** | *CAPTAIN: Semantic Feature Injection for Memorization Mitigation in Text‑to‑Image Diffusion Models* | **特征注入** 在 **去噪阶段** 替换记忆区块；显著降低 **训练集记忆率**（~70%→~15%），同时保持 **Prompt‑Fidelity**（CLIPScore -0.02）。 |

### 4.3 多智能体 / 程序化代理  

| 编号 | 论文 | 方法概览 |
|------|------|----------|
| **[15]** | *AgentProg: Empowering Long‑Horizon GUI Agents with Program‑Guided Context Management* | 将 **交互历史** 编码为 **程序**（变量 + 控制流），配合 **Belief‑MDP** 记忆；在 **AndroidWorld** 与自建长任务上 **成功率提升 18%**。 |
| **[20]** | *Zero‑shot 3D Map Generation with LLM Agents: A Dual‑Agent Architecture for Procedural Content Generation* | **Actor‑Critic 双代理**（Actor 生成参数、Critic 评估）实现 **零样本** PCG；在 **3D‑MapBench** 上生成多样化、结构合法的地图，优于单代理基线 **+12%**。 |
| **[21]** | *Achieving Olympia‑Level Geometry Large Language Model Agent via Complexity Boosting Reinforcement Learning* | **InternGeometry**：借助 **符号引擎** 迭代构造辅助线；**CBRL**（逐步提升难度）让模型在 **44/50** IMO 几何题上超越金牌平均分；仅使用 **13k** 训练样本（AlphaGeometry‑2 的 0.004%）。 |
| **[31]** | *Remember Me, Refine Me: A Dynamic Procedural Memory Framework for Experience‑Driven Agent Evolution* | **ReMe**：三阶段记忆生命周期（蒸馏、适配、精炼），并通过 **梯度正交投影** 保证忘记/保留的冲突最小化；在 **BFCL‑V3** 与 **AppWorld** 中表现超越 **两倍** 参数更大的基线。 |
| **[33]** | *Replace, Don't Expand: Mitigating Context Dilution in Multi‑Hop RAG via Fixed‑Budget Evidence Assembly* | **SEAL‑RAG**：固定 **k** 检索深度下 **“替换不扩展”** 策略，通过 **实体‑锚点抽取 + 微查询**，在 **HotpotQA** 上提升 **＋3–13%** 正确率且证据精度保持 **≥96%**。 |
| **[38]** | *Multi‑Granular Node Pruning for Circuit Discovery* | **多粒度 mask**（块→神经元）同层优化，单次微调完成 **5‑10×** 内存压缩；发现 **细粒度电路** 更小且保持任务性能。 |

#### 趋势解读  

1. **逆向推理** 正在成为 **缺失信息** 与 **跨模型组合**（如 Diffusion Steering） 的通用工具；  
2. **注意力头功能化** 与 **对抗熵干预** 表明 **可解释性 + 强化学习**
