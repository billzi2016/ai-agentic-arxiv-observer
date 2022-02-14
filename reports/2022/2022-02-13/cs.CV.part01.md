# 2022-02-13 · cs.CV · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑02‑13 cs.CV 当日研究动态报告  
**数据来源**：本报告基于 arXiv 当天公开的 17 篇计算机视觉（cs.CV）论文的标题与摘要，严格遵循原文信息，未进行任何捏造或超前推断。所有模型、数据集、方法名称均保持原英文写法。

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文（标题） | 关键技术 | 主要任务/应用 |
|------|-------------------|----------|---------------|
| **无源域适应 & 开放集适应** | “Source‑Free Progressive Graph Learning for Open‑Set Domain Adaptation” | Progressive Graph Learning (PGL)、Balanced Pseudo‑Labeling (BP‑L) | 图像分类、动作识别的跨域迁移，尤其在源数据不可取得时的 **SF‑OSDA** 场景 |
| **音视频同步 & 声源定位** | “Data standardization for robust lip sync”, “Visual Sound Localization in the Wild by Cross‑Modal Interference Erasing” | 3D 人脸重建 + 标准化图像合成；Interference Eraser (IEr)＋Audio‑Instance‑Identifier | 实时唇形同步、野外环境下的 **视觉‑声源定位** |
| **深度伪造 & 安全防御** | “Robust Deepfake On Unrestricted Media: Generation And Detection”, “Progressive Backdoor Erasing via connecting Backdoor and Adversarial Attacks” | 多模态检测鲁棒性策略；利用对抗样本擦除后门 (PBE) | 深假媒体生成与检测、模型后门防御 |
| **生成式模型公平性** | “FairStyle: Debiasing StyleGAN2 with Style Channel Manipulations” | StyleGAN2 style‑space 直接属性通道编辑 | 通过 **style channel** 调控实现 **GAN** 跨属性（性别、眼镜等）去偏 |
| **视频异常检测** | “RandomSEMO: Normality Learning Of Moving Objects For Video Anomaly Detection” | 随机超像素擦除 (RandomSEMO) + Moving Object Loss (MOLoss) | 基于 **auto‑encoder** 的异常检测，聚焦运动目标而非全帧预测 |
| **点云轻量化 & Transformer** | “LighTN: Light‑weight Transformer Network for Performance‑overhead Tradeoff in Point Cloud Downsampling”, “Hierarchical Point Cloud Encoding and Decoding with Lightweight Self‑Attention based Model” | 单头自相关模块 + 资源削减的 Transformer；层级自注意力卷积 (SA‑CNN) | 点云下采样、分类、重建、分割等任务的 **资源受限** 场景 |
| **视觉 Transformer 进化** | “BViT: Broad Attention based Vision Transformer” | **Broad Attention**：跨层注意力关联 + 参数免费注意力 | 在 ImageNet、CIFAR 系列上实现 **状态‑of‑the‑art** 准确率，验证跨层信息互补的有效性 |
| **图像拼接 & 深度感知** | “Natural Image Stitching Using Depth Maps” | 基于深度图的像素‑像素对应 + 最优扭曲渲染 | 解决 **非平面、手持相机** 引起的视差问题，生成自然拼接全景 |
| **相机护罩下的图像恢复** | “Zero‑Reference Image Restoration for Under‑Display Camera of UAV” | 低秩仿射网格估计 + 基于视觉体验的无参考损失 | 在 **UAV** 低成本透明 OLED 防护层引起的雾化、色彩偏差下实现实时恢复 |
| **室内光照预测** | “Deep Graph Learning for Spatially‑Varying Indoor Lighting Prediction” | 深度增强 **Spherical Gaussian** (DSGLight) + GCN | 单幅 LDR 图像 → 128‑点光照 + 深度分布，提升 AR 中光照一致性 |
| **图像修复（Inpainting）** | “Improve Deep Image Inpainting by Emphasizing the Complexity of Missing Regions”, “Do Inpainting Yourself: Generative Facial Inpainting Guided by Exemplars” | 复杂度驱动的样本挑选 + EXE‑GAN 的 exemplar‑guided 风格迁移 | 提升 **dnn** 图像填补质量，尤其在人脸区域保持属性连贯 |
| **光学字符识别（OCR）** | “Omnifont Persian OCR System Using Primitives” | 基于 8 种 **primitive** 结构特征的模型化识别 | 对 14 种波斯文字体、6 种字号实现 **97.06%** 的精度 |
| **医学图像分割的学习率调度** | “Scheduling Techniques for Liver Segmentation: ReduceLRonPlateau Vs OneCycleLR” | ReduceLRonPlateau 与 OneCycleLR 两种 LR 调度对比实验 | 在 MSDC‑T8 肝脏数据集上验证 **快速收敛** 与 **最终精度** 的平衡 |

