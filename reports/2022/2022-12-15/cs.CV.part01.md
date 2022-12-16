# 2022-12-15 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑12‑15 cs.CV Research动态报告  
**数据来源**：本日 arXiv cs.CV 类别共 54 篇论文（标题+摘要）。  
**撰写原则**：全部依据摘要，绝不杜撰；专有名词、模型、数据集、方法均保留原英文；面向非专业读者，兼顾科普解释；对同一方向的工作先概括共性，再逐篇对比亮点。

---

## 一、热点方向概览

| 方向 | 代表性论文（序号） | 关注点 |
|------|-------------------|--------|
| **1. 自动驾驶 & 3D 感知** | 1、30、21、15、6、9、4 | 多模态（LiDAR‑Camera、图像‑LiDAR）融合、稀疏查询、少样本/源自由适配、查询‑重构训练技巧 |
| **2. 弱/半监督与自监督视觉** | 3、5、12、24、28、31、33、17 | 仅图像‑级标签、光流/深度伪标签、EM‑guided Cut‑Paste、深度梯度线段、全局‑局部注意力、跨任务融合 |
| **3. 高效模型 & 移动/边缘部署** | 8、19、27、39、43、45、54、55（NAWQ‑SR） | 动态通道切分、硬件感知 NAS、RAW‑domain 推理、可变 Patch 大小、轻量 NeRF、混合精度 NPU、超低延迟 |
| **4. 大规模 3D/多模态数据集** | 11、14、42、25、16、26 | 多视角交互、光照梯度、3D 物体库、光伏缺陷金标准、手稿作者识别、Indic 手写文本 |
| **5. 多模态理解与生成** | 7、18、37、40、41、50、29、30（跨模态） | 文本‑引导图像增强、摘要‑导向视觉特征、音视频融合、鲁棒性评估、纯像素多模态学习、遮罩‑自由图像润色 |
| **6. 安全、鲁棒与异常检测** | 2、22、38、51、34、20 | 指纹直接攻击、类不平衡/不确定性、IoT 恶意软件、后门检测、可解释异常定位、病理生存预测 |
| **7. 视觉 Transformer 体系结构创新** | 33、39、45、47、31、30、44 | 全局注意力、多尺度、可变 Patch、模块化 MoE、稀疏查询、光谱聚类，提升效率与可解释性 |

---

## 二、代表性工作深度解读  

### 1️⃣ 多模态 3D 感知（自动驾驶核心）

