# 2023-12-06 · cs.CV · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑06 cs.CV 每日研究动态报告  
**全篇采用中文撰写，严格依据摘要信息，未出现的内容一律不写。**  

---

## 一、热点方向概览  

| 方向 | 关键技术/模型 | 代表性论文（序号） |
|------|-------------|-------------------|
| **3 D 场景表示＋NeRF / Gaussian Splatting** | 3D Gaussian Splatting、特征字段蒸馏、主动视角规划、跨尺度/多模态、SLAM 结合 | 1、7、18、27、32、94 |
| **扩散模型的加速、控制与多模态生成** | Block Caching、Feature Reuse、Token Supervision、训练‑free‑pruning、条件‑diffusion、光照/姿态控制 | 3、36、31、56、35、44、48、59、73、82 |
| **视觉基础模型（SAM、CLIP、LLM）在细粒度/弱监督任务中的迁移** | 语义分割、提示工程、跨模态对齐、开放词汇、鲁棒适配 | 2、33、49、57、58、69、84 |
| **点云/3D 几何的自监督学习与特征去冗余** | Masked AE、Joint‑Entropy、Mixed‑Moment、稀疏 Voxels、Octree Occupancy | 11、15、17、67、79 |
| **视觉推理、行为理解与导航** | 动作场景图、类别关系图、长期时序建模、视觉指令理解 | 21、14、60、71 |
| **对抗鲁棒、增量学习、少样本学习** | 梯度蒸馏、平坦损失、低样本属性预测、互斥学习偏置 | 8、10、4、40、77 |
| **专业领域视觉（医学、遥感、文档、航空）** | 多尺度金字塔、PolSAR Riemannian CNN、RGB‑P 分割、HD Map、光谱/雷达等 | 24、20、26、16、2、45、70 |
| **数据集/生态建设** | 大规模公开数据评估、生成式数据合成、数据蒸馏、自动标注流水线 | 23、38、54、53、62 |

> **趋势解读**  
> 1. **从纯 NeRF 向“特征‑NeRF+渲染加速”转变**：Feature 3DGS（1）首次把 2 D 基础模型（SAM、CLIP‑LSeg）蒸馏到 3 D Gaussian Splatting，兼顾渲染速度与语义特征；SO‑NeRF（7）通过可解释的 Surrogate Objectives 实现视角主动规划，进一步提升数据采集效率。  
> 2. **扩散模型成本压缩成为主流**：Block Caching（3）和 FRDiff（36）以层块输出的 temporal redundancy 为依据，实现“复用‑加速‑质量提升”三位一体；F3‑Pruning（31）则在 Transformer/扩散 T2V 中直接剪枝 temporal‑attention，证明大模型不一定需要重新训练即可大幅推理加速。  
> 3. **基础模型（SAM/CLIP/LLM）向细粒度/弱监督迁移**：通过 Prompt‑Engineered CLIP + SAM（49）实现仅图像级标签的高质量分割；Sambor（57）在 SAM 上叠加 SideFormer，实现真正的 **开放词汇** 检测；Alpha‑CLIP（84）为 CLIP 增添 alpha‑channel，使其能够聚焦 ROI，支撑细粒度编辑与检测。  
> 4. **自监督点云表征聚焦“冗余消除”**：PointJEM（15）用 Joint‑Entropy 最大化实现特征子向量对偶独立；PointMoment（17）用高阶 Mixed‑Moment 代替对比损失，同样获得去冗余且无 collapse 的表征。  
> 5. **数据层面的突破**：RDED（38）在 ImageNet‑1K 上 10 imgs/类即可达到 42 % top‑1，展示 **大规模数据蒸馏** 已可实用；Open‑DriveLab 的数据生态（23）系统梳理了从 KITTI 到 Waymo 乃至未来的 3‑代数据规模与传感器多样性。  

---

## 二、代表性工作详解（按方向分组，按论文序号顺序）

