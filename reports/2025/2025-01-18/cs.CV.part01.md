# 2025-01-18 · cs.CV · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑18 cs.CV 每日研究动态报告  

**数据来源**：本日 arXiv cs.CV 类目中共 19 篇论文的标题与摘要。  
**撰写原则**：严格依据摘要内容，不进行臆断；保留所有英文专有名词；对非专业读者提供简要科普解释；信息密度高、结构清晰。

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文（数量） | 关键技术关键词 |
|------|-------------------|----------------|
| 医疗影像分割、诊断与数据治理 | 1、8、9、13、15、18、12 | Bayesian NN、Gaussian Splatting、VLP、生成式扩增、红外‑可见融合、活体数据审查 |
| 多模态大语言模型（MLLM）评估与知识扩充 | 4、13、19 | TemporalVQA、视觉‑语言预训练、检索增强（RAG） |
| 图神经网络 / 高效视觉模型 | 3、15、16 | Vision GNN、DEGC、Top‑k采样、可微分OT |
| 视频检索 & 关键帧/高亮检测 | 6、14、4 | 多模态融合、LD‑DETR、时间序列推理 |
| 资源受限的遥感 / 半监督学习 | 2、10、17 | CMER、MUCA、主动学习+自学习、零样本检测 |
| 嵌入式视觉与机器人定位 | 11 | 手机光流、PID 控制 |

> **整体趋势**：①**模型可靠性与不确定性**（如 Bayesian NN、Gaussian Splatting 中的 3D‑一致特征）正成为医学与三维渲染的核心考量；②**多模态协同**（视觉‑语言‑音频、光流‑深度‑RGB）正被系统性地引入几乎所有细分任务；③**计算/内存效率**（DEGC、CMER、Top‑k OT、半监督）仍是推动大模型落地的关键瓶颈；④**数据与基准的持续迭代**（Living Review、TemporalVQA、活体数据审查）表明，社区正从“模型先行”回归到“数据治理+标注质量”同步提升。

---

## Ⅱ. 代表性工作详解  

