# 2022-06-02 · cs.CV · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑06‑02 **Computer Vision (cs.CV) 研究动态报告**  
**共 51 篇新论文**  

---

## 1. 本日热点方向概览  

| 方向 | 论文数量 | 关键技术关键词 |
|------|----------|----------------|
| 医学图像分割与诊断 | 8 | Transformer‑U‑Net、跨尺度边界建模、知识蒸馏、少样本标注、区域特征、对抗鲁棒性 |
| Vision Transformer 与轻量化 | 10 | 纯注意力网络、EfficientFormer、Pruning‑as‑Search、稀疏查询、结构化注意力、前向/后向优化 |
| 3D 场景表示、NeRF 与点云 | 9 | EfficientNeRF、SparseDet、PETRv2、Points2NeRF、Box2Mask、序列化 CNN 压缩 |
| 噪声建模、低光/去噪 | 4 | Normalizing Flows、等变性约束、光学攻击、ISP‑aware攻击 |
| 对抗攻击与防御 | 4 | 物理激光攻击、特征层防御、RAW‑to‑RGB 对抗、对抗训练评估 |
| 多模态、视觉‑语言预训练 | 3 | Prefix‑Conditioning、VL‑BEiT、CLIP‑类统一 |
| 数据集/基准发布 | 4 | xView3‑SAR、DocLayNet、大型医学数据、增强版车牌数据 |
| 任务级创新（导航、QA、动作预测） | 5 | PointGoal 导航、结构化两流注意力 Q&A、统一递归动作预测、长尾识别、主动细粒度识别 |
| 其它（图像编辑、压缩、评估） | 4 | DE‑Net、Lossless 点云序列压缩、H‑EMD实例分割、概率局部等价评估 |

> **总体趋势**：  
> 1. **Transformer 继续渗透到传统卷积任务**（医学分割、3D 检测、轻量化部署），且**跨尺度/跨模态**的设计成为提升精度的关键。  
> 2. **对真实场景的可部署性**（实时渲染、移动端推理、少标注学习）受到高度关注，出现了“EfficientNeRF”“EfficientFormer”等高效方案。  
> 3. **噪声与对抗安全**转向 **sRGB‑domain**、**ISP‑aware** 以及 **物理光源** 攻击，说明社区正从算法层面向硬件成像管线整体建模。  
> 4. **大型标注成本**依旧是瓶颈，**弱监督/合成数据**（DGNet、Box2Mask、DocLayNet、xView3‑SAR）以及 **主动采样**（Suggestive Annotation）被广泛探索。  

---

## 2. 代表性工作深度解读  

### 2.1 医学图像分割与诊断  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 实验结果 |
|------|------|----------|----------|------------|----------|
| **[1] XBound‑Former** | 首个**跨尺度边界感知的Transformer**，通过三种专门的 **boundary‑learners** 捕获细粒度边缘信息，并在 **全局注意力** 中融合。 | 1) 解决皮肤病变分割中大小、形状、颜色多变以及模糊边界问题。<br>2) 同时在 **ISIC‑2016/PH²** 与 **ISIC‑2018** 上显著提升 **boundary‑wise** 指标。<br>3) 迁移至息肉分割同样取得大幅提升。 | 纯注意力网络，无卷积特征提取；边界学习器采用 **多尺度特征抽取 + 边缘感知注意力**。 | 皮肤病变分割、息肉分割 | 在所有基准上超越最新卷积与Transformer模型，尤其在 **IoU‑B** 与 **Dice‑B** 上提升 3%~5%。 |
| **[7] MISSU** | **Self‑distilling Transformer‑UNet**：在 3D 医学分割中引入 **Self‑Distillation**，仅在训练阶段计算 **local multi‑scale fusion**，推理时几乎无额外成本。 | 1) 解决 Transformer 在 3D 高分辨率特征图上的 **计算/空间复杂度**。<br>2) 通过 **teacher‑student** 机制让主干 CNN 学习细粒度特征，提升边缘保留。 | 采用 **TransUNet** 编码器 + **self‑distillation** 解码；融合块在 **skip‑connection** 处进行多尺度特征融合，仅用于训练。 | BraTS‑2019（脑肿瘤） 与 CHAOS（腹部） | 在两套数据上均刷新 **state‑of‑the‑art**，Dice 提升 2%~4%。 |
| **[13] CVM‑Cervix** | **CNN + Visual Transformer + MLP** 的混合框架，用于 **宫颈细胞（Pap‑smear）** 分类。 | 1) CNN 捕获局部纹理，Visual Transformer 捕获全局结构，MLP 融合两者。<br>2) 在保持高精度的同时加入 **轻量级后处理**，适配临床部署。 | 采用 **Hybrid‑CNN‑ViT** 架构；基于 **ResNet‑like** 与 **Swin‑Transformer** 组合。 | 公开宫颈细胞数据集 | 分类准确率 > 93%；模型体积压缩 30% 仍保持 > 90% 精度。 |
| **[17] Suggestive Annotation** | **梯度引导采样** 框架，只标注最具信息量的 MR 图像，即可达到全数据训练水平。 | 1) 对 **Brain Tumor（BraTS‑2019）** 与 **Whole‑Brain（MALC）** 实现 **7% / 42%** 标注率下的等效性能。<br>2) 通过 **梯度映射** 评估每张图像的贡献度，优先采样。 | 基于 **梯度幅值** 的采样策略 + 常规 U‑Net 训练。 | 脑肿瘤分割、全脑分割 | 与全量标注相比，Dice 差距 < 1%。 |
| **[9] FACM** | 利用 **中间层特征** 对抗 **强对抗样本**，提出 **Feature Analysis + Conditional Matching Prediction + Decision** 三模块组合。 | 1) 证明 **中间层仍保留有效类别特征**（“纠正属性”）。<br>2) 通过 **条件自编码器** 与 **Kullback‑Leibler** 损失匹配预测分布。 | 只需 **微调**，可与现有防御机制叠加。 | 目标检测/图像分类的鲁棒性提升 | 在多种攻击（PGD、AutoAttack）下提升 **准确率 5%~12%**。 |

