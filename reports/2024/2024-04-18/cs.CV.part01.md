# 2024-04-18 · cs.CV · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑18 cs.CV 论文动态报告**  
（共 81 篇论文，覆盖 Vision Transformer 压缩、医学图像分割、偏差消除、文本‑图像 / 文本‑视频生成、超分辨率、提示调优、跨模态大语言模型、Self‑Supervised 医学视觉、少样本/一-shot 分割、事件相机、NeRF 与大规模渲染、动作识别与交互、3D 重建与网格、对象检测与实例分割、光照/去模糊/去阴影、知识蒸馏、迁移学习与联邦学习等热点）

---

## 1️⃣ 关键热点方向总览

| 序号 | 热点方向 | 代表性问题/任务 | 主要技术趋势 |
|------|----------|----------------|--------------|
| ①   | **Vision Transformer（ViT）压缩与加速** | MSA 计算量大、资源受限设备部署 | 图结构感知的 **结构化神经元级剪枝**（SNP），结合 head/ block 剪枝；多头注意力的细粒度稀疏化 |
| ②   | **医学图像少标注分割** | 仅一张标注图即可完成分割 | **跨模型互学习**（CMEMS）利用弱/强扰动、特征层级一致性；**自监督对齐**（OTCXR）引入 Optimal Transport 以提升语义对齐 |
| ③   | **偏差（Bias）与公平性** | 视觉模型对敏感属性的依赖 | 使用 **对抗样本** 作为反事实进行 curriculum learning；**Change‑Penalized Fine‑tuning** 只用极少对立样本消除偏差 |
| ④   | **文本‑图像生成的背景适配** | 文本放置与图像语义冲突 | **TextCenGen** 通过交叉注意力定位冲突目标并重定位，保持图像质量；**StyleBooth / FreeDiff / LazyDiffusion** 系列围绕 **Diffusion** 的编辑/风格控制 |
| ⑤   | **轻量化超分辨率（SR）** | 大核 CNN 计算开销 | **Partial Large Kernel CNN**（PLKSR）用大核的稀疏化与 element‑wise attention 复现 Transformer 的实例依赖能力 |
| ⑥   | **多模态大语言模型（MLLM）与视频** | 从 Image‑LLM 快速构建 Video‑LLM | **RED‑VILLM** 只加时间适配插件；**iRAG** 增量式检索‑生成框架；**BLINK** 与 **V2Xum‑LLM** 探索视觉感知与多模态推理的极限 |
| ⑦   | **自监督医学影像对齐** | X‑光细粒度特征表达不足 | **OTCXR** 用 Optimal Transport + CV‑SIM 捕获局部与全局语义；对比 **When Medical Imaging Met Self‑Attention** 表明仅加入注意力未必提升 |
| ⑧   | **少样本/一‑shot 语义分割** | 只一张支撑图像的分割 | **Group‑On** 通过批量查询互助提升；**Tendency‑driven Mutual Exclusivity** 解决增量分割冲突 |
| ⑨   | **事件相机在低光/动态场景** | 夜间运动模糊 vs 长曝光 | **NER‑Net** 设计时间戳校准 + 非均匀光照感知；**MambaPupil** 双向 GRU+时变状态空间提升眼动追踪 |
| ⑩   | **NeRF 与大规模户外渲染** | 多高度、跨尺度视图合成 | **AG‑NeRF** 注意力特征融合；**Dynamic Gaussians Mesh** 与 **MeshLRM** 把 Gaussian Splatting 与网格重建结合 |
| ⑪   | **动作/交互识别** | 对象‑中心动作、手‑物交互 | **Simultaneous Detection & Interaction Reasoning** 一体化检测+关系建模；**MTGA** 多视图时间粒度对齐提升事件基唇读 |
| ⑫   | **实例分割 / 开放词检测** | 零标注/开放词汇 | **Zip** 将 CLIP 边界先验与 SAM 融合；**SOHES** 完全自监督层次实体分割 |
| ⑬   | **去噪/去模糊/去阴影** | 实时或轻量化图像提升 | **Real‑World Efficient Blind Motion Deblurring** 将模糊像素离散化；**ShadowRefiner** 基于 Fast‑Fourier Transformer；**CoIC** 用雨/细节感知对抗去雨 |
| ⑭   | **知识蒸馏 & 数据免费** | 细粒度类别区分 | **DFKD‑FGVC** 引入注意力生成器 + 高阶注意力蒸馏；**RADAR** 对抗重训练提升检测器鲁棒性 |
| ⑮   | **联邦学习与跨模态 Transformer** | 客户端模态不一致 | **FedCola** 通过模态互补与协作解决跨模态 FL 的特征鸿沟 |
| ⑯   | **3D 场景重建 & 重建评估** | 稀视图、动态场景、质量评估偏差 | **6Img‑to‑3D** 只用 6 张图片实现全景 Triplane；**On FVD 偏差** 揭示内容偏向；**Evaluating Vision Foundation Models for Segmentation** 提供标准化评估框架 |
| ⑰   | **点云 / 3D 任务的 In‑Context 学习** | 单次训练可多任务推理 | **Point‑In‑Context (PIC++)** 用统一坐标标签实现零微调多任务 |
| ⑱   | **其它新颖交叉任务** | 生成动画 Clipart、食物体积估计、行为提醒、光学导航 | **AniClipart** 结合 Text‑Video 先验；**Food Portion Estimation** 通过 3D 模型与渲染估量；**DeepLocalization** 用 Change‑Point + Video‑LLM 检测驾驶行为；**MambaPupil** 事件眼动追踪等 |