### 1. 医疗影像分析与数据治理  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/数据 | 实验结果 |
|------|----------|----------|----------|-----------|----------|
| **1** | **Hierarchical LoG Bayesian Neural Network for Enhanced Aorta Segmentation** | 首次将 **Bayesian NN** 与 **层次化 Laplacian‑of‑Gaussian (LoG)** 融合用于主动血管分割。 | 1）3D U‑Net 提供粗分割；2）可学习的 LoG 核在多尺度血管上自适应增强；3）Bayesian 参数化提供 **置信区间**，提升预测可靠性。 | 3D CT/MRI 主动脉及其分支（两个公开数据集） | Dice 提升 ≥ 3% 超过最先进方法；实现对不同血管段的置信度量化。 |
| **8** | **In the Picture: Medical Imaging Datasets, Artifacts, and their Living Review** | 提出 **“活体审查（living review）”** 框架，持续跟踪医学影像数据集的 **标签质量、shortcut、元数据** 等“研究工件”。 | 1）SQL 数据库记录数据集‑工件引用关系；2）自动化监控数据文档更新；3）提供可视化仪表盘。 | 跨多种医学成像应用（未细化） | 演示平台已公开，供社区实时查询；为后续模型评价提供可靠数据基线。 |
| **9** | **A CNN‑Transformer for Classification of Longitudinal 3D MRI Images – A Case Study on Hepatocellular Carcinoma Prediction** | 首次在 **长时序 3D MRI** 上构建 **CNN‑Transformer** 双模结构 (**ConvNeXt‑3D + Transformer**) 用于肝癌早筛。 | 1）两阶段自监督预训练：①3D ConvNeXt 的视觉特征；②Transformer 的序列顺序预测；2）能够处理不规则随访间隔和变长病历。 | 肝硬化患者的多时点 MRI（真实临床随访数据） | 与基线跨时序模型相比，预测准确率显著提升（具体数值未给出）；证明对个体化监测的实用价值。 |
| **13** | **MedFILIP: Medical Fine‑grained Language‑Image Pre‑training** | 针对医学图文配对，设计 **细粒度对齐** 与 **知识注入** 的 VLP 框架。 | 1）基于大语言模型的 **信息抽取器**，通过灵活 Prompt 将报告拆解成疾病细节；2）**知识注入器** 在类别‑视觉属性间构造关系图；3）使用 **细粒度相似度矩阵** 提供更丰富的标签。 | 多个胸部 X‑光/CT 数据集（RSNA‑Pneumonia、NIH‑ChestX‑ray14、VinBigData、COVID‑19） | 单标签/多标签/细粒度分类均实现 **最高 +6.69%** 的准确率提升。 |
| **15** | **Decoupling Appearance Variations with 3D Consistent Features in Gaussian Splatting** | 在 **Gaussian Splatting**（一种新颖的 3D 场景表示）中引入 **plug‑and‑play** 模块 **DAVIGS**，解耦光照、天气等外观变化。 | 1）在渲染后图像层面执行外观变换，避免对高效渲染过程的侵入；2）通过在 3D 空间聚合外观信息实现视角间一致性；3）仅需极少的优化时间与显存。 | 多个光照/天气变化剧烈的 3D 场景（实验细节未列） | 在多种基线 Gaussian Splatting 上实现 **状态‑of‑the‑art** 渲染质量，且不牺牲实时渲染速度。 |
| **18** | **GAUDA: Generative Adaptive Uncertainty‑guided Diffusion‑based Augmentation for Surgical Segmentation** | 将 **潜在扩散模型 (Latent Diffusion Model)** 与 **贝叶斯下游分割模型** 的 **不确定性** 结合，实现 **在线、针对性** 的数据增强。 | 1）学习图像‑掩码对的紧凑潜在表征；2）根据下游模型的 **epistemic uncertainty** 选取高不确定类进行合成；3）自适应生成少量高价值样本。 | 手术场景语义分割（CaDISv2、CholecSeg8k） | 相比同类增广方法，IoU 平均提升 **+1.6% / +1.5%**。 |
| **12** | **Infrared and Visible Image Fusion: From Data Compatibility to Task Adaption** | 首次系统化 **红外‑可见融合**（IVIF）领域的 **全景综述**，并提供 **多维框架** 与 **查表**（lookup table）梳理。 | 1）从“视觉增强 → 数据兼容 → 任务适配”三层次划分方法；2）对网络结构、损失函数、评估指标进行细致对比；3）整理了注册、融合及高层任务的性能基准。 | 大量公开红外 / 可见配对数据集（未列） | 为后续算法设计提供完整地图，代码仓库已公开。 |

**共性解读**  
- **不确定性建模**（1、18）成为医疗图像任务提升可信度的关键方向。  
- **跨模态对齐**（13、12）通过语言提示或光谱融合，帮助模型捕获更细腻的医学语义。  
- **数据治理**（8）和**持续基准更新**被视为提升模型泛化的前置工作，呼应了“模型与数据同步进化”的趋势。  
- **高效渲染与生成**（15）展示了在保持渲染速度的前提下，仍可对外观变化进行精准控制，这对医学可视化、手术规划有潜在价值。

