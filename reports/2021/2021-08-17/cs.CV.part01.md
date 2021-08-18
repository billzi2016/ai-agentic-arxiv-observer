# 2021-08-17 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑17 cs.CV 每日研究动态报告**  
（共 53 篇论文）  

---

## 一、热点方向概览  

| 方向 | 关键词 | 代表性任务/应用 | 关注点 |
|------|--------|----------------|--------|
| **生成式模型 & 风格迁移** | GAN、动态残差块、注意力蒸馏、跨域图像‑图像翻译 | 艺术风格迁移、跨模态图像合成、虚拟试衣 | 可控、任意‑或集合‑风格、训练效率、教师‑学生注意力传递 |
| **上下文感知卷积 & 动态滤波** | CoConv、动态插值、Per‑pixel 动态滤波原子、全局池化中的位置信息 | 图像分类、目标检测、生成任务 | 在保持参数/计算成本的前提下显式编码全局上下文、像素级自适应权重 |
| **跨模态 / 多模态融合** | LiDAR‑Camera 融合、RGB‑LiDAR 融合、Mono‑Color 双摄、视觉‑语言、视觉‑红外 | 3D 语义分割、颜色化、自动驾驶感知、跨模态 Re‑ID | 跨模态特征对齐、时空同步、不同感知域的协同学习 |
| **自监督 / 弱监督学习** | 对比学习、伪标签、自监督深度估计、伪‑注意力、稀疏标签 | 稀有动物识别、全景分割、姿态估计、视频字幕、医学 CT 表征 | 降低标注成本、利用海量未标记数据、跨域鲁棒性 |
| **长尾 / 稀疏/分布偏移** | 分类平衡、记忆采样、均衡损失、分布匹配、上下文子空间 | 长尾检测、目标检测安全性、跨域性能预测、半监督COVID‑19检测 | 通过统计指标或特征子空间实现性能可解释预测、提升尾部类别 |
| **三维感知与重建** | Light Field、稀疏‑密集 SLAM、点云重建、3D姿态转移、非刚性 SfM、3D 目标检测、人体 Avatar | 轻场超分、稠密场景建模、点云细节恢复、3D 交互、动画准备 | 结合 Transformer、空间‑角度关联、稀疏‑密集协同、跨域预训练 |
| **Transformer 与全局建模** | Polygon 分解、轻场 SR、动作质量评估、稠密视频字幕、跨域适应、视觉‑语言、跨模态检索 | 多模态序列预测、全局依赖捕获、视频段落生成 | 自回归 vs 并行、跨模态注意力、全局‑局部互补 |
| **知识蒸馏 & 多任务学习** | 对比蒸馏、语义引导特征模仿、分类‑回归统一、跨域教师‑学生、联合损失 | 目标检测、弱监督检测、体育 jersey 识别、姿态估计 | 同构/异构网络、全金字塔特征、任务协同学习 |
| **安全关键与可靠性** | 网络泛化预测、插件‑P n P 稳定性、异常检测、混合现实光照估计、Deception 检测 | 自动驾驶感知、医学异常、XR光照、法律/医疗社会行为 | 可解释子空间、理论收敛性、无监督判别、跨域鲁棒性 |
| **数据与工具** | KITTI‑CARLA 合成数据集、Active Speakers in the Wild、MOON 多哈希、VisBuddy 辅助系统 | 数据集发布、跨域检索、辅助交互 | 丰富场景覆盖、提升复现与迁移学习能力 |

> **总体趋势**：  
> 1. **多模态与跨域学习** 继续渗透从自动驾驶到医学影像的所有视觉子领域，重点在于 **特征对齐**（几何、语义、时间）与 **轻量化融合**（early/ mid‑level 融合、层次注意力）。  
> 2. **自监督/弱监督** 成为降低标注成本的主流手段，尤其是 **对比学习 + 结构化约束**（如 CLD、MoCo、跨视图几何）在稀有动物、3D 点云、动作质量等任务上取得显著提升。  
> 3. **生成式模型** 从 **单一风格迁移** 向 **多风格 / 跨域风格集合** 进化，**动态残差块** 与 **注意力蒸馏** 成为提升质量与训练效率的关键技术。  
> 4. **Transformer** 在视觉中的适配多样化：从 **轻场角度‑空间双 Transformer**、到 **Polygon 递归解码**，再到 **视频字幕并行解码**，表明全局依赖建模已不再局限于 NLP。  
> 5. **可靠性 & 安全** 研究开始关注 **预测模型在未见域中的性能**（Context Subspace）以及 **PnP 逆问题的稳定性**，为实际部署提供可解释的安全保证。

---

## 二、代表性工作细分

### 1. 生成式模型与艺术风格迁移  
| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **DRB‑GAN** | 动态残差块（Dynamic ResBlock）将风格码注入卷积层，实现 **任意风格** 与 **风格集合** 双向迁移 | ① Style class‑aware attention 产生风格码 ② SW‑LIN 解码器提升局部纹理还原 ③ 条件判别器统一两种迁移模式 | 在 ImageNet‑style、WikiArt 等数据集上 visual quality 超越 SOTA，代码已公开 |
| **CoConv**（Contextual Convolution） | 将 **上下文感知** 直接嵌入卷积，参数/ FLOPs 与标准卷积相当 | 受神经科学启发，引入跨感受野信息，兼容 ResNet、FPN；在 GAN 生成器中提升 CIFAR‑10、CelebA 质量 | 在 ImageNet 分类、MS‑COCO 检测上均取得改进 |
| **Attention Distillation for Multi‑Domain Image‑to‑Image Translation** | 通过 **梯度注意力** 作为教师知识，指导学生网络在 **多域** 图像翻译中学习 | 支持 teacher 与 student 在不同但相似域上训练的 “伪‑注意力” 传播 | 在多域人脸属性迁移、表情合成上得到量化与视觉提升 |
| **MV‑TON**（Memory‑based Video Virtual Try‑On） | 首个 **无需服装模板** 的视频虚拟试衣网络，使用 **记忆模块** 跨帧保持细节 | ① Pose‑对齐 + 区域像素替换 ② 记忆库缓存已生成帧的潜在表示，供后续帧参考 | 在 WHU‑VT‑V 数据集上实现高分辨率、真实感视频生成，优于已有方法 |