> **总体趋势**：  
> 1. **“无源”或“少数据”** 场景的适应学习持续升温：SF‑OSDA 直接面向真实部署中源数据不可共享的限制。  
> 2. **跨模态协同**（视觉‑音频、视觉‑深度）通过 **去噪/标准化** 与 **跨层注意** 提升鲁棒性。  
> 3. **轻量化与资源敏感** 的网络结构（LighTN、SA‑CNN）在点云、移动端等受算力限制的任务上取得可观收益。  
> 4. **安全、伦理** 议题（deepfake、backdoor、GAN 去偏）从 **检测** 与 **防御** 双向发力，倾向于 **统一框架**（如利用对抗样本的关联性）实现一举多得。  
> 5. **传统视觉技术的再融合**（如超像素擦除、primitive‑based OCR）与 **深度学习** 相结合，形成 **“轻量+高效”** 的新模式。

---

## Ⅱ. 代表性工作深度解读  

### 1. Source‑Free Progressive Graph Learning (SF‑PGL)  
- **核心贡献**  
  - 给出 **开放集域适应 (OSDA)** 的 **泛化误差上界** 理论分析，填补此前缺乏严谨理论的空白。  
  - 引入 **Progressive Graph Learning (PGL)**：把目标域的假设空间划分为 **共享子空间** 与 **未知子空间**，通过 **图结构** 渐进式伪标签化已知样本，实现稳健的假设迁移。  
  - 在 **source‑free** 场景下提出 **Balanced Pseudo‑Labeling (BP‑L)**：对每个类别固定比例挑选置信度最高的样本，而不是全局统一阈值，从而让每类伪标签数量均衡，显著提升 **校准 (calibration)** 性能。  
- **实验**：在常用的 **图像分类** (e.g., Office‑Home) 与 **动作识别** (e.g., UCF101‑HMDB) 数据集上，分别验证 **无监督** 与 **半监督** OSDA/SF‑OSDA 的优势。  
- **代码**：<https://github.com/Luoyadan/SF-PGL>  

> **为什么重要？** 在实际部署（如移动端、隐私敏感场景）往往只能访问 **目标数据**，而源数据因版权或安全限制不可用。SF‑PGL 为此提供了 **理论支撑 + 实际可行的** 解决方案。

### 2. Data Standardization for Robust Lip Sync  
- **问题**：真实环境下口型同步受光照、姿态、遮挡等视觉干扰严重影响。  
- **解决思路**：  
  1. 使用最新的 **3D 人脸重建** 技术把原始图像分解为 **唇部运动** 与 **其他属性**（表情、光照、背景）。  
  2. 依据分离出的唇部运动 **重新渲染** 标准化图像，所有非唇部属性强制设为 **预定义统一值**（如固定光照、固定姿势），从而消除干扰。  
- **效果**：在 **Active Speaker Detection** 任务上，使用该标准化数据后，已有的 lip‑sync 网络明显提升 **数据利用率** 与 **鲁棒性**。  

> **科普说明**：相当于把“说话者嘴巴的动作”从原始视频里抽出来，放进一张“干净的、无干扰的”人脸图像中，让模型只学习“嘴巴动了多少”，而不被背景噪声迷惑。

### 3. Robust Deepfake On Unrestricted Media  
- **内容概览**：综述了 **deepfake** 生成技术的演进、现有检测手段的局限以及 **跨媒体（图片、视频、实时流）** 的挑战。  
- **重点**：提出提升检测 **鲁棒性** 的三条路径  
  1. **跨域对抗训练**（不同分辨率、压缩率），  
  2. **多模态特征融合**（如人脸纹理 + 语音同步），  
  3. **自监督伪造痕迹挖掘**（如光照不一致、几何异常）。  
- **前景**：鼓励社区在 **真实场景**（网络抓取、手机拍摄）中验证检测模型，而非只在受控实验室数据集上。

### 4. FairStyle: Debiasing StyleGAN2  
- **创新点**：直接在 **StyleGAN2** 预训练模型的 **style channel** 上进行属性去偏，而不需要重新训练 GAN。  
  - 通过 **style‑space**（W+ 空间）中对应 **属性通道** 的线性变换，实现 **“属性平衡”**（如性别、戴眼镜比例）。  
  - 只需几分钟的 **微调**，生成质量（FID、感知质量）保持不变。  
