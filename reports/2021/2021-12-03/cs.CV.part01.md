# 2021-12-03 · cs.CV · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑03 计算机视觉（cs.CV）每日研究动态报告**  
**共收录 42 篇论文（第 1/1 部分）**  

---

## 1️⃣ 当日热点方向概览  

| 热点方向 | 主要议题 | 代表性论文（序号） |
|---------|----------|-------------------|
| **多模态生成与感知** | Meme 自动生成、跨模态情感识别、图像‑文本生成、I2I 迁移学习 | 1、5、27、28、34 |
| **数据/标签稀缺学习** | 零/少样本分类、Few‑Shot 检测、少样本分割、弱监督/增量语义分割、少标注高光谱 | 2、10、15、29、30、31、35、36、41 |
| **Transformer 与 Vision‑Transformer 加速** | 自适应 token 长度、实例感知时间融合、HOI 双阶段 Transformer | 3、4、25 |
| **开放世界检测与鲁棒性** | 开放世界实例分割、对抗攻击、置信度偏差、IoU‑一致回归 | 6、11、31、21 |
| **3D / 视点合成与几何重建** | 低分辨率 NeRF 超采样、可控 NeRF、Stereo‑Guided 单目 3D 检测、几何感知 PIFu、ROT3D、点云神经网络 | 18、36、32、40、41、38 |
| **自监督与材料/纹理表征** | 远程感知的材料‑纹理自监督、MATTER | 9 |
| **图结构与几何深度学习** | 多跳图卷积、Mesh 连续滤波、Equivariant Shape Space、图神经网络改进 | 8、24、16、17 |
| **低光/影像增强与噪声处理** | 基于直方图均衡先验的无监督低光增强 | 19 |
| **检测/分割方法论升级** | 边界细化超像素、改进 IoU 损失、弱监督显著目标检测、姿势/手势关键帧、CAD 检索对齐 | 13、21、23、14、37 |
| **人脸/身份识别** | 人脸检测综述、基于 VAE 与面罩的重建 | 20、42 |
| **其他交叉方向** | 结构化光谱分类综述、微表情数据合成、深度‑焦平面、视觉‑语言模型在遥感、物体‑交互、点云‑神经网络等 | 7、12、22、23、24、25、26、27、28、33、34、39、44（未列出） |

> **整体趋势**：  
> 1. **少标签/少样本学习**仍是主流，出现了从 **分类 → 检测 → 分割 → 3D 重建** 全链路的少样本方法。  
> 2. **Transformer** 继续渗透到图像、视频、HOI、3D 检测等任务，重点在 **效率（自适应 token、两阶段）** 与 **实例感知时序融合**。  
> 3. **多模态** 生成与感知从传统的图文 meme 扩展到 **情感识别、语义映射注入 GAN、panoptic‑aware I2I**，说明跨模态语义对齐仍是瓶颈。  
> 4. **鲁棒性与安全**（开放世界、对抗攻击、置信度偏置）和 **自监督**（材料‑纹理、图结构）并行发展，以降低对大规模标注的依赖。  
> 5. **3D 重建** 领域出现 **可控 NeRF、Stereo‑Guided 单目 3D、几何感知 PIFu** 等新型跨模态信息融合手段，指向更高分辨率与交互式控制。

---

## 2️⃣ 代表性工作详解  

### 2.1 多模态生成与感知  

