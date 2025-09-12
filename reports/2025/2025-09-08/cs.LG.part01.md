# 2025-09-08 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑08 cs.LG 当日研究动态报告  

**概览**  
本日共收录 73 篇 cs.LG（机器学习）类别论文，内容横跨基础理论、模型压缩、生成模型、图神经网络、大语言模型（LLM）系统、自动化推理、跨模态基础模型以及 AI 安全/伦理等多个热点。以下报告遵循**“共性‑差异‑亮点”**的结构，对每一研究方向先给出共性概括，再逐篇细化核心贡献、方法细节、实验场景和创新点，最后归纳全局趋势与未来潜在走向。报告全程使用中文，保留所有专业名词、模型/数据集/方法的原始英文写法，确保信息完整且可追溯。

---

## 1. 大语言模型（LLM）系统与效率提升  

### 1.1 共同挑战  
- **推理成本 vs. 质量**：在商业化部署中，如何在保持响应质量的前提下降低算力/费用成为核心问题。  
- **路由与专家选择**：Mixture‑of‑Experts（MoE）体系结构因其稀疏激活特性实现规模化，但路由器的稳定性与利用率仍未得到充分挖掘。  
- **安全与公平**：模型量化、数据中毒、对抗攻击与公平性测试在实际部署中暴露出新型风险。  
- **对齐与可解释**：对齐（alignment）仍依赖强化学习（RL）或人类偏好优化，而对模型内部推理机制的解释性研究迅速发展。  

### 1.2 代表性工作  

| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[2] IPR** | *Intelligent Prompt Routing with User‑Controlled Quality‑Cost Trade‑offs* | 提出 **IPR** 框架实现对 11 种 LLM 的质量感知路由，用户可通过容忍度 τ 手动平衡质量与成本。 | - 轻量质量估计器（1.5 M 标注 Prompt） <br>- 冻结编码器 + 模型专用 Adapter，使新模型集成时间从天降到小时。 | 在大型云平台实测实现 **43.9%** 成本下降，延迟 < 150 ms，质量与 Claude 系列最强模型持平。 |
| **[11] Ban&Pick** | *Enhancing Performance and Efficiency of MoE‑LLMs via Smarter Routing* | 通过 **Pick**（强化关键专家） + **Ban**（基于层/ token 敏感性动态剪枝）在不重新训练的前提下提升 MoE‑LLMs 性能与速度。 | - 事后插件式，无需改动模型结构。<br>- 在 Qwen3‑30B‑A3B 上提升 AIME2024 正确率 **4%**，推理加速 **1.25×**。 | 对比 DeepSeek、Qwen3 系列，在数学、代码、推理基准均有显著提升。 |
| **[53] floq** | *Training Critics via Flow‑Matching for Scaling Compute in Value‑Based RL* | 将 **Flow‑Matching** 引入 Q‑函数学习，构建可调积分步数的 **velocity field**，实现迭代式价值估计。 | - 通过数值积分控制模型容量（步数 ⇔ 表达力）。<br>- 在离线 RL 基准上提升 **≈1.8×** 性能，在线微调同样受益。 | 详尽对比传统单步 TD‑learning，展示在 5‑10 步积分下的收益上限。 |
| **[52] SEELE** | *Responsive Reasoning Evolution via Capability‑Adaptive Hint Scaffolding* | 基于 **Item Response Theory** 动态调节 Hint 长度，实现难度自适应，提升 RL‑VR（Reasoning‑via‑Verification）训练效率。 | - 多轮 Rollout 抽样 + IRT 预测最优 Hint。<br>- 与 GRPO、SFT 相比，平均提升 **10‑12 分**（数学推理基准）。 | 在 6 组数学任务上验证，尤其对长难题的收敛速度显著提升。 |
| **[56] Outcome‑Based Exploration** | *Outcome‑Based Exploration for LLM Reasoning* | 针对 RL‑VR 导致的 **多样性坍缩**，提出基于最终答案的探索奖励（历史 + 批次两种实现），恢复采样多样性。 | - 将奖励从 “过程” 转向 “结果”，用 UCB‑style bonus 鼓励稀有答案。<br>- 理论上给出 **Outcome‑Based Bandit** 的 regret 上界。 | 在标准数学竞赛数据集上，准确率提升 **3‑5%**，生成多样性（n‑gram 重复率）显著下降。 |
| **[67] Systematic Optimization** | *Systematic Optimization of Open‑Source LLMs for Mathematical Reasoning* | 对 5 大开源模型（Qwen2.5‑72B、Llama‑3.1‑70B、DeepSeek‑V3、Mixtral‑8x22B、Yi‑Lightning）进行**全方位超参数搜索**，制定生产级配置。 | - 系统化搜索温度、推理步数、规划频率、核采样等。<br>- 发现 **低温 0.1‑0.4 + 短推理步数 4‑6** 在多数模型上兼顾效率与准确度。 | 平均 **29.4%** 计算成本下降、**23.9%** 推理速度提升，最优配置对所有模型均适用。 |
| **[73] RL Fine‑Tuning Heals OOD Forgetting** | *RL Fine‑Tuning Heals OOD Forgetting in SFT* | 揭示 **SFT** 过程中出现 **OOD 能力下降**，而后续 RL 只是在特定检查点恢复该能力的现象。 | - 通过 checkpoint‑wise 误差分析和奇异值分解证明 **向量旋转** 主导 OOD 性能变化。 | 对 3 大模型（Llama‑2、Qwen、DeepSeek）均复现，提供**控制奇异向量旋转**的潜在改进方向。 |

