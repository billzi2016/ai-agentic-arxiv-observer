# 2024-11-19 · cs.CV · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑19 cs.CV 研究动态报告**  
（共 71 篇论文，按主题聚合，力求完整呈现每篇工作的核心贡献、方法亮点、实验场景与评测结果）

---

## 一、热点概览

| 方向 | 代表性工作 | 关键技术 | 主要实验/数据集 | 亮点 |
|------|-----------|----------|------------------|------|
| **Few‑Shot / 自监督学习** | Self‑Supervised Learning in Deep Networks (ResNet‑101)；Prototype Optimization with Neural ODE；KDC‑MAE；Constant Rate Scheduling（扩散噪声调度） | 自监督预训练 → 少样本微调；原型元学习 + Neural ODE；对比+掩码+KD 融合；噪声调度常率保持 | Mini‑ImageNet、OpenOccupancy、LSUN Horse、多个基准 | 通过自监督提升 95.12% ACC；原型优化显著降低梯度偏差；统一调度提升 2.03 FID；为少样本学习提供新范式 |
| **3D 高效表示与编辑** | 3D Gaussian Splatting 系列（Sketch‑guided Cage‑based Deformation、PR‑ENDO、Beyond Gaussians、Mini‑Splatting2、Gradient‑Weighted Feature Back‑Projection） | cage‑based 形变 + Neural Jacobian Fields；物理‑可重光照；线性核取代 Gaussian；结构‑感知分布；特征逆投影 | 多种 3DGS 基准、Synthetic/Real 动态场景、Endoscopy、Waymo/Occ‑3D | 实时编辑（草图、物理光照）+ 30% FPS 提升；细节保留更锐利；显著降低模型规模 |
| **自动驾驶/3D 场景感知** | REO（Calibration‑free Spatial Transformation）<br>GaussianPretrain<br>DGTR（Distributed Gaussian Turbo‑Reconstruction）<br>STREAM（稀疏几何 State‑Space） | 基于 vanilla attention 的无标定投影；统一几何+纹理预训练；区域划分‑分布式高斯重建；显式几何‑状态空间 O(N) 交互 | OpenOccupancy、Occ3D‑nuScenes、SemanticKITTI、CV‑Cities、ModelNet40、ScanObjectNN、DVS128 | REO 19.8× 加速、+1.1 Geometry‑IoU；GaussianPretrain 7.05% NDS 提升；DGTR 分布式采集分钟级完成大场景重建 |
| **扩散模型新范式** | Constant Rate Scheduling<br>Diffusion Product Quantization<br>Input‑Adaptive Generative Dynamics<br>Frequency‑Aware Guidance for Blind Restoration<br>P²‑LLM（LLM‑驱动无损压缩）<br>PoM（Polynomial Mixer） | 统一噪声率、产品量化、输入自适应轨迹、频域导向、像素‑级 LLM 预测、线性复杂度 Mixer | LSUN Horse、ImageNet、多个低级视觉任务、标准图像压缩基准 | 2.03 FID 领先；1‑bit 量化 24× 体积缩减；采样步数自适应降低 30%+；显著提升盲恢复 PSNR、压缩率 |
| **医学视觉‑语言 / 医疗分割** | Survey of Medical Vision‑and‑Language<br>CCIS‑Diff（可控结肠镜图像合成）<br>SAM‑驱动伪标签 (SAM Carries the Burden)<br>DiM（基于 f‑divergence 的 Sharpness‑aware 优化）<br>Med‑2E3（3D 医学 MLLM）<br>IMed‑361M（交互式医学分割大数据集） | 跨模态特征融合、文本‑条件扩散、SAM prompt‑增强、f‑divergence 正则化、3D‑2D 双编码、交互式标注自动生成 | 多模态医学报告、OpenColon、骨骼/牙齿、SemanticKITTI、3D 医学公开数据集 | 95.8%+ 生成质量；Dice 从 74.29% → 84.17%；f‑divergence 提升跨域稳健性；361M 交互掩码成为首个 10⁸ 规模医学 IMIS 基准 |
| **大模型（LLM / VLM）与多模态** | DynFocus（视频记忆压缩）<br>Timeline Assembler（指令式视觉时间线编辑）<br>CATCH（LVLM 幻觉抑制）<br>Joint Vision‑Language Social Bias Removal<br>From Text to Pose to Image（姿态‑到‑图像控制）<br>VILA‑M3（医学专家知识注入）<br>RadPhi‑3（小型放射学 LLM） | 动态事件原型选取、跨模态记忆削减、对比解码、双向去偏、姿态生成 + 采样、专家模型微调、Phi‑3 微调 | AI City Challenge、LLM‑4o 基准、CLIP Bias Benchmarks、Human Pose 数据集、Radiology 报告 | 多模态记忆降低 65% GPU，驾驶行为定位第 6；CATCH 在 VQA‑Hallucination 上显著下降；VILA‑M3 在医学 VLM 上提升 9% SOTA |
| **数据与知识蒸馏** | What Makes a Good Dataset for Knowledge Distillation?<br>Data‑to‑Model Distillation (D2M)<br>Knowledge‑Distilled Contrastive MAE (KDC‑MAE)<br>Adversarial‑Robustness‑Guided Graph Pruning | 多源数据评估标准、生成式蒸馏、对比+KD 融合、对抗鲁棒图剪枝 | CIFAR‑10、ImageNet‑1K、多尺度图任务 | 发现非域内伪数据亦可有效蒸馏；D2M 支持任意蒸馏比例、跨架构 128× ImageNet‑1K；KDC‑MAE 多模态协同学习提升 |