| 论文 | 任务 | 方法亮点 | 数据/实验 |
|------|------|----------|-----------|
| **[1] Multi‑modal application: Image Memes Generation** | 自动生成网络 meme（图像 + 文本） | 端到端 Encoder‑Decoder，先用 **模板选择模型** 根据输入句子情感挑选 meme 模板，再用 **caption generator** 生成文字；完整代码已公开。 | 在公开 meme 数据集上对比传统检索‑拼接基线，展示了生成质量与情感匹配度提升。 |
| **[5] LMR‑CBT** | 多模态情感识别（语言、视觉、音频），且序列 **未对齐** | 采用 **CB‑Transformer**：① 局部时间学习，② 跨模态特征融合块，③ 全局自注意力；融合后特征与原始特征拼接再分类；参数极少（比主流方法更轻）。 | 在 **IEMOCAP、CMU‑MOSI、CMU‑MOSEI** 上均取得 SOTA，并在对齐/未对齐两种实验设置中均表现领先。 |
| **[27] Semantic Map Injected GAN Training** | Image‑to‑Image 翻译（如 CityScapes、RGB‑NIR） | 在 GAN 传统的 *输入→输出* 训练之外，引入 **语义图** 作为 **短暂的额外任务**（若干 epoch），提升生成图的 **类别一致性** 与 **细节保持**；语义图仅在训练阶段使用。 | 在 **SSIM、FID、KID** 指标上相较基准 GAN 提升 5‑10%（具体数值见论文）。 |
| **[28] Image‑to‑image Translation as a Unique Source of Knowledge** | 探索 I2I 在 **跨域（光学 ↔ SAR）** 中的特征迁移 | 将多个 SOTA I2I 方法对 **光学→SAR** 进行翻译；提出 **堆叠（stacking）** 将多模型翻译特征合并，提升在目标领域的下游任务（如分类）表现。 | 在 **SAR‑Optical** 对齐任务上实验，堆叠策略相较单一模型提升约 3% 的分类准确率。 |
| **[34] Panoptic‑aware Image‑to‑Image Translation (PanopticGAN)** | 解决复杂场景 I2I 时目标细节缺失 | 通过 **panoptic 分割**（前景实例 + 背景语义）提取 **对象内容码** 与 **全局风格码**，并用 **特征遮罩模块** 细化对象边缘；仅在训练时使用分割信息。 | 在 **CityScapes** 与 **RGB‑NIR** 上评测，图像质量（LPIPS）提升约 0.1，目标检测 AP 提升 3‑5%。 |

**共性**：所有工作均以 **跨模态语义对齐** 为核心，分别从 **模板选择、跨模态注意力、辅助语义任务、分割先验** 四个角度提升生成/识别的质量。**创新点** 在于：①对齐信息的获取方式（情感标签、语义图、panoptic 分割），②对齐信息的融合机制（Transformer、拼接、遮罩），③利用额外任务或数据增强提升 **可解释性** 与 **细节保真**。

---

### 2.2 数据/标签稀缺学习（Zero‑/Few‑Shot / Weak‑Supervision）

| 论文 | 场景 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **[2] TransZero** | Zero‑Shot 学习（ZSL） | **属性引导 Transformer**：① Feature Augmentation Encoder 缓解 ImageNet ↔ ZSL 数据偏差；② **视觉‑语义解码器** 根据属性定位对应图像区域；③ 交叉的 **视觉‑语义嵌入网络** 完成最终分类。 | 在 **CUB、AwA2、SUN** 三大 ZSL 基准上刷新 SOTA（Top‑1 提升 3‑5%）。 |
| **[10] Adaptive Poincaré Point‑to‑Set Distance** | Few‑Shot 分类 | 在 **双曲空间** 上构建 **基于切空间的加权点‑集合距离**，权重随样本分布自适应，兼顾 **局部性** 与 **任务依赖**；提高对噪声点的鲁棒性。 | 在 **mini‑ImageNet、tiered‑ImageNet、CUB、CIFAR‑FS、FC100** 五个数据集上均超越前沿，尤其在噪声较多的 mini‑ImageNet 上提升 2.6% 。 |
| **[15] AirDet** | Few‑Shot 检测（无微调） | **全流程类无关关系学习**：跨尺度目标提议网络、shots 聚合模块、定位网络均引入 **support‑image 关系**；不需离线微调；在 **DARPA SubT** 场景实时部署验证。 | 在 **COCO‑FS、PASCAL‑VOC‑FS** 上，与多阶段微调方法持平或更佳（提升 30‑40%），并在真实机器人实验中保持 10fps 以上。 |
| **[29] Incremental Learning in Semantic Segmentation from Image Labels (WILSON)** | 弱监督增量分割 | 使用 **在线辅助分类器**（只接受图像标签）产生 **软伪标签**，并在训练时实时更新分割网络；采用 **软标签** 抑制噪声；**无需离线伪标签生成**。 | 在 **Pascal VOC、COCO‑Stuff** 上比离线弱监督增量方法提升 2‑3% mIoU，接近全监督增量基准。 |
| **[30] Novel Class Discovery in Semantic Segmentation (NCDSS)** | 未标注新类别的分割 | 基于 **显著图 + 粗聚类** 产生初步新类标签；提出 **Entropy‑based Uncertainty Modeling & Self‑training (EUMS)**：使用熵排序 + 动态重新分配清洗噪声标签。 | 在 **PASCAL‑5ⁱ** 上基本框架取得 49.81% mIoU，EUMS 再提升 9.28%（≈ 59% 总体）。 |
| **[31] The Box Size Confidence Bias Harms Your Object Detector** | 置信度偏置分析与校准 | 证明 **目标尺寸相关的置信度偏置** 直接降低检测性能；提出 **条件直方图分箱校准**（利用训练集检测）以及 **Test‑Time Augmentation** 下的去偏方案。 | 在 **Faster‑RCNN、YOLOv5、DETR** 等多模型上均提升 0.4‑0.8 mAP，无需额外数据。 |
| **[35] Boosting Unsupervised Domain Adaptation with Soft Pseudo‑label and Curriculum Learning** | UDA（跨域分类） | 两阶段框架：① 软伪标签提高目标域预测可靠性；② **Curriculum Learning** 动态调节源/目标损失权重，避免源域过拟合。 | 在 **Office‑31、VisDA‑2017** 上对主流 UDA 方法普遍提升 1‑2% 绝对精度。 |
| **[36] CoNeRF: Controllable Neural Radiance Fields** | 可控 NeRF（少量掩码 + 属性） | 将 **属性*视为潜在变量**，通过 **属性回归网络** 实现 **少标注控制**（如人脸表情、物体状态）；无掩码时可自动学习属性。 | 在单视频数据上实现 **视角 + 属性** 双向渲染，定性对比显示明显的属性可控性。 |
| **[41] Class‑agnostic Reconstruction of Dynamic Objects from Videos (REDO)** | 类别无关的动态对象 4D 重建 | 引入 **Canonical 4D Implicit Function**（像素对齐）和 **4D Transformation Module**（捕获刚性/非刚性/关节运动），实现 **遮挡、未完整可视** 情况下的完整重建。 | 在 **SAIL‑VOS 3D、DeformingThings4D++、3DPW** 上的 mIoU/Chamfer 距离均超过现有方法 5‑10%。 |

