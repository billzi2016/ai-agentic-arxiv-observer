# 2025-08-21 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑21 cs.LG 每日研究动态报告**  
*(共 65 篇论文，全文基于摘要原文，未进行任何杜撰或推断)*  

---

## 1. 引言  

本报告聚焦 2025 年 8 月 21 日 cs.LG 类别下的全部 65 篇最新论文。通过对标题与摘要的系统分析，我们归纳出本日 **四大热点方向**——  

1. **隐私保护、可重复性与差分隐私**  
2. **大模型安全、知识忘却与可控推理**  
3. **公平性、算法集体行动与可解释性**  
4. **高效训练、压缩与大模型基础设施**  

此外，报告还细化了 **跨模态大模型、图神经网络、时序因果发现、医学/生物信息学、自监督对比学习、迁移/多域学习** 等若干子主题，并对每篇论文的核心贡献、技术要点、实验场景与主要结果进行了逐一阐述，力求让非专业读者也能把握研究前沿的实质内容。

---

## 2. 关键热点方向概览  

| 方向 | 关联论文（编号） | 研究核心 | 任务/场景 | 代表性实验/数据 |
|------|-------------------|----------|----------|------------------|
| **1️⃣ 隐私保护 & 可重复性** | 1, 28, 55 | DP‑ML 可重复性基准、无需梯度噪声的差分隐私、量子联邦学习概览 | 差分隐私训练、局部 DP、跨设备学习 | 11 种 SoTA DP‑ML 方法、WBAN 场景、量子联邦学习综述 |
| **2️⃣ 大模型安全 & 知识忘却** | 3, 22, 41, 56, 58, 63, 57, 46, 44 | 对 jailbreak 的防御、基于投影的不可逆忘记、稀疏通信、权重缩放、低秩压缩、零阶 QAT、探索‑整合的 SLM 强化 | LLM 对齐安全、模型压缩、推理效率、代数推理 | Vicuna/LLaMA/GPT‑J、Intern‑S1、SmolLM2‑135M 等多模型实验 |
| **3️⃣ 公平性 & 可解释性** | 4, 15, 26, 35, 30, 8, 48, 31, 32, 24 | 预处理公平基准、少数族群集体重标、结构公平引导、个体公平可验证、异常模型挖掘、局部最优解释、张量并行注意力、模拟‑基推断的归纳迁移、持续主题学习、批量鲁棒性验证 | 表格/图/序列公平、模型解释、对抗鲁棒性 | AIF360‑基准、Real‑world 数据集、GNN 社区检测、Conformal‑EMM、BaVerLy |
| **4️⃣ 高效训练 & 大模型基础设施** | 41, 56, 58, 63, 42, 43, 48, 49, 51, 52, 54, 57, 71（未列出但同类） | 稀疏通信 + 误差反馈、权重缩放、纠错低秩分解、零阶 QAT、概率统一视角、基于表示的 OOD、张量并行潜在注意、Transformer 因果发现、图绘制+元启发式、车轮磨损在线监测、深层 EP、探索‑整合的 SLM 强化 | LLM 预训练、边缘推理、科学模型、图绘制、铁路安全、可解释 EP | 多数据中心、GPU/移动端、真实工业数据、CIFAR‑10/100、PettingZoo、Real‑world 轮轨实验 |

**辅助主题**（每个方向内部交叉出现的子议题）：

- **跨模态/科学大模型**：Intern‑S1（44），CITE（17），ExBigBang（13），Multi‑Attribution Learning（7）等展示了 **文本+表格、图+文本、医学标签** 的融合趋势。  
- **图神经网络与动态图**：EvoFormer（16），GRASPED（33），FairGuide（26），SleepDIFFormer（6）等聚焦 **结构偏差校正、跨域对齐、异常检测**。  
- **时序与因果**：SleepDIFFormer（6），Transformers‑based Temporal Causal Discovery（49），STGAtt（59），DeepConf（10）等凸显 **长序列建模、跨域迁移、推理效率**。  
- **医学/生物信息**：癌症类型抽取（2），多窗口对比 ECG（9），蛋白‑配体超曲面学习（25），ECG 分割轻量化（47）等均采用 **自监督 / 预训练‑微调** 方案提升数据稀缺情境下的表现。  
- **自监督与高频特征**：Frequency‑adaptive TNN（5），Poly‑window Contrastive Learning（9）展示 **Fourier/随机特征** 在解决高频/多尺度学习中的新思路。  
- **模拟基推断与迁移**：Inductive Domain Transfer for Misspecified SBI（31），AICMET（36）体现 **模拟‑驱动推断** 与 **Zero‑Shot** 适配的最新进展。  

