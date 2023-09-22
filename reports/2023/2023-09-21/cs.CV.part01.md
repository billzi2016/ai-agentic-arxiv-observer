# 2023-09-21 · cs.CV · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑21 计算机视觉（cs.CV）每日研究动态报告**  
*共计 65 篇论文（第 1/1 部分）*  

---

## Ⅰ. 当日热点方向概览

| 序号 | 热点方向 | 代表性论文（题目） |
|------|----------|-------------------|
| 1 | **无监督 / 在线视频目标分割** | LSTA、TCOVIS、PSCFormer、FTEA |
| 2 | **跨域适应与自监督语义分割** | MoDA、MoPA、Hist‑DA、Depth‑guided Correlation、SCOB、RISE |
| 3 | **大模型（Foundation Model）微调与零样本应用** | Deshadow‑Anything、SAM‑OCTA、TextCLIP、PluGeN4Faces、TinyCLIP |
| 4 | **3D 感知、激光雷达‑相机融合与 NeRF 标注** | FGFusion、MoPA、NeuralLabeling、ORTexME、ZS6D、Active Stereo |
| 5 **多模态动作/姿态识别** | CPR‑Coach、IKEM、IosPSTL、SlowFast‑CSLR、TalkNCE、Sign‑Language VQ‑Net |
| 6 | **模型效率、轻量化与硬件感知加速** | LSTA、DEYOv3、MEFLUT、DualToken‑ViT、Low‑Rank ResNet、Real‑time Multi‑Task Face |
| 7 | **安全性、对抗鲁棒与异常检测** | Bard 对抗攻击、Synthetic‑Image‑Detection、OOD‑Class‑Relevance、3D‑Face‑Morphing |
| 8 | **新颖生成/图像修复** | Deshadow‑Anything、MEFLUT、License‑Plate‑SR‑Diffusion、Vector‑Graphics‑Customization |
| 9 | **数据集与标注新资源** | SANPO、PanoVOS、DIOR、CPR‑Coach、NU‑Scenes‑CAMA、Satellite‑Tensorial‑RF |

> **注**：以上方向均从摘要中抽取关键词（任务、方法、验证数据），未加入任何推断或捏造信息。

---

## Ⅱ. 代表性工作详细归纳

### 1. 无监督 / 在线视频目标分割（Video Object Segmentation, VOS）

**共性**：所有工作均在 **实时性** 与 **跨帧时空一致性** 之间寻找平衡，利用注意力或全局匹配机制在没有人工标注的情况下捕获目标的外观与运动信息。

| 论文 | 关键贡献 | 方法要点 | 实验验证 |
|------|----------|----------|----------|
| **Efficient Long‑Short Temporal Attention Network (LSTA)** | 通过 **Long Temporal Memory** 捕获跨帧全局像素关联；**Short Temporal Attention** 捕获相邻帧局部运动关联；采用 **efficient projection + sliding‑window** 实现近线性时间复杂度。 | 两大模块分别建模外观模式与运动模式，兼顾长距离记忆与局部细节。 | 在 DAVIS、YouTube‑VOS 等主流 VOS 基准上取得 “高效率 + 有竞争力的分割精度”。 |
| **TCOVIS**（Temporally Consistent Online VIS） | 引入 **全局实例分配（global optimal matching）** 与 **时空特征增强（spatio‑temporal enhancement）**，在在线设置下实现 **跨片段全局最优目标匹配**。 | 通过全局匹配优化目标 ID 分配；利用空间特征与语义特征在帧间聚合。 | 在 YouTube‑VIS 2019/2021/2022、OVIS 四大基准上创下 **SOTA**（如 YouTube‑VIS‑2021 ResNet‑50 49.5 AP、Swin‑L 61.3 AP）。 |
| **PSCFormer**（Panoramic Space Consistency Transformer） | 针对 **全景视频 VOS** 的 **空间不连续** 问题，提出 **Panoramic Space Consistency Transformer**，利用前帧的 **语义边界** 在当前帧进行像素级匹配。 | 将全景空间的几何连续性显式编码为 Transformer 注意力；设计 **PSCFormer** 进行跨帧像素对齐。 | 在新建的 **PanoVOS** 数据集（150 条全景视频）上显著超越 15 种 SOTA VOS 方法。 |
| **FTEA**（Fully Transformer‑Equipped Architecture） | 端到端 **Transformer‑only** 架构，视为 **mask 序列学习**；通过 **Stacked Transformer** 捕获候选对象的 **对象级空间上下文**，并引入 **多样性 loss** 强化候选 mask 多样性。 | 将所有候选对象统一送入 Transformer，直接输出二值 mask 序列；文本‑视频跨模态对齐通过语义相似性实现。 | 在 A2D‑Sentences、J‑HMDB‑Sentences、Ref‑YouTube‑VOS 三大 RVOS 基准上均取得 **SOTA**（如 Ref‑YouTube‑VOS 56.6 𝒥&𝓕）。 |

