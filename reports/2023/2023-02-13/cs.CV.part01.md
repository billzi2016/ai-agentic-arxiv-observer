# 2023-02-13 · cs.CV · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑02‑13 计算机视觉（cs.CV）每日研究动态报告**  
（共 47 篇论文，所有内容均基于摘要，未加入任何推断）

---

## 一、当日热点方向概览

| 热点方向 | 论文数量 | 关键技术关键词 |
|----------|----------|----------------|
| **域适应 / 可靠性提升** | 5（[1],[6],[23],[24],[29]） | 类别分布预测、无监督跨域检索、微调+数据增强、写作者风格块、跨域语义分割 |
| **密集预测（检测 / 分割 / 语义）** | 13（[2],[4],[9],[10],[12],[13],[14],[15],[16],[20],[21],[26],[30]） | 级联编码‑解码、跨视角 Patch Attack、局部敏感 Transformer、温度可学习注意力、松散稠密连接、跨模态自监督、车道图聚合、压缩鲁棒伪造检测、统一全景分割、表面偏置特征、真实未对齐 RGB‑HSI 融合、基于轮廓的交互分割、语义特征融合 |
| **视觉‑语言 / 导航** | 4（[5],[25],[38],[47]） | 动作原子概念、关系聚焦 ViT、统一参数高效 Adapter、视角描述对齐 |
| **三维感知 / 点云 / 轨迹预测** | 6（[16],[17],[18],[19],[33],[39]） | 端到端全景分割、胶囊视角学习、导航图+知识蒸馏、跨视图 6‑DoF 本地化、稀疏图网络、NeRF‑感知图像融合 |
| **医学图像 / 生物信息** | 5（[8],[12],[27],[37],[45]） | ACE‑EM 超分辨率重建、RFC‑Net 高分辨率分割、YOLOv4 膰腺检测与分割、开源 CT 体成分分析、鲁棒 StyleGAN 逆向修复 |
| **高效训练 / 稀疏 / 参数压缩** | 5（[3],[11],[34],[42],[44]） | 双向 N:M 稀疏掩码、深度迁移张量分解、预条件采样加速 SGM、时间序列自注意力块、YOLOv3 樱桃计数 |
| **生成模型 / 图像恢复** | 3（[34],[45],[39]） | 预条件分数模型、鲁棒 StyleGAN 逆向、NeRF‑aware 融合 |
| **调查/综述** | 3（[29],[40],[41]） | 语义分割两十年、Vision‑Radar 融合、环视 BEV 检测 |

> **总体趋势**：  
> 1. **跨模态与大模型**（CLIP、ViT、Adapter）被广泛用于提升对齐与泛化；  
> 2. **对分布/压缩/稀疏的鲁棒性**成为实用系统的关键，出现了类分布预测、双向稀疏掩码、压缩对比学习等方案；  
> 3. **从“先验”到“端到端”**的转变明显，尤其在全景分割、点云全景、三维定位等任务上采用统一的端到端框架；  
> 4. **自监督/对比学习**在小规模、跨域、未标注数据上仍是提升性能的主要手段。

---

## 二、代表性工作细分

### 1. 域适应与可靠性提升  
| 论文 | 任务 | 创新点 | 实验与结果 |
|------|------|--------|-----------|
| **[1] Predicting Class Distribution Shift for Reliable Domain Adaptive Object Detection** | 无监督域自适应目标检测（UDA‑OD） | ① 使用预训练的视觉‑语言模型预测未标记数据的类别分布；② 通过分布对齐对伪标签进行弱监督；③ 动态调整每张图像的伪标签数量（基于置信度） | 在多项基准上超过最新方法，面对严重类分布偏移时 mAP 提升 **4.7** |
| **[6] Correspondence-Free Domain Alignment for Unsupervised Cross-Domain Image Retrieval** | 无监督跨域图像检索，无对应关系、无标签 | ① In‑domain Self‑matching Supervision（ISS）抽取判别信息；② Cross‑domain Classifier Alignment（CCA）对齐域特定分类器 | 在四个公开数据集上优于六种最先进方法 |
| **[23] Fine-tuning Is a Surprisingly Effective Domain Adaptation Baseline in Handwriting Recognition** | 手写识别（CTC） | 仅使用数据增强的微调，展示对极小目标域数据的强鲁棒性 | 对 16 行文本 CER 提升 **25%**，对 256 行提升 **50%** |
| **[24] Towards Writing Style Adaptation in Handwriting Recognition** | 手写风格适配 | 引入 Writer Style Block（WSB），利用作者身份嵌入进行自适应实例归一化；对比 WS‑block 与单纯微调 | 在 writer‑dependent 设定下超越基线；在 writer‑independent 环境下微调仍是更优选择 |
| **[29] Semantic Image Segmentation: Two Decades of Research**（综述） | 语义分割 | 系统回顾 20 年演进，重点评述 **UDA‑Seg**、多域学习、源‑自由适配等新趋势 | 为后续工作提供完整技术图谱与基准表 |

