# 2025-02-09 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑09 计算机视觉（cs.CV）研究动态报告  

**数据来源**：本日共收录 36 篇 arXiv 预印本文献（标题+摘要），全部来自 cs.CV 类别。  

**撰写原则**  
- 仅依据摘要内容进行阐述，严禁捏造信息。  
- 专有名词、模型、数据集、方法名称均保留英文原文。  
- 兼顾学术深度和科普可读性，力求每篇论文的核心贡献、技术亮点、实验任务与数据集都有所呈现。  
- 结构上先归纳热点方向，再在每个方向内部先给出共性概述，随后逐篇指出差异与亮点。  

---

## Ⅰ. 热点方向概览

| 序号 | 方向 | 涉及论文（编号） | 关键关键词 |
|------|------|------------------|------------|
| 1 | **轻量化/资源受限视觉模型** | 1、10、20、23、24、15、19、9、26、31 | Edge‑device、低算力、模型剪枝、量化、动态树注意力、无额外内存的蒸馏 |
| 2 | **可控生成与扩散模型** | 2、3、17、25、18、30、28 | Learned compression、Diffusion bridge、Mixed‑Modality Graph、Video Diffusion Transformer、采样策略、双标注偏好、噪声调优 |
| 3 | **多模态推理、交互与安全** | 11、13、14、29、7、36、22、34、33、32 | 视觉对话、LLM‑guided 符号推理、Egocentric agent、Temporal Working Memory、对抗攻击、情感识别、临床知识蒸馏、假信息检测、联邦学习、旅行波网络 |
| 4 | **新数据集、基准与评估** | 5、4、25、35、27、36 | 3CAD、ViT‑auto‑parts、Open‑VFX、HSI、低光图像增强、情感多模态 |
| 5 | **特定行业/场景应用** | 8、6、9、26、21、16、15、19 | 基础设施裂缝、数字孪生建筑、海底目标检测、煤矸石检测、工业视频质量、骨架动作识别、全景深度估计、全景图超分辨率 |

下面按照以上五大热点，逐一展开详细说明。

---

## Ⅱ. 轻量化 & 资源受限视觉模型  

### 2.1 方向共性与发展趋势  
- **核心需求**：在嵌入式设备、移动端、边缘服务器等算力受限环境中，仍需保持对复杂视觉任务（如 VQA、目标检测、深度估计）的准确性。  
- **技术手段**：  
  1. **模型结构轻量化**（如使用轻量化 backbone、分组卷积、注意力模块压缩）。  
  2. **参数量化 + 稀疏化**（统一量化位宽、结构化裁剪）。  
  3. **高效自注意力**（线性注意力、单头注意力、动态树注意力）。  
  4. **后置不依赖额外训练的技巧**（梯度基不确定性、无记忆蒸馏）。  
- **趋势**：从“压缩大模型”转向“从头设计轻量化模型”，并结合 **任务感知的自适应调度**（如在推理时根据输入复杂度选择子网络）。

### 2.2 代表性工作细节  

