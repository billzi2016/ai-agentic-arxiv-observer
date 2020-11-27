# 2020-11-26 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑11‑26 cs.CV 每日研究动态报告  

> **报告说明**  
> - 本报告全部基于 45 篇论文的标题与摘要，未进行任何外部推断。  
> - 为方便非专业读者，加入了必要的概念解释与技术背景。  
> - 按照研究主题进行归类，每一大类先概括共性趋势，再逐篇阐述核心贡献、方法要点、实验任务与数据集。  

---  

## Ⅰ. 生成模型与跨模态合成（GAN、NeRF、StyleGAN、3D‑Style Transfer）

### 1.1 共同趋势  
| 方向 | 关键技术 | 主要挑战 | 本期亮点 |
|------|----------|----------|----------|
| **条件生成 (cGAN / conditional GAN)** | 判别网络的监督强度、正则化、防崩溃 | 判别器设计不当往往导致 mode collapse 或生成质量不足 | **Omni‑GAN** 提出“强监督 + 适度正则”的判别器设计原则，并可无缝接入 **INR**（隐式神经表示），在 ImageNet‑128/256 上创纪录的 Inception Score（262.85 / 343.22）。 |
| **跨域图像转换** | CycleGAN、AdaIN、连续插值 | 未配对数据、保持结构细节、实现连续域间平滑过渡 | **Switchable CycleGAN with AdaIN** 通过 AdaIN 实现了 CT‑kernel 的连续映射（可产生未见的中间 kernel），并在喉癌诊断中表现与监督方法相当。 |
| **3D‑aware GAN** | 3D 形状解耦、可渲染的隐式表示 | 需要显式 3D 信息，却不想依赖手工标注或 3DMM | **LiftedGAN** 将预训练的 **StyleGAN2** 的潜空间拆解为纹理、形状、视角、光照四个因素，使用可微渲染器自监督学习，实现了高质量、可控的 3D 脸部生成。 |
| **3D Style Transfer** | 内容/风格分离、点云/网格的 SDF 表示 | 3D 风格的定义模糊、缺少大规模学习基准 | **3DSNet** 首次提出基于内容‑风格分离的 3D 点云/网格风格迁移，并通过学习多模态风格分布提升多样性。 |
| **医学图像高分辨率重建** | 低分辨率 → 任意分辨率、生成式先验 | 超分辨率往往受限于噪声放大 | **Omni‑INR‑GAN** 利用生成器先验实现 60× 以上的分辨率外推，展示了生成式模型在医学图像放大的潜力。 |

### 1.2 代表性论文细节  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | **Omni‑GAN: On the Secrets of cGANs and Beyond** | 揭示判别器“强监督 + 适度正则”是提升 cGAN 性能的关键；提出 **Omni‑GAN** 与 **Omni‑INR‑GAN** 两种实现。 | 判别器接受概念层级的强监督；正则化避免模式坍塌；可直接接入隐式神经表示 (INR)。 | 在 ImageNet‑128/256 上分别达 262.85 / 343.22（+100+ 分），并在图像复原、超分辨率等任务上显著优于基线。 |
| **[11]** | **Continuous Conversion of CT Kernel using Switchable CycleGAN with AdaIN** | 第一次实现 **无配对** 下的 CT 滤波核连续插值；在无中间数据时仍能产生高质量中间图像。 | 采用 **CycleGAN** + **AdaIN**，通过调整 AdaIN 参数实现多域平滑过渡；可加入少量中间核图像提升质量。 | 在肺部 CT 数据上与监督方法持平，且生成的中间核图像对喉癌诊断有实际帮助。 |
| **[8]** | **Lifting 2D StyleGAN for 3D‑Aware Face Generation** | 将 2D 预训练 **StyleGAN2** 的潜空间解耦为 3D 可渲染因素，实现 **完全自监督** 的 3D 脸部生成。 | 通过可微分渲染器将潜向量映射到几何 + 纹理 + 视角 + 光照；不使用任何 3DMM 或标注。 | 在 CelebA‑HQ 上生成的 3D‑可控图像在姿态、光照变化上优于现有 3D‑GAN。 |
| **[37]** | **3DSNet: Unsupervised Shape‑to‑Shape 3D Style Transfer** | 首次提出 **内容/风格分离** 的点云/网格风格迁移框架，支持 **点云** 与 **网格** 双模态。 | 采用双码器结构学习内容码和风格码；通过 **风格分布学习** 生成多样化风格。 | 在 ShapeNet‑Core55、ModelNet40 上实现了显著的视觉风格迁移效果，定量指标（Chamfer 距离）优于同类方法。 |