> **总体趋势**：  
> 1. **跨模态大模型**（Vision‑Language、Video‑LLM）与 **提示调优**（ProMPT、Omniview‑Tuning）成为主流；  
> 2. **轻量化+高效** 仍是工业落地的关键，体现在 ViT 剪枝、CNN 大核稀疏、事件相机、离线/在线互补的模型设计；  
> 3. **自监督与对齐**（Optimal Transport、Cross‑View Semantics）在医学影像、少标注分割中显著提升；  
> 4. **生成式模型（Diffusion、NeRF）** 在图像/视频编辑、3D 重建、视角控制上不断突破，实现“训练‑免费”“plug‑and‑play”。  

---

## 2️⃣ 代表性工作细分解读

### 2.1 Vision Transformer 压缩 —— **SNP**
- **核心贡献**：提出 **Structured Neuron‑level Pruning (SNP)**，在查询‑键层基于 **attention score** 进行图结构感知的神经元剪枝；值层单独剪枝以消除跨头冗余。  
- **实验亮点**：DeiT‑Small 速率提升 **3.1×**；结合 Head‑Pruning 可将 DeiT‑Base 参数/计算删减 **80%**，在 RTX‑3090 与 Jetson Nano 上分别实现 **3.85× / 4.93×** 加速。  
- **意义**：首次在 **粒度到单神经元** 级别压缩 MSA，提供了在边缘设备上部署 ViT 的可行路径。

### 2.2 医学少标注分割 —— **CMEMS**
- **核心思路**：**Cross‑model Mutual Learning** 使用两套模型在 **图像扰动** 与 **特征层扰动** 两层面互相生成高置信伪标签，缓解 **确认偏差**。  
- **创新点**：跨模型的 **弱‑强扰动** 机制；多粒度（图像、特征）一致性约束；端到端联合示例、合成与未标记数据训练。  
- **结果**：在两个公开医学数据集上，CMEMS 超越所有 **SOTA** 少标注分割方法。

### 2.3 偏差消除与对抗样本 —— **Adversarial Counterfactuals**
- **方法概览**：将 **对抗样本**（误导 DNN 但不误导人类）作为 **反事实**，通过 **Curriculum Learning** 与 **细粒度对抗损失** 进行微调。  
- **实验结论**：在偏差敏感的视觉任务上，模型对 **敏感属性** 的依赖显著下降，整体分类精度亦有提升。

### 2.4 文本‑图像背景适配 —— **TextCenGen**
- **问题定位**：T2I 生成的图片往往在文本放置区域出现 **视觉冲突**，导致可读性差。  
- **技术实现**：利用 **交叉注意力图** 检测冲突目标，用 **力导向图** 将其搬移后再执行 **Attention‑Excluding** 背景优化； **无需再训练**。  
- **评测**：在 27k 条文本‑友好基准上，**Saliency Overlap** 降低 **23%**，语义保真度（CLIP 分）保持 **98%**。

### 2.5 大核轻量化超分辨率 —— **PLKSR**
- **挑战**：大核在高分辨率 SR 中的计算代价极高。  
- **解决方案**：提出 **Partial Large Kernel** 只在关键通道使用大核，并通过 **Element‑wise Attention** 模拟实例权重。  
- **性能**：在 4× SR 四数据集上达 **SOTA**，与 **SRFormer‑light** 比 **延迟下降 68.1%**、GPU 内存占用下降 **80.2%**。

### 2.6 多模态提示调优 —— **ProMPT**
- **框架**：**Progressive Multi‑modal conditional Prompt Tuning**。  
  - **初始化**：先用 VLM 编码图像、文本并过滤相似文本特征。  
  - **多模态迭代演化 (MIE)**：循环生成 **类条件视觉提示** 与 **实例条件文本提示**，并实时 **特征过滤**。  
