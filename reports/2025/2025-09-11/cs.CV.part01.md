# 2025-09-11 · cs.CV · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑11 计算机视觉（cs.CV）每日研究动态报告**  
（共 76 篇论文，报告按研究主题归类，力求覆盖每篇工作的核心贡献、方法亮点、任务场景以及实验验证）

---

## 1️⃣ 当日热点概览  
| 方向 | 关键趋势 | 代表性工作 |
|------|----------|------------|
| **多模态大语言模型（MLLM）+ 医疗/通用视觉** | 通过 **文本‑视觉跨模态对齐**、**噪声鲁棒的知识过滤** 与 **统一生成/推理框架**，显著提升跨域零样本能力。 | Med3DInsight、GA‑DMS、HumbleBench、Unified‑GRPO、SQAP‑VLA |
| **3D/体积医学影像的通用与高效分割** | 采用 **平面切片感知 Transformer**、**In‑Context Learning**、**渐进式剪枝**，在不依赖大量标注的前提下实现 **全分辨率、跨任务** 的统一模型。 | Med3DInsight、Medverse、PSP‑Seg、Resource‑Efficient Glioma Segmentation、DRiFt |
| **多光谱/多模态感知融合** | 引入 **差分/反馈机制**、**可变输入的扩散融合** 与 **深度引导的自适应注意**，在红外、LiDAR、MRI 等跨传感器任务上显著抑制噪声、提升小目标检测。 | IRDFusion、FlexiD‑Fuse、DGFusion、DualTrack、S‑BEVLoc |
| **效率压缩与推理加速** | **量化感知剪枝（Quant‑aware Pruning）**、**结构化逐层剪枝** 与 **无梯度的测试时适配** 成为提升嵌入式/移动端模型实用性的主流手段。 | SQAP‑VLA、PSP‑Seg、Purge‑Gate、RT‑DETR++ |
| **大规模基准与数据集驱动** | 制作 **面向真实场景的检测、生成、评估** 数据集（如 **OpenFake、RRDataset、MatCha、SpatialVID**），并通过 **多模态问答、极端低光、长视频** 等新任务检验模型鲁棒性。 | OpenFake、RRDataset、MatCha、SpatialVID、FLUX‑Reason‑6M |
| **视频与长时序理解** | 通过 **时间戳注入、跨模态检索采样** 与 **自监督特征对齐**，解决 **长视频绝对时间感知** 与 **生成质量** 的瓶颈。 | DATE、Align4Gen、Talk2Event、Kling‑Avatar |
| **自监督 / SSL 与拓扑学习** | 引入 **语义浓缩、噪声容忍的排序损失**，在 **dense representation** 与 **拓扑估计** 上取得突破。 | Semantic Concentration、Noise‑Robust Topology Estimation、GDCN |

---

