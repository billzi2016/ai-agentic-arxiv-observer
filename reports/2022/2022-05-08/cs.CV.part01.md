# 2022-05-08 · cs.CV · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑05‑08 cs.CV 当日研究动态报告**  
（共 25 篇论文，全部基于摘要内容撰写，未作任何捏造）

---

## 一、热点方向概览

| 方向 | 代表性论文（数量） | 主要技术趋势 |
|------|-------------------|--------------|
| **生成模型与图像修复** | RubbingGAN、SCGAN、DCL (Few‑shot Image Generation)、UAV‑GAN | ① 结合 **GAN** 与任务专属数据集实现文化遗产、面部、农业等专属修复；② 引入 **半循环**、**对比学习** 缓解真实‑合成域差距；③ 将 **合成数据** 用于下游检测（如高分辨率 UAV 图像）。 |
| **视觉 Transformer 的轻量化/高效化** | SparseTT、Transformer‑Tracking‑Cyclic‑Window、ConvMAE、RDE‑VOS | ① **稀疏注意力**、**窗口循环移位**、**块级掩码** 有效削减计算量；② 维持或提升精度的同时实现 **实时（40 FPS）** 或 **更短训练时长（‑75 %）**；③ 通过 **多尺度特征监督** 提升下游检测/分割表现。 |
| **多模态/跨模态学习** | RoViST、PFAGN、CCMB‑R2D2、Recipe‑Mixup、SemiMTR、Adversarial Hard‑Positives | ① 从 **评估**、**特征对齐**、**数据增强** 三个层面提升视觉‑语言/视听协同；② 引入 **GAN、对抗学习、混合（mixup）** 解决跨语言、跨域问题；③ 强调 **评价指标的细粒度**（如视觉叙事的可视化、连贯性、冗余度）。 |
| **三维重建与几何推理** | NP‑CVP‑MVSNet、HomoGAN、IGGNet、SoftPool++、COLF | ① **非参数深度分布**、**多尺度 Transformer**、**几何感知注意力** 处理多模态深度、同质面、视差、点云等；② 通过 **稀疏代价聚合**、**光场组合** 实现 **更快、更准** 的 3D 重建；③ 兼顾 **立体一致性** 与 **细粒度几何细节**。 |
| **生物特征识别与公平性** | One‑Class KD‑PAD、Fingerprint Template Invertibility、SCGAN（面部 SR）、TRUST（肤色估计）、Finger Vein Extraction | ① 使用 **单类蒸馏** 与 **少量目标域真实样本** 提升跨域攻击检测；② 评估 **深度模板** 与 **传统细节点** 的可逆性，展示深度特征在 **黑盒攻击** 中更安全；③ 关注 **算法公平性**（肤色、种族）并提出 **全景光照消歧** 方法。 |
| **视频对象分割 & 稀疏记忆** | RDE‑VOS | 通过 **循环动态嵌入** 与 **时空聚合模块** 在 **常量大小记忆库** 中实现 **高效、长视频** 分割，解决传统 STM 内存膨胀与噪声累积问题。 |
| **少样本学习与迁移** | PGADA、Few‑shot Image Generation (分析框架 + DCL) | ① **对抗扰动** + **正则化最优传输** 抑制 **Support‑Query Shift**；② **互信息最大化** 与 **双对比学习** 延缓少样本微调时的多样性衰减。 |
| **评估指标发展** | RoViST、Adversarial Hard‑Positives | 从 **多维度（可视化、连贯性、冗余）** 设计 **学习型评价集**，提升与人类感知的相关性；在 **图像检索** 中通过 **生成硬正例** 使模型更鲁棒。 |

整体来看，**高效Transformer、生成模型在特定领域的迁移、跨模态对齐以及算法公平性** 成为本日最活跃的研究脉络。

---

## 二、代表性工作详解

### 1. 生成模型与图像修复