### 2. 上下文感知卷积与动态滤波  
| 论文 | 贡献 | 细节 |
|------|------|------|
| **CoConv**（已列） | 引入全局上下文的卷积替代 | 直接替换 3×3 卷积，保持计算预算 |
| **Dynamic Interpolation for Extremely Sparse Light Fields** | 用轻量神经网络学习 **像素自适应插值权重** 替代几何 warp，提升宽基线 LF 重建 | 通过学习权重捕获源‑目标对应关系，配合几何‑空间细化模块，显著提升 PSNR/SSIM |
| **Adaptive Convolutions with Per‑pixel Dynamic Filter Atom** | **原子‑级** 动态滤波器 + 多尺度基底，实现 **每像素自适应卷积**，参数效率高 | 兼容传统卷积等价性，适用于显著变化的图像任务 |
| **Global Pooling, More than Meets the Eye** | 揭示 **全局池化** 藏匿的位置信息，并利用该发现设计 **数据增广** 与 **位置‑感知通道分析** | 对语义分割等任务的鲁棒性提升提供新思路 |

### 3. 多模态融合（LiDAR‑Camera、Mono‑Color、跨光谱）  
| 论文 | 任务 | 方法要点 |
|------|------|----------|
| **LIF‑Seg** | LiDAR‑Camera 融合进行 3D 语义分割 | 早期融合全局图像上下文 + **偏移校正** 解决时空同步误差，显著提升 nuScenes mIoU |
| **Guided Colorization Using Mono‑Color Image Pairs** | 单目‑彩色对的引导上色 | 基于块匹配的 **稠密 scribble** + 异常检测 & 颜色种子生成，解决颜色漂移 |
| **Cross‑Modal Person Re‑ID (VI‑reID)** | 可见‑红外跨域行人检索 | 利用 **密集对应** 消除模态差异，像素级特征对齐提升跨模态辨识度 |
| **RGB‑LiDAR Fusion for Semantic Segmentation (Evaluation)** | 实证评估不同融合层级 | 中层融合（mid‑level）在 SemanticKITTI 上提升 2.7% mIoU，验证多模态互补性 |
| **Indoor Semantic Scene Understanding using Multi‑modality Fusion** | 2D‑3D 融合生成室内语义地图 | 2D 掩码逆投影 + 3D 点云分割，基于对象体积进行融合，BenchBot 环境中表现优于基线 |

### 4. 自监督 / 弱监督学习  
| 论文 | 任务 | 创新点 |
|------|------|--------|
| **Self‑Supervised Pretraining + Controlled Augmentation for Rare Wildlife (UAV)** | 稀有野生动物检测 | MoCo + CLD 对比学习 + 几何增强，10% 训练样本仍实现双倍 Recall |
| **Learning by Aligning: Visible‑Infrared Person Re‑ID**（同上已列） | 跨模态 Re‑ID | 利用 **密集跨模态对应** 进行像素级对齐，提升表现 |
| **Cross‑Image Region Mining with Region Prototypical Network (RPNet)** | Weakly‑supervised语义分割 | 通过 **跨图像原型传播** 扩展激活图覆盖，PASCAL VOC 2012、COCO 达到 SOTA |
| **Panoptic FCN** | 全景分割（全/弱监督） | **点位监督** + **统一 kernel‑generator** 方案，无需 bbox，20 点/实例取得 82% 完全监督性能 |
| **Self‑Supervised 3D Human Pose Estimation with Multiple‑View Geometry** | 3D 人体姿态 | 4‑loss 多视图几何约束，无任何 2D/3D 标注，超越所有自监督基线 |
| **Self‑Supervised Monocular Depth for All‑Day Images** | 单目深度估计（昼夜） | **域分离** 网络，私有 + 不变特征子空间 + GAN 生成夜间图像，Oxford RobotCar 上取得 SOTA |

### 5. 长尾、分布偏移与安全关键  
| 论文 | 场景 | 关键技术 |
|------|------|----------|
| **Exploring Classification Equilibrium in Long‑Tailed Object Detection** | LVIS 长尾检测 | **均值分类分数** 引导 **Equilibrium Loss** 与 **Memory‑augmented Feature Sampling**，尾类 AP 提升 15.6 |
| **Network Generalization Prediction for Safety Critical Tasks** | Pedestrian detection (Faster‑RCNN) | 将网络性能映射到 **Context Subspace**，特征选择实现 5% 以内预测误差，跨数据集（JAAD、Cityscapes）偏差 ≤10% |
| **DRAEM**（Discriminatively Trained Reconstruction Embedding） | 表面缺陷检测 | 将重建与判别联合训练，直接输出异常分割，MVTec 上超越无监督 SOTA，接近全监督 |
| **Instabilities in Plug‑and‑Play (PnP) algorithms** | 逆问题求解 | 揭示 **学习型去噪器** 引入的幻象特征；提出 **混合去噪** 与 **加权融合** 稳定 FISTA‑PnP 与 ADMM‑PnP |
| **Distribution Mismatch in Semi‑supervised Covid