| 论文 | 主要贡献 | 方法亮点 | 任务/数据集 | 实验结论 |
|------|----------|----------|-------------|----------|
| **[1] Multi‑level and multi‑modal feature fusion** | 首创三阶段 **LIDAR‑Camera 融合** 的特征提取网络，能够恢复卷积过程丢失的关键特征。 | - 三阶段特征抽取器 + 跨模态、跨层 **全局特征融合** <br>- RPN 产生高召回 proposals，检测头（DH）负责最终输出 | KITTI 2D/3D 检测基准；特别关注远距离、严重遮挡目标 | 在 KITTI 上整体领先最新方法，远距离/遮挡实例提升最明显 |
| **[30] DETR4D** | 将 **Transformer‑sparse attention** 与 **直接多视角 3D 检测** 结合，摆脱传统特征金字塔的空间约束。 | - **Projective cross‑attention** 把查询映射到多视角图像 <br>- **热图初始化** 用于快速 query 生成 <br>- **Hybrid temporal fusion**：跨帧在 query 而非特征层面融合 | nuScenes 多视角数据集 | 与现有多视角检测器相比，保持或提升精度的同时显著降低计算量 |
| **[21] HUM3DIL** | **半监督** 融合 **LiDAR + 图像** 的 3D 人体姿态估计，直接针对自动驾驶中的行人行为感知。 | - 把 LiDAR 点嵌入 **像素对齐的多模态特征** <br>- 多层 **Transformer refinement** 迭代提升姿态 | Waymo Open Dataset (大规模城市驾驶) | 在 3D 姿态估计上超越所有已公布基线，模型轻量、实时 |
| **[15] BPJDet** | 将 **人体 & 部位** 检测统一为 **扩展目标（Extended Object）** 表示，实现**一次检测、一次关联**。 | - 单阶段 **anchor‑based** 检测器 <br>- 中心偏移 + 语义几何信息嵌入统一表示 <br>- 可直接拓展到任意部位 | CityPersons、CrowdHuman、BodyHands | 关联准确率首创，保持高检测速度；在多个基准上创造 SOTA |
| **[6] SQR** | 发现 **Query‑based 检测器** 在最后解码阶段会出现误预测，提出 **Selective Query Recollection** 进行训练强化。 | - **累计中间 query**，在后续解码阶段“选取式”重用 <br>- 训练阶段强调后段，推理不变 | 多种 DETR 系列（Adamixer、DAB‑DETR、Deformable‑DETR） | AP 提升 1.4‑2.8，兼容性强，几乎不影响部署 |
| **[9] PDC** | 在 **Few‑Shot 检测** 中针对 **RPN 提案偏差** 进行校准，使少样本目标得到更平衡的 proposals。 | - 依据 **base 类 proposal 统计** 重新采样 <br>- 额外定位/分类 loss 加速 RoI‑head 对新类学习 | Pascal VOC、MS‑COCO 的 FSOD 实验 | 在所有基准上实现 SOTA，显著提升 novel 类定位能力 |
| **[4] Rethinking pre‑trained nets in SFDA** | 传统 SFDA 在源‑到‑目标迁移时直接抛弃大规模 **pre‑trained 网络**，本文把它们重新 **共学习** 进目标适配过程。 | - **Co‑learning**：源模型 + 预训练网络互相蒸馏 <br>- 利用预训练网络多样化特征提升伪标签质量 | 4 大 SFDA 基准（DomainNet、Office‑Home 等） | 与所有现有 SFDA 方法兼容，统一提升 1‑3% mAP |

> **科普解释**：自动驾驶车需要在各种光照、远近、遮挡情况下快速定位行人、车辆等对象。LIDAR 提供精准深度，摄像头提供语义信息。以上工作通过更巧妙的特征融合、稀疏查询、或把“预训练的大模型”重新利用，显著提升了远距离/少样本目标的检测精度，同时保持了实时性。

---

### 2️⃣ 弱/半监督与自监督视觉（降低标注成本）

| 论文 | 目标 | 创新点 | 关键技术 | 数据集/表现 |
|------|------|--------|----------|-------------|
| **[3] Learning to Detect Semantic Boundaries with Image‑level Labels** | 用 **图像级分类标签** 学习语义边界 | - 通过 **Multiple‑Instance Learning (MIL)** 把两类区域连线视为边界候选 <br>- 新网络结构在 MIL 不确定监督下仍能稳健学习 | 生成伪边界标签 → 训练全监督模型；SBD 数据集上与强监督方法相当 |
| **[5] STC‑Seg (Weakly Supervised Video Instance Segmentation)** | 仅框标注实现 **视频实例分割** | - 融合 **深度估计 + 光流** 生成伪标签 <br>- **Puzzle loss** 在端到端训练中利用 box‑level 标注强化 mask <br>- 使用 **对角点 + 时空差异** 的跟踪模块 | KITTI MOTS、YT‑VIS；在无强标注情况下超越全监督 TrackR‑CNN、MaskTrack‑RCNN |
| **[12] EM‑PASTE** | 完全 **图像级** 监督下的实例分割 | - EM‑like 迭代精炼 **区域提案** <br>- 使用 **DALL‑E** 合成 **语义一致背景** <br>- 通过 **Cut‑Paste** 生成大规模伪标注 | PASCAL VOC 2012、MS‑COCO；在 mAP0.50 上分别提升 +7.4 / +2.8，兼顾长尾类别 |
| **[24] DeepLSD** | 兼顾 **传统** 与 **深度** 线段检测的优点 | - 深度网络输出 **线段吸引场** → 转化为伪梯度供任何手工线段检测器 <br>- 通过 **vanishing‑point** 进行 **后处理优化** | 低层线段指标 + 多任务基准 | 在精度/鲁棒性上超过纯手工或纯学习检测器 |
| **[28] FOUND** | 逆向 **背景** 学习实现 **无监督目标定位** | - 只用 **自监督 Patch 表征** 生成粗背景掩码 <br>- 1×1 Conv 进行快速微调 → 精细目标掩码 | Saliency Detection、Object Discovery、Unsupervised Semantic Retrieval | 在无监督基准上达 SOTA，且训练极快 |
| **[31] QueryPose** | **稀疏端到端** 多人姿态回归 | - **空间感知部件查询** + 实例查询 <br>- **Spatial Part Embedding Generation Module** 提取局部空间注意 <br>- **Selective Iteration Module** 逐层更新查询 | MS‑COCO mini‑val、CrowdPose | AP 73.6 / 72.7，超越密集端到端基线 |

