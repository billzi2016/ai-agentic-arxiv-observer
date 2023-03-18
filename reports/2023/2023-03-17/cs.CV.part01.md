# 2023-03-17 · cs.CV · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑17 cs.CV 当日研究动态报告  

**数据来源**：本日 arXiv（cs.CV）共 74 篇论文的标题与摘要。  
**撰写原则**：严格依据摘要内容，保留所有英文专有名词、模型、数据集与方法名称；不进行任何未出现的推断。报告分为 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，并在每篇论文后给出核心贡献、技术要点、任务场景及实验亮点，帮助非专业读者把握整体脉络。

---

## Ⅰ 热点研究方向概览

| 序号 | 方向 | 主要关注的问题 | 代表性技术/关键词 |
|------|------|----------------|-------------------|
| 1 | **轻量化 Vision Transformer 与 NAS** | 在资源受限的移动端、车载等多样硬件上实现高精度、低时延的视觉模型 | ElasticViT、Dual‑Path Adaptation、LION、TBP‑Former、CAPE |
| 2 | **Diffusion 模型的生成与判别双重价值** | 将扩散生成模型用于自监督特征学习、无监督目标发现、条件生成、版权保护等 | Denoising Diffusion Autoencoders (DDAE)、DiffusionSeg、DiffusionRet、FreeDoM、Watermark‑DM、IRGen |
| 3 | **跨域适应与自监督学习** | 利用混合、提示、噪声等手段提升模型在不同域的鲁棒性，特别是 **标注稀缺** 场景 | Bidirectional Domain Mixup、Sparse Visual Domain Prompt (SVDP)、TeSLA、DUDES、Diffusion‑based Target Sampler、Uncertainty‑informed Mutual Learning |
| 4 | **3D / 4D 重建与多视角感知** | 从单视图、稀疏点云、视频等获取高质量几何信息，关注半透明、细薄结构以及多模态融合 | Single‑view NeRF with Depth Teacher、αSurf、Fluid Dynamics Network、GraphSCNet、ElasticViT（作为 3D‑ViT）、CAPE |
| 5 | **视频/图像超分辨率与去雾/去雪** | 提高低质量视觉内容的可用性，尤其在自动驾驶、AR/VR 等实时场景 | SRFormer / SRFormerV2、Video Dehazing (Multi‑Range Temporal Alignment)、Star‑Net、Dynamic Multi‑scale Voxel Flow Network |
| 6 | **医学影像 / 健康大数据可解释性** | 兼顾准确性、可靠性与解释性，处理缺失模态、分割/分类联合、时间‑事件预测等 | Prototype Knowledge Distillation、UML、ShaRPy、Interpretable T‑to‑Event Prediction、SITReg |
| 7 | **多模态/跨模态数据集与应用** | 为音频驱动 3D 人脸、药品检测、机器人抓取、表情识别等提供大规模标注 | MMFace4D、Multi‑Pill Detection (Graph NN), ABAW expression, Remote Grasp Area Teaching |
| 8 | **模型压缩、加速与硬件友好推理** | 通过结构化剪枝、稀疏提示、动态置信度等手段在保持精度的前提下降低计算/存储 | Dynamic Structure Pruning、Dynamic Confidence (SNN)、Cascaded Forward (CaFo)、Sparse Visual Prompt |
| 9 | **可解释/可控生成与编辑** | 利用对抗、扩散、对话等手段实现可解释的视觉编辑或检索 | Adversarial Counterfactual Explanations、DialogPaint、GlueGen、IRGen、DiffusionSeg |
| 10| **新颖学习范式** | 将传统任务（如图像重构、姿态回归）重新包装为自监督/生成式学习 | Revisiting Image Reconstruction for Semi‑Supervised Segmentation、Neural Refinement for APR、Confidence‑aware 3D Gaze Estimation |

---

## Ⅱ  代表性工作深度解读  

### 1. 轻量化 Vision Transformer 与 NAS  

| 编号 | 论文 | 任务/场景 | 方法亮点 | 实验/结果 |
|------|------|-----------|----------|-----------|
| **[4]** | **ElasticViT** | 在多种移动设备上部署快速 ViT（1G FLOPs 以下） | 两阶段 NAS：冲突感知超网训练 + 复杂度/性能感知采样；解决“梯度冲突”问题 | ImageNet Top‑1 67.2%–80.0%（60M–800M FLOPs）; ElasticViT‑S1 2.62× Faster than EfficientNet‑B0，精度提升 0.1% |
| **[31]** | **Dual‑Path Adaptation** | 将图像预训练 ViT / Swin 迁移到视频理解 | 双路径：空间适配 + 时间适配，每个 Transformer Block 加轻量瓶颈 Adapter；网格化帧集模拟时间关系 | 四大动作识别基准均超越统一适配器，说明仅少量可训练参数即可释放图像 ViT 能力 |
| **[47]** | **LION** | 减少 Vision Transformer 推理参数成本 | 隐式 Vision Prompt Tuning：在主干两端插入两层隐式平衡层，参数仅 0.1% 的 backbone；基于 lottery‑hypothesis 剪枝 | 在多数据集上实现最高 11.5% 参数削减且精度升于 VPT，展示“隐式提示”新方向 |
| **[66]** | **CAPE** | 多视角 3D 目标检测（LiDAR‑Free） | 局部相机坐标系下的 3D 位置嵌入（Camera View Position Embedding），消除相机外参干扰；加入时间建模 + ego‑motion | NuScenes 上 NDS 61.0% / mAP 52.5% 为 LiDAR‑Free 方法最高 |

