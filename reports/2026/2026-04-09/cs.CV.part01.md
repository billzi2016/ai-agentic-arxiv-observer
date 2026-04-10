# 2026-04-09 · cs.CV · Part 1/1

> 论文数：147 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑09   计算机视觉（cs.CV）  当日研究动态报告**  
（共 147 篇最新预印本文献，全文基于摘要原文撰写，未作任何捏造或推断）

---

## Ⅰ. 当日热点方向概览

| 序号 | 关键研究主题 | 代表性论文（编号） | 研究聚焦 |
|------|--------------|-------------------|----------|
| 1 | **单目深度估计（Monocular Depth Estimation, MDE）** | 1、2 | 采用特征恢复视角、深度‑尺度卷积、辅助视角增强等新型模块，提高 KITTI 等基准的 RMSE、SqRel。 |
| 2 | **基础模型（Foundation / Large Multimodal Models）压缩、量化与融合** | 3、16、52、57、70、71、80 | 低位量化（2‑bit/4‑bit/8‑bit）、Logit‑层融合、时序适配器、医学超声、海洋遥感等跨域应用。 |
| 3 | **多模态伪造检测 / 深度伪造（Deepfake）防御** | 9、13、14、54、55、56、69、71 | 采用跨模态注意力、模态‑无关特征、视频‑音频协同、情感迁移、EEG‑视觉联动等多种创新。 |
| 4 | **三维/几何建模与重建（Gaussian Splatting、Articulated Objects）** | 7、10、11、24、25、31、33、39、40、44、46、51、54、62、93、122、139 | 通过 EM‑style 交替优化、可逆变换、动态高斯、姿态‑语义桥接、可微渲染等手段，实现高保真、可动画、可交互的三维资产。 |
| 5 | **开放词汇与训练‑自由分割（Open‑Vocabulary Segmentation）** | 6、64、84、100、106、110 | 直接解析分布差异、全局拼接、多层结构对齐、边界感知等，使模型在无需微调的情况下即可实现语义分割。 |
| 6 | **大规模数据集与基准** | 12、41、42、45、65、73、78、91、112、126、128、138 | 包括 10⁵‑规模船舶检测、百万人级视频元数据、UAV 高速轨迹、稀有图像检索、长视频理解、医学基准、跨域检测等。 |
| 7 **效率提升与推理加速** | 20、34、35、44、50、55、58、60、71、84、86、94、99、105、112、135、136、140 | 视觉‑语言 token 剪枝、可训练的 logit 融合、稀疏自注意力、动态稀疏等方法显著降低 FLOPs 与显存，提升实时性。 |
| 8 | **生成模型安全与可控性** | 23、53、57、71、92、98、101、105、107、115、124、127、133、138 | 包括生成过程中的 NSFW 检测、Self‑Swap 引导、跨模态背叛、对抗后门、解释一致性度量等。 |
| 9 | **视觉‑语言推理、工具使用与指令微调** | 14、15、30、42、45、56、71、77、93、114、119、122、124、136、143、144、150、158、166 | 重点在 MLLM 的意图解析、工具调度、推理一致性、元学习、自动化网页交互等。 |

> **总体趋势**：  
> 1. **“特征恢复”与“尺度自适应”** 成为单目深度估计的主流方向；  
> 2. **可逆/可微变换 + Diffusion** 被广泛用于特征提升和三维重建；  
> 3. **跨模态通用性**（模态无关特征、跨语言桥接）已从单一任务扩展到多模态伪造检测、医学检索、航空遥感等；  
> 4. **训练‑免费 / 轻量化** 方案（Logit‑Prod、HAWK、ESOM、HAWK、FAISS‑style token pruning）在大模型部署中占据核心位置；  
> 5. **大规模领域‑专属数据集**（WUTDet、SceneScribe‑1M、MotionScape、SearchAD、WildDet3D 等）正驱动模型从“通用”向“细分垂直”迁移。

---

## Ⅱ. 细分方向与论文列表（按主题聚类）

> 为保证信息完整，下面每篇论文均给出 **核心贡献、技术亮点、实验任务与数据集、主要实验结果**。若同一方向下有多篇论文，先给出共性概述，再分别标明差异。

