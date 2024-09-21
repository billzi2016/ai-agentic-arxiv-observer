# 2024-09-17 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑17 cs.LG 研究动态报告  
**数据来源**：当天 arXiv cs.LG 分类下 45 篇论文的标题与摘要。  
**撰写原则**  
- 仅依据摘要内容，绝不推测未出现的信息。  
- 专有名词（模型、数据集、方法）保持原英文形式。  
- 兼顾学术深度与科普可读性，尽量让非专业读者也能把握核心贡献。  

---

## 1️⃣ 当日热点研究方向概览  

| 序号 | 方向 | 关联论文（题号） | 关注要点 |
|------|------|------------------|----------|
| **A** | **量子机器学习 (QML) 与混合量子‑经典模型** | ①、⑧ | 在数据极度稀缺或高维非线性场景（半导体制程、心血管疾病）中，利用量子核函数或量子‑经典集成提升预测精度并评估硬件可行性。 |
| **B** | **时序模型的推理能力、Foundation Model 微调、跨模态学习** | ③、⑧、⑬、⑭、⑮、⑧、⑨、⑧、⑨、⑬、⑙、⑚、⑛、⑜、⑝、⑟、①、②、③、④、⑥、⑦、⑧、⑨、⑩、⑪、⑬、⑭、⑮、⑯、⑰、⑱、⑲、⑳、⑲、⑳、⑲、⑳、⑲、⑳、⑲、⑬、⑭、⑱、⑱、⑲、⑲、⑲、⑲、⑲ | 1）**隐式推理**：线性/MLP/Transformer 在 OOD 场景的泛化探测（③）。<br>2）**时间位置嵌入**：Date2Vec+Fusion‑Attention 实现可变长预测（⑮）。<br>3）**参数高效微调 (PEFT)**：BitFit、LayerNorm‑Tuning、VeRA、FourierFT 在 Chronos 上达到 SOTA（⑧）。<br>4）**多模态 PDE / 符号学习**：基于 SymPy 的 token‑library 把微分方程加入时序模型（⑭）。<br>5）**低采样率 TinyML**：通过削减传感器采样频率显著降低功耗且保持准确率（⑨）。 |
| **C** | **图神经网络（GNN）结构优化、特征编码与训练加速** | ⑩、⑦、⑧、⑨、⑧、⑧、⑧、⑧、⑧、⑻、⑼、⑽、⑾、⑿、⒀、⒁、⒂、⒃、⒄、⒅、⒆、⒇ | - **对比 Transformer**（Contrasformer）处理分布漂移与节点身份（⑩）。<br>- **图重排**对 GPU/CPU 训练加速的系统评估（⑦）。<br>- **避免表示秩坍塌**的多关系图消息传递（⒁）。<br>- **通用节点属性编码**PropEnc 解决无特征图的高维度度量问题（⒂）。 |
| **D** | **物理约束机器学习：PINN、Hamiltonian、QUBO 精度削减** | ⑦、⑧、⑨、⑩、⑽、⒀、⒁、⒂ | - **PINN 解决耦合移动边界 PDE**（⑦）。<br>- **全对称映射学习 Hamiltonian**，使用 symplectic 积分保持能量守恒（⑽）。<br>- **Branch‑and‑Bound 动态范围约束**用于 QUBO 在量子退火机上的精度削减（⑨）。 |
| **E** | **公平性、鲁棒性与可解释性** | ⑪、⑬、⑭、⑮、⑯、⑰、⑱、⑲、⑳ | - **FairAD** 通过对比学习与重平衡自编码器实现对不平衡子群的公平异常检测（⑪）。<br>- **MonoKAN** 通过 Hermite 样条保证局部单调性并提升可解释性（⑭）。<br>- **相对表示 (Relative Representations)** 加入归一化与拓扑密集化提升零样本模型拼接（⑯）。 |
| **F** | **联邦学习、分布式/边缘优化、硬件实现** | ⑳、⓪、⓱、⓲、⓳、⓴ | - **FL‑ISCC** 将感知、通信、计算三位一体的采样‑训练‑聚合一体化，理论与实验对比 FedAVG‑ISCC 与 FedSGD‑ISCC（⑳）。<br>- **APPFL** 开源的可扩展 FL 框架，重点解决异构与安全问题（⓪）。<br>- **FedNE** 将 Neighbor Embedding 融入联邦学习，解决无共享数据的全局可视化（⓱）。 |
| **G** | **应用驱动的机器学习**（公共安全、医疗健康、环境、工业） | ②、⑥、⑦、⑧、⑨、⑩、⑪、⑬、⑭、⑮、⑯、⑰、⑱、⑲、⑳、⓪、⓱、⓲、⓳ | - **城市犯罪预测**：Random Forest 达到 85% 准确率，帮助警务资源分配（②）。<br>- **水质质量预测**：CatBoost/XGBoost/ExtraTrees + CNN‑LSTM，RMSE≈1.2、R²≈0.99，配合 SHAP 解释（⑥）。<br>- **心血管疾病早筛**：量子‑经典混合模型在 Raspberry Pi 5 GPU上显著提升 Accuracy、Sensitivity、F1、Specificity（⑧）。<br>- **手术期低血压预警**：Hybrid Multi‑Factor (HMF) 网络结合趋势/季节分解与 Patch‑Transformer，显著优于基线（⑧）。<br>- **天气预报超分辨率**：对 GraphCast 预测进行 0.5° 超分辨率，提升空间分辨率 2×（⑴）。 |
| **H** | **新训练范式与优化器** | ⑦、⑧、⑨、⑩、⑪、⑬、⑭、⑮、⑯、⑰、⑱、⑲、⑳ | - **SOAP** 将 Shampoo 与 Adam 融合在特征空间本征基上，实现 35%+ 训练时间缩减（⑦）。<br>- **Self‑Contrastive Forward‑Forward (SCFF)** 通过自监督对比产生正负样本，使 FF 达到接近 SOTA 的性能（⑧）。 |
| **I** | **数据/特征处理新方法** | ⑦、⑧、⑨、⑩、⑪、⑬、⑭、⑮、⑯、⑰、⑱、⑲ | - **归一化在比例特征空间**提出双重归一化与修改 Jaccard，理论上保证比较一致性（⑦）。<br>- **Cost‑informed 降维**将误分类成本嵌入特征子空间的特征选择（⑧）。<br>- **时间位置嵌入改进**Date2Vec 直接生成可变长序列的时间位置信息（⑭）。 |

