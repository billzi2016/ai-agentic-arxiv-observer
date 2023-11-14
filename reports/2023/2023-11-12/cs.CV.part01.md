# 2023-11-12 · cs.CV · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑12 计算机视觉（cs.CV）研究动态报告**  
（共收录 19 篇论文，覆盖图‑结构融合、多模态大模型、生成式扩散、机器人感知、异常检测、可解释性等多个热点）

---

## 一、热点方向概览

| 方向 | 代表性工作 | 关键技术/数据集 | 主要贡献 |
|------|-----------|----------------|----------|
| **1. 场景理解与图结构融合** | Two‑Stream Scene Understanding on Graph Embedding | ADE20K、UPSNet、ViT / Swin、GCN / GraphSAGE / GAT | 第一次将 **图特征流** 与 **图像特征流** 同时输入，使用多种图网络实现场景图生成与图像分类的互补提升。 |
| **2. 参数高效微调 / 负迁移抑制** | EFfective Factor‑Tuning (EFFT)；Concept‑wise Fine‑tuning (Concept‑Tuning) | VTAB‑1K、11 个下游数据集 | ① 通过 **Factor‑Tuning** 在 ViT 上实现 0.28% 参数量的 SOTA 微调；② 引入 **概念层次（patch‑level）** 的微调策略，显著削弱罕见特征和伪相关特征导致的负迁移。 |
| **3. 多模态大模型 & 低层视觉指令** | Q‑Instruct；InfMLLM | Q‑Pathway (58 K 低层视觉反馈)、VTAB‑1K、COCO‑Caption、VQAv2、RefCOCO | Q‑Instruct 通过 **大规模人类细粒度反馈** 让基础模型具备“感知 + 评价”低层视觉能力；InfMLLM 采用 **三阶段训练 + pool‑adapter** 在图文任务（caption、VQA、visual grounding）上实现 SOTA。 |
| **4. 生成式扩散模型创新** | IMPUS；Sampler Scheduler；CD‑COCO | ADE20K、CIFAR‑10、MS‑COCO（扭曲版） | IMPUS 用 **感知均匀采样 + 端到端路径约束** 解决跨语义差异的图像插值；Sampler Scheduler 提出 **多采样器调度（SDE→ODE）**，在固定 NFE 下显著降低 FID；CD‑COCO 为 **真实场景失真** 生成提供了可公开的基准。 |
| **5. 机器人感知 & 跨视角推理** | Deep Perspective Transformation (Bird‑Eye View)；DialMAT；Adaptive Recurrent Vision；ReIDTracker Sea | 自建 BEV 数据集、DialFRED、PathFinder + Mazes、BoaTrack/SeaDronesSee | ① 用 **单摄像头+透视‑BEV 转换** 直接获取车辆相对位置；② **Moment‑based Adversarial Training** 让嵌入式语言‑视觉‑动作模型在对话中鲁棒；③ **自适应卷积 RNN** 通过可学习 halting 动态分配计算，使模型零样本外推到更高难度的视觉推理；④ **完全无监督的海上 MOT** 通过 ImageNet 自监督实现高效跟踪。 |
| **6. 工业 / 医疗异常检测 & 分割** | Dual‑Branch Reconstruction Network (DBRN)；SegReg | MVTec 3D‑AD、MVTec‑AD、Head‑Neck CT/MRI | DBRN 用 **轻量双支路 (RGB‑D)** 重建直接学习正常/异常边界，无需大模型或记忆库；SegReg 通过 **Elastic Symmetric Normalization** 将 MRI 注册到 CT 上，显著提升 OAR 分割精度。 |
| **7. 人脸、情感与生理信号** | ChatAnything；Contrastive Learning of View‑Invariant Representations (ViewFX)；Video‑based sympathetic arousal | 人脸 Landmark 检测、KDEF / DDCF、21 人同步视频+EDA/PPG | ChatAnything 结合 **Mixture of Voices (MoV)** 与 **Mixture of Diffusers (MoD)**，让用户仅用文字即可生成具声纹、外观、口型的“人格化”角色；ViewFX 用 **对比学习 + Barlow Twins** 消除视角差异，实现跨视角表情识别 SOTA；基于 RGB 视频的血流测量首次展示 **光学方式捕获交感神经活动**（相关系数 0.57‑0.63）。 |
| **8. 可解释性综述** | Explainability of Vision Transformers | 多种解释方法、评价指标、工具箱 | 提供 **解释方法分类体系**（基于梯度、注意力、扰动等）和 **评估基准**，指出当前 Vison Transformer 解释仍缺少统一框架、因果解释等关键方向。 |
| **9. 运动场景检测** | 长距实时球员/球体检测（SoccerNet v3） | SoccerNet v3、YOLO8n、FootAndBall | 提供 **YOLO 格式标注** 的长距足球视频基准，证实 **YOLO8n** 在实时长距检测上优于传统模型。 |

