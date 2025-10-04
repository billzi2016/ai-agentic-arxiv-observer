# 2025-10-02 · cs.CV · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑02 cs.CV 研究动态报告  

> **报告原则**  
> * 严格依据摘要，禁止任何凭空推断。  
> * 所有模型、数据集、方法名称均保持原文（英文）不翻译。  
> * 报告分为热点方向、代表性工作、方法创新、值得关注的趋势四大板块，兼顾科普性，力求让非专业读者也能把握核心贡献。  

---

## 一、今日热点方向概览  

| 方向 | 关键技术/关键词 | 代表论文 (编号) |
|------|----------------|-----------------|
| **1. Diffusion 与生成模型的前沿** | Listwise Preference Optimization、Video Diffusion、Flow‑Matching、低步数去模糊、可控生成、Prompt‑Guided 控制 | 2、3、12、17、24、26、34、46、52、58、59、61、62、65、66 |
| **2. 半监督 / 少样本学习 与 域适应** | Topological Consistency、Source‑free DA、Bayesian Deep Learning、Few‑shot Anomaly Detection | 1、4、5、14、31 |
| **3. 医学影像、可靠性与评估** | 不确定性量化、医学图像质量评估 (MedQ‑Bench)、脑肿瘤分割、口腔癌检测 | 4、20、22、42 |
| **4. 多模态大语言模型 (MLLM) 的扩展与应用** | 视觉‑语言‑动作、视觉推理数据集、离散视觉编码、概念瓶颈模型、Blind & Low‑Vision 辅助 | 3、6、7、9、10、15、33、34、36 |
| **5. 3D 重建、场景表示与渲染** | 3D Gaussian Splatting、Video Diffusion for Robust Reconstruction、4DGS Editing、非线性 Null‑Space 投影 | 11、17、25、35、40 |
| **6. 任务特定创新（检测、分割、匹配、交互）** | 动态卷积模板匹配、Pixel‑Space Adaptive Reasoning、视觉‑语言‑动作强化学习、低计算超分辨率 | 13、18、19、28、30、32、36、47、48、50、53、54、55、56、63、64、71、78、80、81、82、83 |
| **7. 数据集与评测基准** | ImageNet‑Think‑250K、VLA‑CoT‑13K、MedQ‑Bench、DCG‑Bench、F2C、ReD Bench、TriAlignXA 等 | 7、10、22、33、53、65、76 |

> **整体趋势**：  
> 1）**Diffusion** 继续向“高效‑可控‑安全”三个维度深化；  
> 2）**少样本/无标签学习** 通过拓展拓扑约束、贝叶斯不确定性和源‑自由适配，实现在数据稀缺医学、历史文献等领域的突破；  
> 3）**多模态大语言模型** 正在从“单一任务”向“统一框架、离散表示、低资源微调”跨越；  
> 4）**3D 场景表示** 从单视图高保真向“大规模、交互编辑、几何一致”快速演进。  

---

## 二、代表性工作及核心贡献

### 1. **Diffusion 系列——从偏好学习到可控生成**