> **科普解释**：传统的目标检测、分割需要数千甚至上万张人工标注的图片。上述工作通过 **使用更弱的标注**（只要类标签、框、甚至无标注）或 **利用其他模态的自然信息**（深度、光流、语言生成的背景），让模型自己“造标签”，从而大幅降低标注成本。尤其是 **EM‑PASTE** 和 **STC‑Seg** 让只要框、甚至只有整体图像的情况下，也能训练出接近全监督水平的实例分割模型。

---

### 3️⃣ 高效模型与移动/边缘部署

| 论文 | 任务 | 核心技术 | 计算/存储优势 | 评测 |
|------|------|----------|----------------|------|
| **[8] DCS‑RISR** | **Real‑world Image Super‑Resolution** | - **Dynamic Channel Splitting**：基于轻量降解预测网络动态决定通道分配 <br>- **Octave Convolution** 按频率自适应尺度 <br>- **Non‑local 正则化** 加强跨尺度信息 | 在 PSNR/SSIM 与 FLOPs/参数之间取得最佳平衡；可在资源受限设备上运行 |
| **[19] ColabNAS** | **HW‑aware NAS** 为特定任务寻找轻量 CNN | - **Derivative‑free** 搜索，灵感来自 **Occam’s razor**（更简模型） <br>- 仅 3.1 GPU‑hour 在 **Google Colab/Kaggle** 免费资源上完成搜索 | 在 TinyML 基准 **Visual Wake Word** 上实现 SOTA，使用成本极低 |
| **[27] ρ‑Vision** | **RAW‑domain 高层语义与压缩** | - **CycleR2R**（无配对 RAW↔RGB）训练 **unrolled ISP / inv‑ISP** <br>- 直接在 **RAW** 上训练 YOLOv3、图像压缩器 (RIC) | 在同等模型下，RAW‑domain 检测 mAP 提升、压缩率更高；跨相机普适 |
| **[39] FlexiViT** | **可变 Patch 大小的 ViT** | - 训练时 **随机化 Patch 大小**，单一权重能适配从 4×4 到 32×32 的多种配置 | 在分类、检索、检测、分割等 10+ 任务上与固定‑Patch ViT 相当或更好，部署时可依据算力灵活切换 |
| **[43] Real‑Time Neural Light Field** | **NeRF 速算** 与移动端渲染 | - 全新轻量网络结构 + **移动端专属加速** <br>- 与 **MobileNeRF** 相比 15‑24× 存储节省，渲染 18 ms/帧 (iPhone 13) | 保持与 NeRF 接近的视觉质量，实时渲染真人 3D 场景 |
| **[45] EfficientFormerV2** | **ViT 与 MobileNet 同速同尺寸** | - 重新设计 **supernet** 与 **细粒度联合搜索**（同时优化 latency 与参数） | 在 ImageNet‑1K 上 Top‑1 76%+，比 MobileNetV2 高 3.5% 且延迟相当 |
| **[54] NAWQ‑SR** | **NPU‑上运行的超分辨率** | - **
