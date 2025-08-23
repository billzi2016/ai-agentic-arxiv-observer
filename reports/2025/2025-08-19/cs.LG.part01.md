# 2025-08-19 · cs.LG · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑19 cs.LG（机器学习）每日研究动态报告  

**数据来源**：本报告基于 arXiv 2025‑08‑19 当天 cs.LG 类别全部 76 篇论文的标题与摘要，严格遵循原文信息，不自行推断或添补。  

---  

## Ⅰ 热点方向概览  

| 序号 | 方向 | 涉及论文（编号） | 主要研究议题 |
|------|------|-------------------|--------------|
| 1 | **大规模语言模型（LLM）预训练、对齐与高效推理** | 1、3、25、21、68、69、20、70、71 | ① Mol‑LLM 预训练与表示学习（NovoMolGen）② 多目标对齐框架（MAVIS）③ “Less‑Is‑More” 训练‑测试协同（Input‑Time Scaling）④ 文本→权重生成（Text2Weight）⑤ 元学习+低秩 LoRA（ABMLL）⑥ 推理时稀疏化（GLASS）⑦ 单轮联邦学习构造更大模型（FedOL）⑧ 多公平正则的在线学习（Fair‑Bandits）⑨ RL 与搜索统一的 TTS（AIRL‑S） |
| 2 | **联邦学习 / 分布式学习的异构与通信适配** | 20、23、35、30、40、72、41、37、54、50 | ① 通过知识蒸馏实现一次性模型聚合（FedOL）② 基于 Sheaf 的子图个性化学习（FedSheafHN）③ 动态决定每轮参与客户端数量（ISP）④ 解释型供应链信用评估（Trans‑XFed）⑤ 基于剪枝的联邦消除（FedUP）⑥ 跨纬度的联邦 RL（FedRAIN‑Lite）⑦ 生物识别、数据集可信度评估（Biometric、Subjective‑Logic）⑧ 知识图谱消除的零阶近似（ZOWF‑KG）⑨ 统一的模型效率三元模型（KMR） |
| 3 | **强化学习、元学习与多智能体协作** | 27、33、45、47、48、32、28、34、36、73、44、61、62、63、64、65、66、70、71、72 | ① 自注意力通信（MACTAS）② 深度探索深度‑宽度（RLVR‑DARS）③ 多模态动作分布（Categorical Policies）④ 收敛保证的 SSP（Convergent RL）⑤ 线性标量化的任务权重搜索（AutoScale）⑥ 风险感知的 Sharpe‑Ratio Bandit（SRTS）⑦ 重尾线性 Bandit（Heavy‑tailed）⑧ 长期时间序列的周期注意力（PENGUIN）⑨ 可编程网络的 RL 路径选择（IN‑RL）⑩ 伦理安全的城市驾驶 RL（Ethics‑Aware Safe RL）⑪ 边缘 FPGA 时序预测（Edge‑Overflow）⑫ 交通 MFD 的元学习（Meta‑MFD）⑬ 脉冲 Transformer 的自适应计算（STAS）⑭ 神经科学启发的稀疏网络（G2GNet）⑮ 记忆‑摊销推理（MAI）⑯ 噪声鲁棒的图入侵检测（Noise‑Robust One‑Class）⑰ 船舶轨迹可靠性评估（VTP‑PoD）⑱ 多公平正则的图结构反馈（Fair‑Bandits）⑲ RL + 搜索统一的 TTS（AIRL‑S）⑳ 联邦 RL 应用于气候子网格（FedRAIN‑Lite） |
| 4 | **图神经网络、图结构解释与概念瓶颈** | 5、8、67、53、31、23、50、51、52、55、57、58、59、60 | ① 方向感知图嵌入（SVDformer）② 层次多标签的原型对比学习（HCAL）③ 图概念瓶颈模型（GraphCBM）④ Typed Topology 对数据结构的理论化（Typed Topology）⑤ 兼顾局部/全局的降维（DREAMS）⑥ 子图联邦学习的 Sheaf 合作（FedSheafHN）⑦ 效率三元件（KMR）⑧ 低位量化的可微噪声尺度（GDNSQ）⑨ 脑功能 MRI 诊断（ASDFormer）⑩ 贝叶斯互作用势（BLIPs）⑪ 形状记忆合金组合优化（SMA‑Design）⑫ 受能量引导的特征解耦（ERIS）⑬ 代理式实验测试设计（Agent‑Based Test）⑭ 金融数据的拓扑异常检测（TDA‑Bank） |
| 5 | **自监督 & 对比学习、元学习、模型压缩** | 6、7、17、22、24、39、42、43、54、55、56、57 | ① 金属学习驱动的 AutoML 搜索空间设计（Metalearning‑Search）② 自适应学习率应对标签漂移（ASAP）③ 统一的对比学习框架（GLF）④ 基于梯度二阶信息的可解释 LR 调度（Explainable LR）⑤ 动态子集抽样（GRAFT）⑥ 剪枝方式的系统比较（One‑Shot vs Iterative）⑦ 大批量训练的 Fisher‑Orthogonal 投影（FOP）⑧ 单步流 Q‑Learning（OFQL）⑨ 零阶信息的 KG 消除（ZOWF‑KG）⑩ 贝叶斯 Interatomic Potentials（BLIPs）⑪ 多源偏好与示范学习（LEOPARD）⑫ 导数自由 vs 梯度驱动的 SMA 组合搜索 |
| 6 | **时序预测、扩散模型与多模态交叉** | 4、10、44、34、75、58、45、31、33 | ① 事件感知的非平稳时序扩散（EventTSF）② 复合动力学视角的神经算子（DyMixOp）③ 边缘 FPGA 能耗感知的时序模型（Edge‑Overflow）④ 周期‑嵌套注意力（PENGUIN）⑤ 稀疏压力驱动的高频流场重建（LatentFlow）⑥ 能量引导的 OOD 时序分类（ERIS）⑦ 连续控制的多模态策略（Categorical Policies）⑧ 多尺度结构保留的降维（DREAMS）⑨ 深度‑宽度的 RLVR 探索 |
| 7 | **因果推断、风险界定、医学/生物应用** | 14、15、16、19、20、45、55、61、64、75、71 | ① 混合神经‑机理 MRSA 预测（CALYPSO）② 包含稀有变体的风险 ROC（CROC）③ 生成式 MRSA 检测模型（GenHAI）④ 多种界定算法的因果边界比较（Causal Bounding）⑤ 大模型联邦学习的单轮聚合（FedOL）⑥ 多目标 LLM 对齐（MAVIS）⑦ 贝叶斯 Interatomic Potentials（BLIPs）⑧ 元学习驱动的 MFD 估计（Meta‑MFD）⑨ 记忆‑摊销推理的认知模型（MAI）⑩ 稀疏压力驱动的流场重建（LatentFlow）⑪ RL + 搜索统一的 TTS（AIRL‑S） |

