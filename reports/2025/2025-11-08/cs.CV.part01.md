# 2025-11-08 · cs.CV · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑08 cs.CV 日度研究动态报告**  
（共 50 篇论文，全文基于摘要原文撰写，未做任何捏造或推断）

---

## 一、整体热点概览

| 主题 | 代表性论文 (编号) | 关键技术关键词 |
|------|-------------------|----------------|
| **医学影像与跨模态分割** | 2、3、4、14、20、29、30、32 | Vision‑Language 对齐、系统矩阵 SR、Transformer‑CNN 融合、频率自适应、Diffusion‑Auto‑Encoder、ViT‑Conditioned Diffusion |
| **姿态/动作/符号识别** | 1、33、41、42 | Graph‑GRU、Point‑Pair Features、3D‑Gaussian Splatting、Diffusion‑Transformer（移动端） |
| **高效注意力与稀疏计算** | 6、19、39、45 | Hilbert 曲线局部注意力、DyViT、隐式聚合 Token、CNN‑ViT 混合 |
| **跨模态/视觉‑语言大模型** | 2、8、13、16、21、31、35、38 | 文本驱动跨域对齐、跨层融合适配器、MoEGCL、开放域 3D 场景图、交互‑中心知识蒸馏、运行时安全监控、Self‑Supervised Diffusion VFI |
| **生成模型安全与可控性** | 9、11、18、47、49 | 分类器校准、概念擦除、因果追踪、流动匹配潜空间、AI 奇点数学框架 |
| **低位量化/算力友好** | 6、17、42 | Hilbert‑Guided Local Attention、Q²、移动端 Diffusion Transformer |
| **专用任务（表情、心率、手写等）** | 7、15、22、24、25、28、44、45、46 | Mamba‑out‑based rPPG、Hybrid 梯度直方图、全局多提取网络、Relational Graph rPPG、Unsupervised 多边形匹配、Few‑Shot 多模态异常检测、AI‑Assist for Visually Impaired、运动模糊文本恢复、Disentangled Latent Optimization |
| **数据集/基准** | 10、12、31、40、48 | CPS3D‑Seg、Light‑Field 数据、运行时安全监控综述、Spatio‑Spectral Mutual Learning、实时 Bundle Adjustment |

从数量与深度来看，**医学影像跨模态分割**仍是最大热点；紧随其后的是**高效注意力/稀疏计算**以及**大模型跨模态适配**。在**生成模型安全**与**低位量化**方向出现了显著的交叉——即在保证模型可用性的同时强化安全与算力效率。

---

## 二、重点方向深度剖析

### 2.1 医学影像与跨模态分割  
**共性**：几乎全部工作围绕 **“视觉‑语言/文本语义对齐 + 多尺度/多模态特征融合”** 进行；采用 **Encoder‑Decoder**（Transformer 编码器 + CNN/UNet 解码器）或 **Diffusion** 生成式框架；实验均在 **跨模态（CT↔MRI）**或 **多器官/多任务** 数据集上进行，显著提升了 **Dice / mIoU** 等分割指标。

