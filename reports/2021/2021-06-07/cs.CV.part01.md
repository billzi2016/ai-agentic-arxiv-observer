# 2021-06-07 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑06‑07 cs.CV 每日研究动态报告  

**数据来源**：本日报告共收录 arXiv cs.CV 版块（第 1/1 部分，共 59 篇）在当日发布的论文标题与摘要。  
**撰写原则**：全部信息严格依据摘要，未出现的内容绝不推测；专有名词、模型、数据集、方法均保持原文英文形式；面向非专业读者，提供必要的科普解释；信息密度高，结构清晰。

---

## Ⅰ. 当日热点研究方向概览

| 方向 | 代表性论文（编号） | 关注的核心问题 |
|------|-------------------|----------------|
| **视频分析 & 视频实例分割** | 1、2、5、21、36、54 | 事件检索/识别、跨帧特征关联、实例分割、未来帧生成、动作段划分、跨视角视频预测 |
| **Vision Transformer（ViT）系列创新** | 8、28、32、35、37、45 | 引入局部归纳偏置、跨窗口连接、注意力细化、对抗鲁棒性、少样本训练、任务感知主动学习 |
| **单图像去雾 / 图像增强** | 4 | 分类、监督方式、数据集等全景综述 |
| **深度学习驱动的分割与检测** | 6、14、15、16、24、38、53、55 | 文档表征、细粒度正则化、立方体抽象、阈值自适应、 多出口分割、超像素、RGB‑D显著对象检测、弱监督体积分割 |
| **跨域/多目标适配** | 12、13、20 | 多目标结构化协同学习、源自由开放复合适配、单样本一拍跨域检测 |
| **3D 表征、形状抽象与重建** | 7、15、17、18、25、44、47、48、49、50、56、57、59 | 宽基相机姿态、点云抽象、可微泊松重建、点云配准、逆问题正则化、人体重建、GAN 生成太阳图、异常检测、无监督视频分解、动作先验、结构从运动、运动空间 |
| **自监督 / 元学习** | 3、11、19、20、23、33、34、41、51、52 | 图像美学、分辨率可学习、情感依赖图、单样本跨域检测、深度估计、误负样本剔除、局部感知 Transformer、姿态动态学习、OOD 检测、音视频主动说话人检测 |
| **医学影像 & 其他垂直应用** | 10、30、31、58 | 神经纤维瘤分割、仙人掌病害检测、放射治疗剂量预测、证件分类 |
| **安全 / 对抗** | 26、35、40 | 排名系统攻击防御、ViT 对抗鲁棒性、图像到图像翻译的安全性 |
| **工具/平台** | 46、48、45、44 | 视觉模型调试、超分辨率挑战、主动学习框架、人体渲染框架 |

> **总体趋势**：  
> 1. **跨帧/跨模态信息交互**（如 Video Imprint、Inter‑frame Communication Transformers、双流或记忆网络）在视频理解中持续占据中心位置。  
> 2. **ViT 结构改进**呈现多元化路径：引入卷积归纳偏置（ViTAE、Shuffle Transformer）、注意力细化（Refiner）、小数据自监督（Efficient Training of VT）等。  
> 3. **自监督与元学习**被用于突破数据稀缺局限：从图像美学度量、深度估计到跨域检测均呈现“一拍即适”或“少样本即学”特性。  
> 4. **多目标/多域适配**与**源自由**的设想逐渐走向实用化，针对隐私、存储和开放域的需求提供了可行的框架（SF‑OCDA、Multi‑Target DA）。  
> 5. **3D 形状抽象**从离散体素/网格向更轻量、可微分且可解释的表示（如 Shape‑As‑Points、Cuboid abstraction）迁移。  

---

## Ⅱ. 代表性工作详细解读