> **总体趋势**  
> 1. **自监督+少样本** 正在统一视角，尤其是把自监督特征作为原型或噪声调度的先验。  
> 2. **3D Gaussian Splatting** 成为高效 3D 表示的核心，围绕 **编辑、光照、线性核、结构感知** 进行层层深化。  
> 3. **扩散模型** 不再仅是“固定噪声→去噪”，出现 **噪声调度常率、输入自适应、频域约束、极端压缩** 等多维度创新。  
> 4. **医学跨模态** 与 **大模型** 融合快速进展，数据规模（IMed‑361M）与模型兼容性（Med‑2E3、VILA‑M3）同步提升。  
> 5. **可解释、鲁棒、去偏** 成为多模态大模型的共识需求，图剪枝、去偏 CLIP、LVLM 幻觉抑制等方法提供了实用方案。  

---

## 二、详细工作解析

### 1. 少样本学习与自监督（6 篇）

| 编号 | 题目 | 方法核心 | 关键创新 | 实验数据 & 成绩 |
|------|------|----------|----------|-----------------|
| **[1]** | **Self‑Supervised Learning in Deep Networks: A Pathway to Robust Few‑Shot Classification** | 先用 **自监督** 在海量未标注数据上预训练 ResNet‑101，再在 Mini‑ImageNet 上微调 | 将自监督视为特征通用化阶段，显式提升少样本特征表达 | **ACC / F1 = 95.12%**，超越 ResNet‑50、DenseNet 等基线 |
| **[12]** | **Prototype Optimization with Neural ODE for Few‑Shot Learning** | 把 **原型** 看作可优化变量，提出 **MetaNODE**（Neural ODE 元优化器）以及高效版 **E2MetaNODE** | 揭示 **梯度偏差** 在稀疏样本中的根本原因，用 ODE 捕获连续优化路径 | 在多套少样本基准上领先；E2MetaNODE 将计算量下降 **≈30%** |
| **[13]** | **KDC‑MAE: Knowledge Distilled Contrastive Mask Auto‑Encoder** | 同时融合 **对比学习**、**掩码建模** 与 **知识蒸馏**，并提出 **模块化掩码策略** | 首次在同一框架下协调三大 SSL 目标，提升跨模态、跨任务表征 | 在 ImageNet‑1K、COCO 等多任务上取得 **+2–3%** 精度提升 |
| **[4]** | **Constant Rate Scheduling** | 通过 **分布变化速率恒定**（用户自定义差异度量）对 **噪声调度** 进行统一优化（训练 + 采样） | 引入 **三种可组合的分布度量**，实现噪声变化速率的全局控制 | LSUN Horse 256×256 **FID 2.03**（SOTA）；在 5–250 步迭代中均保持领先 |
| **[30]** | **Frequency‑Aware Guidance for Blind Image Restoration via Diffusion Models** | 在扩散采样阶段加入 **离散小波频域一致性损失**（空间+频率） | 解决仅空间约束导致的细节扭曲，提升盲去模糊与湍流成像 | PSNR **+3.72 dB**（去模糊），视觉质量显著提升 |
| **[70]** | **Input‑Adaptive Generative Dynamics in Diffusion Models** | 训练 backbone 在 **可变噪声时长 & 轨迹** 下保持鲁棒，从而在推理时可根据样本复杂度 **自适应采样步数** | 打破“一刀切”噪声轨迹，能够 **减少 30% 平均采样步** 同时保持质量 | 在条件图像生成基准上验证，显著加速而不牺牲 FID |