| 编号 | 任务 | 创新点 | 实验/数据 |
|------|------|--------|-----------|
| 2 | 无监督跨模态医学分割（CT↔MRI） | **Text‑driven Cross‑Semantic Alignment**（文本类描述引导视觉特征）、Vision‑Language Covariance Cosine Loss、Prototype Alignment Module | 心脏、腹部、脑肿瘤跨模态基准，全面超越 SOTA |
| 3 | MPI 系统矩阵超分辨率 | 将 **位置先验（对称性）** 嵌入深度 SR 框架，提供理论分析 | 2D / 3D 系统矩阵 SR 实验，显著提升校准速度 |
| 4 | MACMD 医学分割解码器 | **Multi‑dilated Contextual Attention + Channel Mixer**，层间跳连 + Hierarchical Dilated Convs | 多种 Transformer 编码器，上下文保留 + 计算效率提升 |
| 14 | SAR 去斑 | **频率自适应（Wavelet 分解 + 低频 ODE、 高频 U‑Net+Deformable Conv）** | 合成 & 真实 SAR 数据集，噪声抑制与结构保持均优 |
| 20 | AD‑DAE（Alzheimer 病进程 Diffusion AE） | **条件化 Diffusion Auto‑Encoder**，潜空间子空间控制进展，**无监督** 生成随访影像 | 两个 AD 数据源（结构+功能）验证进展生成与下游分类 |
| 29 | 乳腺 MRI 预筛（Contrast / Non‑Contrast） | **DINOv2‑based Medical Slice Transformer**，四种简化协议的 AUC 对比 | 1847 例内部 + 924 例外部验证，97.5 % 敏感度下 19 %/17 % 特异度 |
| 30 | DiA‑gnostic VLVAE | **Disentangled Alignment‑Constrained Vision‑Language VAE**，Mixture‑of‑Experts disentangle shared & modality‑specific特征，LLaMA‑X 解码 | IU‑Xray、MIMIC‑CXR 上 BLEU@4 超越 SOTA |
| 32 | Breast Ultrasound 双模条件 Diffusion | ViT 编码器 + UNet 生成器 + **Adaptive Conditioning Bridge** + **Topological Denoising Consistency** 损失 | BUSI、BrEaST、BUS‑UCLM 数据集，Dice 0.96‑0.97，结构一致性显著 |
| 33 | SE(3) 上的关节对象姿态追踪（PPF‑Tracker） | **点对特征（PPF）+ SE(3) 不变投票**，融合关节轴约束 | 合成 + 真实数据，展示跨帧鲁棒性 |
| 36 | 分布式医学图像去噪 | 对 NIH Chest‑Xray14 加高斯噪声的 **U‑Net / U‑Net++**，采用 **DDP + AMP** 优化 | PSNR / SSIM 提升，训练时间降低 60 % |
| 38 | 视频帧插值（MiVID） | **Diffusion‑based自监督**，3D U‑Net + Transformer‑style temporal attention，**Cosine Progressive Masking** | UCF101‑7、DAVIS‑7，CPU‑only训练 50 epoch 达到监督基线水平 |

**亮点对比**  
- **文本驱动对齐**（2）在医学 UDA 中首次将 **类描述** 直接映射到视觉特征；  
- **系统矩阵先验**（3）是硬件物理约束与深度学习的结合，属于 **模型‑物理混合** 的新范式；  
- **频率自适应**（14）提出 **神经 ODE** 处理低频，强调 **连续动力学** 而非离散网络；  
- **条件化 Diffusion AE**（20）通过 **潜空间子空间约束** 实现 **无监督** 病程模拟，突破了对长期随访的依赖；  
- **ViT‑Conditioned Diffusion**（32）用 **ACB** 跨尺度融合，首次在超声分割中加入 **拓扑一致性** 正则化。

**趋势**：跨模态 **文本/语言** 语义正逐步成为 **医学图像对齐** 的通用桥梁；**物理先验**（如系统矩阵、频率统计）与 **深度生成模型** 的融合会进一步提升 **可解释性** 与 **校准效率**。

---

### 2.2 姿态、动作、3D 场景感知

| 编号 | 任务 | 创新点 | 实验 |
|------|------|--------|------|
| 1 | 手语识别（骨架） | **Graph‑GRU** 同时捕捉空间图结构与时间依赖 | AUTSL 数据集，高准确率 |
| 33 | 关节物体姿态追踪（SE(3)） | **点对特征 + SE(3) 投票** + 关节轴约束 | 合成 & 真实场景实验 |
| 41 | 实时自由视点视频（StreamSTGS） | **3D Gaussian Splatting + 2D‑图像编码**，自适应码率 | 多基准，PSNR +1 dB，帧体积 170 KB |
| 42 | 移动端文本‑to‑Video（Neodragon） | **DistilT5**、**Asymmetric Decoder Distillation**、块裁剪+步数蒸馏 | 2 s 640×1024，6.7 s 端侧，VBench 81.6 |

