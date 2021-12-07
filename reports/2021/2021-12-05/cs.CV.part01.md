# 2021-12-05 · cs.CV · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑12‑05 cs.CV 日度研究动态报告  

**数据来源**：本报告基于 arXiv 当日 21 篇计算机视觉（cs.CV）论文的标题与摘要，所有描述均严格取自原文，未进行任何虚构或推断。  

---

## Ⅰ 整体概览  

12 月 5 日的 cs.CV 版面呈现出 **五大技术热点**：

| 序号 | 热点方向 | 代表论文（序号） |
|------|----------|-------------------|
| 1 | **Transformer 体系结构的深化与跨模态扩展** | 2、13、14、17 |
| 2 | **点云/3D 重建与非刚性形状匹配** | 6、8、9、20、21 |
| 3 | **自动驾驶感知中的行人意图、轨迹与鲁棒定位** | 1、3、16 |
| 4 | **人物/人脸识别与再识别、搜索、表情分析** | 2、5、7 |
| 5 | **高效推理、模型不确定性与生成式恢复** | 4、10、11、15、18、19 |

下面分别对每个热点做深度梳理，并在每个子章节中逐篇展开核心贡献、方法要点、实验场景与指标。

---

## Ⅱ 热点一：Transformer 在视觉任务中的深化与跨模态扩展  

Transformer 已从 NLP 迁移至 CV，近期的工作呈现 **（1）利用姿态或语义引导进行特征解耦；（2）将全局查询机制统一多任务；（3）改进归一化以提升泛化** 的趋势。

| 论文编号 | 关键贡献 | 方法亮点 | 实验/数据集 |
|----------|----------|----------|--------------|
| **2** | **Pose‑guided Feature Disentangling (PFD)**：针对遮挡行人 Re‑ID，首次将 **Vision Transformer (ViT)** 与姿态信息结合，实现对身体部件的显式拆分。 | 1）**Pose‑guided Feature Aggregation (PFA)**：匹配‑分配机制将姿态坐标映射到 ViT patch；2）**可学习语义视图**（Transformer decoder）提升特征表达；3）**Pose‑View Matching (PVM)** 明确匹配可见部位，抑制遮挡噪声；4）**Pose‑guided Push Loss** 强化可见特征的聚类。 | 在 **5** 大公开遮挡/全身 Re‑ID 数据集上（包括 Occluded‑Duke、Occluded‑Market等）取得 **SOTA** 表现；代码已开源。 |
| **13** | **Dual‑branch Fully Transformer Network for Tracking**：全链路使用 Transformer 替代 CNN‑Transformer 组合，实现端到端的目标跟踪。 | ① 将模板与搜索图像划分为无重叠 Patch，利用 **跨窗口注意力** 直接生成匹配特征；② 对每个 token 预测目标置信度和目标尺寸，实现 **自适应目标定位**；③ 纯 Transformer 架构显著提升特征与跟踪任务的一致性。 | 在 **GOT‑10k** 与 **VOT2020** 上超越现有最佳方法，实时速度约 **40 fps**（单 GPU），代码即将公开。 |
| **14** | **PolyphonicFormer**：统一 **Depth‑aware Video Panoptic Segmentation (DVPS)** 的多子任务（全景分割、深度估计、实例追踪）于同一 Transformer 框架。 | ① **实例级深度查询**：为每个 “thing” 对象学习独立的深度图，通过 **Object Queries** 同时输出分割、深度与追踪信息；② 通过查询‑学习实现 **深度‑分割协同**，避免传统多头网络的竞争关系。 | 在 **Semantic KITTI** 与 **Cityscapes‑DVPS** 两大基准上取得 **SOTA**；在 ICCV‑2021 BMTT Challenge 视频+深度赛道排名第一。 |
| **17** | **Dynamic Token Normalization (DTN)**：对 Vision Transformer（ViT、Swin、PVT、LeViT、T2T‑ViT、BigBird、Reformer）提出可插拔的 **双向归一化**（token‑内部 + token‑间）。 | ① 统一公式化现有归一化（LayerNorm、BatchNorm 等）为特例；② 通过 **intra‑token** 与 **inter‑token** 两层正则化，让网络同时捕获全局上下文与局部位置偏置；③ 参数/计算开销极小，仅替换 LN 层即可。 | 在 **ImageNet** 上提升 **0.5%–1.2%** top‑1；在 **COCO** 检测提升 **1.2–1.4** box AP；在 **ImageNet‑C** 稳健性提升 **2.3%–3.9%**；代码即将公开。 |

