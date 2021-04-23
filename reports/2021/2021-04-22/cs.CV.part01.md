# 2021-04-22 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑04‑22 计算机视觉（cs.CV）每日研究动态报告**  
*共 54 篇论文（第 1/1 部分），全部基于摘要信息撰写，未加入任何推断或臆造。*

---

## 1. 本日热点概览  

| 热点方向 | 代表性论文数量 | 关键技术关键词 |
|-----------|----------------|----------------|
| 医疗/健康图像分析 | 3 | Colonoscopy Polyp 检测、血液/药片识别、虫害激光中和 |
| 自动驾驶感知与定位 | 9 | SLAM 循环检测、Vehicle Re‑ID、3D 目标检测 (FCOS3D)、车辆运动感知 (VM‑MODNet)、8‑PA 360°姿态、LiDAR BEV 域适应、道路/障碍检测 (Heterogeneous Grid Conv)、运动轨迹预测、Open‑World 跟踪 |
| 域适应 & 无监督学习 | 7 | 夜间语义分割 (DANNet)、Patch‑wise 对比学习、半监督分割 (Consensus Regularisation)、语义不精确标签自监督 (CHILLAX‑plus)、跨域鸟视图 (Cycle‑GAN)、跨域人脸操作 (3D‑Guided)、视觉‑语言跨模态自监督 (VATT) |
| Transformer 与新型网络结构 | 6 | Token‑Labeling、SoT Classification Head、Multiscale Vision Transformers、Network Space Search (NSS)、Heterogeneous Grid Convolution、Equivariant Wavelets |
| 多模态/跨域知识蒸馏 | 3 | Audio‑Visual Compositional Contrastive Learning、3D‑Adversarial Patch、跨域人脸 manipulation |
| 数据集/基准建设 | 5 | Colonoscopy 数据集、冰场定位数据集、Aerial 多场景数据集 (MAI)、H2O 手‑物体交互数据集、TAO‑OW 开放世界跟踪基准 |
| 对抗鲁棒性与安全 | 4 | Crowd‑Counting 对抗补丁 (APAM)、3D‑Adversarial Cloak、Patch‑Shortcuts（黑盒漏洞检测）、GAN 评估中的别名缩放问题 |

---

## 2. 代表性工作细分解读  

### 2.1 医疗与健康图像  
1. **Colonoscopic Polyp Detection and Classification**  
   - 构建了来源多样、经胃肠专家标注的结直肠镜内镜数据集，提供了 **polyp 位置** 与 **分类** 两类标签。  
   - 对比了 **8 种最先进的深度检测模型**，结果表明 CNN 在 CRC（结直肠癌）筛查中的潜力。该数据集可作为后续算法的基准。  

2. **VeriMedi: Pill Identification using Proxy‑based Deep Metric Learning and Exact Solution**  
   - 采用两阶段网络：① **Mask R‑CNN** 进行药片分割；② 使用 **Proxy Anchor Loss** 进行深度度量学习，生成特征向量；随后通过 **Exact Solution** 的全连接层完成药片分类。  
   - 增强的 Proxy 初始化支持 **持续学习**，在新药种加入时无需全量再训练。  

3. **Detect caterpillar, grasshopper, aphid and simulation program for neutralizing them by laser**  
   - 基于 **卷积神经网络** 对害虫（蚜虫、蝗虫、菜蛾）进行检测，随后设计了 5 W 激光枪与实时坐标传输系统，实现对害虫的硬件中和。  

> **趋势**：医疗/农业图像任务正向 **端到端系统** 迁移，从 **高质量标注数据集**（如结直肠镜）到 **嵌入式硬件**（药片 IoT、激光驱虫），强调跨模态（图像+硬件）闭环。

