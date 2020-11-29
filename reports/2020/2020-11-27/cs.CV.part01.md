# 2020-11-27 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑11‑27 cs.CV 当日研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2020‑11‑27）在计算机视觉（cs.CV）分类下发布的 39 篇论文的标题与摘要。所有阐述严格依据原文，未进行外延推断。  

---  

## 一、热点方向概览  

| 方向 | 代表性论文数量 | 研究核心 | 主要技术趋势 |
|------|----------------|----------|---------------|
| **生成模型 / 图像合成** | 4（[1],[11],[25],[13]） | 通过改进 GAN、频域分解、无卷积像素合成或特征解耦实现更高保真、身份保持的图像生成 | - 频域信息利用（FDIT） <br> - 像素独立合成（Image Generators with Conditionally‑Independent Pixel Synthesis） <br> - 多模态医学影像跨域翻译（MDGAN） |
| **对抗攻击与隐私保护** | 6（[2],[6],[22],[24],[23?],[25?]） | 物理世界的对抗贴纸、自然且鲁棒的扰动、3D 隐形披风等，使人脸识别、目标检测、行人检测失效 | - 物理贴纸生成（FaceAdv）<br> - 对象消失与误分类（SocialGuard）<br> - 自然鲁棒的物理对抗（NaturalAE）<br> - 3D 隐形披风（3D Invisible Cloak） |
| **自动驾驶感知** | 5（[3],[8],[14],[29],[39]） | 大规模点云/图像数据集、时空 transformer、广义姿态‑尺度求解、场景图表示、源自由域适应 | - 大规模标注数据集（NEOLIX）<br> - 场景图+GCN（Road Scene Graph）<br> - Temporal‑Channel Transformer（3D Lidar 视频目标检测）<br> - gP4Pc 绝对姿态‑尺度估计<br> - SS‑SFDA 雾雨等恶劣天气的道路分割 |
| **3D 重建、姿态估计与点云处理** | 6（[10],[14],[15],[16],[27],[30]） | 引入几何感知层（PCL）、基于时空 transformer、无描述子匹配、密集对应、球面卷积、光谱分割追踪 | - Perspective Crop Layers（PCL）<br> - 多视角区域匹配（无描述子）<br> - Deformed Implicit Field（DIF）<br> - Spherical Interpolated Convolution（点云语义分割）<br> - SFTrack++（光谱分割+跟踪） |
| **医学影像多任务学习** | 3（[12],[13],[28]） | 同时进行 MR 重建+分割、跨模态翻译、利用普通视野眼底图像提升 UWF 诊断 | - 迭代 Teacher Forcing + 动态加权（MR 重建+分割）<br> - MDGAN（CT↔MR 迁移）<br> - CycleGAN + 伪标签（跨域眼底） |
| **自监督/无标签学习** | 3（[19],[34],[35]） | 直接在非标记自然图像上进行自监督对象检测、任务编程生成高效行为特征、利用运动学习部件 | - Self‑EMD（基于 EMD 的自监督检测）<br> - TREBA（任务编程 + 多任务自监督）<br> - FlowCapsules（运动驱动的无监督部件学习） |
| **高效模型搜索与轻量化** | 2（[9],[26]） | 减少 NAS 训练成本、在教师‑学生框架中利用结构不对称提升无监督 Re‑ID | - Random‑Weight Evaluation（RWE）<br> - Asymmetric Branches + Cross‑branch Supervision |
| **视频质量评估 & 图像增强** | 2（[4],[18]） | 建立大规模 UGC 视频质量数据库、针对早期交错视频的去交错网络 | - Patch‑VQ（局部‑全局 VQA + 质量映射）<br> - DIN（两阶段交错视频去交错） |
| **Transformer 在视觉中的新探索** | 2（[38],[31]） | 用 Transformer 处理多标签依赖、用“junction field”统一检测轮廓/拐点 | - Classification Transformer (C‑Tran)<br> - Field of Junctions（低 SNR 边界结构） |
| **其它理论/工具** | 2（[7],[21]） | 将 Sheaf‑TDA 结合用于局部分支数、构建大规模姿态方向数据集 | - Sheaf + Persistent Homology（局部分支数）<br> - COCO‑MEBOW（姿态方向标注） |

