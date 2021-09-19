# 2021-09-18 · cs.CV · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑18 cs.CV 研究动态报告  
（共 17 篇论文，涵盖视频合成、跨模态识别、领域自适应、 Transformer 在密集预测中的新突破、以及安全‑隐私与数据集建设等多条热点）

---

## 1. 当日热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文（篇号） |
|------|--------------|-------------------|
| **跨模态/跨域视觉识别** | 可见光 ↔ 红外、RGB‑Infrared、源‑目标标签空间不一致、低层边缘信息传递 | 2、4、10、3 |
| **基于 Transformer 的密集预测与时序检测** | 多尺度特征金字塔、稀疏提案、解耦注意力、语义感知金字塔 | 5、13、16 |
| **多模态视频理解与视觉‑声学/图像融合** | 视频调和、视觉声源分离、暴力检测、动作检测 | 1、6、14、5 |
| **数据集与基准建设** | 视频调和、Rogue Wave、自然运动模糊、移动视觉的计算成像 | 1、9、11、8 |
| **生成模型与训练技巧** | 维持流形、对抗训练、蒸馏、BN层调节、后门攻击 | 15、12、17、7 |
| **其他新兴趋势** | 边缘先验、低层信息利用、模型轻量化、AI + 计算成像 | 10、11、6、8 |

> **科普说明**  
> - **跨模态识别**指的是把来自不同感知渠道（如可见光摄像头和红外摄像头）的图像对应起来，常用于夜间监控、跨光谱检索等场景。  
> - **Transformer**是一类基于自注意力（self‑attention）的网络结构，近年来在图像分割、目标检测等“密集预测”任务上出现了大量创新。  
> - **后门攻击**与**数据集建设**体现了 CV 社区对安全与可复现性的双重关注。

---

## 2. 代表性工作深入解读  

### 2.1 跨模态/跨域视觉识别  

| 论文 | 核心贡献 | 方法特点 | 任务场景 | 实验与效果 |
|------|----------|----------|----------|------------|
| **[2] Homogeneous and Heterogeneous Relational Graph for Visible‑infrared Person Re‑identification** | 首次同时建模**同构结构关系**（同一模态内部的局部特征关联）与**异构结构关系**（可见光 ↔ 红外跨模态对应） | - 两层图结构：HOSG（模态内部“一对多”关系）<br>- HGAM（跨模态边强度路由搜索）<br>- CMCC 损失：最大化两模态特征互信息、去冗余 | 可见光‑红外行人再识别（VI‑ReID） | 在 SYSU‑MM01、RegDB 上分别提升 Rank‑1 13.73% / 9.45%（mAP） |
| **[4] Memory Regulation and Alignment toward Generalizer RGB‑Infrared Person** | 引入**多粒度记忆调节与对齐**（MG‑MRA），在特征中显式加入从细粒度到粗粒度的潜在属性，缓解对已见类的过度自信 | - 记忆库保存不同语义粒度的属性向量<br>- 通过稀疏属性的哈希相似度度量实现跨模态匹配 | RGB‑Infrared 行人再识别 | 在 RegDB 与 SYSU‑MM01 上刷新 SOTA，代码已公开 |
| **[10] Unsupervised Domain Adaptation for Semantic Segmentation via Low‑level Edge Information Transfer** | **首次利用低层边缘信息**（域间差异小）来指导高层语义迁移；提出两套**熵重加权**策略提升对抗学习稳定性 | - 独立 Edge 流处理边缘图，生成高质量目标域语义边界<br>- Edge Consistency Loss 对齐预测与边界<br>- Entropy Re‑weighting 用于对抗与自监督 | 从合成数据向真实城市街景的语义分割自适应 | 在 GTA5→Cityscapes 与 SYNTHIA→Cityscapes 两个 benchmark 上均超过已有最优方法 |
| **[3] Self‑Adaptive Partial Domain Adaptation (SAPDA)** | 解决 **标签子集不匹配**（目标标签为源标签子集）时的负迁移；提出**自适应类权重评估**，动态区分共享、异常、混淆类 | - 端到端网络；类权重随训练动态更新<br>- 同时兼容 PDA 与常规无标签 DA | 跨域分类、跨模态（可见光–红外）等场景 | 在 Office‑Home、ImageCLEF‑DA 等多套 PDA 基准上取得业界领先的准确率，且对无标签 DA 也表现竞争力 |