## 2️⃣ 3D 医学影像：全分辨率、跨任务与高效推理  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[1]** | **Enhancing 3D Medical Image Understanding with Pretraining Aided by 2D Multimodal Large Language Models** | 首次将 **2D 多模态大语言模型**（MLLM）用于 **3D 医学卷积/Transformer 的自监督预训练**，实现无标注的语义对齐。 | - **Plane‑Slice‑Aware Transformer** 跨域对齐 3D 体块与 2D 文本<br>- **部分最优传输（Partial Optimal Transport）** 使对齐对 LLM 生成噪声更鲁棒 | 在 CT 与 MRI 上的 **分割 & 分类**（两个下游任务）均刷新 SOTA，且可直接插入现有 3D 网络。 |
| **[21]** | **Medverse: A Universal Model for Full‑Resolution 3D Medical Image Segmentation, Transformation and Enhancement** | 训练 **22 项公开数据集**，实现 **一次训练、全任务、全器官** 的通用模型。 | - **Next‑Scale Autoregressive ICL**：从粗到细递进预测，保持全分辨率体积一致性<br>- **Blockwise Cross‑Attention**：稀疏长程交互，计算友好 | 在未见的器官、模态、中心的 ** held‑out** 数据上显著超越所有现有 ICL 基线。 |
| **[25]** | **Unified Start, Personalized End: Progressive Pruning for Efficient 3D Medical Image Segmentation** | 通过 **渐进式剪枝** 在保持 **nnU‑Net** 预测水平的同时大幅削减资源。 | - **块级剪枝 + 功能解耦损失** 迭代删除冗余模块<br>- **PSP‑Seg‑S** 版在 5 大公开数据集上 GPU 内存省 42‑45%，训练时间缩 29‑48% | 与 7 种 SOTA+6 种轻量模型对比，精度几乎持平。 |
| **[44]** | **Resource‑Efficient Glioma Segmentation on Sub‑Saharan MRI** | 关注 **低资源、低数据** 环境，采用 **3D Attention UNet + Transfer Learning**，实现 90 MB 模型在消费级硬件上 **<1 min/vol** 推理。 | - 迁移自 **BraTS‑2021** 预训练权重<br>- 针对 SSA MRI 的 **轻量残差块** 与 **注意力融合** | 在 **BraTS‑Africa** 95 例上取得 **Dice ET 0.76 / NETC 0.80 / SNFH 0.85**，展示跨地域可迁移性。 |
| **[40]** | **Decoupling Clinical and Class‑Agnostic Features for Reliable Few‑Shot Adaptation under Shift** | 在 **医学 VLM** 中分离临床信号与任务无关噪声，显著提升 **分布迁移** 稳定性。 | - **LoRA + 可学习 Prompt** 实现参数高效微调<br>- 大规模 **Web‑生成医学图文对** 作为高质量微调语料 | 在多中心 MRI/CT 基准上 Top‑1 ↑11.4%，Macro‑F1 ↑3.3%，且对未知数据保持鲁棒。 |
| **[52]** | **Invisible Attributes, Visible Biases: Exploring Demographic Shortcuts in MRI‑based Alzheimer’s Disease Classification** | 揭示 **种族/性别属性** 在 AD 诊断模型中的 **shortcut learning** 与偏差。 | - 通过 **ResNet / Swin‑Transformer** 预测种族、性别；分析特征归因 | 在多个公开 AD 数据集上证实模型会利用人口属性进行决策，提供公平性改进的基准。 |
| **[27]** | **Modality‑Agnostic Input Channels Enable Segmentation of Brain lesions in Multimodal MRI with Sequences Unavailable During Training** | 提出 **AGN‑MOD‑SEG**（模态无关输入通道）让 U‑Net 能兼容 **任意组合的 MRI 序列**，并通过 **合成伪模态** 进行训练。 | - **模态无关路径 + 模态特定路径** 双通道结构<br>- **人工 MRI 序列增强**（区分病灶/健康组织） | 在 8 种 MRI 序列、5 类病理的 8 项数据集上均保持 **与全模态基线相当**，且能利用新模态提升分割。 |

> **趋势解读**：  
> 1. **跨模态预训练**（2D‑3D 对齐）与 **In‑Context Learning** 正向 **通用医学影像模型** 迈进，标志着“**一次训练、全任务**”的愿景正逐步落地。  
> 2. **高效剪枝/量化** 与 **轻量注意力 UNet** 成为 **资源受限地区**（如 SSA）部署的关键技术。  
> 3. **医学 VLM 与公平性审视**（DRiFt、Shortcut Bias）体现社区对 **安全、可解释、跨域** 的日益关注。

---

## 3️⃣ 多模态大语言模型（MLLM）与视觉‑语言交叉  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[8]** | **Gradient‑Attention Guided Dual‑Masking Synergetic Framework for Robust Text‑based Person Retrieval** | 构建 **5 M 条高质量人物图文对（WebPerson）**，并用 **梯度注意力** 动态屏蔽噪声文本。 | - **GA‑DMS** 通过 **梯度‑注意力相似度** 生成掩码<br>- **Masked Token Prediction** 强化细粒度语义 | 在 多模态人物检索基准上刷新 SOTA（显著提升 Recall@1）。 |
| **[57]** | **Measuring Epistemic Humility in Multimodal Large Language Models** | 设计 **HumbleBench**，评估模型在 **“None of the above”** 场景下的 **拒答能力**（即“谦逊”。） | - 利用 **全景场景图** 生成多选题并加入 “None” 选项<br>- 大规模 **GPT‑4‑Turbo** 生成题目、人工过滤 | 对 10+ 主流 MLLM（包括专用推理模型）进行评测，发现多数模型缺乏可靠的 **否定推理**。 |
| **[58]** | **Unified Multimodal Models as Auto‑Encoders**
