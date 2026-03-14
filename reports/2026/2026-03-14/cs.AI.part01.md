# 2026-03-14 · cs.AI · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑14  cs.AI 当日研究动态报告**  
（共 23 篇论文，约 6 500 字，信息密度高，兼顾非专业读者的科普需求）  

---

## 一、热点方向概览

| 方向 | 代表性论文 (编号) | 关键技术关键词 | 主要应用场景 |
|------|-------------------|----------------|--------------|
| **1. 大语言模型（LLM）在医疗与行为分析中的跨模态/多代理应用** | 1、2、3、12、15、14、19、10 | Few‑shot prompting、Self‑Evolving Memory、Evidence‑Calibrated Reasoning、Hallucination‑aware training、GRPO、SFT vs RL | 病历表型抽取、PET‑theranostics 预后、亲子阅读干预检测、放射报告生成、医学推理可信度、数学/逻辑推理 |
| **2. 气象/降水极端预测的专用 Transformer** | 4、7 | MeTok、HyAGTransformer、Precipitation‑Adaptive MoE、Dual‑Axis Compressed Latent Attention | 6 h 降水现在预报、极端暴雨预警、农业与防洪调度 |
| **3. 多代理系统安全与可解释性** | 11、12、14、19、23 | 图‑监控+蜜罐、防御‑剪枝、证据驱动推理、反射奖励、Plug‑and‑Play 预测器 | 多 agent 协同任务、医用报告、数学推理安全、资源高效的 Tree‑of‑Thought |
| **4. AI 在行业运营、数字孪生与金融风险的落地** | 6、8、13、16、18、20、21、22 | PDCA 循环、Wash‑Trading Pattern、vla‑eval、图信号评估协议、Hybrid Digital Twin、Demand‑Driven Context、Institutional Scaling Law、Domain‑Specific Superintelligence | 医院物流韧性、DeFi 诈骗预警、Vision‑Language‑Action 基准、加密欺诈检测、桥梁疲劳监测、企业知识库构建、生成式 AI 规模与可持续性 |
| **5. 多模态情感回归与材料性能预测** | 5、9 | 多目标优化、VAD‑Aware 音频建模、LLM‑vs‑PLS 对比 | 电影/视频情感强度评估、聚砜膜力学性能估算 |

可以看到，**LLM 与多模态/多代理的融合**依旧是最多论文聚焦的热点；与此同时**气象极端预测**和**AI 在行业运营中的闭环落地**也分别形成了两条独立的技术浪潮。下面进入详细解析。

---

## 二、代表性工作深度解析