### 1. 视频分析与实例分割
| 编号 | 论文标题 | 关键贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **1** | **Video Imprint** | 提出统一视频分析框架 **ER3**，核心是 **video imprint**（时空特征张量），支持事件检索、识别、复述三大任务。 | - 特征对齐模块去除跨帧冗余<br>- 基于记忆网络的 **reasoning network** 同时完成类别识别与关键证据定位<br>- 通过注意力高亮 video imprint 区域直接用于复述 | 在现有检索基准上取得更好 mAP；对关键帧、关键区域定位可逆映射 |
| **2** | **Video Instance Segmentation using Inter‑Frame Communication Transformers** | 端到端 **VIS** 解法，显著降低跨帧信息交互的计算/内存开销。 | - **Memory tokens** 作为紧凑的帧间信息桥梁<br>- 只需一次前向即可完成信息交流（无需全局注意力）<br>- 支持近实时（89.4 FPS）与离线（AP 44.6）两种模式 | 在 **YouTube‑VIS 2019** 验证 SOTA，同时保持高帧率 |
| **5** | **Contextual Guided Segmentation Framework for Semi‑supervised Video Instance Segmentation** | 三阶段 **CGS** 框架：预览‑分割‑引导，兼顾人类与非人类实例的多样性。 | - **Instance Re‑Identification Flow** 自动推断实例属性（人类/非、人形/刚体/已知类等）<br>- 人类实例利用 **skeleton‑guided** 分割<br>- 非人类实例依据外观变化采用 **FCN‑synthetic‑training** 或 **instance segmentation**<br>- 最终 **非矩形 ROI** 引导细粒度分割 | 在 **DAVIS Test‑Challenge** 中连续三届排名第 3，分别取得 75.4%、72.4%、78.4% 的全局/相似度/轮廓分数 |
| **21** | **Efficient training for future video generation based on hierarchical disentangled representation of latent variables** | 两阶段训练降低未来视频生成的显存/计算需求。 | - 先 **图像重建** 学习 **层次化潜变量**（背景‑前景‑时变/时不变）<br>- 再 **潜变量预测** 生成未来序列<br>- 通过层次分解实现 **低维压缩** | 在复杂数据集上实现高质量预测，训练成本显著低于传统方法 |
| **36** | **Unsupervised Action Segmentation for Instructional Videos** | 采用 **顺序自回归模型** 实现对教学视频中原子动作的无监督分割。 | - 学习动作之间的 **时序关系**<br>- 自动自标记（self‑labeling） | 在多种教学视频数据上验证，可在缺乏标注的场景中自动发现动作结构 |
| **54** | **Novel View Video Prediction Using a Dual Representation** | 仅利用 RGB 帧预测 **新视角视频**（最大 45°），不依赖任何先验。 | - **双表示**：视点‑依赖 + 全局共享特征<br>- 对比 SOTA 方案实现 **SSIM +26.1%、PSNR +13.6%、FVD +60%** 的提升 | 在 **NTU‑RGB+D** 与 **CMU Panoptic** 数据集上实验验证 |

### 2. Vision Transformer（ViT）系列创新
| 编号 | 论文标题 | 关键贡献 | 方法亮点 |
|------|----------|----------|----------|
| **8** | **ViTAE: Vision Transformer Advanced by Exploring Intrinsic Inductive Bias** | 将 **卷积的局部/尺度归纳偏置** 融入 ViT，实现 **多尺度金字塔** 与 **并行卷积块**，显著提升尺度不变性与局部特征学习。 |
| **28** | **Shuffle Transformer** | 通过 **空间 shuffle** 与 **深度可分离卷积** 重新连接非重叠的局部窗口，代码改动仅两行，实现跨窗口信息流动，兼具效率与性能。 |
| **32** | **Refiner: Refining Self‑attention for Vision Transformers** | **Attention expansion** 与 **卷积增强** 双管齐下，提高注意力图的多样性与局部表达，提升 ViT 在 ImageNet 的 **Top‑1 86%**（仅 81 M 参数）。 |
| **35** | **Reveal of Vision Transformers Robustness against Adversarial Attacks** | 系统评估 **ViT / hybrid‑ViT** 在 **Lp‑攻击、EOT、预处理防御** 下的鲁棒性，发现 ViT 在多数情况下比 CNN 更抗攻击。 |
| **37** | **Efficient Training of Visual Transformers with Small Datasets** | 提出 **自监督任务**（空间关系预测）辅助训练，使 VT 在数据稀缺场景下显著提升精度，可直接插件到任意 VT 架构。 |
| **45** | **Visual Transformer for Task‑aware Active Learning** | 将 **ViT** 用作主动学习的 **采样器**，通过非局部关联度评估未标样本重要性，实现 **任务感知** 的联合训练，显著提升 CIFAR‑10/100、Pascal VOC 等基准的标注效率。 |

> **趋势解读**：ViT 正在从“仅依赖大规模预训练”向“通过结构 inductive bias、跨窗口交互、注意力细化、少样本自监督”等方向演进，以降低对海量标注数据的依赖并提升鲁棒性。

### 3. 单图像去雾（Dehazing）综述
| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **4** | **A Comprehensive Survey and Taxonomy on Single Image Dehazing Based on Deep Learning** | 对 **监督 / 半监督 / 无监督** 三大类方法进行全景梳理，系统化归纳 **物理模型、数据集、网络模块、损失、评估**；提供 **GitHub** 汇总资源，并指出未解决的挑战（如真实雾图缺乏、跨场景泛化等）。 |