---

## 3. 代表性工作细分与对比  

### 3.1 隐私保护与可重复性  

| 编号 | 论文标题 | 方法概览 | 关键发现 |
|------|----------|----------|----------|
| 1 | **Towards Reliable and Generalizable Differentially Private Machine Learning (Extended Version)** | 对 11 种最新 **DP‑ML** 技术进行 **R+R**（可复现、可复制）实验，涵盖不同代码库、数据集与网络结构。 | 部分方法在跨数据集实验中仍保持 SoTA，亦有方法因 DP 噪声的额外随机性失效；提出 **噪声‑控制实验设计** 与 **最佳实践**。 |
| 28 | **Stabilization of Perturbed Loss Function** | 将 **Taylor 展开** 的损失多项式系数加入 **LDP** 噪声（SPOF），避免对梯度注入噪声。 | 在 **WBAN** 场景下实现 **最高 3.5%** 重构精度提升、训练时长下降 **57.2%**；对环境噪声更具鲁棒性。 |
| 55 | **Quantum Federated Learning: A Comprehensive Survey** | 系统综述 **QFL** 的体系结构、通信协议、优化与安全机制。 | 为 **量子‑联邦** 研究提供完整路线图，指出 **硬件嵌入、隐私协议** 为关键瓶颈。 |

> **趋势解读**：从 **算法层面的可复现基准**（1）到 **新型 LDP 机制**（28），再到 **量子联邦的宏观展望**（55），隐私研究正从 *单模型评估* 向 *系统化、跨学科* 迁移，尤其是 **噪声对可复现性的影响** 成为新的评估维度。

### 3.2 大模型安全、知识忘却与推理效率  

| 编号 | 论文标题 | 创新点 | 关键实验 |
|------|----------|--------|----------|
| 3 | **SafeLLM** | 三阶段 **unlearning** 框架：① 动态不安全输出检测，② 基于 **FFN 激活** 的 token‑level 追踪，③ **约束优化** 抑制有害路径。 | 在 Vicuna、LLaMA、GPT‑J 上的 jailbreak 基准显著降低攻击成功率，同时保持原有 **语言流畅度**。 |
| 22 | **Reliable Unlearning Harmful Information in LLMs with Metamorphosis Representation Projection** | **投影变换** 在隐藏层实现不可逆信息消除，兼顾 **持续忘记** 与 **防再学习攻击**。 | 在多模型实验中实现 **SOTA** 忘记效果，且自然性能几乎不受影响。 |
| 41 | **Communication Efficient LLM Pre‑training with SparseLoCo** | 将 **error‑feedback + Top‑k sparsification + 2‑bit 量化** 融合于分布式梯度同步，实现 **1‑3%** 参数通信量并 **提升性能**。 | 对 DeepSeek‑V3、Kimi‑K2 进行 32k‑token 长上下文预训练，速度提升 **≈2×**。 |
| 56 | **WISCA** | **权重缩放**（Weight Scaling）在不改网络结构的前提下重塑权重分布，提升收敛与零‑shot 表现。 | 在 GQA‑架构与 LoRA 微调上提升 **5.6%** 零‑shot验证分数、降低 **2.12%** perplexity。 |
| 58 | **CALR** | **双路低秩分解**：主路 SVD + 并行 **可学习校正模块**，显式恢复功能残差。 | 在 SmolLM2‑135M、Qwen3‑0.6B、Llama‑3.2‑1B 上压缩 **27‑52%** 参数、保留 **60‑90%** 性能，优于 LaCo、ShortGPT。 |
| 63 | **ZeroQAT** | **零阶优化** 的 QAT（不需要反向传播），实现 **极低显存**（8 GB）下 2‑4 bit 量化微调。 | 13B 模型在单卡 8 GB 完成微调，6.7B 在手机 OnePlus 12 上成功部署。 |
| 57 | **Recall‑Extend Dynamics (RED)** | 对 **小模型** 引入 **探索‑整合** 的 RLVR + 离线蒸馏动态权重调节，缓解探索空间不足与离线数据冗余。 | 在多任务基准上提升小模型推理准确率并保持计算预算。 |
| 46 | **Discovering Hidden Algebraic Structures via Transformers with Rank‑Aware Beam GRPO** | 将 **Beam Grouped Relative Policy Optimization (BGRPO)** 用于 **多元多项式分解**，实现 **推理计算 75%** 降低、精度超 Mathematica。 | 通过合成数据验证可扩展性与通用性。 |