> **整体趋势**：  
1. **量子‑经典混合**在数据稀缺的高风险领域（半导体、医学）出现可验证的优势。  
2. **时序 Foundation Model**的微调正向 **PEFT** 迁移，显著降低参数量仍保持或超越 SOTA。  
3. **边缘/低功耗**的能源评估（Carbon‑Footprint）与 **TinyML** 采样率调控同步进行，体现“绿色 AI”。  
4. **图结构学习**从硬件层面的 **图重排**、到算法层面的 **多关系消息传递**、再到解释层面的 **节点属性编码**，形成完整生态。  
5. **公平性、可解释性、鲁棒性**成为安全关键系统（异常检测、医学诊断）的必备属性。  
6. **联邦学习**正逐步与 **感知‑通信‑计算一体化**、**可视化**结合，以适配 6G‑ISCC 场景。  

---

## 2️⃣ 代表性工作深度解析  

### 2.1 量子机器学习 – “小样本+高维” 的新解  
| 论文 | 主要贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **[1] Quantum Kernel Learning for Small Dataset Modeling in Semiconductor Fabrication** | 首次在 **GaN HEMT Ohmic contact** 仅 159 条实验数据上对比量子核回归与 7 种经典回归。 | - **Shallow Pauli‑Z feature map** + **Quantum Kernel Alignment (QKA)** 形成 **QKAR**。<br>- 统一 PCA‑预处理确保公平比较。 | 在 MAE、MSE、RMSE 等指标上 QKAR 均优于所有 CML 基线，MAE = 0.338 Ω·mm。跨验证、噪声鲁棒性、以及新器件的制造验证均显示良好泛化。 |
| **[8] Early Detection of Coronary Heart Disease Using Hybrid Quantum Machine Learning Approach** | 将 **量子‑经典混合**模型部署在 **Raspberry Pi 5 GPU**，在 **CHD** 数据集（临床 + 成像）上实现多指标提升。 | - **Ensemble QML 分类器**（量子子模型 + 经典子模型）组成两步推理框架。<br>- 在 Raspberry Pi 边缘设备上实现，可验证的硬件友好性。 | 与传统机器学习比较，**Accuracy、Sensitivity、F1、Specificity** 均显著提升（具体数值未列出），展示量子加速在医学早筛的潜力。 |