### 1. 单目深度估计（Monocular Depth Estimation, MDE）

| 论文编号 | 核心贡献 | 方法特点 | 任务/数据集 | 实验表现 |
|----------|----------|----------|--------------|----------|
| **1** | **Diffusion‑Enhanced Depth Restoration**：首次把深度估计视作特征恢复问题。 | • 将预训练编码器特征视为“退化特征”。<br>• 引入 **Invertible Transform‑enhanced Indirect Diffusion (InvT‑IndDiffusion)**，在无直接特征监督的情况下通过稀疏深度图间接约束。<br>• **Auxiliary Viewpoint‑based Low‑level Feature Enhancement (AV‑LFE)** 在有辅助视角时强化局部细节。 | KITTI、多个公开基准 | 在 KITTI 基准 RMSE 提升 **4.09 %**（普通训练）与 **37.77 %**（弱监督） |
| **2** | **Depth‑converted‑Scale Convolution (DcSConv)**：显式建模对象尺度随深度变化的几何关系。 | • 采用自适应卷积尺度而非局部形变。<br>• **Depth‑converted‑Scale aware Fusion (DcS‑F)** 将 DcSConv 与传统卷积特征自适配融合。<br>• 可作为插件嵌入任意 CNN‑based MDE 框架。 | KITTI | SqRel 下降 **11.6 %**，多基线 Ablation 证实 DcSConv 与 DcS‑F 均对提升有贡献。 |
| **共性**  | 两篇都聚焦 **特征层面的几何约束**，摆脱仅靠像素‑级监督的局限，采用 **插件式** 设计，易于集成至已有 Encoder‑Decoder。 | | | |

### 2. 基础模型压缩、量化与融合

| 论文编号 | 核心贡献 | 方法亮点 | 任务/数据集 | 关键结果 |
|----------|----------|----------|--------------|----------|
| **3** | **Permutation‑COMQ**：后训练量化（PTQ）算法，无需反向传播，仅靠点乘与四舍五入。 | • **Weight‑aware 重排** 在同层内部重新排序权重，缓解通道‑尺度缩放带来的精度损失。<br>• 同时支持 **2‑bit / 4‑bit / 8‑bit** 量化。 | 医学影像基础模型 | 在所有比特宽度上取得 **最佳** 量化精度。 |
| **16** | **LogitProd**：针对多种 Pathology Foundation Model 的 **Logit‑level 融合**。 | • 将每个独立 FM 的 slide‑level logits 视为固定专家，学习样本感知的加权乘积。<br>• 只在 logits 层操作，无需 encoder 对齐或再训练。 | 22 项病理子任务（分类、基因突变、存活预测） | 在 **20/22** 任务上排名第一，平均提升 **≈3 %**，训练成本下降 **≈12×**。 |
| **52** | **Adapting Foundation Models for Annotation‑Efficient Adnexal Mass Segmentation** | • 使用 **DINOv3** 作为视觉 backbone，结合 **Dense Prediction Transformer (DPT)** 解码器。<br>• 在 7,777 帧数据上实现 **Dice 0.945**，在仅 25 % 数据下仍保持竞争力。 | 超声子宫附件肿块 | 与 U‑Net 系列相比显著提升边界一致性（Hausdorff 距离 -11.4 %）。 |
| **57** | **AtlasOCR**：首个 **Darija（摩洛哥阿拉伯方言）OCR** 开源模型 | • 采用 **QLoRA + Unsloth** 对 **Qwen2.5‑VL‑3B** 进行高效微调。<br>• 合成 + 真实双源数据构建 **AtlasOCRBench**。 | Darija 与标准阿拉伯 OCR | 在两基准上实现 **SOTA**，对小模型同样有竞争力。 |
| **70** | **T‑Gated Adapter**：为医疗 3D 分割注入时序信息的轻量 Adapter | • 将相邻切片的 token 通过 **Temporal Transformer** 融合，配合 **Spatial Context Block** 与 **Adaptive Gate**。<br>• 仅在 30 体积标注上训练。 | FLARE22（13 器官） | Dice 提升 **+0.206**；跨域 CT→MRI 场景下同样显著。 |
| **71** | **OceanMAE**：面向海洋遥感的 **Masked Auto‑Encoder**，加入多光谱与物理海洋描述作为辅助信号。 | • 通过海洋专属属性提升自监督特征的 “海洋感”。<br>• 迁移至 **MADOS、MARIDA、MagicBathyNet** 进行分割与深度回归。 | 海洋污染分割、测深 | 在海洋分割任务上取得 **显著** 增益，测深任务中保持竞争。 |
| **80** | **DBMF**：双支路多模态 OOD 检测框架（文本‑图像 + 视觉） | • 两支路分别计算 **文字‑图像匹配分数** 与 **纯视觉异常分数**，后融合得到最终 OOD 分数。 | 内镜图像 | OOD 检测 AP 提升最高 **24.84 %**。 |