- **优势**：从粗到细逐层对齐 V‑L 特征，显著提升在 **few‑shot / zero‑shot / domain‑shift** 三大场景下的鲁棒性。

### 2.7 视频大语言模型的资源高效构建 —— **RED‑VILLM**
- **思路**：把 **Image‑LLM** 作为基础，通过 **Temporal Adaptation Plug‑and‑Play** 模块注入时间信息，省去大规模视频预训练。  
- **成果**：首次在中文社群内实现 **Video‑LLM**，在极少数据与算力下跑赢传统 Video‑LLM。

### 2.8 自监督 X‑光对齐 —— **OTCXR**
- **创新**：将 **Optimal Transport** 融入自监督框架，引入 **Cross‑Viewpoint Semantics Infusion Module (CV‑SIM)**，实现 **局部空间特征 + 全局上下文** 双向对齐。  
- **正则**：在 OT 中加入 **方差 / 协方差** 正则，聚焦临床重要特征。  
- **实验**：在三大公开胸片数据集上均显著超越最新 SSL 方法。

### 2.9 一‑shot 语义分割互助 —— **Group‑On**
- **关键技术**：批量处理多个查询图像，利用 **MoME（Mask of Experts）** 模块中 **场景驱动路由器** 动态挑选多个 **mask expert**，实现查询之间的 **相互支撑**。  
- **结果**：在 ONE‑shot 设置下，比前沿方法提升 **显著**，且仅使用 **1 张支撑图** 就能媲美使用 5 张支撑图的方案。

### 2.10 夜间动态成像 —— **NER‑Net**
- **发现**：夜间事件相机呈现 **时间拖尾** 与 **空间非平稳** 分布。  
- **网络**：包括 **Learnable Event Timestamps Calibration (LETC)** 与 **Non‑Uniform Illumination Aware Module (NIAM)**，对齐时间并稳定空间分布。  
- **数据**：构建 **RLED**（64,200 对齐低光事件‑图像）真实数据集。  
- **表现**：在真实夜间数据上质量与泛化均领先现有方法。

### 2.11 Diffusion 编辑的频率视角 —— **FreeDiff**
- **洞察**：在扩散的早期时步，网络主要恢复 **低频** 成分，导致编辑过度扩散。  
- **方法**：**Progressive Frequency Truncation**：逐步截断低频信号，从而把指导限制在更高频细节上。  
- **优势**：**免微调**，对任意编辑任务均可直接套用，效果可媲美复杂的注意力‑导向编辑模型。

### 2.12 大尺度多高度 NeRF —— **AG‑NeRF**
- **难点**：单一高度训练导致低空/高空细节差异。  
- **解决**： **源图像选择 + Attention‑Based Feature Fusion**，在多高度图像中挑选最相关特征进行融合。  
- **效率**：半小时训练即可达到 **BungeeNeRF** 的同水平 PSNR，显著提升大尺度户外渲染可用性。

### 2.13 对象中心动作识别 —— **Simultaneous Detection & Interaction Reasoning**
- **创新**：一次性 **检测 + 交互推理**（Patch‑based Object Decoder → Interactive Object Refining → Object Relation Modeling），无需预训练目标检测器。  
- **实验**：在 **Something‑Else** 与 **Ikea‑Assembly** 数据集上，同时在常规、组合、few‑shot 任务上超越 SOTA。

### 2.14 交叉模态 LLM 生成描述 —— **WalkAndText**
- **任务**：使用 LLM 为 **动作** 与 **步态** 生成丰富文本描述，用于 **动作识别** 与 **步态检索**。  
- **方案**：对 **BABEL‑60** 与 **DenseGait** 数据集生成 LLM 文本，提升跨模态对齐；代码公开。

### 2.15 零标注实例分割 & 开放词检测 —— **Zip**
- **观察**：SAM 与 DINO 对 **对象边界** 探测不足。  
- **突破**：挖掘 CLIP **中间层聚类边界先验**，实现 **分类‑先‑发现** 流程（Zip），实现 **无需标注** 的开放词检测与实例分割。  
- **结果**：COCO 上 SAM Mask AP 提升 **12.5%**，在多种设置下均创下 SOTA。

### 2.16 硬度感知语义场景补全 —— **HASSC**
- **核心**：对 **硬负样本**（边界、空洞体素）实施 **Hardness‑Aware** 动态选取；局部 **几何各向异性** 进一步细化。  
- **策略**：加入 **Self‑Distillation** 让训练更稳定；在不增加推理成本的前提下提升场景补全精度。

### 2.17 事件‑基唇读 —— **MTGA**
- **输入**：自创 **Time‑Segmented Voxel Graph List** 捕获局部关键体素的时间链接；  
- **融合**：