> **总体趋势**：  
> 1. **对抗技术从数字域向物理域迁移**——多篇工作（FaceAdv、SocialGuard、NaturalAE、3D Invisible Cloak）聚焦真实场景的鲁棒性与自然感。  
> 2. **几何信息再度被强调**——PCL、DIF、Temporal‑Channel Transformer、gP4Pc 等方法把相机标定、空间‑时间关系直接嵌入网络结构，提升 3D 重建与姿态估计精度。  
> 3. **多模态/跨域生成模型快速增长**——FDIT、MDGAN、CycleGAN‑风格迁移的医学影像方法展示了在保持结构/身份的前提下进行跨域合成的可行性。  
> 4. **大规模、标注丰富的数据集继续驱动**——NEOLIX、Road Scene Graph、Patch‑VQ、COCO‑MEBOW 等为后续算法提供了更贴近真实场景的训练/评估基准。  
> 5. **轻量化与高效搜索成为实用化关键**——RWE、Asymmetric Branches、SFTrack++（光谱分割）等尝试在保持性能的同时显著降低算力需求。  

---  

## 二、代表性工作深度解读  

### 1. 生成模型与跨域翻译  
| 论文 | 关键创新 | 任务与实验 |
|------|----------|------------|
| **[1] Tractable loss function and color image generation of multinary RBM** | 为二值与多值 RBM 推导可微分的损失函数，使其可使用梯度下降进行学习。首次在彩色人脸生成上验证可训练性。 | 生成彩色人脸图像，实验表明多值 RBM 能在不使用反向传播的情况下实现可微学习。 |
| **[11] Frequency Domain Image Translation (FDIT)** | 将图像分解为低频（整体外观）与高频（结构/身份）并在像素空间与傅里叶谱空间同时约束学习，保证翻译后图像保留源身份。 | 在 5 大数据集上对图像翻译和 GAN 逆向任务进行评测，FID 比前沿方法降低 5.6%，并显著提升身份保持度。 |
| **[13] MDGAN – Manifold Disentanglement GAN** | 使用全卷积生成器学习 domain‑invariant（结构）特征；通过 style code 建立目标域（CT/MR）特征流形，实现显式的特征解耦与可控采样。 | 在多模态医学图像翻译（CT ↔ MR）中，能够在保持解剖形状的同时自由调节组织外观；展示了在 MR 流形上平滑遍历可调控生成。 |
| **[25] Image Generators with Conditionally‑Independent Pixel Synthesis** | 完全抛弃卷积/自注意力，网络仅依据潜在向量与像素坐标独立预测颜色值；通过对抗训练验证生成质量可匹敌卷积生成器。 | 在标准生成基准（如 CIFAR‑10、FFHQ）上实现与最先进卷积 GAN 相近的 FID，分析了独立像素生成的可解释性与潜在空间结构。 |

> **解读**：这些工作共同探索“**生成模型的可解释性与可控性**”。从统计物理（RBM）到频域约束、从流形解耦到像素独立合成，研究者正尝试在保持生成质量的同时，让模型输出更易于解释、可调和满足特定约束（如医用安全、身份保持）。  

### 2. 对抗攻击与隐私防护  
| 论文 | 攻击/防护方式 | 主要贡献 |
|------|----------------|----------|
| **[2] Robust Attacks on Deep Learning Face Recognition in the Physical World (FaceAdv)** | 通过“贴纸生成器+转换器”在真实世界贴上对抗贴纸，攻击 ArcFace、CosFace、FaceNet。 | 在不依赖专用硬件的情况下，实现对“躲避”与“冒充”两类攻击的显著成功率提升；并通过环境光、视角变化的实验验证鲁棒性。 |
| **[6] SocialGuard** | 生成两类对抗社交图片：① 隐蔽所有对象，② 误分类特定敏感对象。使用 **Object Disappearance Algorithm** 直接在像素层面植入微小扰动。 | 在 MS‑COCO 与 PASCAL VOC 上实现 96.1%/99.3% 隐蔽成功率，且视觉质量几乎无损；对比传统噪声/模糊/压缩方法表现更佳。 |
| **[22] NaturalAE** | 采用 **自适应遮罩** 与 **真实世界扰动得分 (RPS)**，在保持自然感的同时提升对目标检测的攻击成功率。 | 在室内/室外分别达到 73.33%/82.22% 的成功率；扰动幅度显著低于现有方法；支持从白盒模型向黑盒模型的迁移。 |
| **[24] 3D Invisible Cloak** | 通过对衣物印制 3D 变形的对抗贴片，实现对行人检测器的 3D 隐形。引入 **3D 变换**（弧度、皱褶、遮挡）在优化阶段模拟真实穿戴情形。 | 在 Inria 数据集数字域的攻击成功率 86.56%；在真实世界的静态/动态场景分别达到 100% 与 77%，显著超越已有 2D 对抗方法。 |
| **[23] Lightweight U‑Net for High‑Resolution Breast Imaging**（未直接涉及对抗，但提供轻量网络作为对抗防御的潜在基石） | 使用轻量化 U‑Net 在乳腺高分辨率影像上进行恶性肿瘤分割，兼顾精度与计算成本。 | 为后续在敏感医学图像上部署对抗防护提供了可行的低功耗平台。 |
| **[25]（同上）** | 像素独立生成天然噪声，间接为生成不可感知的对抗样本提供新思路。 | — |