---

## 二、代表性工作细分解读

### 1. 场景理解与图结构融合

- **核心思路**：将 **图特征**（反映对象间关系）与 **图像特征**（捕获局部视觉纹理）并行处理，再通过 **多模态融合** 提升图像分类和 **Scene Graph Generation** 的精度。  
- **技术细节**：  
  - **图特征流**：基于 UPSNet（可换成 ResNet、ViT、Swin）做语义分割 → 生成 **Scene Graph**（对象标签 + 邻接关系）→ 采用 GCN / GraphSAGE / GAT 进行 **节点特征聚合**。  
  - **图像特征流**：直接输入 Vision Transformer / Swin Transformer 进行 **全局分类**。  
  - **融合方式**：实验比较了特征拼接、注意力加权以及跨模态对齐等多种 **Data Fusion** 手段。  
- **实验**：在 **ADE20K** 上达到比单一流（仅图像或仅图）更高的 Top‑1 分类准确率，验证了两流互补的有效性。  

### 2. 参数高效微调 & 负迁移抑制

#### (a) EFfective Factor‑Tuning (EFFT)

- **问题**：LoRA、FacT 等 **Tensor‑decomposition** 微调方法未能充分削减 **层间冗余** 与 **跨层冗余**。  
- **方案**：提出 **Factor‑Tuning**：首先 **Aggregate**（聚合矩阵），然后 **Decompose**（分解为低秩因子），最后 **Fine‑Tune** 仅更新这些因子。  
- **结果**：在 **VTAB‑1K** 上，以 **0.28%** 参数量实现 **75.9%** 的 Top‑1 平均准确率，刷新所有已报告基线。  

#### (b) Concept‑wise Fine‑tuning (Concept‑Tuning)

- **负迁移根源**：预训练模型中 **稀有特征** 与 **伪相关特征** 在微调时仍被放大。  
- **模型层次**：把 **patch** 看作 **概念**（concept），在 **patch‑level** 上最大化同类样本互信息，并在 **channel‑patch** 上使用 **Front‑door 调整**（基于注意力的因果修正）。  
- **效果**：在 11 个数据集上提升 **4.76%**（相对）最多，兼容 **监督/自监督** 预训练、不同网络结构与不同样本规模。  

### 3. 多模态大模型 & 低层视觉指令

#### (a) Q‑Instruct

- **数据**：**Q‑Pathway** 包含 **58 K** 条人类对 **18 973** 张图片的低层视觉描述（亮度、清晰度、色彩等），平均 45 字。  
- **加工**：利用 **GPT** 将自然语言反馈转化为 **200 K** 条 **指令‑响应对**（多种格式），形成 **Instruction‑tuning** 数据。  
- **实验**：在多个基础模型（如 **CLIP‑ViT**, **FLAVA**）上微调后，低层视觉任务（去噪、对比度提升、颜色校正）显著提升，说明模型已具备类似人类的 **视觉质量评估** 能力。  

#### (b) InfMLLM

- **训练三阶段**：  
  1. **轻量对齐预训练**（visual‑to‑text 对齐）  
  2. **中等权重多任务混合训练**（caption、VQA、visual grounding）  
  3. **LLM 微调**（提升指令遵循）  
- **视觉适配器**：提出 **pool‑adapter**，在保留 **position embedding** 的前提下，以 **池化+线性投影** 压缩视觉特征数量，降低显存占用。  
- **优势**：在 **visual grounding** 上通过保留位置编码显著提升定位精度；整体在 **COCO‑Caption、VQAv2、RefCOCO** 上达到或超越最新 MLLM（如 **LLaVA**, **MiniGPT‑4**）。  

### 4. 生成式扩散模型创新

#### (a) IMPUS（Image Morphing with Perceptually‑Uniform Sampling）