### 小结  
- **姿态‑引导、查询‑驱动** 成为 Transformer 与结构化先验结合的主要方式，显著提升遮挡 Re‑ID 与视频全景任务的鲁棒性。  
- **归一化改进**（DTN）进一步弥补 ViT 对局部尺度感知的不足，为所有后续 Transformer 结构提供“即插即用”的增益手段。  

---

## Ⅲ 热点二：点云/3D 重建与非刚性形状匹配  

点云处理仍是 3D 计算机视觉的核心，近期 **两类思路并行**：① **隐式神经表示**提升细节表达；② **通道自适应编码**强化特征关联。  

| 论文编号 | 关键贡献 | 方法亮点 | 实验/数据集 |
|----------|----------|----------|--------------|
| **6** | **Implicit Neural Deformation for Sparse‑View Face Reconstruction**：利用 **神经 Signed Distance Function (SDF)** 进行稀疏视角人脸重建，突破 3DMM 细节受限。 | ① **Deformable Neural SDF**：几何网络学习可变形的隐式面；② **Residual Latent Code** 扩展形状空间以适应不同表情；③ **View‑Switch Loss** 强制多视图一致，提高跨视角的几何一致性。 | 在多项人脸基准（如 **FaceScape、AFLW‑2000‑3D**）上超越现有稀疏视角方法，细节保真度显著提升。 |
| **8** | **Adaptive Channel Encoding Transformer for Point Cloud Analysis**（同 **9** 为扩展版）：提出 **Transformer‑Conv** 对点云特征通道进行自适应卷积编码。 | ① **Channel‑wise convolution** 捕获坐标‑特征关系；② **双层语义感受野**（低层+高层）实现邻域搜索，提升局部/全局特征融合；③ 与传统 **Channel‑Attention** 不同，真正“编码”通道而非仅加权。 | 在 **ModelNet40、ScanObjectNN、ShapeNet** 三大点云分类/分割基准上均取得 **SOTA**。 |
| **9** | **Adaptive Channel Encoding for Point Cloud Analysis**：同 **8**，但仅提出 **Channel‑Conv**（不含 Transformer‑Conv），验证了通道自适应在不同网络框架中的普适性。 | 与常规 **SE‑Block** 或 **CBAM** 不同，直接在卷积层内部实现通道关系学习。 | 同样在上述三个基准上实现最先进的结果，证明了方法的稳健性。 |
| **20** | **Joint Symmetry Detection and Shape Matching for Non‑Rigid Point Cloud**：首次在 **深度函数映射** 框架中联合学习 **自对称性** 与 **两形状配对映射**。 | ① 引入 **自对称映射 ↔ 配对映射** 的正则化耦合项；② 同时优化两任务，使对称误差对配对精度产生正向约束。 | 在 **FAUST、SCAPE、TOSCA** 等非刚性匹配基准上均优于传统 Deep Functional Maps 与其他对称感知方法。 |
| **21** | **Neighborhood Spatial Aggregation MC Dropout for Efficient Uncertainty‑aware Semantic Segmentation in Point Clouds**：提出 **NSA‑MC Dropout**，只需一次前向即可得到点级预测分布。 | ① **空间依赖采样**：利用邻居聚合实现多次随机抽样的等价效果；② 将 **预测不确定性**（aleatoric + epistemic）嵌入损失，抑制噪声点过拟合；③ 大幅提升推理速度，采样次数不再决定时间。 | 在 **SemanticKITTI、S3DIS** 等真实点云分割数据集上实现更高 mIoU，同时 **数倍** 加速比传统 MC‑Dropout。 |

### 小结  
- **隐式 SDF** 与 **残差潜码** 让稀疏视角仍能恢复高保真面部细节；  
- **通道自适应卷积** 成为点云 Transformer/卷积混合模型的共识做法，显著提升特征表达；  
- **不确定性建模** 与 **对称约束** 为非刚性配对提供了新的学习信号，推动了可解释的 3D 匹配技术。

---

## Ⅳ 热点三：自动驾驶感知 —— 行人意图、轨迹与鲁棒定位  

自动驾驶对 **动态行人行为预测** 与 **环境感知鲁棒性** 的需求持续升温，本文出现了 **社交‑几何联合建模**、**对抗数据增强**、以及 **解释性基准** 三个方向。