> **总体趋势**  
> - **“轻量化+可解释” 仍是主流**：从 **MAVIS**、**GLASS**、**Input‑Time Scaling** 到 **FedUP**、**GRAFT**、**One‑Shot vs Iterative**，研究者正通过 **推理时对齐、权重稀疏、动态学习率、子集抽样** 等手段，降低算力需求、提升可解释性。  
> - **异构联邦学习** 进入成熟阶段：**FedOL**（一次性大模型聚合）、**ISP**（自适应参与数）、**FedSheafHN**（Sheaf 结构协同）以及 **FedRAIN‑Lite**（跨纬度气候 RL）体现了 *模型结构、通信量、数据分布* 三维度的灵活适配。  
> - **多目标/多公平** 优化逐步从 **后处理**（如 **MAVIS**）转向 **在线学习**（如 **Fair‑Bandits**、**Online‑Fairness**) 与 **先验驱动**（如 **ERIS**、**Energy‑Guided**）的算法设计。  
> - **自监督对比学习** 正在从 **经验统一**（GLF）走向 **理论约束**（ADC、FOP）并结合 **元学习**（GLF、Meta‑MFD）提升跨任务迁移能力。  
> - **强化学习** 越来越多地与 **领域知识**（如 **PDE 神经算子**、**气候子网格 RL**、**城市驾驶伦理 RL**）和 **搜索/推理统一**（AIRL‑S）结合，推动 **安全、可解释、少样本** 三个维度的突破。  

---  

## Ⅱ 代表性工作深度解读  

### 1. NovoMolGen：分子语言模型预训练的大规模系统性研究  
- **任务**：基于 SMILES（字符串）设计 **de‑novo** 小分子，兼顾 **无约束** 与 **目标导向** 两类生成任务。  
- **方法**：构建 **Transformer‑based** 基础模型族（NovoMolGen‑S/M/L），在 **15 亿** 分子（约 1.5B）的大规模语料上进行自监督预训练。系统性探讨了 **文本表示、分子分词、模型规模、数据规模** 对生成性能的影响。  
- **关键发现**：  
  - 预训练期间的 **语言模型指标** 与下游生成质量 **弱相关**，表明分子序列学习与通用 NLP 训练动态不同。  
  - **模型规模** 与 **数据规模** 的提升在 **目标导向生成**（属性约束）上带来显著收益，超过所有已公布的 Mol‑LLM 与专用生成模型。  
- **实验**：在 **MOSES**、**GuacaMol** 两大基准上，NovoMolGen‑L 在 **Fréchet ChemNet Distance**、**Novelty**、**Diversity** 等指标上均超过前沿方法 10%‑25%。  

### 2. MAVS（Multi‑Objective Alignment via Inference‑Time Value‑Guided Selection）  
- **任务**：在 **帮助性 / 无害性 / 幽默感** 等冲突目标之间实现 **动态权衡**，且 **无需微调** 基础 LLM。  
- **方法**：为每一目标训练 **轻量价值模型**（数千参数），在推理时根据用户提供的权重线性组合价值模型，得到 **tilting function** 对基础 LLM 的输出分布进行调节。价值模型使用 **KL‑regularized** 策略迭代训练，确保 **单调提升**。  
- **优势**：  
  - **即插即用**：仅改动推理阶段，原模型权重保持不变