### 2.2 自动驾驶感知与运动理解  
| 论文 | 任务 | 创新点 | 实验/结果亮点 |
|------|------|--------|----------------|
| Self‑optimizing loop sifting and majorization for 3D reconstruction | vSLAM 循环检测 & 优化 | 引入 **Dense Map Posterior (DMP)** 评价循环有用性，无阈值自适应；与传感器类型、回环检测器、优化器无关 | 在公开数据集上超越最新方法 |
| A Strong Baseline for Vehicle Re‑Identification | 跨摄像头车辆 Re‑ID | (1) 真实/合成域差距缩减；(2) 多头注意力网络；(3) 自适应损失权重 | CityFlow 私有集 61.34 % mAP；Veri 基准 87.1 % mAP |
| FCOS3D: Fully Convolutional One‑Stage Monocular 3D Object Detection | 单目 3D 目标检测 | 将 7‑DoF 目标投影至图像，**2D‑3D 属性解耦**；基于 **2D Gaussian Center‑ness** 重新定义 | nuScenes 挑战 1‑st（vision‑only） |
| VM‑MODNet: Vehicle Motion aware Moving Object Detection | 移动目标检测 (基于运动) | 将车辆 6‑DoF 动作转为像素张量 **Vehicle Motion Tensor (VMT)** 供 CNN 使用 | mIoU 提升 5.6 %；KITTI_MoSeg_Extended 达 SOTA；FPS 85 (TitanX) |
| Robust 360‑8PA: Redesigning The Normalized 8‑point Algorithm for 360‑FoV Images | 360° 本质矩阵估计 | **非刚性变换** 将球面相机映射至新空间，实现特征分布均衡；结合 **Gold Standard Method** 与 **RANSAC** 划减 | 位姿误差下降约 20 % |
| Cycle and Semantic Consistent Adversarial Domain Adaptation for Reducing Simulation‑to‑Real Domain Shift in LiDAR Bird's Eye View | LiDAR BEV 域适应 | **CycleGAN + 语义约束** 保留小目标信息；在 KITTI 3D 检测框架上评估 | 优于现有方法，尤其对小目标保持 |
| Maneuver‑based Anchor Trajectory Hypotheses at Roundabouts | 车辆轨迹预测 (圆环交叉口) | 引入 **maneuver‑specific anchor trajectories**，基于 **多模态意图** 产生多模态分布 | RMSE 比最佳基线降低 28 % |
| Opening up Open‑World Tracking (TAO‑OW) | 开放世界多目标跟踪 | 首个 **已标注未知对象** 评估基准；提供评估协议与基线实现 | 为“检测/跟踪未知对象”提供实验平台 |
| H‑Net: Unsupervised Attention‑based Stereo Depth Estimation Leveraging Epipolar Geometry | 无监督双目深度 | **Siamese Auto‑Encoder + Mutual Epipolar Attention**；利用 **optimal transport** 抑制不可见区域 | KITTI2015 / Cityscapes 超越所有同类无监督方法 |

> **趋势**：  
- **多源信息融合**（传感器、运动模型、几何约束）是提升感知鲁棒性的主流手段；  
- **单目/双目 3D 检测** 趋向 **端到端、无先验**（FCOS3D、H‑Net）；  
- **运动/轨迹预测** 开始使用 **原语化的锚点**（Maneuver‑based Anchor）和 **车辆运动张量**（VM‑MODNet）来显式补偿自车位姿变化。  

### 2.3 域适应、无监督与自监督学习  
| 论文 | 方法核心 | 适用场景 | 实验表现 |
|------|----------|----------|----------|
| DANNet: A One‑Stage Domain Adaptation Network for Unsupervised Nighttime Semantic Segmentation | **像素级伪标签 + 重加权** 使用昼夜粗对齐图对；一次性端到端训练，无需夜间标签 | 夜间自动驾驶语义分割 | Dark Zurich、Nighttime Driving 均达 SOTA |
| Token Labeling for Training Better Vision Transformers | 让 **所有 patch token** 参与 **密集标签** 训练，使用机器标注的位置信息 | 提升 ViT 分类、语义分割 | ViT‑26M Top‑1 84.4 % (ImageNet)；150M 达 86.4 % |
| Self‑Supervised Learning from Semantically Imprecise Data (CHILLAX‑plus) | **层级分类器** + **约束式语义外推** 产生伪精细标签，解决根标签无信息问题 | 利用弱标签（“动物”）提升细粒度分类 | 相比原 CHILLAX 提升 0.84‑1.19 % |
| Patch‑wise Contrastive Learning for Domain Adaptation (Seg) | 基于 **Patch‑wise 对比学习** 对齐结构相似的标签块，取代 adversarial 对齐 | 半/无监督语义分割 | 在两大适配任务上统一超越 SOTA；弱标注时仍保持高效 |
| Semantic Consistent Adversarial Domain Adaptation for LiDAR BEV | **CycleGAN + 语义约束** 保持小目标特征 | LiDAR BEV 虚实域差异 | 在 KITTI 3D 检测基准上显著提升 |
| Cross‑Domain and Disentangled Face Manipulation with 3D Guidance | 3DMM 参数 → **StyleGAN2** 潜空间映射 + **跨域适配** | 任意域（绘画、卡通、动物）人脸编辑 | 多属性（姿态、表情、光照）可精细控制，质量领先 |

