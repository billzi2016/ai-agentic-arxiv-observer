# 2025-07-07 · cs.LG · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑07 cs.LG 当日研究动态报告**  
（共 77 篇论文，全部基于摘要原文，未做任何捏造或推断）  

---

## 一、热点概览（本日最具关注的技术方向）

| 方向 | 关键技术/模型 | 代表论文（序号） |
|------|---------------|-------------------|
| **边缘无线智能** | 轻量化调制识别、物理‑驱动信道预测 | ①、② |
| **强化学习样本效率** | 辅助起始状态、策略改进约束、后训练安全性 | ③、⑤0、⑤1、⑤8、⑤9 |
| **大语言模型（LLM）效率、可解释性与安全** | 4‑bit/3‑bit/2‑bit自学习量化、Hallucination 消除、训练前‑后对齐、工具化推理、隐私推断、摘要日志重加权 | ④、⑪、⑭、⑮、⑯、⑰、⑲、⑳、④1、④2、④3、④4、④5 |
| **扩散模型与数据蒸馏** | 信息引导采样、离散轨迹对齐、Stein‑Guidance、对象中心扩散 | ⑤、⑲、⑳、⑲1 |
| **图神经网络、跨模态与冷启动** | 自教图 Transformer、邻居‑自‑注意、噪声‑容错 GNN、层感知比特翻转攻击 | ⑨、⑩、⑬、⑬1、⑬2、⑬3 |
| **轻量化/自适应网络结构** | 双路径残差收缩、连续演化 NAS、SOSAE 自动稀疏、MJKAN KAN‑MLP 混合、Soft Weight Rescaling 重塑可塑性 | ①、⑦、⑧、⑫、⑬、⑭0 |
| **因果学习、干预鲁棒与解释** | 概念瓶颈奖励、因果独立约束、因果基模型、交叉干预分布估计 | ⑭、⑤5、⑤6、⑤7 |
| **新基准与评测框架** | 物理推理基准 ABench‑Physics、BLAS 代码生成评测、通用 LLM 排名一致性、PPI 图‑层评估、GPU 编译器集成、TinyML 神经符号 AI | ⑭1、⑭2、⑭3、⑭4、⑭5、⑭6 |
| **行业垂直应用** | 超精密加工信号增强、二维晶体管参数逆向、软组织变形与力预测、太阳耀斑预测、农田排放预测、金融报表对抗攻击、血清病 TCR 诊断、LBD 影像诊断等 | ⑨、⑩3、⑩4、⑩5、⑩6、⑤8、⑨1、⑨2、⑨3、⑨4 |

> **总体趋势**：  
> 1. **资源受限场景**（边缘设备、TinyML）与 **模型压缩/量化** 持续并行发展。  
> 2. **强化学习** 正在从“更快采样”转向“安全/约束‑驱动的探索”。  
> 3. **LLM** 研究焦点从“大模型”向“低位宽、可解释、隐私安全”和 “训练‑前‑后对齐” 多维度迁移。  
> 4. **扩散模型** 与 **信息论** 结合，用于**数据蒸馏**、**轨迹对齐** 与 **低密度指导**，提升生成质量与可控性。  
> 5. **因果与干预** 逐步渗透到表示学习、RL奖励建模以及跨域迁移，提供更稳健的鲁棒性。  
> 6. **跨模态/图网络** 在**冷启动**、**缺模态**、**硬件攻击** 场景下得到系统化的安全性和效率分析。  

下面对每篇论文逐一概括，按照主题进行归类，便于快速定位。

---

## 二、边缘无线智能  

### ①  *A Lightweight Deep Learning Model for Automatic Modulation Classification using Dual Path Deep Residual Shrinkage Network*  
- **任务**：在资源受限的 IoT / 边缘终端上实现自动调制识别（AMC），服务认知无线电的频谱分配与干扰抑制。  
- **方法**：提出 **Dual‑Path Deep Residual Shrinkage Network (DP‑DRSN)**，使用 Garrote 阈值进行信号降噪；在此基础上构建仅 27 k 参数的 **CNN‑LSTM** 混合网络。  
- **实验**：在公开 RML2016.10a/b、RML2018.01a 三个数据集上分别达 61.2%、63.8%、62.1% 的平均分类准确率，兼顾模型轻量化与精度。  

### ②  *Photon Splatting: A Physics‑Guided Neural Surrogate for Real‑Time Wireless Channel Prediction*  
- **任务**：实时预测复杂环境中的无线信道冲激响应（CIR），支撑 6G 数字孪生与动态频谱规划。  
- **方法**：构造 **surface‑attached virtual photons**，在几何信息驱动下携带方向波形；通过 **geodesic rasterizer** 将光子投射至接收天线角域，实现从发射‑接收配置到完整 CIR 的映射。  
- **实验**：在 3D 标准场景及 1000 接收点的室内咖啡厅场景中，推理时延约 30 ms，CIR 预测精度高且可迁移至未见配置（新天线波束、移动接收器），显示出强解释性与实时适配能力。  

---

## 三、强化学习（样本效率与安全）  

### ③  *Accelerated Online Reinforcement Learning using Auxiliary Start State Distributions*  
- **任务**：提升在线 RL 在稀疏‑奖励、难探索环境中的样本效率。  
- **核心思路**：利用少量专家演示与可任意重置的仿真器，构造 **辅助起始状态分布**（可与真实起始分布不同），并通过**安全性度量**（基于 episode 长度）筛选该分布。  
- **成果**：在硬探索环境中实现 **state‑of‑the‑art** 的样本效率提升，验证了“安全‑感知的起始分布”对探索的极大促进作用。  