> **共性分析**  
> - **跨模态**工作普遍强调 **特征对齐** 与 **语义一致性**，但手段从 **图结构建模**（[2]）到 **记忆库属性调节**（[4]）再到 **低层边缘约束**（[10]）呈现出多样化趋势。  
> - **自适应权重**（[3]）提供了一种 **软硬结合** 的思路：不再“一刀切”地削弱所有异常类，而是让网络自行辨别“混淆度”，这对于实际业务中标签分布不确定的场景尤为重要。

### 2.2 基于 Transformer 的密集预测与时序检测  

| 论文 | 关键创新 | 结构/模块 | 适用任务 | 结果亮点 |
|------|----------|----------|----------|----------|
| **[5] Towards High‑Quality Temporal Action Detection with Sparse Proposals (SP‑TAD)** | 将 **稀疏提案** 与 **层次特征金字塔** 结合，使每个提案只关注局部高分辨率段落，克服全局注意力的计算瓶颈 | - 提案→局部段特征交互<br>- 多尺度特征金字塔 | 视频中的动作时段定位（Temporal Action Detection） | THUMOS14 mAP@0.6=45.7%、@0.7=33.4%，在高 IoU 阈值上领先同类 Transformer 方法 |
| **[13] UNetFormer: A UNet‑like Transformer for Efficient Semantic Segmentation of Remote‑Sensing Urban Scene Imagery** | 采用 **轻量 ResNet18 编码器 + Transformer‑解码器**，在解码阶段加入 **全局‑局部混合注意力** | - Transformer‑based decoder<br>- 兼容 Swin‑Transformer 编码器 | 遥感城市图像语义分割（UAVid、LoveDA、Vaihingen） | 在 UAVid / LoveDA 上分别达 67.8% / 52.4% mIoU，推理速度 322 FPS（512×512） |
| **[16] SDTP: Semantic‑aware Decoupled Transformer Pyramid for Dense Image Prediction** | **三大模块**：<br>1) Intra‑level Semantic Promotion (ISP) – 丰富单层语义多样性<br>2) Cross‑level Decoupled Interaction (CDI) – 在解耦空间实现多层全局注意力，降低计算<br>3) Attention Refinement Function (ARF) – 精细化注意力 | - 金字塔结构的 Transformer，兼顾 **多尺度交互** 与 **语义多样性** | 密集预测（语义分割、目标检测等） | 在多项密集预测基准上显著超越 SOTA，且各模块均可即插即用 |

> **趋势洞察**  
> - **稀疏/解耦注意力** 正在取代传统的全局自注意力，目标是 **降低 O(N²)** 计算，同时保持对 **长程依赖** 的感知能力。  
> - 将 **轻量 CNN 编码器** 与 **高效 Transformer 解码器** 结合（如 UNetFormer）已成为 **实时遥感/移动端** 语义分割的主流思路。  
> - **语义多样性**（ISP）与 **跨层交互**（CDI）被证实是提升 Transformer 在密集预测上突破瓶颈的关键因素。

### 2.3 多模态视频理解与视觉‑声学融合  

| 论文 | 任务 | 主要技术 | 数据集/实验 | 成果 |
|------|------|----------|-------------|------|
| **[1] HYouTube: Video Harmonization Dataset** | **视频调和**：使前景颜色/光照与背景匹配 | - 构建 **合成复合视频**（前景替换）<br>- 额外收集 100 条 **真实复制‑粘贴** 视频以缩小域差距 | 公开数据集（GitHub） | 为视频调和研究提供首个大规模基准，填补了该领域的**数据空白** |
| **[6] V‑SlowFast Network for Efficient Visual Sound Separation** | **视觉声源分离**（在音频频谱上分离对应视觉对象的声音） | - 三流架构：Visual、Slow Spectrogram（粗时域）、Fast Spectrogram（细时域）<br>- 两个 **对比学习目标** 强化视觉判别性<br>- **音视频全局注意力模块** 融合特征 | MUSIC‑21、AVE、VGG‑Sound | 在单帧视觉声源分离上刷新 SOTA，且轻量变体实现 **74% 参数** 与 **81% GMAC** 大幅削减 |
| **[14] Violence Detection in Videos** | 视频暴力内容检测 & 分类 | - 音频 MFCC + 视觉 Blood、Motion、SentiBank 特征<br>- 对每类特征训练 **二分类 SVM**<br>- **加权后融合**（grid‑search 选权） | Violent Scene Detection (VSD) 数据集 | 在二分类任务上优于 MediaEval‑2014 基准；提供了 **多类暴力类别** 识别的可行方案 |
| **[5] SP‑TAD**（亦列于时序检测） | 同上，强调 **稀疏提案** 对短时动作的精准定位 | 见上表 | THUMOS14、ActivityNet‑1.3 | 在高 IoU 阈值下表现尤为突出，验证稀疏交互的有效性 |