- **实验**：对 **FFHQ** 数据集进行性别与眼镜属性的均衡生成，定量指标显示 **属性分布趋于 50%/50%**，且视觉质量几乎无损。  
- **代码/模型**：<http://catlab-team.github.io/fairstyle>  

> **科普**：想象有一个已经训练好的“画家”模型（StyleGAN2），我们只调动它的“调色板”里对应性别的颜色，让它画出的人物不再偏向某一性别，且不需要重新教它画画。

### 5. RandomSEMO for Video Anomaly Detection  
- **挑战**：传统 **frame‑predicting auto‑encoder** 过于强大会把异常帧也重建好，导致异常难被捕获；此外，海量前景/背景对象会分散注意力。  
- **方法**：  
  - **Random Superpixel Erasing on Moving Objects (RandomSEMO)**：在运动目标的 **超像素** 区域随机擦除，使网络必须利用 **局部运动模式** 而非全局像素回归。  
  - **Moving Object Loss (MOLoss)**：在擦除区域的相邻像素上放大损失，引导网络更关注 **运动对象的正常外观**。  
- **结果**：在 **ShanghaiTech Campus、UCSD Ped2、Avenue** 三个基准上均超过最新方法，验证了 **“让模型忘记一部分信息再学习”** 的有效性。  

### 6. 点云轻量化 Transformer 与 SA‑CNN  

| 论文 | 关键技术 | 任务/数据集 | 主要贡献 |
|-----|----------|------------|----------|
| **LighTN** | 单头自相关模块（去掉 3 个投影矩阵）+ 资源削减的 **feed‑forward scaling** | 点云分类 (ModelNet40)、配准 (3DMatch) | 在 **资源占用** 极低的前提下实现 **SOTA** 下采样效果；可即插即用。 |
| **SA‑CNN** | 层级 **self‑attention** 与 **卷积/转置卷积** 堆叠，保持 **极低参数量**（数十万） | 分类、部件分割、点云重建、形状检索等多任务 | 在多个基准上实现 **SOTA 或相当** 表现；模型体积比 C 类 Transformer 小 2‑3 量级。 |

> **共同趋势**：在点云处理里，**Transformer** 的强表达能力正在被 **结构化瘦身**（单头、参数共享、层级注意）所平衡，以满足 **边缘计算** 与 **实时** 的需求。

### 7. BViT: Broad Attention based Vision Transformer  
- **不足**：传统 ViT 只在单层 **自注意** 中捕获关系，忽视 **跨层信息互补**。  
- **Broad Attention**：  
  - **Broad Connection**：在每层之间增加 **无参数的跨层链接**，实现信息在不同尺度之间的流动。  
  - **Parameter‑free Attention**：利用已有层的 **注意力矩阵** 直接构造跨层注意，而不再引入新权重。  
- **性能**：在 **ImageNet** 上 5M 参数模型达到 **74.8%** Top‑1，22M 参数模型达到 **81.6%**，在 **CIFAR‑10/100** 上亦超过同等规模的 ViT。  
- **通用性**：将 Broad Attention 移植到 **Swin Transformer** 与 **T2T‑ViT** 均带来 **>1%** 的提升，证明该机制对 **所有基于注意力的视觉模型** 有普适价值。  

### 8. Natural Image Stitching Using Depth Maps  
- **难点**：手持拍摄产生的 **视差**（非平面场景）导致传统基于单应性的拼接失真。  
- **方案**：  
  1. 用 **鲁棒特征匹配 + RANSAC** 过滤错误匹配，估计 **两图的基础矩阵/极线几何**。  
  2. 通过 **单目深度估计**（可接入最新的 MiDaS / DPT）得到每张图的 **深度图**，把 **极线几何** 转化为 **像素‑像素对应**。  
  3. 基于 **最优扭曲 (optimal warping)** 对图像进行 **深度驱动的变形**，并在渲染阶段加入 **遮挡消除、渐进混合** 等模块消除接缝伪影。  
- **实验**：在 **Three Datasets**（包括城市场景、建筑内景）上显示对 **非重叠区域** 能保持**视角一致**，对 **重叠区域** 的对齐误差显著低于传统方法。  

> **科普**：想象把两张拍得有点倾斜的全景图先用“深度相机”算出每个像素的远近，再让软件把远的像素移动得多，近的像素移动得少，使得两张图在空间上真正对齐，拼接效果自然。

### 9. Zero‑Reference Image Restoration for Under‑Display Camera of UAV