**共性**：  
- **跨域/跨尺度特征融合**（边界、全局、局部）是提升医学分割鲁棒性的核心。  
- **自蒸馏 / 多任务学习** 渗透到 Transformer‑U‑Net 中，兼顾 **计算效率** 与 **细节保留**。  

### 2.2 Vision Transformer 与轻量化  

| 编号 | 论文 | 关键创新 | 设计细节 | 实验平台 | 关键指标 |
|------|------|----------|----------|----------|----------|
| **[1] XBound‑Former** | 跨尺度边界学习（已在 2.1） | — | — | — | — |
| **[4] EfficientNeRF** | **有效采样**：在 coarse 阶段使用 **valid sampling**，fine 阶段使用 **pivotal sampling**；**缓存数据结构** 在测试时加速渲染。 | 1) 采样分布统计 → **显著减少无效点**。<br>2) 场景缓存 → **200 FPS** 渲染速度。 | 训练时间降低 88%；渲染误差略升 < 0.5% | 真实‑世界新视角合成 |  |
| **[30] EfficientFormer** | 通过 **维度一致的纯 Transformer** + **latency‑driven 削减**，实现 **MobileNet‑级速度**（iPhone 12 1.6 ms）且 **ImageNet‑Top1 79.2%**。 | 1) 重新审视 ViT 主干中的 **低效算子**（如大尺度自注意力）。<br>2) **层级剪枝 + 结构重新参数化** 形成 L1‑L7 系列。 | 移动端实测（CoreML） | L1：1.6 ms、Top‑1 79.2%；L7：7 ms、Top‑1 83.3% |
| **[31] Pruning‑as‑Search (PaS)** | 将 **结构化剪枝** 视为 **可微搜索**：在每层加入 **depth‑wise binary convolution** 学习剪枝策略。 | 1) **梯度驱动** 决定每层稀疏度；<br>2) 与 **结构化重参数化** 合并，生成 **VGG‑like、轻量级网络**。 | ImageNet‑1000、实例分割、图像翻译 | Top‑1 提升约 1% 同等速度；在下游任务上亦显著优于基线 |
| **[36] DDQ (Dense Distinct Queries)** | 为 **End‑to‑End 检测** 提出 **Dense Distinct Queries**：把密集先验引回网络、去重后再稀疏化。 | 1) 采用 **密集候选 + 重复剔除**，兼顾召回率与计算效率。<br>2) 只需 **12 epoch** 即可达到 **44.5 AP**（COCO）。 | COCO 检测、实例分割 | 与 DETR 系列相比 **收敛更快、鲁棒性更好** |
| **[32] REVIVE** | 在 **知识驱动 VQA** 中强调 **区域视觉表示**，改进 **OK‑VQA**。 | 1) 对象区域用于 **知识检索** 与 **答案推理** 双阶段。<br>2) 通过 **region‑aware encoder** 增强跨模态匹配。 | OK‑VQA | 准确率 58.0%（+3.6%） |
| **[33] Unveiling Position‑Information Pattern** | 提出 **PPP** 度量用于量化卷积层 **padding** 中的绝对位置编码，批判以往不可靠的度量方法。 | 通过 **新指标** 评估 **PosENet、F‑Conv** 等方案的位置信息泄露程度。 | — | 证实 **PPP** 主要为学习副产物，与 padding 本身关系不大 |
| **[34] Box2Mask** | **弱监督 3D 实例分割**：仅使用 **3D bounding盒**（易标注）训练 **dense mask**。 | 1) **Hough‑Vote‑style** 网络直接预测 bounding‑box 参数；<br>2) 专用 **聚类** 将 box 投票转化为 mask。 | ScanNet、ARKitScenes | mAP@50 达 **97%**（相当于全监督） |
| **[35] SiameseIM** | 融合 **Instance Discrimination** 与 **Masked Image Modeling**，提出 **Siamese Image Modeling**。 | 两支 **Siamese** 网络：在线分支预测 **密集表示**，目标分支生成 **目标表示**；使用 **相对位置** 监督。 | 多任务（ImageNet fine‑tune、COCO、ADE20K） | 在 **Few‑shot / 长尾 / 鲁棒** 场景显著领先 |