### 3. 多模态深伪造检测（Deepfake / Multi‑modal Forensics）

| 论文编号 | 核心贡献 | 方法亮点 | 任务/数据集 | 实验结果 |
|----------|----------|----------|--------------|----------|
| **9** | **MSCT**：多尺度跨模态 Transformer（self‑attention + differential cross‑modal attention） | • 采用层级互补的 **多尺度自注意力**；<br>• **差分跨模态注意力** 用于音‑视频特征融合。 | FakeAVCeleb | 与最新基线持平或略胜一筹。 |
| **13** | **MAF (Modality‑Agnostic Forgery)**：首次提出 **模态通用伪造** 框架，解耦风格‑特有信息，提取跨模态潜在伪造特征。 | • 两层次的 **Transferability（Weak MAF）** 与 **Robustness（Strong MAF）** 评估。<br>• 新基准 **DeepModal‑Bench** 用于系统评估。 | 多模态伪造数据 | 在“暗模态”上实现 **显著** 迁移性能提升。 |
| **14** | **CG‑CLIP**：高难度视频‑Person Re‑ID（运动、舞蹈场景） | • **Caption‑guided Memory Refinement (CMR)** 调用 MLLM 生成的字幕。<br>• **Token‑based Feature Extraction (TFE)** 用静态 learnable token 进行跨帧交叉注意。 | MARS、iLIDS‑VID + 新建 SportsVReID、DanceVReID | 超越所有 SOTA，尤其在高难度子集表现突出。 |
| **69** | **Face‑D(^2)CL**：面向持续学习的 **多域协同表示** + 双持续学习机制 | • 融合 **空间** 与 **频域** 特征。<br>• **EWC** 与 **OGC** 双重防忘策略。 | 多数据集（FaceForensics++ 等） | 检测 AUC 提升 **7.9 %**，错误率下降 **60.7 %**。 |
| **71** | **DinoRADE**：雷达‑相机融合的 **全光谱目标检测**，视觉特征来自 **DINOv3**。 | • 多模态 **Deformable Cross‑Attention** 将相机点映射到 Radar 参考点。 | K‑Radar（恶劣天气） | 对 5 类目标整体提升 **12.1 %**，尤其对 VRUs 召回显著。 |
| **115** | **OpenVLThinkerV2**（基于 **Gaussian GRPO**） | • 使用 **非线性分布匹配** 的 **G²RPO** 目标，保证跨任务梯度平衡。<br>• 长序列 **Entropy shaping** 与 **Response length shaping** 稳定生成。 | 18 项视觉‑语言基准 | 在 18 项基准上均优于闭源与开源基线。 |

### 4. 三维/几何建模、可动画资产与姿态/关节恢复

| 论文编号 | 核心贡献 | 方法亮点 | 任务/数据集 | 主要结果 |
|----------|----------|----------|--------------|----------|
| **7** | **GEAR**：EM‑style 交替优化的 **Gaussian Splatting**，同时建模几何与运动。 | • 将 **部件分割** 视为潜变量；<br>• **2D Segmentation Prior** 为多视角部件提供先验。 | GEAR‑Multi（新构建多关节数据） | 在复杂多关节对象上几何误差、运动误差均为 **SOTA**。 |
| **11** | **DailyArt**：单张闭合姿态图像推