| 编号 | 论文题目 | 关键技术 | 任务 & 数据集 | 亮点 |
|------|----------|----------|---------------|------|
| **1** | Performance Analysis of Traditional VQA Models Under Limited Computational Resources | 评估 **BidGRU、GRU、BidLSTM、CNN** 在不同词表/嵌入维度下的表现；重点关注 **计数/数值问答** | VQA（通用） | 在 **300‑dim embedding、词表 3000** 时，BidGRU 达到最高整体性能；消融实验证实 **注意力机制** 与 **计数信息** 对资源受限场景的重要性。 |
| **10** | MicroViT: A Vision Transformer with Low Complexity Self Attention for Edge Device | **Efficient Single Head Attention (ESHA)**：使用分组卷积只处理部分通道；**MetaFormer** 多阶段堆叠 | ImageNet‑1K、COCO | 在保持 **ViT** 精度的前提下，推理速度提升 **3.6×**，能耗下降 **40%**，优于 **MobileViT** 系列。 |
| **20** | QP‑SNN: Quantized and Pruned Spiking Neural Networks | **统一量化 + 结构化剪枝** + **权重重新标定** + **奇异值剪枝准则** | 多任务 SNN（分类/检测） | 在保持 **SNN** 异步稀疏优势的同时，将模型参数/存储压缩 **≈ 50%**，并通过 **奇异值准则** 恢复精度，达到 SNN 领域新状态。 |
| **23** | Acceleration Multiple Heads Decoding for LLM via Dynamic Tree Attention | 将 **固定树注意力** 替换为 **动态树注意力**，用于 **MEDUSA** 框架的多头解码 | LLM 推理（语言） | 动态生成候选树结构，显著提升多头解码的效率，保持生成质量，展示了自注意力结构在 **多模态/跨模** 场景的潜力。 |
| **24** | Revisiting Gradient‑based Uncertainty for Monocular Depth Estimation | **梯度‑基不确定性**：使用伪深度（单图/特征增强）做辅助一致性损失；仅后向传播取梯度 | KITTI、NYU Depth | 在不重新训练的前提下，提供 **像素级不确定性图**，比传统 Monte‑Carlo Dropout 更轻量，适用于安全关键的 **单目深度** 场景。 |
| **15** | SphereFusion: Efficient Panorama Depth Estimation via Gated Fusion | 双投影特征 (**equirectangular + spherical**) + **门控融合** + **缓存网格** 加速 | 3 公共全景深度数据集（Matterport3D 等） | 在 **512×1024** 全景图上 **17 ms** 推理，兼顾细节保留和速度，是全景深度估计中首个 **门控融合** 方案。 |
| **19** | Fast Omni‑Directional Image Super‑Resolution (FAOR) | 将 **Implicit Image Function** 迁移至 **ERP** 域；加入 **像素‑与语义‑层球面畸变映射** 与 **测地线重采样** | ODI‑SR（Equirectangular） | 在保持精度的同时实现 **任意尺度快速 SR**，显著快于传统球面卷积模型。 |
| **9** | EPBC‑YOLOv8: An efficient and accurate improved YOLOv8 underwater detector | 在 YOLOv8 主干加入 **通道+空间注意力**、**Pointwise Convolution**、**Weighted Concat**、**CARAFE** 细粒度特征重组 | URPC‑2019/2020（水下目标） | mAP 提升 **2.3% / 0.7%**，并对水下图像的光学退化具备更强鲁棒性。 |
| **26** | SNAT‑YOLO: Efficient Cross‑Layer Aggregation Network for Edge‑Oriented Gangue Detection | 采用 **ShuffleNetV2** 轻量 backbone；**Triplet Attention** 改进 C2PSA；**Inner‑FocalerIoU** 损失 | 煤矿工业图像 | 参数/计算量分别下降 **41% / 40%**，检测准确率 **99.10%**，实现工业边缘设备实时部署。 |
| **31** | DiTASK: Multi‑Task Fine‑Tuning with Diffeomorphic Transformations | **奇异值保留 + 可微分奇异值变换**；任务特定的 **全秩更新** | PASCAL MTL、NYUD（多任务） | 与 LoRA 等低秩方法相比，参数占用 **75%** 更少，却在四项密集预测上取得 **SOTA**，展示了 **保持预训练几何结构** 的优势。 |

**综合评价**：  
- **模型层面的创新**：从 **单头线性注意力**（MicroViT）到 **动态树结构**（Acc. Multi‑Head Decoding），均在保持或提升精度的同时大幅削减计算。  
- **训练/推理技巧的提升**：梯度‑基不确定性、门控特征融合、空间‑通道混合注意力等，突显了 **“后处理+轻量结构”** 的双管齐下策略。  
- **应用落地**：从 **海底监测**（EPBC‑YOLOv8）到 **煤矸石检测**（SNAT‑YOLO），展示了轻量模型在工业、海洋、移动端的直接落地价值。

