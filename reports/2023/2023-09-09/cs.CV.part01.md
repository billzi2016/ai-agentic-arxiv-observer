# 2023-09-09 · cs.CV · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑09 计算机视觉（cs.CV）当日研究动态报告  

> **报告结构**  
> 1️⃣ 热点方向概览  
> 2️⃣ 代表性工作深度评述（按主题聚类）  
> 3️⃣ 新颖方法速览（单篇亮点）  
> 4️⃣ 值得关注的趋势与潜在影响  
> 5️⃣ 全文论文清单（核心贡献一览）  

> **阅读提示**：所有描述均严格依据摘要内容，未出现的细节不做推断；专有名词、模型/数据集名称均保留原文英文。

---

## 1️⃣ 热点方向概览

| 方向 | 主要关注点 | 代表性论文 |
|------|-----------|-----------|
| **模型安全与可信性** | 对抗鲁棒性、伪造检测、误报抑制 | \[1\]、\[17\]、\[30\] |
| **多模态 & 统一视觉‑语言** | 视觉 token 化、文本‑图像检索、跨模态生成 | \[4\]、\[5\]、\[10\] |
| **低标注/自监督学习** | 半监督、few‑shot、长尾自监督 | \[3\]、\[9\]、\[11\]、\[24\]、\[28\] |
| **时序／视频建模** | 目标跟踪、医学视频检测、多帧超分、U‑Display 相机视频恢复 | \[6\]、\[7\]、\[13\]、\[20\]、\[26\] |
| **三维几何与姿态** | 镜面 NeRF、未标定多视图三角化、可控人像生成、姿态预测 | \[12\]、\[14\]、\[18\]、\[25\]、\[26\] |
| **特定场景视觉** | 水下检测、循环经济医疗、U‑Display 相机、热成像等 | \[8\]、\[15\]、\[16\]、\[21\] |
| **评价指标与可解释性** | 实例分割新指标、视觉语义相似度指标、计数任务 | \[27\]、\[29\]、\[23\] |
| **高效/低功耗学习** | Tsetlin Machine 组合、轻量化模块 | \[19\] |

---

## 2️⃣ 代表性工作深度评述（主题聚类）

### 2.1 模型安全与可信性  
| 论文 | 核心贡献 | 关键技术 | 实验与效果 |
|------|----------|----------|-----------|
| **[1] Exploring Robust Features for Improving Adversarial Robustness** | 提出 **特征解耦模型**，把“鲁棒特征”从“非鲁棒特征”和“域特定特征”中分离出来，并利用 **域判别器** 检测对抗样本。| ① 特征解耦网络 ② 域判别器 ③ 双分类器（干净 vs 对抗）| 在四个常用数据集与多种攻击下，鲁棒特征提升了对抗鲁棒性；域判别器几乎完美地区分干净/对抗样本，实现 **零额外检测成本**；对干净图像的精度不下降。 |
| **[17] Latent Spatiotemporal Adaptation (LAST) for Generalized Face Forgery Video Detection** | 将视频伪造检测从像素空间迁移到 **潜在空间**，通过轻量 CNN + Vision Transformer 捕获长期时空模式，实现跨伪造方法的强泛化。| ① 轻量 CNN 抽局部空间特征 ② Vision Transformer 编码长时序 ③ 只在真实视频上进行自监督预训练（重构+对比学习） ④ 半监督微调 | 在公开伪造视频数据集上 **SOTA**，在未见伪造方法上仍保持高检测率，说明潜在时空适配是提升泛化的关键。 |
| **[30] Reducing the False Positive Rate Using Bayesian Inference in Autonomous Driving Perception** | 将 **贝叶斯推断** 融入多模态感知（RGB + LiDAR），用高斯核密度估计的累计分布函数建模似然，用归一化直方图构建先验，从而显著降低误报率。| ① 似然函数 → KDE 累积分布 ② 先验 → 归一化直方图 ③ 与多种深度网络（DenseNet、NasNet、EfficientNet、PointNet、PintNet++）联用 | 在 KITTI 数据集上，针对汽车、骑行者、行人三类目标，误报率显著下降，验证了概率推断在安全关键感知中的实用价值。 |