**共性**：  
- **高效采样** 与 **结构化稀疏**（EfficientNeRF、PaS、SparseDet）成为提升 **训练/推理速度** 的主流思路。  
- **跨尺度/区域信息**（XBound‑Former、REVIVE、Box2Mask）在提升 **细粒度** 与 **弱标注** 能力时被多次利用。  
- **自监督/对比学习** 与 **生成式预训练**（SiameseIM、VL‑BEiT）继续在 **表示学习** 端取得突破。  

### 2.3 3D 场景表示、检测与点云处理  

| 编号 | 论文 | 任务 | 关键技术 | 实验数据 | 主要成果 |
|------|------|------|-----------|----------|----------|
| **[4] EfficientNeRF** | 新视角合成 | **有效采样 + 场景缓存** | 两套基准（Synthetic / Real） | 训练时间 ↓88%；渲染 200 FPS |
| **[12] SparseDet** | **端到端 3D 检测** | **Learnable 稀疏 proposals + Stacked Transformers** | Waymo, nuScenes | 34.5 FPS，精度与 SOTA 持平 |
| **[38] PETRv2** | **多视角 3D 感知**（检测、BEV 分割、车道） | **Temporal 3D Position Embedding** + **Task‑specific Queries** | nuScenes、Waymo | 三任务均刷新 SOTA；验证了 **Temporal Alignment** 的有效性 |
| **[39] Points2NeRF** | **从点云生成 NeRF** | **Hyper‑network** 将带颜色的点云映射到 NeRF 权重 | ShapeNet、自采点云 | 在未见物体上仍保持高保真度，证明 **条件 NeRF** 的可迁移性 |
| **[34] Box2Mask** | **弱监督 3D 实例分割** | **Bounding‑box 投票 + 聚类** | ScanNet、ARKitScenes | 仅使用 box 标注实现 97% fully‑supervised 性能 |
| **[40] Lossless Compression of Point Cloud Sequences** | **点云序列无损压缩** | **序列优化 CNN**（在 Octree 每层训练）+ **二‑像素组上下文** | MPEG‑PCSR、自建序列 | 编码/解码时延与最新方案持平，压缩率更优 |
| **[41] H‑EMD** | **实例分割（医学/生物）** | **基于概率地图的候选生成 + 层级 EMD 选取** | 多个生物医学 2D+3D 数据集 | 与专用实例分割模型持平或更佳，且为 **后处理** 可插拔 |

**共性**：  
- **稀疏/有效采样** + **Transformer 编码** 成为 **3D 场景感知** 的核心加速手段。  
- **弱监督（Box2Mask）** 与 **跨模态（Points2NeRF）** 展示了 **标注成本** 与 **可迁移性** 之间的平衡。  

### 2.4 噪声建模、低光增强与 ISP‑aware 攻击  

| 编号 | 论文 | 任务 | 方法亮点 | 数据/实验 | 结果 |
|------|------|------|----------|-----------|------|
| **[2] Modeling sRGB Camera Noise with Normalizing