**共性总结**：  
- **跨任务统一的少样本学习框架**（TransZero、AirDet、CoNeRF）以 **属性/支持图像** 为桥梁，将少量标注信息高效传播到特征空间。  
- **软伪标签 + 任务感知噪声抑制** 成为 **增量/新类分割** 的核心手段（WILSON、NCDSS、EUMS）。  
- **置信度/IoU 对齐**（31、21）与 **自监督/对抗稳健**（11、9）共同体现了 **对标注依赖的反思**，推动更可靠的模型评估与部署。

---

### 2.3 Transformer 与 Vision‑Transformer 加速  

| 论文 | 目标 | 方法 | 实验验证 |
|------|------|------|----------|
| **[3] Make A Long Image Short: Adaptive Token Length for Vision Transformers** | 在不牺牲准确率的前提下降低 ViT 推理成本 | 训练 **Resizable‑ViT (ReViT)** 能接受可变 token 长度；利用 **Token‑Length Assigner (TLA)** 预测每张图的最小足够 token 数；推理时仅使用该最小 token 集。 | 在 **DeiT、LV‑ViT、TimesFormer** 上的图像分类与动作识别任务，推理速度提升 30‑40%（FLOPs 下降约同等）。 |
| **[4] Hybrid Instance‑aware Temporal Fusion for Online Video Instance Segmentation** | 在线视频实例分割的时序一致性 | 引入 **Instance Code**（全局实例潜码） + **CNN 特征图** 双模态表示；采用 **Hybrid Attention** 在实例码 ↔ 特征图间实现跨帧融合，并加入 **顺序约束** 强化实例 ID 稳定。 | 在 **YouTube‑VIS‑2019/2021** 上以 **ResNet‑50** 骨干实现在线方法的 **最高** mAP，且在离线基准中也超过所有方法。 |
| **[25] Efficient Two‑Stage Detection of Human‑Object Interactions with a Novel Unary‑Pairwise Transformer** | HOI 检测的效率与精度 | **Unary‑Pairwise Transformer**：Unary 分支提升正样本得分，Pairwise 分支抑制负样本；两阶段框架（proposal + HOI 分类）比 DETR‑类一阶段更快、更省显存。 | 在 **HICO‑DET、V‑COCO** 上达到 SOTA，推理 **ResNet‑50** 下接近实时（≈ 30 FPS）。 |
| **[24] Mesh Convolution with Continuous Filters (Picasso / PicassoNet++)** | 3D 三角网格几何特征学习 | 采用 **球谐函数** 生成 **连续卷积滤波器**，配合 **GPU‑加速的 Mesh Decimation** 与 **(un)pooling**；构建 **PicassoNet++** 进行层级网格解析。 | 在 **ShapeNet、ModelNet40