**共性**：三篇工作均不直接在网络结构上做“更大更深”，而是 **在特征层面、概率层面、潜在空间层面** 引入新约束或适配机制，能够在保持原有精度的前提下提升安全性或鲁棒性。  

### 2.2 多模态与统一视觉‑语言  

| 论文 | 目标任务 | 创新点 | 实验亮点 |
|------|----------|--------|----------|
| **[4] Unified Language‑Vision Pretraining in LLM with Dynamic Discrete Visual Tokenization** | 让大型语言模型（LLM）能够直接 **读取图像**，实现统一的生成式多模态学习。 | ① **视觉 tokenizer**：把图像映射为离散序列（类似语言 token）<br>② 支持 **可变长度**，动态适应不同分辨率<br>③ 构建 **LaVIT**：统一的视觉‑语言生成框架 | 在大量视觉‑语言基准（如 VQAv2、COCO‑Caption 等）上显著超越已有的 frozen‑LLM 方法，展示了真正的 **多模态通用接口**。 |
| **[5] BiLMa: Bidirectional Local‑Matching for Text‑based Person Re‑identification** | 根据自然语言描述检索对应的行人图像。 | ① **双向局部匹配**：同时做 **MLM**（图像→文本）和 **MIM**（文本→图像）<br>② **Semantic MIM**：利用最先进的人体解析器自动标注被遮挡的图像局部 | 在三个公开 TBPReID 基准上实现 **Rank@1** 与 **mAP** 新最高，验证了双向匹配对跨模态对齐的价值。 |
| **[10] Towards Better Multi‑modal Keyphrase Generation via Visual Entity Enhancement and Multi‑granularity Image Noise Filtering** | 给定图文对生成关键短语。 | ① 引入 **外部视觉实体**（图像标签）做跨模态语义对齐<br>② 通过 **图文匹配分数 + 区域‑文本相关度** 构建 **多粒度噪声过滤**，并利用真实关键短语进一步校准 | 在公开关键短语数据集上取得 **SOTA**，尤其在图文不匹配或噪声较大的场景下仍保持高质量生成。 |

**共性**：三篇均强调 **跨模态语义对齐**，通过 **局部/细粒度信息**（局部匹配、视觉实体、离散视觉 token）来弥补单一模态的不足，且都在 **大规模预训练或生成任务** 上验证了方法的通用性。

### 2.3 低标注/自监督学习  

| 论文 | 任务 | 方法要点 | 关键发现 |
|------|------|----------|----------|
| **[3] Progressive Feature Adjustment for Semi‑supervised Learning from Pretrained Models** | 将 **预训练特征** 与 **半监督学习** 融合。 | ① 使用 **伪标签** 更新特征提取器（对错误标签鲁棒）<br>② 只让分类器学习有标签数据<br>③ **渐进式特征调节** 维持类间可分性 | 在多种视觉基准上显著超过直接在预训练模型上做 SSL 的做法，说明 **特征偏差** 是阻碍效果的根本。 |
| **[9] Frequency‑Aware Self‑Supervised Long‑Tailed Learning (FASSL)** | 无标签、**长尾分布**的自监督特征学习。 | ① 学习 **频率感知原型** 以捕捉类频率信息<br>② 重点强化 **少数类** 与原型的关系（自监督对齐） | 在长尾图像数据集上证明对少数类特征的显著提升，提供了 **无需标签的长尾解决方案**。 |
| **[11] When to Learn What: Model‑Adaptive Data Augmentation Curriculum (MADAug)** | 为每张样本动态选择 **数据增强** 策略。 | ① 采用 **双层优化**：外层在验证集上最小化误差，内层更新增强策略网络<br>③ 学到的策略自然形成 **易到难** 的 Curriculum | 在多个分类任务上与已有 DA 方法持平或更好，**对困难类提升尤显著**，且策略可迁移到细粒度数据集。 |
| **[24] Few‑Shot Medical Image Segmentation via Region‑enhanced Prototypical Transformer (RPT)** | 少样本医学图像分割。 | ① **区域划分** 产生多个前景原型<br>② **Bias‑alleviated Transformer (BaT)** 通过自选机制抑制噪声原型 | 在三大公开医学数据集上均超越同类 Few‑Shot 方法，展示了 **原型多样化+Transformer 抑噪** 的效能。 |
| **[28] Semi‑supervised Instance Segmentation with a Learned Shape Prior** | 利用 **形状先验** 进行实例分割，减少标注需求。 | ① 用 **VAE** 学习形状先验（仅几十个真实或合成形状）<br>② 结合少量真实形状与大量合成形状，完成 **半监督** 分割 | 在两种细胞分割数据集上与全监督方法持平；在所有三种数据集上对抗 **仅少量真实形状** 的设置表现更佳。 |