**共性与差异**  
- **共性**：均强调 **弱监督/自监督** 以弥补标注缺失；利用 **预训练大模型**（CLIP、视觉‑语言）或 **自匹配** 提升跨域对齐；实验均在公开基准进行大规模对比。  
- **差异**：[1] 直接预测 **类别分布** 进行伪标签校准，针对检测；[6] 通过 **分类器对齐** 进行特征空间统一，侧重检索；[23]/[24] 关注 **文字图像**，方法极其简洁（微调）但效果惊艳；[29] 为宏观综述，提供全景视角。

**值得关注的趋势**：类分布预测、分类器对齐等 **“分布层面”** 的对齐方式正逐步取代仅在特征层做对齐的传统做法；微调+数据增强在小样本领域仍是最具性价比的基线。

---

### 2. 密集预测（检测·分割·语义）  

#### 2.1 多尺度特征融合与编码‑解码创新  
| 论文 | 任务 | 方法亮点 |
|------|------|----------|
| **[2] CEDNet: A Cascade Encoder‑Decoder Network for Dense Prediction** | 目标检测、实例分割、语义分割 | 级联的 **相同 encoder‑decoder 结构**，所有阶段在 **decoder 内完成多尺度融合**；高层特征在早阶段即用于低层学习，显著提升特征融合效率。 |
| **[12] RFC‑Net** | 医疗图像分割（息肉） | **Loose Dense Connection** + **m‑way Tree** 结构，实现 **高分辨率全局特征学习**，在 **Kvasir / CVC‑ClinicDB** 上刷新 SOTA。 |
| **[30] GS2F2App** | 室内场景分类 | 引入 **Segmentation‑based Semantic Features (SSF)**（像素计数、均值位置、方差）与 **CNN 全局特征** 双支路融合，取得 **SUN RGB‑D** 与 **NYU Depth V2** 最佳成绩。 |
| **[26] Contour‑based Interactive Segmentation** | 交互式分割 | 首次使用 **松散轮廓** 代替传统点击，实现 **单轮轮廓** 与多点击同等精度，显著降低交互成本。 |
| **[21] Hyperspectral Image Super‑Resolution with Real Unaligned RGB Guidance** | HSI 超分辨率 | 采用 **异构特征抽取 + 多级特征对齐 + 自适应注意力融合**，解决 **真实非刚性对齐** 的难题；在自建真实数据集上显著优于既有方法。 |

#### 2.2 稀疏／高效训练  
| 论文 | 关键技术 |
|------|----------|
| **[3] Bi‑directional Masks for Efficient N:M Sparse Training** | 前向‑后向采用 **不同稀疏掩码**，并通过 **行置换** 保持梯度质量，实现 **N:M** 稀疏的 **双向加速**。 |
| **[34] Preconditioned Score‑based Generative Models** | 引入 **矩阵预条件** 加速 SGM 采样，最高 **28×** 加速（1024×1024 图像）且不牺牲质量。 |
| **[42] Enhancing Multivariate Time Series Classifiers through Self‑Attention and Relative Positioning Infusion** | 两个新注意力块（GTA、TPS）提升时间序列分类 **3.6%**，并在 **UEA** 基准上实现 **SOTA**。 |
| **[44] YOLO‑v3 Sweet Cherry Phenotyping** | 应用 **YOLOv3** 实时计数、尺寸、颜色检测，精度近 **99%**，显著超越人工计数。 |