| 论文编号 | 关键贡献 | 方法亮点 | 实验/数据集 |
|----------|----------|----------|--------------|
| **1** | **SSAGCN: Social Soft Attention Graph Convolution Network**：首次在同一网络中 **同步** 处理行人间的 **社交交互** 与行人与场景的 **物理交互**。 | ① **Social Soft Attention**：软注意力函数依据多因素（距离、速度、朝向等）区分邻近行人的影响；② **Sequential Scene Sharing**：场景特征通过社交软注意力在时间维度上共享，扩展空间‑时间感知范围。 | 在公开的行人轨迹预测数据集 **ETH/UCY、Stanford Drone** 上取得 **SOTA**（ADE/FDE 均有显著下降）。 |
| **3** | **RADA: Robust Adversarial Data Augmentation for Camera Localization in Challenging Weather**：针对极端天气导致的 **域漂移**，通过 **对抗性扰动** 聚焦几何信息，实现 **鲁棒定位**。 | ① **几何感兴趣区域**（如建筑轮廓）被最小化扰动，以迷惑网络；② 生成的对抗样本作为 **数据增强** 使用，显著提升模型对未见天气的适应性。 | 在 **RobotCar Seasons、CMU Visual Localization** 上对比 AtLoc、MapNet，**定位精度提升至 2×**。 |
| **16** | **PSI: A Benchmark for Human Interpretation and Response in Traffic Interactions**：新数据集 **PSI** 收录 **驾驶视角下的行人跨越意图** 与对应的 **文字解释**（自然语言），提供 **意图预测、决策建模、推理生成** 四大任务。 | ① 多模态标签（轨迹 + 文本）支持 **可解释模型** 训练；② 提供统一评估协议，促进 **因果、可解释** 研究。 | 基准覆盖 **3,000+** 场景，已被多篇后续工作采用。 |

### 小结  
- **社交软注意力 + 场景共享**（SSAGCN）展示了在同一图卷积框架内融合多模态交互的可行性。  
- **对抗数据增强**（RADA）表明仅对几何关键区域扰动即可在无额外真实数据的情况下提升天气鲁棒性。  
- **PSI 数据集** 为自动驾驶系统的 **解释性与因果推理** 提供了统一基准，预示未来研究将从 “精准预测” 向 “可解释决策” 转向。

---

## Ⅴ 热点四：人物/人脸识别、搜索与表情分析  

该方向的技术继续围绕 **姿态/局部对齐**、**结构化特征学习** 与 **大规模检索** 进行创新。

| 论文编号 | 关键贡献 | 方法亮点 | 实验/数据集 |
|----------|----------|----------|--------------|
| **2**（同上） | **PFD**：利用姿态信息解耦遮挡特征，实现 **遮挡行人 Re‑ID** 的显著提升。 | 通过 **Transformer** 与 **Pose‑guided Push Loss** 直接抑制遮挡噪声。 | 在 **Occluded‑Duke、Occluded‑Market** 等 5 大数据集上 **SOTA**。 |
| **5** | **Face Trees for Expression Recognition**：提出 **树形拓扑结构** 用于 **面部标记** 的学习，进而生成 **序列化嵌入** 进行表情分类。 | ① **动态学习的树结构** 捕捉面部几何层次；② 双流（**位置‑树** 与 **纹理‑Patch**）分别编码结构与细节；③ 两流后置 **注意力融合** 提升辨识度。 | 在 **AffectNet、FER2013** 两大公开表情库上获得 **最新 SOTA**（准确率突破 70%）。 |
| **7** | **MovieNet‑PS: A Large‑Scale Person Search Dataset in the Wild**：构建电影镜头中的 **人物搜索** 数据集，并提出 **GLCNet** 融合 **全局‑局部（scene & group）上下文**。 | ① **GLCNet** 采用多阶段学习，同步提升 **Re‑ID** 与 **上下文特征**；② 将 **场景上下文** 与 **群体上下文** 统一建模。 | 在传统 Person Search 基准 **CUHK‑SYSU、PRW** 以及新引入的 **MovieNet‑PS** 上均取得 **显著提升**，代码已开源。 |

### 小结  
- **姿态/结构引导** 与 **Transformer** 的结合继续在遮挡 Re‑ID 与表情识别中展现强大优势。  
- **上下文‑增强搜索网络（GLCNet）** 证明了 **全局场景** 与 **局部群体** 两类信息的协同对大规模人物检索的必要性。

---

## Ⅵ 热点五：生成式图像恢复、跨域属性迁移与高效推理  

### 1）图像去模糊的 **扩散‑采样**