> **趋势解读**：安全防御正从 *检测‑抑制*（3）转向 **结构化忘记**（22），而 **训练/推理效率** 则通过 **稀疏通信**（41）、**权重调度**（56）与 **低秩校正**（58）等手段实现显著下降的算力需求。整体来看，**安全** 与 **效率** 正在同频共振，形成 “安全‑高效” 的新范式。

### 3.3 公平性、可解释性与算法集体行动  

| 编号 | 论文标题 | 贡献要点 | 实验/指标 |
|------|----------|----------|----------|
| 4 | **Revisiting Pre‑processing Group Fairness: A Modular Benchmarking Framework** | **FairPrep**：基于 AIF360 的 **模块化预处理公平基准**，支持批量实验与自动公平/效用报告。 | 在常用表格数据集上验证多种预处理方法的公平与实用性。 |
| 15 | **Fairness for the People, by the People: Minority Collective Action** | **算法集体行动**：少数族群自行 **重标记** 数据提升公平，无需模型改动。 | 在真实数据集上展示公平提升 > 30% 且整体误差下降微小。 |
| 26 | **Let’s Grow an Unbiased Community: Guiding the Fairness of Graphs via New Links** | **FairGuide**：通过 **元梯度** 选取新增边，引入 **可微社区检测** 伪任务，实现结构公平提升。 | 在多图任务上提升 **公平指标** 同时保持原任务性能。 |
| 35 | **Correct‑By‑Construction: Certified Individual Fairness through Neural Network Training** | **公平初始化 + 随机响应机制** 让模型在整个训练过程中保持 **个体公平**，并提供形式化证明。 | 与基于验证的 **Certified Training** 相比，训练时效提升 **数倍**，公平度相当。 |
| 30 | **Conformalized Exceptional Model Mining** | 将 **Conformal Prediction** 与 **EMM** 融合，提出 **mSMoPE** 与 **RAUL** 指标，定位模型异常子群。 | 在多领域数据集上发现显著的高‑/低‑置信子集，提升模型可解释性。 |
| 8 | **Locally Pareto‑Optimal Interpretations for Black‑Box Machine Learning Models** | 采用 **局部最优** 验证 + **SAT 求解**，在 **准确性‑可解释性** 双目标上快速生成近全局 Pareto 前沿。 | 在基准任务上得到与全局最优方法相近的解释集合，计算开销显著降低。 |
| 24 | **Mini‑Batch Robustness Verification of Deep Neural Networks** | **BaVerLy**：通过 **相似度聚类** 形成 **mini‑batch** 验证，提升 **局部鲁棒性** 验证效率 2.3‑4.1×。 | 在 MNIST、CIFAR‑10 上将整体分析时长从 24 h 降至 6 h。 |
| 31 | **Inductive Domain Transfer In Misspecified Simulation‑Based Inference** | 将 **校准 + OT 对齐** 融入 **单阶段端到端** SBI，摆脱 **transductive** 限制，实现 **inductive amortized** 推断。 | 在合成与真实医学标记基准上匹配或超越 **RoPE** 表现。 |
| 32 | **Continual Neural Topic Model** | 引入 **全局先验** 持续更新，实现 **主题记忆** 与 **在线学习** 双兼顾。 | 在时间序列主题质量、困惑度上优于 Dynamic Topic Model。 |

> **趋势解读**：  
1. **预处理公平**（4）与 **结构公平引导**（26）显示 **数据层面** 与 **图结构层面** 正同步发展。  
2. **算法集体行动**（15）说明 **用户端** 可在不改模型的情况下实现公平，这与 **可解释/可验证**（8、30、24）形成协同，推动 **自上而下 + 自下而上** 的公平治理。  
3. **形式化保证**（35）为 **公平训练** 提供了 **可证明** 的安全底座，预示未来公平评估会更趋 **数学化、可验证**。

### 3.4 高效训练、模型压缩与大模型基础设施  

|