**共性**：**跨模态时空建模**（图结构、点云、Gaussian）与 **高效推理**（GRU、GPU‑友好、端侧）并行发展。  
**差异**：1 使用 **骨架图** + **循环网络** 侧重 **离线** 识别；33 采用 **SE(3) Lie‑group** 处理 kinematic 约束；41、42 则把 **渲染/生成** 与 **压缩** 强耦合，关注 **实时流媒体**。

**趋势**：**时空稀疏表示 + 物理约束** 正成为高分辨率 3D/视频实时系统的核心技术；移动端生成模型的 **蒸馏 + 结构裁剪** 方案将推动 AI 在边缘设备的广泛落地。

---

### 2.3 高效注意力与稀疏计算

| 编号 | 方法 | 核心思路 |
|------|------|----------|
| 6 | **Hilbert‑Guided Sparse Local Attention** | 将 tokens 按 Hilbert 曲线重排，提升 block‑sparsity；实现 **Window Attention** 4×、**Slide Attention** 18× 加速 |
| 19 | **CoMA**（Complementary MAE） | **Complementary Masking** 保证每像素均被采样，配合 **DyViT**（动态多窗口自注意力）降低参数/ FLOPs |
| 39 | **Implicit Aggregation for VPR** | 预置 **Learnable Aggregation Tokens**，利用 Transformer 自注意力完成隐式全局聚合；提出插入策略与初始化方法 |
| 45 | **Hybrid CNN‑ViT for Motion‑Blurred Text Restoration** | CNN 编码‑解码保留局部细节，ViT 带来全局长程关联；多损失（MAE、MSE、感知、SSIM） |

**共性**：均通过 **结构改造**（mask、token、窗口）在 **不损失精度** 前提下降低 **计算/显存**。  
**亮点**：  
- **Hilbert‑Guided**（6）把 **空间局部性** 映射到 1‑D 顺序，理论上可与任何 **Block‑Sparse Kernel** 兼容；  
- **CoMA**（19）在 **Mask** 设计上实现 **像素均匀采样**，显著压缩 pre‑training 代价；  
- **Implicit Aggregation**（39）首次证明 **无需显式聚合层** 也能得到强鲁棒全局描述，开启 **Transformer‑Only VPR** 路径。

**趋势**：未来的 **高分辨率视觉** 仍将依赖 **稀疏化、局部重排与自适应 token** 设计，以实现 **端侧/实时** 需求。

---

### 2.4 跨模态 / 视觉‑语言 大模型适配

| 编号 | 应用 | 方法亮点 |
|------|------|----------|
| 2 | 医疗 UDA 分割 | 文本驱动跨语义对齐 + prototype alignment |
| 8 | 手写 AD 筛查 | **CLIP‑based Cross‑Layer Fusion Adapter**（CLFA），多层融合适配器实现 **零/少样本** 推理 |
| 13 | 多视图聚类 | **MoEGCL**：Mixture‑of‑Ego‑Graphs Fusion + Ego‑Graph Contrastive Learning，实现 **样本级** 融合 |
| 16 | 开放域 3D 场景图 | VLM + Retrieval‑Augmented Reasoning，实现 **无固定词表** 3D 关系检测和查询 |
| 21 | 开放词汇场景图生成 | **ACC**：交互‑中心知识注入与转移，双向交互 Prompt + 交互‑引导查询选择 |
| 31 | **Safety Monitoring Survey** | 分类监控输入/内部/输出三大类，系统性梳理运行时安全检测 |
| 35 | VLM 偏见分析 | 对 **FairFace** 上 5 大 VLM 进行 **occupation‑reasoning** 评估，揭示交叉偏见根源 |
| 38 | 自监督视频帧插值（MiVID） | Diffusion + 3D U‑Net + Transformer‑style temporal attention，**无监督** 生成高质量中间帧 |
| 40 | 深度完成（S2ML） | **Spatio‑Spectral Mutual Learning**：空间 + 频域特征相互强化，利用 amplitude/phase 差异进行深度补全 |

**共性**：**文本/语言** 作为 **跨模态桥梁**，配合 **适配器/Prompt