### 1. 大语言模型在医学/行为分析中的跨模态与多代理创新

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **1** | **LLM‑MINE**: Large Language Model based Alzheimer’s Disease and Related Dementias Phenotypes Mining from Clinical Notes | 首次展示使用大语言模型直接从非结构化临床笔记中抽取 AD/ADRD 表型，并用这些表型进行无监督疾病分期 | *Few‑shot prompting* 结合两套专家定义的表型列表；使用 **Chi‑square** 检验表型在不同患者群体的统计显著性；聚类采用 **AR​I**、**NMI** 评价 | 在真实 EHR 数据上，记忆受损表型区分力最强；Few‑shot 提示的聚类 ARI=0.290、NMI=0.232，显著超越生物医学 NER 与字典基线 |
| **2** | **TheraAgent**: Multi‑Agent Framework with Self‑Evolving Memory and Evidence‑Calibrated Reasoning for PET Theranostics | 第一次将 **agentic** 框架引入 PET‑theranostics 预后预测，解决了 “数据稀缺 + 多源信息融合 + 证据可信” 三大难点 | 1）**Multi‑Expert Feature Extraction**：三位专家模型分别处理 PET/CT、实验室指标、自由文本，输出带 **置信度权重** 的共识；2）**Self‑Evolving Agentic Memory (SEA‑Mem)**：基于累积病例抽取隐式预测模式，实现类 **案例推理**；3）**Evidence‑Calibrated Reasoning**：接入 VISION/TheraP 试验的知识库，防止 LLM 幻觉 | 在 35 例真实 mCRPC 患者和 400 条合成病例上总体准确率 75.7%（真实）/87.0%（合成），比 MDAgents、MedAgent‑Pro 高出 >20% |
| **3** | **InterventionLens**: A Multi‑Agent Framework for Detecting ASD Intervention Strategies in Parent‑Child Shared Reading | 自动检测并时序标注家长在共享阅读中采用的干预策略，显著降低昂贵人工标注成本 | 采用 **协作多代理** 架构，无需为任务单独训练/微调；多模态视频（视觉、语音、文字）特征通过 **跨代理信息融合** 产生细粒度策略标签 | 在 ASD‑HI 数据集上 F1=79.44%，相对基线提升 19.72%；显示出在自然家庭环境中可直接部署的潜力 |
| **12** | **EviAgent**: Evidence‑Driven Agent for Radiology Report Generation | 解决现有 MLLM 生成放射报告“黑箱”问题，提供 **可追溯的视觉证据** 与 **外部临床知识** 支持 | 将生成任务拆解为若干 **操作单元**；对接 **多维视觉专家**（如检测、分割模型）与 **检索模块**（医学文献/临床指南），形成 **证据‑驱动的推理链** | 在 MIMIC‑CXR、CheXpert‑Plus、IU‑Xray 三大公开数据集上均超越通用大模型和专业医学模型，报告的临床准确性与可解释性显著提升 |
| **15** | **Faithful or Just Plausible?** Evaluating the Faithfulness of Closed‑Source LLMs in Medical Reasoning | 首次针对闭源商业 LLM（ChatGPT、Gemini 等）进行 **系统性黑盒可信度** 检测，区分“可信”与“仅貌似可信” | 三类 **扰动探针**：① 因果消融（检验 CoT 是否真的影响答案）；② 位置偏置（检查答案是否受输入位置驱动）；③ Hint Injection（检验模型对外部暗示的敏感度） | 结果显示 CoT **并不因果决定** 预测，模型容易接受外部提示而不标注；位置偏置影响有限。结合人类评估，指出必须把 **faithfulness** 置于 **accuracy** 前列 |
| **14** | **Supervised Fine‑Tuning versus Reinforcement Learning**: A Study of Post‑Training Methods for Large Language Models | 统一视角审视 **SFT** 与 **RL** 两大后训练范式，提出 **混合/协同训练** 的新趋势 | 系统比较目标函数、数据需求、训练成本；归纳 **SFT+RL**、**Hybrid pipelines**、**Reward‑augmented SFT** 等近期工作；提供 2023‑2025 代表案例的趋势图 | 发现 **SFT** 在数据充分且需求可解释的领域仍占优势；**RL** 更适合强化 **安全/对齐**；混合方案正快速渗透到医学、法律等高风险领域 |
| **19** | **GRPO and Reflection Reward for Mathematical Reasoning in Large Language Models** | 将 **反射（reflection）奖励** 融入 **Group Relative Policy Optimization (GRPO)**，提升 LLM 在数学推理中的自我纠错能力 | 四阶段训练：① 传统 SFT；② 引入 **reflection reward**（鼓励模型在生成后主动检查并改写）；③ 采用 **全参数 SFT**（而非 LoRA）对比；④ 多奖励组合（准确度、格式、反射） | 在公开数学推理基准上实现 **SOTA**；消融表明 **reflection reward** 是性能提升的关键因子 |
| **10** | **The Phenomenology of Hallucinations** | 揭示 LLM **“幻觉”根源**：模型能够检测不确定输入，但该不确定性未被有效传递至 logits，导致仍然输出自信答案 | 通过 **高维拓扑分析**、**梯度/Fisher 探针**、**因果干预实验**，发现不确定性在内部形成 **低灵敏子空间**，训练目标（交叉熵）缺失“拒答”吸引子 | 实验证明直接将不确定性信号连接到输出层即可显著降低幻觉率，为后续 **抗幻觉训练** 提供理论依据 |
| **23** | **Domain‑Specialized Tree of Thought through Plug‑and‑Play Predictors** | 为 **Tree‑of‑Thought (ToT)** 提供轻量 **Plug‑and‑Play 预测器 (DST)**，在保持或提升准确率的同时大幅削减计算成本 | DST 采用 **监督式轻量启发式**（如梯度阈值、局部置信度）对搜索分支进行 **动态剪枝/扩展**；在难度高的节点自动放宽剪枝 | 在数学、通用逻辑等 10+ 基准上，与标准 ToT 相当甚至更好，计算开销下降 **26%‑75%**，使 ToT 更易在实际系统中部署 |