> **趋势**：  
- **对比学习** 与 **像素/块级伪标签** 正在取代传统的 adversarial 方式，降低训练不稳定性。  
- **跨模态/跨域的 3D 引导** 正在向**任意视觉域** 延伸，突破了 3DMM 只能用于真实人脸的限制。  

### 2.4 Transformer 体系结构创新  
| 论文 | 关键创新 | 受益任务 | 实验结果 |
|------|----------|----------|----------|
| All Tokens Matter: Token Labeling | 将 **所有 token** 用作分类监督，构造 **稠密标签** | 分类、下游密集预测 | 26M ViT Top‑1 84.4 %；150M 达 86.4 % |
| SoT: Delving Deeper into Classification Head for Transformer | 同时使用 **classification token** 与 **高层 word token**；**多头全局交叉协方差池化** + **奇异值幂归一化** | ImageNet、ImageNet‑A、CoLA、RTE 等 | 在所有基准上显著提升 |
| Multiscale Vision Transformers (MViT) | **多尺度通道‑空间金字塔**：早层高分辨率、后层高通道 | 视频动作识别、图像分类 | 在 Kinetics‑400/600/700、Moments、ImageNet 中均创记录 |
| Network Space Search for Pareto‑Efficient Spaces | 将 **搜索目标从单网络** 扩展到 **网络空间**，自动发现 **Elite Spaces**，兼顾 FLOPs、参数等约束 | 为 NAS 提供高效搜索空间 | CIFAR‑100 错误率下降 2.3 %，约 90 % 样本可省 |
| Heterogeneous Grid Convolution | 在卷积层内部 **动态图‑基图**（聚类+方向感知图卷积），实现 **自适应、可控计算** | 语义分割、路网提取、显著目标检测 | 3 项任务中 1 项 FLOPs 降 90 %，路提取达 SOTA |
| Equivariant Wavelets | 引入 **旋转等变** 与 **平移不变** 的小波散射网络 (EqWS)；提供 **旋转角度估计** | 手写字符、彩色图像、天体物理模拟 | 在 EMNIST、CIFAR‑10/100 中表现与 CNN 持平且解释性强 |

> **趋势**：  
- **Token‑Level监督** 与 **多源信息池化** 正在突破传统仅使用 CLS token 的瓶颈。  
- **可变计算图（heterogeneous grid / equivariant wavelet）** 与 **网络空间搜索** 向 **效率‑性能 Pareto** 方向发展，满足嵌入式与大模型共存的需求。  

### 2.5 多模态、跨域知识蒸馏与自监督  
| 论文 | 目标 | 方法 | 结果 |
|------|------|------|------|
| Distilling Audio‑Visual Knowledge by Compositional Contrastive Learning | 将 **音频‑视频‑图像** 跨模态知识迁移 | **组合对比学习**：将三模态嵌入组合后再做对比 | 在 UCF101、ActivityNet、VGGSound 三大基准上显著超过所有已有蒸馏方法 |
| Learning Transferable 3D Adversarial Cloaks for Deep Trained Detectors | 生成 **3D 可转移对抗贴图** 攻击检测器 | 在 **3D 人体网格纹理** 上优化，使用可微渲染映射至 2D | 对多视角、真实场景均保持攻击成功率 |
| KeypointDeformer: Unsupervised 3D Keypoint Discovery for Shape Control | 无监督发现 **3D 关键点** 用于形变 | 将 **latent keypoint 差异** 用于控制形变网络 | 同类关键点在跨实例上保持一致，支持零标注新类别 |

> **趋势**：多模态蒸馏正从单纯对齐转向 **组合式语义桥接**；对抗补丁的**三维化**提升了实物世界攻击的可行性；无监督关键点学习展示了 **几何抽象** 在形状控制中的潜力。

### 2.6 数据集、基准与评测工具  
- **Colonoscopic Polyp 数据集**（[1]）提供了医学级别的标注，为 CRC 早筛 AI 设立标准基准。  
- **冰场定位数据集**（[4]）通过 **ResNet18 回归四点** 与 **Hann 平滑** 解决广播视频的抖动问题。  
- **ELC10**（[13]）利用 **Google Earth Engine** 在 4 天内完成全欧洲 10 m 多光谱+雷达土地覆盖图，精度 90 % 超越传统 CORINE。  
- **H2O**（[33]）提供 **双手+对象 6‑DoF** 标注的 egocentric 数据，首次支持 **全身姿态 + 物体姿态** 联合学习。  
- **MAI**（[34]）的 **多场景航空图像** 数据集配合 **原型记忆网络**，展示了 **少量多场景标注** 的高效学习策略。  
- **TAO‑OW**（[39]）公开 **“任意对象”开放世界跟踪**