**共性**：这些工作都围绕 **“少标注”** 的核心痛点展开，分别从 **特征偏差、类别频率、增强策略、原型多样性、形状先验** 四个层面提供了解耦或约束手段，验证了 **自监督/半监督+任务特定约束** 能够弥补标注稀缺。  

### 2.4 时序 / 视频建模  

| 论文 | 场景 | 创新技术 | 实验表现 |
|------|------|----------|----------|
| **[6] DeNoising‑MOT** | 多目标跟踪（尤其 **严重遮挡**） | ① 在 **Encoder‑Decoder** 中加入 **噪声轨迹** 进行 **去噪** 学习<br>② **Cascaded Mask** 策略防止相邻轨迹相互抑制<br>③ 完全 **端到端**，无需匹配/运动模型 | 在 MOT17、MOT20、DanceTrack 上领先现有 SOTA，特别在高密度场景下错误率显著下降。 |
| **[7] A Spatial‑Temporal Deformable Attention based Framework for Breast Lesion Detection in Videos (STNet)** | 乳腺超声视频检测 | 引入 **空间‑时间可变形注意力**，在 Encoder‑Decoder 各层进行局部特征融合；**Encoder Feature Shuffle** 共享特征，加速多帧推理 | 在公开乳腺超声视频数据集上 **AP** 达到新高，推理速度提升约 2×。 |
| **[13] Deep Video Restoration for Under‑Display Camera** | **Under‑Display Camera (UDC)** 视频去噪/上色 | • **GAN** 生成真实 UDC 退化管线 → 构建 **PexelsUDC** 大规模数据集<br>• **Transformer‑based** 基线：空间分支（局部‑aware Transformer）+ 时间分支（Temporal Transformer）+ 融合模块 | 在两种显示器（RAW / RGB）子集上均领先已有视频恢复方法，显著提升视觉质量。 |
| **[20] Towards Real‑World Burst Image Super‑Resolution: Benchmark and Method** | **Burst SR**（多帧超分） | • 发布 **RealBSR** 大规模真实 Burst 数据集（RAW、RGB 两版）<br>• **Federated Burst Affinity network (FBAnet)**：采用 **同构仿射对齐 + Federated Affinity Fusion**，后接 Transformer 解码 | 在 RealBSR 上超越所有 SOTA Burst SR 方法，重建细节更丰富，且对真实噪声鲁棒。 |
| **[26] AnyPose: Anytime 3D Human Pose Forecasting via Neural ODEs** | 人体姿态 **任意时间点** 预测 | 将姿态序列建模为 **连续时间微分方程**（Neural ODE），实现 **随时点** 推断；轻量化结构 | 在 Human3.6M、AMASS、3DPW 上保持 SOTA 精度的同时，推理速度显著低于离散时间预测模型。 |

**共性**：这些论文均在 **时序信息利用** 上提出 **去噪、可变形注意力、跨帧对齐、连续时间建模** 等新思路，突破了传统仅靠光流或固定帧对齐的局限，尤其在 **遮挡、真实噪声** 环境下展现出更好的鲁棒性。  

### 2.5 三维几何、姿态与生成  

| 论文 | 目标 | 创新 | 实验/结果 |
|------|------|------|-----------|
| **[12] Mirror‑Aware Neural Humans** | 只用 **单摄像头 + 镜子** 实现 3D 人体捕捉 | 将 **NeRF** 扩展为 **镜面感知**（mirror‑aware NeRF），通过 2D pose 自动标定、镜面方向估计，实现 **全身形状 + 稠密纹理** 重建 | 在真实镜面场景中显著提升 3D 重建精度，展示了低成本捕捉的可行性。 |
| **[14] Probabilistic Triangulation for Uncalibrated Multi