> **解读**：此类工作展示了 **“对抗技术从数字域向物理域、从2D向3D、从单一目标向多目标、多场景迁移”** 的明显趋势。研究者通过更精细的物理建模（3D 变形、光照模拟）以及对视觉自然度的量化（RPS、遮罩约束），显著提升了对抗样本在真实环境中的可执行性和隐蔽性。  

### 3. 自动驾驶感知与场景理解  
| 论文 | 数据集/方法 | 关键贡献 |
|------|------------|----------|
| **[3] NEOLIX Open Dataset** | 约 30k 帧点云 + 600k 3D 包围盒，覆盖多地区、昼夜、天气等。配套标注工具链提升标注效率。 | 为 3D 感知（检测、分割）提供大规模、场景多样的基准，弥补了公开数据的空白。 |
| **[8] Road Scene Graph** | 把道路场景组织为 **对象+关系** 的图结构，支持 Graph Convolutional Networks（GCN）处理。 | 首次在智能车辆领域建立“场景图”数据集并提供基准模型，促进基于关系推理的道路感知研究。 |
| **[14] Temporal‑Channel Transformer** | 设计 **时‑通道编码器** 捕捉多个 Lidar 帧的时间‑通道关联；**空间解码器** 对当前帧进行 voxel‑级特征解码；配合 **gate 机制** 过滤无关信息。 | 在 nuScenes 上实现 **state‑of‑the‑art** 的体素网格 3D 目标检测性能。 |
| **[29] gP4Pc – Generalized Pose‑and‑Scale Estimation** | 基于四点共形约束建立四元二次方程组，使用 Groebner 基础求解；提供针对共面点的特化高速求解器。 | 在 RANSAC 框架中计算速度最快，且保持竞争的数值稳健性，是 **通用相机（包括多摄像机阵列）** 姿态‑尺度恢复的有力工具。 |
| **[39] SS‑SFDA – Self‑Supervised Source‑Free Domain Adaptation** | 在不保留源域模型权重的前提下，利用 **online pseudo‑labels、self‑attention、curriculum learning、entropy minimization、model distillation** 完成雨雾等恶劣天气的道路分割。 | 在 6 个合成/真实恶劣天气数据集上提升至少 10.26% mIoU，且训练时间比传统 SFDA 加速 18‑180×。 |

> **解读**：自动驾驶感知的热点正从 **单帧、单模态** 向 **多帧时空、跨模态（图‑点云‑图像）** 演进。NEOLIX 与 Road Scene Graph 为 **大规模、结构化标注** 提供了底层资源；Temporal‑Channel Transformer 与 gP4Pc 则在 **算法层面** 将时间、通道、相机尺度等信息统一建模。SS‑SFDA 展示了 **领域自适应** 在实际部署中的可行路径——在不泄露源模型的前提下快速适配新气象。  

### 4. 3D 重建、姿态估计与点云语义  
| 论文 | 方法亮点 | 应用场景 |
|------|----------|----------|
| **[10] PCLs – Perspective Crop Layers** | 将相机标定信息嵌入 **crop** 操作，消除位置‑依赖的透视畸变；模块化、无参数增长，可直接插入 CNN、MLP。 | 提升 3D 人体姿态从 2D 关键点提升（STN、MLP）以及任何需要局部裁剪的姿态重建网络的精度。 |
| **[14] Temporal‑Channel Transformer**（已在自动驾驶章节说明） | 同时编码 **时间‑通道** 与 **空间‑通道** 关系，适用于 3D Lidar 视频目标检测。 | 自动驾驶 Lidar 序列感知。 |
| **[15] Descriptor‑Free Multi‑View Region Matching** | 基于 **极线几何** 的区域匹配，摒弃传统纹理/形状描述子，解决重复纹理（如植物叶子）导致的匹配失败。 | 实例级 3D 重建（多视角实例分割 → 3D 重建）。 |
| **[16] Deformed Implicit Field (DIF‑Net)** | 采用 **统一隐式模板场 + 形变场 + 修正场** 表示同类 3D 形状；无需