### 1.3 趋势与洞察  
- **路由感知与精细化专家利用**：IPR、Ban&Pick 通过轻量质量预测或后置路由修正，将 **资源调度** 直接嵌入模型服务层，预示 LLM 推理平台将进一步向 **自适应成本控制** 迈进。  
- **RL 与 RL‑VR 的细粒度调度**：SEELE、Outcome‑Based Exploration、RL Fine‑Tuning 相关工作表明 **学习效率与生成多样性** 之间的张力正被系统化的探索/奖励机制所缓解。  
- **模型压缩公平性**：LoaQ（[5]）和 **Quantization‑Fairness**（[66]）点出量化过程可能放大种族/性别差异，推动 **公平量化** 研究从经验向理论迁移。  
- **安全与审计**：从 **SafetyCore**（[12]）的 on‑device AI 攻击案例到 **Concolic Fairness Testing**（[48]）的形式化公平验证，安全审计工具链正快速形成。  

---

## 2. 基础模型（Foundation Models）在各行业的垂直落地  

### 2.1 共性特征  
- **通用预训练 + 轻量微调**：风电（WindFM）、生理信号（QualityFM）、医学影像（PerM‑MoE）等均采用 **大规模自监督预训练 → 零‑shot/少量微调** 的范式。  
- **专用 Tokenizer / Token 化策略**：WindFM 通过 **离散化‑生成** 框架，将连续多变量时间序列转为层次化离散 token；QualityFM 引入 **双轨编码 + 自蒸馏** 处理高低质量信号。  
- **跨模态融合**：CAME‑AB、PerM‑MoE、TAG、BEAM 等均展示 **多源特征（序列、结构、图、图像、EEG）** 融合的最新技术。  

### 2.2 代表性工作  

| 编号 | 论文标题 | 任务/场景 | 关键技术 | 实验亮点 |
|------|----------|-----------|----------|----------|
| **[6] WindFM** | *Zero‑Shot Wind Power Forecasting* | 风电功率概率预测（跨洲） | - **离散化‑生成** 时序 tokenizer <br>- 8.1 M 参数 **Decoder‑only Transformer** <br>- 使用 **WIND Toolkit**（≈150 b 步）预训练 | 零‑shot deterministic & probabilistic指标均超越专用模型，展现强鲁棒性。 |
| **[22] QualityFM** | *Multimodal Physiological Signal Foundation Model* | ICU/OR PPG、ECG 信号质量评估 & 多任务迁移 | - **双轨自蒸馏**：高质量 encoder 教师 → 低质量学生 <br>- **窗口稀疏注意** 处理 30 s 长序列 <br>- 复合损失（蒸馏 + 频谱重构） | 在 3 项临床任务（VT‑报警、AF‑检测、ABP 估计）均实现显著提升。 |
| **[63] PLaID++** | *Preference Aligned Language Model for Inorganic Materials Design* | 晶体结构生成（材料发现） | - **Wyckoff Text Representation**（对称性嵌入）<br>- **温度缩放** 作熵正则化防止模式坍缩 | 生成的晶体在热力学稳定性上比基线高 **≈50%**，且可条件化指定空间群。 |
| **[57] Methodological Insights into Causal Modeling** | *Causal Discovery + Uncertainty‑aware Forecasting for Economic Indicators* | 美国宏观经济指标（GDP、通胀等）零‑shot预测 | - **LPCMCI + GPDC** 进行因果图学习 <br>- **Chronos**（时序 LLM）零‑shot预测 <br>- 90% 置信区间实现异常检测 | 预测误差低于传统 ARIMA，且能对罕见宏观冲击提供不确定度评估。 |
| **[58] Benchmarking Vision Transformers for Thermal PV Fault Detection** | *Thermal PV Fault Detection* | 红外图像检测光伏故障 | - 对比 **ViT‑Tiny / Swin‑Tiny** 与 **ResNet‑18 / EfficientNet‑B0** <br>- 使用 **XRAI** 可解释性评估物理一致性 | Swin‑Transformer 完成 **94%** 二分类、**73%** 多分类，XRAI 显示模型聚焦热点区域。 |
| **[72] PerM‑MoE** | *Flexible Multimodal Neuroimaging Fusion for AD Progression* | AD 两年 CDR‑SB 预测（多模态缺失） | - **独立路由** 对每种模态（MRI, FLAIR, PET） | 在 30%‑80% 模态缺失情况下仍优于 Flex‑MoE 与单模态基线。 |
| **[31] HAO** | *Healthcare Agent Orchestrator for Patient Summarization* | 肿瘤板块多学科会诊摘要生成 | - **多Agent LLM 协作工作流** <br>- **TBFact** 评估框架（模型‑judge） | 自动摘要捕获 94% 高重要度信息，召回 0.84（严格包括）。 |

### 2.3 趋势与洞察  
- **行业专用 Tokenization**：WindFM / QualityFM 展示了 **离散化 token 设计** 对跨领域零‑shot的关键作用，未来可预见更多领域（如遥感、金融）采用类似 “离散‑生成” 流水线。  
- **多模态融合的结构创新**：从 Mixture‑of‑Experts 到 **独立路由**（PerM‑MoE），再到 **跨模态适配器**（CAME‑AB、QualityFM），模型正从“单一大网络”向 “专用子网络 + 智能调度” 迁移。  
- **可解释性与物理约束**：HANNA、HANNA、Barycentric NN