| 编号 | 题目 | 核心贡献 (简述) | 创新点 / 任务 |
|------|------|----------------|---------------|
| **2** | **Towards Better Optimization For Listwise Preference in Diffusion Models** | 首次将 **Listwise Preference Optimization (LPO)** 引入扩散模型，基于 **Plackett‑Luce** 构造列表式 DPO 目标。 | 将人类反馈中隐含的排序信息完整利用，显著提升 T2I、图像编辑、个人化对齐的视觉质量。 |
| **3** | **Growing Visual Generative Capacity for Pre‑Trained MLLMs** | **Bridge**：纯自回归 MLLM，采用 **Mixture‑of‑Transformers** 架构，结合 **semantic‑to‑pixel** 离散表示，仅增加 7.9% 序列长度即实现高保真图像生成。 | 兼顾理解与生成，突破了连续嵌入‑扩散混合方案对自回归范式的破坏。 |
| **12** | **FideDiff: Efficient Diffusion Model for High‑Fidelity Image Motion Deblurring** | 单步 **Consistency Model** + **Kernel ControlNet**，实现一次前向即完成运动去模糊，保持高保真且推理时间大幅下降。 | 将 **blur trajectory** 视作 diffusion 时间轴，实现时序一致性学习。 |
| **46** | **Unlocking Vision‑Language Models for Video Anomaly Detection via Fine‑Grained Prompting** | **ASK‑Hint**：结构化细粒度 Prompt（按动作、交互拆分）+ **Group‑Relative Policy Optimization (GRPO)**，提升 VAD 任务 AUC 并提供可解释推理链。 | 通过细粒度提示把冻结 VLM 的“抽象”能力转化为对异常细节的感知。 |
| **52** | **DragFlow: Unleashing DiT Priors with Region Based Supervision for Drag Editing** | 利用 **FLUX/DiT** 的强大 priors，提出 **region‑based** 拖拽编辑（仿射变换 + 颜色 mask）并结合 **IP‑Adapter** 与 **MLLM** 解歧义。 | 首次在 **DiT** 上实现高质量区域拖拽，克服点特征稀疏导致的编辑失真。 |
| **58** | **Self‑Forcing++: Towards Minute‑Scale High‑Quality Video Generation** | **Self‑Forcing++**：在无长视频 teacher 的情况下，以 **自生成片段** 为监督，保持 **Temporal Consistency**，实现 4 分钟视频（≈100× 教师时长）生成。 | 通过 “teacher‑guided self‑sampling” 打破传统 **teacher‑student** 长度限制。 |
| **66** | **FOCUS: Optimal Control for Multi‑Entity World Modeling in Text‑to‑Image Generation** | 将 **Flow Matching** 重新解释为 **Stochastic Optimal Control**，提出 **test‑time controller** 与 **Adjoint Matching** 两种实现，显著提升多实体场景的属性分离与一致性。 |
| **62** | **NoiseShift: Resolution‑Aware Noise Recalibration for Better Low‑Resolution Image Generation** | 训练‑free 方法：在低分辨率下重新索引噪声调度，使 **噪声‑时间对应** 与高分辨率保持一致，提升 SD3/SD3.5/Flux‑Dev 低分辨率 FID。 |
| **65** | **StealthAttack: Robust 3D Gaussian Splatting Poisoning via Density‑Guided Illusions** | 在 **3DGS** 的低密度区域注入特制 Gaussian 点，实现 **视角依赖的幻像攻击**，并提供 KDE‑based 攻击难度评估协议。 |
| **71** | **How Confident are Video Models? Empowering Video Models to Express their Uncertainty** | 首个针对生成式视频模型的 **Uncertainty Quantification (UQ)** 框架 **S‑QUBED**，分解 **aleatoric / epistemic** 不确定性并提供 **rank‑correlation** 校准度量。 |

> **科普解读**：这些工作共同描绘了一个“**高效、可控、可解释且安全**”的生成模型图景。传统 Diffusion 需要数百步噪声逆推才能生成图像或视频，最新方法通过 **一次前向**、**时序一致性约束**、**控制理论** 或 **细粒度 Prompt** 大幅降低计算成本，同时在“人类偏好”“异常检测”“编辑准确性”等实际需求上取得了实质性提升。

---

### 2. **半监督 / 少样本学习 与 域适应**

| 编号 | 题目 | 核心贡献 | 适用场景 |
|------|------|----------|----------|
| **1** | **MATCH: Multi‑faceted Adaptive Topo‑Consistency for Semi‑Supervised Histopathology Segmentation** | 引入 **多尺度扰动预测**（随机 dropout + 时间快照）并强制 **拓扑一致性**，通过 **空间重叠 + 全局结构对齐** 的匹配策略，显著降低组织学分割的拓扑错误。 | 病理切片分割（对象密集、拓扑结构重要） |
| **4** | **Robust Classification of Oral Cancer with Limited Training Data** | **CNN + Bayesian Deep Learning**（变分推断）实现 **不确定性量化**；在仅有千级手机拍照数据的情况下，准确率接近传统 CNN，且对真实世界多源数据的泛化提升 15%+。 | 医疗影像少样本、移动端部署 |
| **5** | **Consistent Assistant Domains Transformer for Source‑free Domain Adaptation** | **CADTrans**：构建 **Assistant Domain**（中间全局注意聚合）产生多样化特征