| 论文 | 任务 / 场景 | 关键技术 | 数据 / 实验 |
|------|------------|----------|--------------|
| **End-to-End Rubbing Restoration Using Generative Adversarial Networks**（RubbingGAN） | 传统文化 **拓印（rubbing）字符** 修复 | 首个 **GAN** 架构针对拓印字符；构建 **Zhang Menglong Bei** 数据集（首个拓印修复数据） | 在该数据集上实验表明可快速、有效修复轻度和重度缺损字符 |
| **Semi-Cycled Generative Adversarial Networks for Real-World Face Super-Resolution**（SCGAN） | **真实场景人脸超分**（严重失真、未知噪声） | 两条 **独立降解分支**（前向/后向）共享同一 **恢复分支**；**半循环** 结构降低真实‑合成 LR 域差距 | 在两套合成数据和两套真实数据上均超越 SOTA，在结构细节恢复与定量指标上有显著提升 |
| **A Closer Look at Few-shot Image Generation**（DCL） | **小样本图像生成**（10‑shot） | 通过 **互信息最大化**（对比损失）保持源域多层次多样性；提出 **Dual Contrastive Learning (DCL)** | 在公开数据集上验证 DCL 能显著延缓多样性衰减，生成质量和定量指标均达 SOTA |
| **High-Resolution UAV Image Generation for Sorghum Panicle Detection** | 农业 **玉米/高粱穗头检测**（数据稀缺） | 基于 **图像‑图像翻译 GAN** 生成 **高分辨率 UAV RGB** 合成图并带标签 | 合成数据用于数据增广后，穗头检测与计数指标均得到提升 |

> **趋势提示**：跨领域 GAN 正从通用图像合成转向 **专属行业/文物/生物** 的定制化修复，且 **数据集自建** 与 **域适应结构**（半循环、对比学习）成为提升真实场景性能的关键。

---

### 2. 视觉 Transformer 的高效化

| 论文 | 任务 | 创新点 |
|------|------|--------|
| **SparseTT: Visual Tracking with Sparse Transformers** | **单目标视觉跟踪** | 引入 **稀疏注意力** 只聚焦搜索区域重要信息；**双头预测器** 同时提升前景‑背景分类与目标框回归；在 LaSOT、GOT‑10k 等基准 **显著超越 SOTA**，且 **40 FPS**；训练时长比 **TransT** 减少 **75 %** |
| **Transformer Tracking with Cyclic Shifting Window Attention** | 视觉跟踪 | **窗口级** 注意力（多尺度循环移位）替代像素‑到‑像素；通过 **位置扩展** 提升匹配精度，削减冗余计算；在 VOT2020、UAV123、LaSOT、TrackingNet、GOT‑10k 五大基准均刷新 **SOTA** |
| **ConvMAE: Masked Convolution Meets Masked Autoencoders** | Vision Pre‑training（图像分类、检测、分割） | 将 **Masked Convolution** 与 **MAE** 结合，防止信息泄漏；**块级掩码** 降低计算；多尺度特征直接监督提升特征质量；在 ImageNet‑1K 上 finetune 提升 **+1.4 %**，检测仅 **25 epoch** 超过 MAE 100 epoch |
| **Recurrent Dynamic Embedding for Video Object Segmentation**（RDE‑VOS） | 视频目标分割 | 通过 **Spatio‑Temporal Aggregation Module (SAM)** 动态生成 **常量大小** 记忆嵌入；**无偏导引导损失** 防止长视频误差累积；自校正策略提升记忆中低质量掩码的利用率；在 **速度‑精度** 权衡上达到 **最佳**（代码已公开） |

> **趋势提示**：**稀疏/窗口注意力** 与 **掩码卷积** 成为降低 Transformer 计算成本的主要手段；同时 **记忆机制** 与 **自校正策略** 让 Transformer 在 **时序** 任务中更具实用性。

---

### 3. 多模态 / 跨模态学习