> **共性与差异**  
> - **多模态**研究倾向于 **特征级融合**（音频‑视觉、颜色‑光照）以及 **跨域（真实‑合成）** 数据对齐。  
> - **V‑SlowFast** 通过 **不同时间分辨率的声谱** 提取，体现了对 **时频分辨率权衡** 的深度思考；与 **SP‑TAD** 共享“稀疏‑局部交互”思想，只是前者侧重声学，后者侧重动作时间段。  
> - **HYouTube** 的数据集发布为后续 **视频调和**、**颜色迁移** 任务提供了统一评估平台，预计会催生基于 **GAN / Diffusion** 的调和生成模型。

### 2.4 数据集、基准与系统性回顾  

| 论文 | 内容概述 | 贡献亮点 |
|------|----------|----------|
| **[8] Computational Imaging and Artificial Intelligence: The Next Revolution of Mobile Vision** | 综述 **计算成像（CI）+ AI** 的全链路（采集‑处理‑决策），并提出 **深度融合框架**（以自动驾驶为例） | ① 阐明传统“先拍后算”已难满足移动端算力/时延需求 ② 强调 **端‑侧 AI**、**高速通信** 与 **新材料** 的协同发展 |
| **[9] Measuring the rogue wave pattern triggered from Gaussian perturbations by deep learning** | 用 **RWD‑Net** 检测海上**怪波**（Rogue Wave），并构建 **RWD‑10K** 数据集（10 191 张标注图片） | ① 首次在计算机视觉层面自动量化怪波单元密度（DRW） ② 演示深度检测在非传统物理现象分析中的可行性 |
| **[11] Edge Prior Augmented Networks for Motion Deblurring on Naturally Blurry Images** | 引入 **边缘先验**（Edge Prior）至去模糊网络；并发布 **ROMB** 数据集（自然运动模糊与对应锐化对） | ① 双支路（内容‑去模糊、边缘‑增强）+注意力融合，显著提升锐度 ② ROMB 为 **真实车速运动模糊** 场景提供首批配对数据 |
| **[12] A Studious Approach to Semi‑Supervised Learning** | 通过 **教师‑学生蒸馏** 在少标记情形下提升性能，同时显著压缩模型体积 | ① 实验证明 **标签更少** 时学生网络相对优势更大，验证蒸馏在 **轻量部署** 场景的价值 |
| **[15] Manifold‑preserved GANs** | 将 **Wasserstein GAN** 推广到 **高维流形**；提出 **Topological Consistency** 约束实现任意 **K‑Lipschitz** 连续性 | ① 在 CelebA 256×256 上 FID 12.43，明显优于 Realness GAN（23.51） |
| **[7] Backdoor Attack on Hash‑based Image Retrieval via Clean‑label Data Poisoning** | 新型 **CIBA** 攻击：使用 **混淆扰动** + **目标触发贴片**，在不易被发现的干净标记数据中植入后门 | ① 通过 **Hamming 空间内部散度** 与 **跨类位移** 生成扰动，提升后门成功率 |
| **[17] The Unreasonable Effectiveness of the Final Batch Normalization Layer** | 系统化实验验证 **最后一层 BN** 能显著提升 **高度不平衡分类**（单多数类＋多少数类）中的准确率与不确定性度量 | ① 揭示 **批大小、失衡阈值、激活函数** 对 BN 效果的影响，为实际部署提供调参指南 |

---

## 3. 新颖方法与技术细节速览  

1. **异构图对齐（[2]）**  
   - **HOSG**：对每个局部特征节点，计算它与同一模态中其余所有节点的相似度（one‑vs‑rest），形成稠密图结构。  
   - **HGAM**：在可见光图与