---

## Ⅲ. 可控生成与扩散模型（Diffusion & Compression）

### 3.1 方向共性  
- **生成质量 vs 计算成本**：传统扩散模型对显存/计算依赖极大，当前研究聚焦 **线性/稀疏注意力**、**噪声调优** 与 **采样策略改进**，在不增加训练成本的情况下提升输出质量。  
- **可控性**：通过 **文本‑条件、时间‑控制、空间‑Mask**、**多模态图结构** 等手段，使生成过程更精准可调。  
- **跨模态压缩**：将 **学习型压缩** 与 **生成模型** 结合（如 LALIC），实现 **高效编码‑解码**，并在标准压缩基准上超过传统视频编码器 VTM。

### 3.2 代表性工作细节  

| 编号 | 论文题目 | 创新点 | 任务 & 数据 | 性能或贡献 |
|------|----------|--------|------------|------------|
| **2** | Linear Attention Modeling for Learned Image Compression (LALIC) | 引入 **Bi‑RWKV** 线性注意力块 + **Omni‑Shift** 卷积；提出 **RWKV‑SCCTX** 关联建模 | Kodak、CLIC、Tecnick（图像压缩） | 在 **BD‑Rate** 上分别比 VTM‑9.1 优秀 **‑15.26% / ‑15.41% / ‑17.63%**，实现轻量化的学习式压缩。 |
| **3** | UniDB: A Unified Diffusion Bridge Framework via Stochastic Optimal Control | 将 **Doob h‑transform** 视为 **SOC** 的特例；推出 **可调终端惩罚系数**；闭式最优控制解 | 图像翻译、恢复（去噪、去雨等） | 在多任务上显著提升细节保留，且可 **无缝接入** 现有扩散桥模型，只需少量代码改动。 |
| **17** | MMGDreamer: Mixed‑Modality Graph for Geometry‑Controllable 3D Indoor Scene Generation | **双支路 diffusion** + **Mixed‑Modality Graph**（文字+视觉节点）+ **关系预测器** | 3D 室内场景（家具布局） | 通过图结构实现 **几何尺寸的精细控制**，在生成真实感和布局一致性上超越前沿方法。 |
| **25** | VFX Creator: Animated Visual Effect Generation with Controllable Diffusion Transformer | 首个 **Open‑VFX** 数据集（15 类 VFX 视频）+ **Video Diffusion Transformer** + **空间‑时间 LoRA** 控制 | VFX 视频生成 | 通过 **mask‑control** 与 **时间戳 token** 实现 **空间‑时间双向可控**，在多项指标上领先现有模型。 |
| **18** | Beyond Fine‑Tuning: A Systematic Study of Sampling Techniques in Personalized Image Generation | 系统对比 **概念轨迹 vs 超类轨迹** 的采样；提出 **决策框架** 选取最优采样策略 | 各类 Text‑to‑Image（Stable Diffusion 系列） | 明确指出 **采样策略** 对概念保真度的关键作用，提供 **可解释的策略选取指南**。 |
| **30** | Dual Caption Preference Optimization for Diffusion Models (DCPO) | 为每个偏好对 **生成两条不同 caption**（caption、perturbation、hybrid）实现更强的 **偏好对齐**；构造 **Pick‑Double Caption** 数据集 | 偏好学习（Diffusion‑DPO） | 在 **PickScore、HPSv2.1、CLIPScore** 等多指标上显著超越 **Stable Diffusion 2.1** 与 **Diffusion‑DPO**。 |
| **28** | Noise is an Efficient Learner for Zero‑Shot Vision‑Language Models (TNT) | **Test‑Time Noise Tuning**：在视觉输入空间学习可学习噪声；加入 **跨视图对齐** 与 **置信度筛选** | CLIP 零样本评估 | 在自然分布基准提升 **+7.38%**，跨数据集提升