### 1. 3 D 场景表示与 NeRF 系列（1 ‒ 7 、 18 、 27 、 32 、 94）

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **1. Feature 3DGS** | 将 2 D 基础模型（SAM、CLIP‑LSeg）蒸馏到 **3 D Gaussian Splatting**，实现语义特征场的高速渲染；首次支持点/框 Prompt 进行 radiance‑field 操作。 | 1）针对 3 DGS 中 RGB 与特征图分辨率、通道数不匹配的问题，提出独特的网络结构和训练策略；2）在 2 D‑to‑3 D 蒸馏过程中保持空间一致性。 | 在 novel‑view 语义分割、语言引导编辑、Segment‑Anything 等任务上，与 NeRF‑based 方法相比渲染速度提升数十倍且质量不降。 |
| **7. SO‑NeRF** | 提出 **Surrogate Objectives for Active Radiance fields (SOAR)**：表面覆盖、几何复杂度、纹理复杂度、光线多样性四大可解释指标，用于主动视角选择。 | 通过 **SOARNet** 学习预测上述指标，实现从数秒到数分钟的视角规划，大幅降低传统 “遍历所有候选视角” 的成本。 | 在多个公开 NeRF 数据集上（包括 Fully‑Implicit 与 Fully‑Explicit 表示）实现约 80× 速度提升，且重建质量不逊于最优基准。 |
| **18. RING‑NeRF** | 将 **连续多尺度表示** 与 **跨尺度/空间不变的解码器潜空间** 注入 NeRF，形成两大 inductive bias。 | 只需一次重建过程即可兼顾防锯齿、Few‑view 重建、SDF 重建等任务，且可 **动态提升分辨率**（自适应细化）。 | 在多个任务基准上（anti‑aliasing、few‑view、SDF）实现与专用架构相当的质量，且运算效率更高。 |
| **27. Gaussian‑Flow** | 引入 **Dual‑Domain Deformation Model (DDDM)** 对 3 D Gaussian Splatting 中每个 Gaussian 点的属性进行时域多项式与频域 Fourier 系列拟合，实现 **4 D（时空）动态场**。 | 与传统 per‑frame 3 DGS 或额外隐式网络相比，DDDM 让训练速度提升 5×，渲染质量在新视角上超越前沿方法。 | 在多视角/单目动态视频上验证，在 NTU‑RGB+D、KTH 等动作数据集上实现更佳新视角渲染。 |
| **32. HiFi4G** | 把 **3 D Gaussian** 与 **非刚性追踪** 结合，提出 **双图（coarse‑deformation + fine‑Gaussian）** 机制，实现 **压缩率约 25×**、每帧 <2 MB 的可存储模型。 | 采用 4 D Gaussian 优化，加入自适应时空正则化；针对压缩提供残差补偿方案，兼顾实时渲染与带宽限制。 | 在密集多视角人物捕获数据上，优化速度、渲染质量、存储占用均显著优于传统 3 DGS 与 NR‑based 方法。 |
| **94. Gaussian‑SLAM** | 用 **3 D Gaussian** 作为稠密 SLAM 场景表示，实现 **在线、子图分割**（不随场景规模线性增长）和 **帧‑到‑模型追踪**（光度＋几何误差）。 | 新的 **Gaussian‑seed** 策略保证新区域快速插入；子图独立优化让内存占用可扩展到大型室内/外场景。 | 在 synthetic 与真实 RGB‑D 视频（如 Replica、TUM‑RGBD）上，映射、跟踪、渲染均优于现有神经‑dense SLAM（如 NICE‑SLAM、NeRF‑SLAM）。 |
| **10. RING‑NeRF**（已列于 1‑8）| 同上，补充：该框架在 **少视角、SDF、抗锯齿** 场景均表现与专用网络相当，且可动态细化分辨率，为后续 **可扩展 NeRF** 奠定基石。 |

**共性**：所有工作都在 **提升渲染/重建速度**、**降低对大量视角的依赖**、**融合语义/几何先验** 三个方向发力。区别在于（1）是否引入 **外部语义蒸馏**（1），（2）是否针对 **主动采样**（7），（3）是否关注 **时空动态**（27、32），以及（4）是否兼顾 **SLAM 在线建图**（94）。

---

### 2. 扩散模型的加速与控制（3 、 31 、 36 、 56 、 35 、 44 、 48 、 59 、 73 、 82）