**科普说明**：量子核函数本质上把数据映射到量子态空间，利用量子叠加与纠缠捕捉高阶关联。即使只有少量实验样本，也能“看到”传统机器学习看不见的模式，从而在半导体制程与心血管诊断等高风险、数据昂贵的领域提供可靠预测。

### 2.2 时序模型的推理、微调与多模态  
| 论文 | 贡献 | 方法 | 关键实验 |
|------|------|------|----------|
| **[3] Implicit Reasoning in Deep Time Series Forecasting** | 首次评估深度时序模型的 **隐式推理** 能力，区分记忆 vs 真正理解。 | 系统构造 **线性、MLP、Patch‑Transformer** 在一系列 OOD（分布外）情境下的泛化实验。 | 发现部分模型在 OOD 场景仍能有效预测，暗示潜在的推理能力超越单纯模式记忆。 |
| **[15] D2Vformer: A Flexible Time Series Prediction Model Based on Time Position Embedding** | 设计 **Date2Vec** 生成时间位置信息，**Fusion‑Attention** 融合输入‑预测序列的时间相似度。 | 支持 **非相邻** 与 **可变长度** 预测任务，显著降低训练资源。 | 在 6 大 benchmark 上超越 SOTA，尤其在变长预测上表现突出。 |
| **[27] Beyond LoRA: Exploring Efficient Fine‑Tuning Techniques for Time Series Foundational Models** | 系统比较四种 **Parameter‑Efficient Fine‑Tuning (PEFT)**（BitFit、LayerNorm‑Tuning、VeRA、FourierFT）在 **Chronos** TSFM 上的 ICU 生命体征预测。 | **FourierFT** 在仅 2.4k 参数（相较 700k）下超过现有 SOTA，展示极低参数即可完成有效域适配。 | 对比 LoRA 与基线，PEFT 方法在 RMSE/MAE 指标均有显著提升。 |
| **[29] Towards Time Series Reasoning with LLMs** | 将 **轻量时序编码器** 与大语言模型 (LLM) 融合，利用 **Chain‑of‑Thought** 微调实现 **自然语言推理**。 | 训练阶段引入 **时间序列特征→隐藏表示**，推理阶段生成可解释的 reasoning 路径。 | 在多个跨域任务上零样本表现优于 GPT‑4o，证明 LLM 能在时序任务中进行可解释推理。 |
| **[45] Time‑Series Forecasting, Knowledge Distillation, and Refinement within a Multimodal PDE Foundation Model** | 自动化 **SymPy‑based token 库** 将偏微分方程转为模型可读符号令牌，配合 **贝叶斯过滤** 实现方程与时序的协同学习。 | 通过 **符号‑时序多模态** 结构，省去手工预处理步骤。 | 在 PDE‑驱动的时序预测基准上保持高精度，展示符号信息提升预测可靠性的可能性。 |

**科普说明**：时序数据（如心率、交通流量）往往随时间变化复杂。**时间位置嵌入