| 论文 | 多模态任务 | 核心贡献 |
|------|-----------|----------|
| **RoViST: Learning Robust Metrics for Visual Storytelling** | 视觉叙事自动生成评价 | 提出 **三套评估指标**：视觉对齐、连贯性、非冗余；在 VIST 数据集上对 4 种 SOTA 生成模型进行相关性分析，指标与 **人类评分** 相关度最高，可作为 **学习型评估** 互补 |
| **Past and Future Motion Guided Network for Audio Visual Event Localization**（PFAGN） | 音视事件定位（有/弱监督） | 新增 **past‑future Motion Extraction (pf‑ME)** 捕获视频运动； **Motion Guided Audio Attention (MGAA)** 将视觉运动信息注入音频注意力；在 AVE 基准上 **显著超越** 现有方法 |
| **CCMB: A Large-scale Chinese Cross-modal Benchmark** + **R2D2** | 中文视觉‑语言预训练 & 下游 | 构建 **Zero**（2.5 亿图像‑文字）和 5 套大规模中文微调数据；提出 **R2D2** 框架：**pre‑Ranking + Ranking** 学习、双向蒸馏（target‑guided & feature‑guided） | 在 12 项中文跨模态下游（检索、匹配、生成、零样本分类）均刷新 **SOTA** |
| **Adversarial Learning of Hard Positives for Place Recognition** | 图像检索‑地点识别 | 对抗学习生成 **hard positive**（局部/全局增强）提升网络鲁棒性；在 Pitts250、Tokyo24/7、rOxford、rParis 上取得 **最高召回率** |
| **Multimodal Semi-Supervised Learning for Text Recognition**（SemiMTR） | 场景文本识别（有/无标签） | **自监督 + 监督** 融合的单阶段预训练；首创 **对比式** 文本识别框架；在多套真实场景数据集上实现 **SOTA** |
| **Cross-lingual Adaptation for Recipe Retrieval with Mixup** | 跨语言（英‑中）食谱‑图像检索 | **Recipe Mixup** 通过离散交换配方段落构造 **中间域**；设计 **mixup loss** 强制中间域位于 **最短测地线**；在 Recipe1M（英语）→Vireo‑FoodTransfer（中文）实验显示显著迁移效果 |

> **趋势提示**：多模态系统正从 **单一对齐** 向 **细粒度交互**（如运动‑音频、全局光照‑人脸）推进；同时 **大规模中文跨模态基准** 与 **跨语言 mixup** 为 **低资源/跨域** 场景提供新思路。

---

### 4. 三维重建与几何推理

| 论文 | 任务 | 创新技术 |
|------|------|----------|
| **Non-parametric Depth Distribution Modelling based Depth Inference for Multi-view Stereo**（NP‑CVP‑MVSNet） | 多视图立体深度 | 用 **非参数深度分布** 替代单峰假设，在粗层提供 **多深度假设**；随后 **稀疏代价聚合网络** 在细层搜索；在 DTU、Tanks & Temples 上 **大幅领先**，对边界区域提升尤为明显 |
| **Unsupervised Homography Estimation with Coplanarity-Aware GAN**（HomoGAN） | 两图像对的单平面单应矩阵估计 | **多尺度 Transformer** 进行粗‑细同层预测；GAN 生成 **对齐掩码** 并用判别器约束 **共面性**；在大规模数据集上 **误差降低 22 %** |
| **Iterative Geometry-Aware Cross Guidance Network for Stereo Image Inpainting**（IGGNet） | 立体图像缺失区域填补 | 引入 **Geometry‑Aware Attention (GAA)** 基于 **对极几何** 传递视差信息；**Iterative Cross Guidance (ICG)** 在两视图之间交替收敛缺失区域；实验表明在 Stereo‑Inpainting 与单图像 Inpainting 基准上均领先 |
| **SoftPool++: An Encoder‑Decoder Network for Point Cloud Completion** | 点云补全 | 提出 **Soft‑Pooling** 操作实现 **Permutation‑Invariant** 特征抽取，无需 **max‑pool/voxelization**；引入 **skip‑connection + 变换矩阵** 在编码器‑解码器间共享几何信息；在 ShapeNet 上 **低/高分辨率** 均达 **SOTA** |
| **Compositional Object Light Fields (COLF)** | 无监督对象光场学习 & 新视角合成 | 将对象级 **光场** 替代 **光线‑marching**，显著降低渲染/训练时间；提出 **light‑field compositor** 将局部光场组合成全局光场；在