### 4. 分割、检测与正则化技术
| 编号 | 论文标题 | 关注任务 | 创新点 |
|------|----------|----------|-------|
| **6** | **SelfDoc: Self‑Supervised Document Representation Learning** | 文档图像理解 | - **块级** 多模态（位置、文字、视觉）建模<br>- **跨模态注意力** 自动加权语言/视觉<br>- 较少的无标签文档即可实现下游任务的 SOTA |
| **14** | **Channel DropBlock** | 细粒度视觉分类（FGVC） | - **随机遮蔽关联通道**，破坏通道共适应，提高特征多样性 |
| **15** | **Unsupervised Learning for Cuboid Shape Abstraction via Joint Segmentation from Point Clouds** | 3D 形状抽象 | - **VAE** 生成 **参数化立方体**<br>- 与 **点‑立方体分配** 同步学习，四种自监督损失保证几何相似与紧凑性 |
| **16** | **supervised adaptive threshold network for instance segmentation** | 实例分割 | - 在 **Mask RCNN** 基础上加入 **层级自适应阈值网络** 与 **自适应特征池**，提升二值化质量与特征传递效率 |
| **24** | **Multi‑Exit Semantic Segmentation Networks** | 语义分割（实时/多平台） | - 将 **早期退出** 机制系统化，提供 **两阶段训练** 与 **可搜索的退出策略**，实现 **2.83×** 延迟提升或 **+5.33%** 精度提升 |
| **38** | **HERS Superpixels: Deep Affinity Learning for Hierarchical Entropy Rate Segmentation** | 超像素分割 | - **Deep Affinity Learning (DAL)** 学习像素对相似度<br>- **Hierarchical Entropy Rate Segmentation (HERS)** 基于 affinity 快速生成任意数量超像素 |
| **53** | **Progressive Multi‑scale Fusion Network for RGB‑D Salient Object Detection** | RGB‑D 显著目标检测 | - **Progressive multi‑scale 融合** + **Mask‑guided Feature Aggregation** 与 **Refinement**，显著抑制错误深度带来的噪声 |
| **55** | **Weakly Supervised Volumetric Image Segmentation with Deformed Templates** | 3D 医学体积分割（弱标注） | - 只需稀疏 3D 表面点，**模板变形** 生成粗分割，进而训练细粒度网络 |

### 5. 跨域 / 多目标适配
| 编号 | 论文标题 | 目标 | 方法要点 |
|------|----------|------|----------|
| **12** | **Multi‑Target Domain Adaptation with Collaborative Consistency Learning** | 同时适配 **多个目标域** | - 为每个源‑目标对训练 **专家模型**<br>- 通过 **桥接模块** 促进目标域间协同<br>- **学生模型** 同时模仿各专家并正则权重一致性 |
| **13** | **Source‑Free Open Compound Domain Adaptation in Semantic Segmentation** | **源模型只能保留**，面对 **多目标 + 开放域** | - 两阶段：① **通用源模型预训练** + **Cross‑Patch Style Swap (CPSS)** 生成多样化特征<br>- ② **自监督目标适配**，CPSS 同时降低伪标签噪声 |
| **20** | **Self‑Supervision & Meta‑Learning for One‑Shot Unsupervised Cross‑Domain Detection** | **仅一张目标样本** 的跨域检测 | - **自监督分支** 进行 **单样本跨域元学习**，测试时迭代解决该样本的自监督任务，实现“一拍即适”检测 |
| **51** | **Shifting Transformation Learning for Out‑of‑Distribution Detection** | OOD 检测 | - 自动从 **训练集** 学习 **多种平移变换**，无需 OOD 样本<br>- 动态调节变换对表示学习的影响，实现 SOTA OOD 检测 |

### 6. 3D 表征、形状与重建
| 编号 | 论文标题 | 任务 | 创新 |
|------|----------|------|------|
| **7** | **Wide‑Baseline Relative Camera Pose Estimation with Directional Learning** | 宽基相机姿态（大位移、遮挡） | - 通过 **离散分布** 表示 **5D 相对姿态**（旋转 + 平移方向），使用 **方向向量** 参数化，使学习更稳健，误差下降约 50% |
| **17** | **Shape As Points: A Differentiable Poisson Solver** | 将 **点云** 与 **网格** 通过 **可微泊松重建** 桥接 | - **GPU 加速** 求解指示函数<br>- 相比隐式网络推理快 10×，生成 **拓扑无关、闭合的流形** |
| **18** | **FINet: Dual Branches Feature Interaction for Partial‑to‑Partial Point Cloud Registration** | 部分点云配准 | - **特征交互模块** 在特征提取阶段强化源‑参照关联<br>- **双分支** 分离旋转/平移特征，配合 **Transformation