> **共性**：均围绕 **“在硬件受限环境保持高精度”** 进行架构搜索或轻量适配。**差异** 在于：ElasticViT 通过搜索空间冲突感知提升 NAS 效率；Dual‑Path 通过显式分离空间/时间适配提升跨模态迁移；LION 采用隐式层实现参数极度压缩；CAPE 则从几何嵌入角度解决多视角匹配。

### 2. Diffusion 模型的生成与判别双重价值  

| 编号 | 论文 | 任务 | 创新点 | 关键实验 |
|------|------|------|--------|----------|
| **[11]** | **DDAE（Denoising Diffusion Autoencoders）** | 将扩散模型用于自监督特征学习 | 通过无监督图像生成预训练，内部层自然形成线性可分特征；无需额外编码器 | CIFAR‑10 线性评估 95.9% ，Tiny‑ImageNet 50.0% ，与对比学习、MAE 持平 |
| **[23]** | **DiffusionSeg** | 无监督目标发现（显著性分割、定位） | 两阶段：① 合成图像 + AttentionCut 合成 mask，② 逆向扩散映射特征用于下游 | 在多数据集上显著提升无监督分割质量，且不依赖任何标签 |
| **[32]** | **DiffusionRet** | 文本‑视频检索（生成‑判别混合） | 将检索建模为噪声到联合分布的扩散生成；同时保留对比学习的判别损失 | 在 5 大基准中均领先 SOTA，且对 OOD 检索保持鲁棒 |
| **[28]** | **FreeDoM** | **训练‑免费** 条件扩散（任意条件） | 利用 off‑the‑shelf 网络（如人脸检测）构造时间无关能量函数，引导扩散；无需任何条件模型训练 | 在图像、潜码域均表现良好，展示“一键式”条件生成的可能 |
| **[62]** | **Watermark‑DM** | 为扩散模型插入数字水印 | 通过训练/微调时加入水印‑aware 目标函数，兼顾生成质量与版权追踪 | 在 Stable Diffusion 上实现高检出率水印，开启 DMs 版权保护新篇章 |
| **[61]** | **IRGen** | 将图像检索视作生成式序列‑到‑序列任务 | 将图片映射为语义 token 序列，用 seq2seq 直接生成检索序列 | 在 3 大检索基准与两套千万级数据集上刷新 SOTA，简化检索流程 |

> **共性**：所有工作都把 **扩散模型视作统一的特征或生成工具**，突破传统“仅用于高质量图像生成”的局限。**差别** 在于任务侧重点（特征学习 vs 检索 vs 条件生成 vs 版权保护），以及是否需要额外的**训练**（FreeDoM/Watermark‑DM 为训练‑免费或低成本）。

### 3. 跨域适应与自监督学习  

| 编号 | 论文 | 场景 | 方法要点 | 结果 |
|------|------|------|----------|------|
| **[2]** | **Unsupervised Self‑Driving Attention** | 自动驾驶注意力预测（无标注） | 不确定性挖掘分支 (UMB) 生成伪标签，知识嵌入块 (KEB) 融合驱动知识 | 三大公开数据集上媲美或超越全监督 SOTA |
| **[12]** | **Bidirectional Domain Mixup (BDM)** | 领域自适应语义分割 | 两步 Cut‑&‑Paste：剪掉低置信度区域并粘贴对方域的补丁；兼顾类分布、空间结构、伪标签置信度 | 与多种 SOTA 适应器组合均显著提升 |
| **[16]** | **Sparse Visual Domain Prompt (SVDP)** | Dense 预测（分割、深度）Test‑Time Adaptation | 仅 0.1% 参数的稀疏图像级提示 + 动态放置(DPP) + 样本级更新(DPU) | 在 TTA 与 Continual TTA 基准上取得 SOTA |
| **[33]** | **TeSLA** | Test‑time 自学习 + 对抗增强 | 基于互信息的自监督损失 + 可学习对抗增强模块 | 多分类/分割基准，尤其医学测量偏移场景显著提升，且保持良好校准 |
| **[72]** | **Diffusion‑based Target Sampler (DTS)** | 无监督域适配（UDA） | 条件扩散生成高质量伪目标样本，类条件控制 | 与主流 UDA 方法结合后，所有基准均有大幅提升 |
| **[70]** | **Dynamic Confidence** | 脉冲神经网络（SNN）动态加速 | 学习 confidence 随时间递增，决定何时提前停止推理 | CIFAR‑10 / ImageNet 上平均 40% 推理加速，保持 SNN 精度 |

> **共性**：**不依赖大量标注** 是核心；通过 **不确定性 / 伪标签 / 能量 / 对抗** 等机制让模型自主发现跨域共性或自行决定推理时长。**趋势**：从“单一混合 (Mixup)”向 **稀疏、动态、可学习的提示** 迁移；从 **全局噪声生成** 向 **目标‑导向的扩散采样** 进化。

### 4. 3D/4D 重建与多视角感知  

| 编号 | 论文 | 任务 | 方法要点