**综合评价**  
- **跨模态 + 证据链** 已成为医用 LLM 的显著趋势（EviAgent、TheraAgent、InterventionLens）。  
- **记忆自进化**（SEA‑Mem）与 **少样本提示**（LLM‑MINE）显示出在**数据稀缺**情境下的潜力。  
- **可信度** 与 **幻觉抑制** 研究（10、15、14）形成理论‑实践闭环：先解释幻觉机理 → 设计评估探针 → 提出后训练或奖励机制。  
- **反射奖励** 与 **GRPO** 代表了 **自我纠错** 方向的最新进展，对后续构建 **可信推理代理** 具有重要意义。

---

### 2. 气象极端降水预测的专用 Transformer

| 编号 | 题目 | 关键技术 | 解决的核心难题 | 实验表现 |
|------|------|----------|----------------|----------|
| **4** | **MeTok**: An Efficient Meteorological Tokenization with Hyper‑Aligned Group Learning for Precipitation Nowcasting | **MeTok**（基于特征相似性分组的 Tokenizer）+ **HyAGTransformer**（Grouping Attention + Neighborhood FFN） | 传统 Transformer 过度依赖**位置信息**，不利于气象要素的协同交互；对极端降水模式的鲁棒性不足 | 在 ERA5 6 h 预报任务上 **IoU 提升 ≥8.2%**，尤其在极端降雨（>95th percentile）上表现显著；训练样本增多、模型参数扩大均继续提升，展示良好 **可扩展性** |
| **7** | **PA‑Net**: Precipitation‑Adaptive Mixture‑of‑Experts for Long‑Tail Rainfall Nowcasting | **PA‑MoE**：根据局部降雨强度动态激活不同数量的专家；**Dual‑Axis Compressed Latent Attention**：分解时空注意力并通过卷积压缩降低计算 | **计算成本** 难以适配 **百万级时空 token**；**长尾**（重雨）样本极少导致模型偏向轻雨 | 在 ERA5 中对比 SOTA（e.g., MetNet‑2、DeepSTF）提升 **heavy‑rain CSI** 与 **rainstorm RMSE**；在极端场景下 **误差下降 30%+**，验证 **强度自适应** 的有效性 |

**共性与差异**  
- 两篇均通过 **“基于气象要素的分组”** 来突破传统 **位置‑中心** 的限制，但 **MeTok** 侧重 **特征聚类**（group token），而 **PA‑Net** 则在 **专家激活** 上引入 **强度感知**，实现 **计算预算随雨强自适应**。  
- 实验都使用 **ERA5** 数据集，均展示 **对极端降水的显著提升**，暗示未来降水预报模型可能会向 **“数据‑感知自适应计算”** 方向演进。

---

### 3. 多代理系统的安全、防御与可解释性

| 编号 | 题目 | 主要创新 | 防御/解释机制 | 评估结果 |
|------|------|----------|--------------|----------|
| **11** | **Group