#### 2.3 对抗鲁棒性与伪造检测  
| 论文 | 任务 | 方法 |
|------|------|------|
| **[4] Threatening Patch Attacks on Object Detection in Optical Remote Sensing Images** | O‑RSI 目标检测的 Patch Attack | 采用 **First‑Order Difference** 选取子块、**Bounding box Drifting Loss**（基于 IoU）实现 **不损视觉质量的更具威胁性 PA**；在 **DIOR / DOTA** 上对四种检测器表现优异。 |
| **[15] Anti‑Compression Contrastive Facial Forgery Detection** | 视频伪造检测（压缩鲁棒） | 将 **弱压缩/强压缩** 视为两种视图，对比学习保持相似关系；在强压缩场景下显著提升检测率。 |

#### 2.4 视觉注意力与局部建模  
| 论文 | 核心贡献 |
|------|----------|
| **[9] Towards Local Visual Modeling for Image Captioning** | **LSTNet** 引入 **Locality‑Sensitive Attention (LSA)** 与 **Locality‑Sensitive Fusion (LSF)**；在 **MS‑COCO** 获得 **CIDEr 134.8 / 136.3**（离线/在线）。 |
| **[10] Learning to Scale Temperature in Masked Self‑Attention for Image Inpainting** | 通过 **多头温度学习** 动态调节自注意力 Softmax 温度，提升大范围缺失区域修复质量；兼容 **sketch‑guided** 编辑。 |
| **[25] VITR: Augmenting Vision Transformers with Relation‑Focused Learning for Cross‑Modal Retrieval** | 在 **ViT** 上加入 **局部关系推理** 与 **全局融合**，在 **RefCOCOg / CLEVR / Flickr30K** 上全面超越 SOTA。 |
| **[38] UniAdapter: Unified Parameter‑Efficient Transfer Learning for Cross‑modal Modeling** | 将 **单模/多模 Adapter** 统一、部分权重共享，仅调 1‑2% 参数即可在 **Video‑Text、Image‑Text、VideoQA、VQA** 上取得或超过全微调性能。 |

#### 2.5 综合评述  
- **多尺度融合** 仍是提升密集预测性能的核心，**CEDNet** 与 **RFC‑Net** 通过 **decoder‑侧融合** 或 **稀疏高分辨率连接** 有效解决传统 backbone 主导导致的特征延迟问题。  
- **局部建模**（LSA/LSF、Bi‑Mask、Locality‑Sensitive）帮助模型在 **细粒度** 场景（如图像字幕、光流、对象定位）中更好捕获细节。  
- **对抗与压缩鲁棒性** 的研究表明，**安全性** 与 **实用性** 正在成为密集预测的必考量。  

---

### 3. 视觉‑语言、导航与跨模态对齐  

| 论文 | 任务 | 方法 |
|------|------|------|
| **[5] Actional Atomic‑Concept Learning for Demystifying Vision‑Language Navigation** | VLN | 将视觉观测映射到 **动作原子概念**（“go up stairs”），使用 **CLIP** + **概念映射模块** + **概念细化 Adapter** + **共嵌入**；在 **R2R、REVERIE、R2R‑Last** 上刷新 SOTA，且提升解释性。 |
| **[25] VITR** | 跨模态检索（关系聚焦） | 在 ViT 上加入 **局部关系抽取器** 与 **全局‑局部融合模块**；在 **RefCOCOg、CLEVR、Flickr30K** 中显著提升图像‑文本配对精度。 |
| **[38] UniAdapter** | 跨模态适配（视频‑文本、图像‑文本等） | **统一 Adapter** 结构，**部分权重共享**，只调 1‑2% 参数；在 6 大基准上多数情况下 **胜过全微调**。 |
| **[47] Paparazzi** | 3D 视角描述 grounding (CLIP) | 构建 **环绕视角