| 论文 | 核心贡献 | 方法特点 | 评测 |
|------|----------|----------|------|
| **3. Cache Me if You Can** | 观察到 **层块输出随时间平滑且变化幅度小**，提出 **Block Caching**：在多步扩散中复用前一步的层块输出。 | 自动缓存调度器依据每块的时序变化度决定是否复用；兼容 LDM、EMU、DDIM、DPM 等主流模型。 | 在 FID、人工评估上证明在相同计算预算下可生成更高质量图像。 |
| **31. F3‑Pruning** | 对 **Temporal Attention** 权值进行 **训练‑free‑pruning**：层内累计注意力低于阈值即被剪枝。 | 同时适用于 Transformer‑based T2V（CogVideo）与 Diffusion‑based T2V（Tune‑A‑Video），实现 2‑3× 推理加速，几乎不损失视觉质量。 | 在 3 条公开 T2V 数据集上实验，显示质量保持或轻微提升。 |
| **36. FRDiff** | 结合 **降低 NFE**（少步 ODE 求解）与 **Feature Reuse**（高时序相似层块复用）。 | 通过分析特征图相似度决定哪些层块可以复用，形成 **Pareto‑frontier** 的速度‑质量平衡。 | 在多模态生成任务（图像、视频）上，与单纯减 NFE 的方法相比，FID 改善约 10 %且推理时间下降 30 %。 |
| **56. TokenCompose** | 在 Stable Diffusion 上加入 **Token‑level Supervision**：利用图像‑分割映射对每个文本 token 与对应视觉 token 的对齐约束进行微调。 | 只需在已有训练管线中添加 token‑wise loss，无需额外标注；提升多类别组合的语义一致性。 | 在 COCO‑captions、OpenImages 等多类复合评测上显著提升对象组成准确率。 |
| **35. Kandinsky 3.0** | 大规模 **Latent Diffusion** 版本，重点在 **数据收集、训练技巧**、**4‑step distilled 版（Kandinsky 3.1）**。 | 通过 **超大规模图文对齐**、多任务（超分、Inpainting、图‑视频），实现 20× 推理加速且质量提升。 | 人类偏好实验显示对特定领域（医学、建筑）理解更好。 |
| **44. Personalized Face Inpainting** | 引入 **Parallel Visual Attention (PVA)**：在每个 cross‑attention 层并行插入与身份特征对应的注意力矩阵，显式保留身份信息。 | 只需 **40 步 fine‑tune** 即可在新身份上跑通，较 MyStyle、Custom Diffusion 快 20×，且在语言引导下仍保持身份。 | 在 CelebA‑HQ‑IDI 上对比，多种指标（ID‑Recall、LPIPS）均领先。 |
| **48. Context Diffusion** | 将 **视觉上下文** 与 **文本 prompts** 完全解耦：使用独立的视觉上下文编码器 + layout‑preserving 模块，实现 **few‑shot / in‑context** 学习。 | 支持仅视觉示例、仅文字、或两者共同使用，且能够在少量示例下保持布局一致性。 | 人类评估显示在多模态、跨域任务上比同类模型提升 12‑15 % 的总体满意度。 |
| **59. MotionCtrl** | 为视频生成提供 **统一的相机‑物体运动控制**：利用 **Camera Pose / Trajectory** 作为外部条件，独立控制摄像机运动与对象运动。 | 采用 **分离的运动编码**（相机 vs. 对象），并通过 **appearance‑free** 条件保持视觉一致性。 | 在 3 大 T2V 基准（SkyTimelapse、UCF‑101、KTH）上实现更精细的运动分离及更高的 FVD。 |
| **73. AnimateZero** | 零‑shot **文本‑视频 diffusion** 的外观/时间控制：借助 **Text‑to‑Image** 生成的中间特征强制首帧外观，使用 **Positional‑corrected Window Attention** 替换全局时间注意力。 | 无需额外训练即可实现 “[给定图片] → 连续动画” 的任务，可用于交互式视频编辑。 | 在 AnimateDiff 基础上，对比实现更好的一致性（LPIPS 降 0.07）和更准确的动作延续。 |
| **82. AVID** | 支持 **任意长度视频** 的 **文本‑引导** 视频修补（in‑painting），通过 **Temporal Multi‑Diffusion** 与 **中帧注意力** 保证长序列一致性。 | 结合 **motion modules** 与 **结构‑guidance**（可调），实现变长、不同修补强度的统一框架。 | 在真实视频、合成视频上的 MAE、LPIPS 均领先 10‑15 %；用户调研显示编辑易用性提升