**共性**：均围绕 **特征/噪声的可适应性**（自监督特征、原型元优化、噪声调度）展开，以 **提升少样本鲁棒性** 为目标。**差异点**在于：  
- **[1]** 聚焦 **预训练‑微调** 流程；  
- **[12]** 关注 **原型的动态优化**；  
- **[13]** 将 **三大 SSL 目标** 融合；  
- **[4]、[70]** 主攻 **扩散噪声调度**（全局 vs 输入自适应）；  
- **[30]** 引入 **频域约束**，侧重 **盲恢复**。

---

### 2. 3D Gaussian Splatting（GS）与相关渲染/编辑技术（10 篇）

| 编号 | 题目 | 方法亮点 | 主要贡献 |
|------|------|----------|----------|
| **[2]** | **Sketch‑guided Cage‑based 3D Gaussian Splatting Deformation** | **草图** + **笼框（cage）变形** + **Neural Jacobian Fields**；借助 **ControlNet + 2D Diffusion** 保证语义一致性 | 实现 **单视角草图** 精细几何编辑，可用于 **动画** |
| **[28]** | **Beyond Gaussians: Fast and High‑Fidelity 3D Splatting with Linear Kernels** | 用 **线性核** 替代高斯核，抹平软边导致的 **漂浮** 与 **过度重建** | 细节保留更锐利，**FPS +30%**，在高频区域显著提升 |
| **[33]** | **PR‑ENDO: Physically Based Relightable Gaussian Splatting for Endoscopy** | 将 **单光源‑相机同轴** 的内镜特性建模，加入 **物理光照 MLP** | 生成 **可重光照** 的内镜 3D 场景，显著降低光照伪影 |
| **[54]** | **Efficient Scene Modeling via Structure‑Aware and Region‑Prioritized 3D Gaussians** | **Mini‑Splatting2**：结构感知的 **稀疏重排** + **区域优先优化** | 4× 更少 Gaussian、3× 更快收敛，同时保持 SOTA 渲染质量 |
| **[69]** | **Gradient‑Weighted Feature Back‑Projection for 3D Gaussian Splatting** | **训练‑free** 特征回投：直接把 2D 特征投回已有 GS，使用 **高斯影响权重** 加权 | 在 2D/3D 语义分割上与基于训练的特征场渲染相媲美且更快 |
| **[55]** | **Efficient Physics Simulation for 3D Scenes via MLLM‑Guided Gaussian Splatting** | 利用 **MLLM‑P3** 零‑shot预测物体物理属性 → **MPDP** 分布估计 → **PGAS** 采样 | 2 min 单 GPU 完成 **物理驱动** 动态模拟，显著降低计算 |
| **[58]** | **CLIC: Contrastive Learning Framework for Unsupervised Image Complexity Representation** | 虽非 GS，提供 **复杂度特征** 可在 3D‑GS 采样时做 **自适应采样步数** 参考（与 **[70]** 思路相通） | 无监督获取复杂度表征，为后续 **自适应渲染** 打基础 |
| **[32]** | **SCIGS: 3D Gaussians Splatting from a Snapshot Compressive Image** | 首次 **单张压缩图** 重建 3D 场景，利用 **相机姿态嵌入 + 原始原语变换网络** | 在动态 SCI 场景中实现 **结构一致性**，超越 NeRF 解码 |
| **[34]** | **Rethinking Top Probability from Multi‑view for Distracted Driver Behaviour Localization** | 虽不直接涉及 GS，但使用 **跨摄像头对齐** 与 **对称 InfoNCE**，可与 **3DGS** 融合做 **跨视图定位** | 在 AI City Challenge 中排名第 6 |
| **[69]**（已列）| **Gradient‑Weighted Feature Back‑Projection** | 见上 |  | 

**共性**：围绕 **3DGS** 的 **渲染质量、几何完整性、编辑交互** 三大核心需求展开。**差异化**体现在：

| 方向 | 代表作品 | 差异点 |
|------|----------|--------|
| **编辑/变形** | **[2]**（草图 + cage） | 交互式几何编辑，依赖 2D Diffusion 先验 |
| **光照/真实性** | **[33]**（物理光照） | 专注内镜光照一致性，加入专属 MLP |
| **核函数优化** | **[28]**（线性核） | 改进底层核，实现更锐利细节 |
| **结构感知 & 稀疏化** | **[54]**（Mini‑Splatting2） | 通过结构分布 + 区域优先，实现 4× 更紧凑 |
| **训练‑free 特征注入** | **[69]** | 把 2D 语义特征直接映射到已训练的 GS |
| **物理驱动