### ⑤0  *Going Beyond Heuristics by Imposing Policy Improvement as a Constraint*  
- **任务**：在 RL 中安全使用人工设计的启发式奖励，防止奖励被游戏化（reward hacking）。  
- **方法**：提出 **HEPO (Heuristic Enhanced Policy Optimization)**，将 **“最大化策略改进”** 而非“策略不变性” 设为约束，在优化目标中显式约束策略的提升幅度。  
- **实验**：在多种基准任务上，即便启发式奖励质量不高，HEPO 仍能显著提升性能，展示了对非专家启发式的鲁棒利用。  

### ⑤1  *Epistemically‑guided forward‑backward exploration*  
- **任务**：改进 **Zero‑Shot RL**（无奖励）中的探索效率，使前向‑后向（FB）占优表示能自我驱动采样。  
- **方法**：基于 FB 表示，设计 **最小化后验方差** 的探索策略，以降低 epistemic 不确定性。  
- **结果**：在多种稀疏奖励任务上，样本复杂度显著低于传统探索手段。  

### ⑤8  *Dynamic Regret Reduces to Kernelized Static Regret*  
- **任务**：在线凸优化中实现 **动态 regret**（相对于随时间变化的比较基准） 的最优上界。  
- **技术**：通过 **RKHS** 构造函数空间，将动态 regret 转化为 **静态 regret**，进而得到 **$\mathcal{O}(\sqrt{\sum_t\|u_t-u_{t-1}\|})$** 的最优保证，并推广至非线性损失。  

### ⑤9  *Reinforcement Fine‑Tuning Naturally Mitigates Forgetting in Continual Post‑Training*  
- **任务**：在多任务持续后训练（CPT）中防止模型遗忘。  
- **对比**：将 **监督微调 (SFT)** 与 **强化微调 (RFT)** 进行系统比较。  
- **发现**：RFT 自动产生 **基于奖励方差的隐式正则化**，显著抑制灾难性遗忘，且在 MMMU、MMLU‑Pro 等基准上提升整体能力。  

### ⑭0  *Interpretable Reward Modeling with Active Concept Bottlenecks*  
- **任务**：在 **RLHF**（人类偏好强化学习）中提供 **可解释的奖励模型**。  
- **方案**：将奖励拆解为若干 **概念**（Concept Bottleneck），并通过 **信息增益驱动的主动标注** 高效获得概念标签。  
- **实验**：在 UltraFeedback 数据集上，CB‑RM 在解释性和样本效率上均优于传统黑盒奖励模型。  

### ⑭1  *Causal Foundation Models: Disentangling Physics from Instrument Properties*  
- **任务**：对时序观测数据进行 **因果分离**——物理信号 vs 仪器误差。  
- **模型**：双编码器 + **结构化对比学习**，利用同一目标在不同仪器、不同目标在相同仪器的三元组进行训练。  
- **结果**：在模拟的 TESS 星光变曲线上，显著提升低数据 regime 下的预测精度，证明因果结构化表示的价值。  

---

## 四、LLM 体系：量化、可解释、隐私、推理方式  

### ④  *any4: Learned 4‑bit Numeric Representation for LLMs*  
- **贡献**：提出 **any4** —— 通过学习的 **4‑bit 量化** 表示，支持 **任意数值映射**（不需预处理），在 Llama2/3、Mistral、Mixtral 系列上超越传统 **int4、fp4、nf4**。  
- **特色**：只需 **单样本校准**，并提供 **tinygemm** GPU‑优化的查表矩阵乘实现。  

### ④1  *Fine‑tuning on simulated data outperforms prompting for agent tone of voice*  
- **任务**：让对话模型在语音交互中保持 **自然对话语气**。  
- **方法**：在 **Llama3.2‑1B‑Instruct** 上使用 **LoRA** 微调 100 条合成数据；对闭源 GPT‑4 系列亦做相同微调。  
- **发现**：微调在保留内容质量的前提下大幅提升对话风格匹配度，且 **8‑bit 量化** 训练收敛更快。  

### ④2  *Identify, Isolate, and Purge: Mitigating Hallucinations in LVLMs via Self‑Evolving Distillation*  
- **对象**：视觉‑语言模型（LVLM），如 **LLaVA‑1.5**、**InternVL2**。  
- **框架**：**SEED**——在模型内部检测幻觉、隔离并通过 **模式‑寻路蒸馏** 将“纯净知识”重新注入模型，实现自我进化。  
- **结果**：POPE‑Random 评价指标从 81.3 提升至 88.3，显著抑制幻觉。  

### ④3  *Train‑before‑Test Harmonizes Language Model Rankings*  
- **核心**：提出 **train‑before‑test** 流程——在每个评测基准上先进行统一微调，再进行正式评估。  
- **发现**：该流程下 **模型潜力排序** 在 24 个基准、61 个模型之间高度一致，恢复了 **困惑度 ↔ 下游性能** 的联系，说明潜力由单一潜在因子支配。  

### ④4  *Logit Reweighting for Topic‑Focused Summarization*  
- **任务**：在摘要生成时强制保持 **主题聚焦**。  
- **技术**：在生成阶段 **直接对主题相关 token 的 logits** 进行 **常数偏移、因子缩放或阈值选取** 三种重加权。  
- **实验**：在 NEWTS 数据集上使用 **Gemma‑2B** 与 **Llama‑3‑8B**，阈值方式在不降低摘要质量的前提下显著提升主题词使用率。  

### ④5  *Cascade: Token‑Sharded Private LLM Inference*  
- **问题**：大模型推理的 **隐私泄露**