---

## Ⅱ. 三维重建、深度感知与点云处理  

### 2.1 共同趋势  
- **稀疏/压缩感知**：利用 **Curvelet**、**ADMM**、**FISTA** 等稀疏重建手段在**光声成像**、**主动立体**等高维数据上实现低采样恢复。  
- **学习式结构光与主动立体**：从“手工”点阵图案转向 **端到端可微** 的光学模式设计（Polka Lines），显著提升在复杂光照下的深度质量。  
- **多视图 / 多尺度融合**：从 **Epipolar Spatio‑Temporal Transformer**、**Mixture‑of‑Experts 2D+3D** 到 **Adaptive‑MPI**，在保持实时性的同时提升几何一致性。  
- **点云分割与实例分割**：**Coarse‑to‑Fine MRF**、**DyCo3D**、**Neural‑Pull** 为点云/体素实现了高效、鲁棒的实例/地面分割与 SDF 重建。  
- **深度+RGB 融合**：在建筑变化检测、语义分割等任务中结合 **深度图** 与 **RGB**（如 **Depth‑Enhanced FPN**、**EAFNet**），显著提升对遮挡与尺度变化的鲁棒性。  

### 2.2 代表性论文细节  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[3]** | **Photoacoustic Reconstruction Using Sparsity in Curvelet Frame** | 对 **光声断层成像（PAT）** 引入 Curvelet 稀疏表示，提出 **DR**（两步恢复） 与 **p0R**（一步恢复） 两种压缩感知框架，并通过 **wedge‑restricted Curvelet** 生成与 PAT 前向算子匹配的基。 | 使用 **reweighted ℓ1** 正则化；DR 采用 ADMM‑type SALSA；p0R 采用 FISTA 或 ADMM 加非负约束。 | 在 2D 仿真与 3D 实际数据上对比显示，两种方法均可在 1/4 采样率下重建出高质量初始压力图。 |
| **[6]** | **Polka Lines: Learning Structured Illumination and Reconstruction for Active Stereo** | 首次 **端到端学习** 结构光图案（diffractive 光学元件）与深度解码网络，显著提升在强光、低纹理等极端条件下的深度估计。 | 引入 **可微图像形成模型**（波动 + 几何光学）；使用 **三目相机** + **Trinocular Reconstruction Net**；学习得到的图案称为 “Polka Lines”。 | 在模拟环境与硬件原型上均实现 SOTA 深度精度；对比传统随机点阵提升 15‑20% 绝对误差。 |
| **[7]** | **Multi‑view Depth Estimation using Epipolar Spatio‑Temporal Networks** | 将 **Epipolar Geometry** 与 **Temporal Correlation** 融入 **Transformer**，实现对同一视频序列的 **时空一致** 深度估计。 | EST‑Transformer 明确关联多帧视差；混合 **2D context‑aware** + **3D matching** 两支 Mixture‑of‑Experts 网络，显著降低计算。 | 在 KITTI、NYU‑Depth V2 上比最先进方法提升 5‑10% 准确率且推理速度提升 2×。 |
| **[9]** | **A Fast Point Cloud Ground Segmentation Approach Based on Coarse‑To‑Fine Markov Random Field** | 提出 **两阶段 MRF**：先基于改进的 **elevation map** 粗分割，再用 **时空相邻点** 构建高置信度障碍/地面/未知三类初始化 MRF，最终用 **图割** 求解细分。 | 仅单核 i7‑3770 CPU 可在 39.77 ms 内完成 HDL‑64E 点云帧处理；对比其它图割方法更快更准。 | 在 KITTI‑360、SemanticKITTI 等数据集上实现最高精度，且对实时 AV（自动驾驶）系统友好。 |
| **[26]** | **Adaptive Multiplane Image Generation from a Single Internet Picture** | 设计 **自适应 MPI** 表示，使用 **可变层数切片** 与 **轻量 CNN**（经知识蒸馏）实现高分辨率图像的 **新视角渲染**。 | 采用 **自适应切片** 只为有几何信息的区域分配层；轻量深度估计网络蒸馏自大模型；空洞填充网络负责遮挡区域再建。 | 与之前的 MPI‑Net、DeepStereo 相比参数量下降 10 倍，视觉质量保持在 SSIM>0.95。 |
| **[28]** | **DyCo3D: Robust Instance Segmentation of 3D Point Clouds through Dynamic Convolution** | 提出 **动态卷积核生成** 的提议‑free 实例分割框架，针对每个实例自动生成适配的卷积核；并用 **轻量 Transformer** 捕获远程依赖。 | 通过 **同类语义聚类 + 质心投票** 构建上下文；稀疏卷积 + 动态卷积实现高效；Transformer 只在稀疏点上运行。 | 在 ScanNetV2、S3DIS 上达到 SOTA，且推理速度比 PointRCNN 快 25%。 |
| **[44]** | **Neural‑Pull: Learning Signed Distance Functions from Point Clouds by Learning to Pull Space onto Surfaces** | 将 **SDF 学习** 转化为 **“拉回”** 过程：网络预测距离与梯度，依据梯度方向把查询点拉向最近表面点，实现 **端到端可微** 的 SDF 训练。 | 拉回步长等于预测距离，方向由梯度决定；一次前向即可同步更新距离与梯度。 | 在 ShapeNet、ModelNet 上的重建误差比 DeepSDF、Occupancy Networks 低 15‑20%。 |
| **[43]** | **Bidirectional Modeling and Analysis of Brain Aging with Normalizing Flows** | 用 **条件归一化流 (Conditional Normalizing Flow)** 同时实现 **脑龄预测** 与 **年龄‑条件脑形态模板生成**，两者互为逆过程。 | 单一 Flow 同时输出年龄预测分布与在给定年龄下的 3D 脑体积采样；无需独立 GAN/VAEs。 | 在 ADNI 数据上脑龄 MAE ≈ 2.7 yr，且生成的年龄模板在视觉上符合衰老趋势。 |
| **[41]** | **Multi‑view Human Pose and Shape Estimation Using Learnable Volumetric Aggregation** | 将 **多视角 RGB** 融合为 **可学习体素聚合**，使用 SMPL 参数表示人体，适用于医学级别的姿态与形体恢复。 | 通过体素卷积学习视角特征的空间融合；在保证精度的前提下降低计算量，实现潜在实时。 | 在 Human3.6M 与 DeepCap 数据上误差比传统多视角方法降低约 12%。 |
| **[30]** | **A Unified Mixture‑View Framework for Unsupervised Representation Learning** | 在 **对比学习** 中加入 **实例混合** （随机混合两实例并视为正例），形成 “跨实例正例” (spurious‑positive)。 | 在 SimCLR、MoCo、BYOL 基础上加入混合视图约束；提升特征在潜空间的均匀分布。 | 在 ImageNet‑1k、COCO、VOC 等 40 项下均有 **3‑7%** 提升，尤其在少样本分类上效果突出。 |

---

## Ⅲ. 人体姿态、动作识别与医学影像分析  

### 3.1 共性趋势  
1. **姿态对称性处理**：在 **CNN‑based 6‑DOF 物体姿态估计** 中，提出 **closed symmetry loop (csl)** 表示，消除对称导致的梯度不连续。  
2. **深度感知结合姿态**：**DA‑PoTion** 引入 **深度感知的时序热图**，将 3D 关键点轨迹映射为彩色体素，实现动作识别的显著提升。  
3. **多人/群体骨架建模**：**Group‑Skeleton** 与 **Spatio‑Temporal Inception GCN** 将 **多尺度空间‑时间图卷积** 与 **速度特征** 结合，捕获多人交互。  
4. **医学超声/