**细分亮点**：  
- **时序记忆 vs 匹配全局**：LSTA 侧重记忆池式全局像素关联；TCOVIS 采用全局最优匹配；PSCFormer 强调全景空间几何一致性。  
- **模型轻量化**：LSTA 通过投影和滑窗实现近线性复杂度；TCOVIS 与 PSCFormer 则在保持精度的前提下只在 Transformer 中加入专门的匹配模块。  

---

### 2. 跨域适应与自监督语义分割

**共性**：利用 **未标记视频/深度/光流/运动先验** 生成高质量伪标签，或引入 **2D/3D 先验**（如 SAM 掩码）来缓解目标域标注匮乏。

| 论文 | 关键贡献 | 关键技术 | 实验说明 |
|------|----------|----------|----------|
| **MoDA**（Motion‑guided Domain Adaptive segmentation） | 将 **自监督学习的对象运动** 作为跨域对齐信号；提出 **对象发现** 与 **语义挖掘** 两阶段模块。 | 通过运动线索定位移动对象，利用这些掩码精炼目标域伪标签；与光流信息对比验证运动先验更有效。 | 在 **Domain Adaptive Video/Image Segmentation** 场景（如 GTA→Cityscapes）上提升显著，且兼容现有 UDA 方法。 |
| **MoPA**（Multi‑modal Prior Aided UDA） | 为 **稀有类别** 引入 **Valid Ground‑based Insertion (VGI)** 与 **SAM consistency loss**，利用 2D SAM 掩码提供像素级监督。 | VGI 将真实稀有对象插入目标场景；SAM 生成的语义掩码作为跨模态一致性约束。 | 在 **MM‑UDA** 基准上创下 **SOTA**，尤其在罕见类别上提升显著。 |
| **Hist‑DA**（Domain Adaptation from Past Traversal Features） | 利用 **历史 LiDAR 扫描统计**（空间量化特征）进行 **自监督特征正则化** 与 **轻量回归头**；支持 **无标签重复遍历** 数据。 | 通过历史特征指导目标域对齐，结合 **自训练** 稳定学习。 | 在真实自驾数据集上对行人、远距离目标检测提升 **20 point**（尤其是行人）。 |
| **Depth‑guided Feature Correlation & Sampling** | 将 **深度信息** 融入 **无监督语义分割** 的特征相关学习；采用 **最远点采样** 在 3D 空间挑选关键特征。 | 1）深度‑特征关联提升结构感知；2）Farthest‑point 采样提升特征代表性。 | 在 多个公共分割基准（如 Cityscapes、ADE20K）上实现 **显著性能提升**。 |
| **SCOB**（Supervised Contrastive Learning for OCR) | 通过 **字符级监督对比学习 + 在线文本渲染**，在 **文档+场景文字** 双域间实现 **域桥接**。 | 在线渲染产生字符对，使用 **Supervised Contrastive** 统一语义空间；支持弱标注学习。 | 在多项文字理解基准上 **接近或超过 SOTA**，且对跨域场景鲁棒。 |
| **RISE**（Regularized Invariance with Semantic Embeddings） | 用 **CLIP 文本表征** 约束学生网络的 **图像表征**，实现 **域泛化**。 | 两类正则化 (absolute / relative) 将图像特征拉向对应的文本嵌入。 | 在 **DomainBed** 系列基准上均优于已有 DG 方法。 |