- **难点**：语义差异大的两张图片的 **latent diffusion embedding** 分布差别大，直接线性插值会产生 **ghosting**。  
- **解决方案**：  
  1. **文本嵌入优化**：在 CLIP 文本空间对两端进行微调，使之对应图像的条件分布更接近。  
  2. **概率流 ODE** 将图像映射到 **latent Gaussian** 空间。  
  3. **相对感知路径多样性分数**（Relative Perceptual Path Diversity Score）引入 **瓶颈约束**，自动调节 **路径直线程度 vs 多样性**。  
  4. **感知均匀采样**（Perceptually‑Uniform Sampling）保证每一步的视觉变化均匀，避免突兀跳变。  
- **实验**：在人像、风景等跨语义对上实现 **平滑、逼真** 的过渡，并可迁移至 **文本‑到‑图像**、**图像‑到‑图像** 等任务。  

#### (b) Sampler Scheduler for Diffusion Models

- **背景**：现有 **ODE / SDE** 采样器在整个生成过程只能使用单一算法，导致 **“取舍”**（速度 vs 质量）难以兼顾。  
- **创新**：在 **不同采样步骤** 动态切换采样器，例如 **前期使用 SDE** 捕捉广义分布，**后期使用 ODE** 精细收敛。  
- **结果**：在 CIFAR‑10 上，NFE=24 时 **FID 1.899**（SDE+ODE），明显优于单一 **DPM++ 2M (2.02)**、**Heun (11.90)** 等。  

#### (c) CD‑COCO

- **数据制作**：在 **MS‑COCO** 基础上利用 **深度图 + 语义标签**，对每个对象施加 **局部**（遮挡、光照）以及 **全局**（噪声、压缩） **真实感失真**，并保持 **场景上下文** 的一致性。  
- **用途**：可直接用于 **Object Detection、语义分割、失真分类** 等任务的鲁棒性训练与评估。  

### 5. 机器人感知、跨视角推理与对话交互

| 论文 | 任务 | 关键技术 | 数据/平台 | 成效 |
|------|------|----------|-----------|------|
| **Deep Perspective Transformation** | 单摄像头生成 **Bird‑Eye‑View (BEV)** 路图 | 透视‑到‑BEV **Transformer** + 车辆分割 | 自建 **Perspective‑BEV** 合成数据集 | 用单目 RGB 即可输出相对距离/方向，降低多传感器成本 |
| **DialMAT** | Embodied instruction following with dialogue (DialFRED) | **Moment‑based Adversarial Training**（语言、视觉、动作三模态扰动）+ **Cross‑modal Parallel Feature Extraction**（语言、视觉同层特征） | 采自 **DialFRED** 衍生数据集 | 在 **Success Rate** 与 **Path‑Weighted SR** 上显著超越基线，夺得 CVPR 2023 Embodied AI workshop 冠军 |
| **Adaptive Recurrent Vision** | 零样本外推至未见难度的视觉推理（PathFinder / Mazes） | **ConvRNN + Learnable Halting (Graves 2016)**，支持 **weight‑tying**、**lateral gating** | PathFinder、Mazes 视觉推理基准 | 动态增加 recurrent 步数，实现 **Zero‑Shot** 对更高难度任务的正确求解 |
| **ReIDTracker Sea** | 海上 UAV/USV 多目标追踪（MOT） | **自监督 ImageNet 预训练** + 高质量检测器；**无关联策略**（仅依赖外观特征） | BoaTrack、SeaDronesSee‑MOT | 在 UAV 与 USV 两大基准均进入 **Top‑3**，实现 **轻量化、无标注依赖** 的 MOT 方案 |

### 6. 工业 / 医疗异常检测与分割

- **DBRN**（Dual‑Branch Reconstruction Network）  
  - **输入**：RGB‑D（深度图代替点云，免去点云配准负担）。  
  - **结构**：两支路分别做 **重建** 与 **判别**，中间加入 **Importance Scoring Module** 自动加权两模态特征。  
  - **优势**：无需大型预训练模型或记忆库，推理 **AUROC 92.8%** 在 **MVTec 3D‑AD** 上达到实时水平。  

- **SegReg**（Segmenting OARs by Registering MR Images and CT Annotations）  
  - **核心**：使用 **Elastic Symmetric Normalization (ElasticSyN)** 将 MRI 注册到 CT，后利用 CT 的几何信息完成 **Organ‑at