### 2. 多模态大模型（MLLM）评估与知识扩充  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/数据 | 实验结论 |
|------|----------|----------|----------|-----------|----------|
| **4** | **Can Multimodal LLMs do Visual Temporal Understanding and Reasoning? The answer is No!** | 构建 **TemporalVQA** 基准，系统评估现有 MLLM 在 **时间顺序理解** 与 **时间间隔估计** 两大任务上的能力。 | 1）两阶段数据集：Temporal Order（视频帧序列）与 Time‑Lapse（静态图像对）<br>2）覆盖 GPT‑4o、Gemini‑1.5‑Pro 等前沿模型 | 视频帧序列、时间间隔多选题（公开数据集） | GPT‑4o 仅 **49.1%**（顺序） / **70%**（间隔）一致准确率；开源模型更差，凸显当前 MLLM 对时间动态的认知不足。 |
| **13** | **MedFILIP**（已在医疗方向列出） | 将 **医学专属知识** 注入视觉‑语言预训练，提高细粒度诊断的准确性。 | 通过大语言模型抽取报告细节、知识注入器、细粒度相似度矩阵，实现更精确的图文对齐。 | 医学影像报告 + 图像（多个胸部数据集） | 多任务上取得 **SOTA**，最高提升 +6.69%。 |
| **19** | **Visual RAG: Expanding MLLM visual knowledge without fine‑tuning** | 提出 **Visual Retrieval‑Augmented Generation (RAG)** 方案，通过 **检索‑增强的 In‑Context Learning**，在推理阶段为 MLLM 动态补充最相关的演示样例。 | 1）使用检索模块挑选最相似的示例；2）显著降低所需示例数量（≈ 23%）；3）在 8 大分类数据集上平均 **+2%** 精度提升。 | 图像分类任务（跨域） | 与最先进的 many‑shot ICL 相比，性能相近甚至略优，同时显著降低计算/上下文负担。 |

**共性解读**  
- **时间感知仍是短板**：TemporalVQA 暴露了即使是最强的商业 MLLM 在动态视频理解上几乎与人类一半的水平差距。  
- **知识注入与检索**（13、19）是提升 MLLM 细粒度和跨域能力的两条主要路径：前者通过 **结构化医学知识**，后者通过 **外部检索** 动态补充。  
- **Prompt / Retrieval 设计** 成为实际落地的关键技术，而非再度进行大规模微调。

### 3. 图神经网络、点云与高效 3D 渲染  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/数据 | 实验结果 |
|------|----------|----------|----------|-----------|----------|
| **3** | **ClusterViG: Efficient Globally Aware Vision GNNs via Image Partitioning** | 提出 **DEGC (Dynamic Efficient Graph Convolution)**，通过图像分区并行构图，实现 **全局感知** 与 **高效推理**。 | 1）局部‑全局特征交叉学习；2）分区图构建避免 k‑NN 计算瓶颈；3）在此基础上构建 **ClusterViG**——CNN‑GNN 混合架构。 | 多种视觉任务（图像分类、目标检测、实例分割） | 推理时延最高 **5×** 加速，且在所有任务上达到 SOTA。 |
| **15** | **Decoupling Appearance Variations with 3D Consistent Features in Gaussian Splatting** | **DAVIGS**：在渲染后图像层进行外观校正，解耦光照/天气等变化，实现 **3D‑一致** 的外观统一。 | 插件式、低显存、极少训练时间；通过 3D 空间聚合提升跨视角一致性。 | 多场景 3D 渲染（光照/天气变化） | 与原始 Gaussian Splatting 比，渲染质量显著提升，未牺牲实时性。 |
| **16** | **CS‑Net: Contribution‑based Sampling Network for Point Cloud Simplification** | 将点云采样视作 **Top‑k** 选择问题，利用 **可微分最优传输 (OT)** 的熵正则化实现端到端学习。 | 1）特征嵌入 + 级联注意力；2）贡献评分驱动采样，避免重复点；3）轻量级空间池化层。 | ModelNet40、PU147（分类、配准、压缩、表面重建） | 在分类/配准/压缩/重建四项任务中均达到 **SOTA**。 |

**共性解读**  
- **效率至上**：DEGC 与 Top‑k OT（CS‑Net）均针对传统 GNN/点云采样的 **计算/显存瓶颈** 进行结构性改进。  
- **全局信息的高效获取**：ClusterViG 通过分区‑并行构图，实现 **全局上下文** 的捕获，弥补了 ViG