**细分亮点**：  
- **运动 vs 2D 先验**：MoDA 侧重 **动态** 运动线索，MoPA 则通过 **静态 2D 语义掩码** 加强稀有类别；两者可互补。  
- **历史统计 vs 生成式插入**：Hist‑DA 通过 **历史统计** 做软约束；MoPA 使用 **真实对象插入** 做硬约束。  
- **跨模态对齐的统一框架**：SCOB 与 RISE 均探索 **文本/字符** 产生的语义监督，以降低纯视觉自监督的噪声。  

---

### 3. 大模型（Foundation Model）微调与零样本应用

| 论文 | 大模型 | 任务 | 创新点 |
|------|--------|------|--------|
| **Deshadow‑Anything** | **Segment Anything Model (SAM)** | 零样本 **阴影去除** | 在大规模数据上 **Fine‑tune**，并结合 **Multi‑Self‑Attention Guidance (MSAG)** 与 **DDPM‑AIP** 加速 diffusion 迭代；实现细节保留的阴影消除。 |
| **SAM‑OCTA** | **SAM + Low‑Rank Adaptation (LoRA)** | OCTA 血管 **分割**（局部血管、动脉‑静脉） | 采用 **LoRA** 对 SAM 进行 **低秩微调**，并提出 **Prompt Point Generation** 生成多任务掩码；在 OCTA‑500 数据集上拿到 **SOTA**。 |
| **TextCLIP** | **StyleGAN + CLIP** | **文本引导的图像生成 & 操作**，无对抗训练 | 通过 **映射网络 + CLIP 文本嵌入** 将 **StyleGAN** 的生成空间对齐到文本；支持 **随机噪声 → 图像** 与 **已有图像 → 文本编辑** 两种模式，分辨率 1024×1024。 |
| **PluGeN4Faces** | **StyleGAN** | **面部属性与身份的显式解耦** | 使用 **电影帧多姿态/属性** 采集，加入 **对比损失** 把同一人物的图像聚在潜在空间；显著降低属性编辑时的身份漂移。 |
| **TinyCLIP** | **CLIP (ViT‑B/32)** | **跨模态蒸馏**  → 轻量模型 | **Affinity Mimicking** 让学生模型模仿教师的视觉‑语言相似度；**Weight Inheritance** 直接继承预训练权重；压缩 50% 参数仍保持 **Zero‑Shot** 能力。 |
| **LLM‑Grounder** | **大型语言模型 (LLM) + 3D Grounding Tool** | **零样本 3D 视觉语言定位** | LLM 将自然语言拆解为子查询，调用 **OpenScene / LERF** 进行 3D 目标检索，最后基于空间/常识关系决策。Scannet‑Refer 零样本准确率领先。 |

**共性**：利用 **大规模预训练模型** 的通用特征，结合 **少量任务特定微调**（LoRA、Prompt、Fine‑tune、Contrastive）或 **跨模态引导**（CLIP、LLM），在 **零样本** 或 **少样本** 场景中实现 **显著性能提升**。  

**值得注意的创新**：  
- **Diffusion‑guided 陰影去除**（Deshadow‑Anything）展示了 **生成模型** 在 **图像修复** 中的潜力。  
- **LoRA** 在 SAM 上的轻量微调为 **大模型在医用显微图像** 的跨域适配提供了典范。  
- **TinyCLIP** 的 **Affinity Mimicking** 为 **跨模态蒸馏** 提供了新思路，可在资源受限设备上部署 CLIP 能力。  

---

### 4. 3D 感知、激光雷达‑相机融合与 NeRF 标注

| 论文 | 任务 | 关键技术 | 实验/数据 |
|------|------|----------
