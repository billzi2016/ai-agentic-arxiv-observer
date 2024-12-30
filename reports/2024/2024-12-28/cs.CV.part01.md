# 2024-12-28 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑28 cs.CV 研究动态报告**  
（共 41 篇论文，按技术主题聚类并逐篇概述核心贡献、方法要点、实验场景与应用方向）

---

## Ⅰ. 多视角深度估计与位姿鲁棒性  
### 1) **DepthMamba with Adaptive Fusion**  
- **问题**：传统多视角深度估计几乎都假设相机位姿精确；实际自动驾驶等场景中位姿噪声常见，导致现有方法失效。  
- **贡献**  
  1. **鲁棒基准**：构建了多种噪声位姿设置的评估基准，系统量化了位姿误差对深度估计的冲击。  
  2. **双支路网络**：采用 **Mamba**（一种基于状态空间模型的高效特征提取 backbone）分别构建 **单视角** 与 **多视角** 两条分支。  
  3. **自适应融合**：设计基于注意力的融合模块，动态在两条分支的深度图中挑选更可靠的像素（如运动物体、纹理缺失区）。  
- **实验**：在 **KITTI** 与 **DDAD** 噪声位姿版上对比多种 SOTA 方法，显示在 10%~30% 位姿噪声下仍保持竞争性能。  
- **意义**：首次系统化评估多视角深度在位姿不准情况下的鲁棒性，并提供了兼容单/多视角信息的通用框架。  

---

## Ⅱ. 扩散模型、逆问题与采样加速  
### 2) **An Ordinary Differential Equation Sampler with Stochastic Start for Diffusion Bridge Models**  
- **背景**：Diffusion bridge（从受损图像而非纯噪声开始）在图像恢复、翻译上表现好，但现有采样器基于 SDE，计算开销大。  
- **核心**：引入 **随机起始**（在逆过程第一步用后验采样）来平滑 PF‑ODE 的奇异点，随后使用 **Heun 二阶 ODE 求解器** 完成后续采样。  
- **优势**：在 **NFEs（神经函数评估次数）** 大幅下降的同时，FID 与视觉质量均领先 SOTA。  
- **兼容性**：无需重新训练，直接兼容已发布的 Diffusion Bridge 模型。  

### 3) **Enhancing Diffusion Models for Inverse Problems with Covariance‑Aware Posterior Sampling (CA‑DPS)**  
- **问题**：多数逆问题采样只使用逆过程均值（Tweedie 近似），忽略协方差导致后验近似偏差。  
- **方法**：推导逆过程 **闭式协方差**，利用有限差分在已有 DDPM 上近似得到；结合均值与协方差形成新的后验似然近似。  
- **结果**：在 **图像去噪、去模糊、超分辨率** 等任务上显著提升 PSNR/SSIM，且不需额外超参数调节。  

### 4) **MADiff: Text‑Guided Fashion Image Editing with Mask Prediction and Attention‑Enhanced Diffusion**  
- **目标**：在时尚图像上实现精准、强幅度的文本编辑（如“把连衣裙改成红色丝绸”）。  
- **创新**  
  - **MaskNet**：结合前景分割、DensePose 与大型语言模型生成的 **mask prompts**，通过轻量 UNet 预测编辑遮罩。  
  - **Attention‑Enhanced Diffusion**：在扩散噪声生成时加入 **Attention Processor**，融合噪声、注意力图与遮罩，得到更强的编辑力度。  
- **数据**：自建 **Fashion‑E** 数据集（28 390 训练对、2 639 测评对），涵盖四类时尚编辑任务。  
- **表现**：编辑定位准确率与视觉一致性均超过所有公开基线。  

### 5) **StyleAutoEncoder for manipulating image attributes using pre‑trained StyleGAN**  
- **思路**：在已训练好的 **StyleGAN** 上挂载轻量 **AutoEncoder**（StyleAE），无需大规模再训练即可实现属性编辑。  
- **优势**：与基于可逆正态流的最先进方法相当，却更 **简洁、快速**，且对属性空间的控制更直观。  

### 6) **UniRestorer: Universal Image Restoration via Adaptively Estimating Image Degradation at Proper Granularity**  
- **挑战**：全能图像恢复面临两难：① **降解不可知**（降解无感知）② **降解估计误差**。  
- **方案**：  
  1. 对降解空间做 **层次聚类**，得到若干 **granularity**（粗/细）专家（MoE）。  
  2. 同时预测 **降解类型** 与 **granularity**，依据两者动态选取对应专家进行恢复。  
- **实验**：在 **14** 种常见逆任务（超分、去噪、去雾、去模糊等）上均显著领先现有 **all‑in‑one** 与单任务 SOTA。  

### 7) **ST$^3$: Accelerating Multimodal Large Language Model by Spatial‑Temporal Visual Token Trimming**  
- **背景**：多模态大语言模型（如 **LLaVA**）在推理时消耗大量视觉 token。  
- **技术**：  
  - **PVTP（Progressive Visual Token Pruning）**：跨层削减不活跃 token。  
  - **VTA（Visual Token Annealing）**：随生成长度逐层递减 token 数。  
- **效果**：在保持原始性能的前提下，实现约 **2×** 推理加速、显存降低至 **30%**，且无需再训练。  

---

## Ⅲ. 多模态大模型、视觉‑语言预训练与细粒属性  
### 8) **FashionFAE: Fine‑grained Attributes Enhanced Fashion Vision‑Language Pre‑training**  
- **动机**：时尚检索/分类极度依赖纹理、材质等细粒属性，传统 **VLP** 只捕获粗粒语义。  
- **两大任务**  
  1. **Attribute‑emphasized Text Prediction**：强制模型在文本模式下预测细粒属性标签。  
  2. **Attribute‑promoted Image Reconstruction**：在图像恢复时注入属性向量，引导视觉特征对细节更敏感。  
- **指标提升**：在 **Fashion Retrieval** 子集上 mAP 提升 **2.9%（子集）/5.2%（全体）**，在 **Fashion Recognition** 上平均提升 **1.6%**。  

### 9) **MAKIMA: Tuning‑free Multi‑Attribute Open‑domain Video Editing via Mask‑Guided Attention Modulation**  
- **差异**：相较于单属性或全局视频编辑，MAKIMA 直接在 **预训练 T2I** 基础上实现 **多属性**、**无微调** 的开放域编辑。  
- **关键**：使用 **mask‑guided attention modulation** 同时在 **self‑attention** 与 **cross‑attention** 中强化对应空间 token 的关联，抑制属性间干扰；通过 **关键帧编辑 + 稳定特征传播** 提升帧间一致性与生成效率。  

### 10) **Exploring Compositional Generalization of Multimodal LLMs for Medical Imaging**  
- **任务**：在医学影像的 **Modality‑Anatomy‑Task** 三元组空间中验证 **组合泛化（CG）** 能力。  
- **方法**：构建 **Med‑MAT**（106 个医学数据集），系统评估多任务训练 vs 单任务；发现 **CG** 是多任务训练提升跨数据集表现的核心因素。  
- **意义**：为医学多模态 LLM 的 **数据稀缺** 与 **任务迁移** 提供了理论与实验依据。  

### 11) **Cross‑Modal Mapping: Mitigating the Modality Gap for Few‑Shot Image Classification**  
- **问题**：在 **CLIP** 等视觉‑语言模型中，图像与文本特征分布不一致导致少样本分类性能受限。  
- **方案**：  
  1. 全局 **线性映射** 把图像特征对齐到文本空间。  
  2. **Triplet loss** 维护局部空间关系。  
- **效果**：在 11 个 FSL 基准上 Top‑1 提升 **1.06%**，在 4 个分布漂移数据集上表现尤为突出。  

---

## Ⅳ. 视频理解、异常检测与时空建模  
### 12) **STNMamba: Mamba‑based Spatial‑Temporal Normality Learning for Video Anomaly Detection**  
- **框架**：双编码器 + **Mamba** 模块（MS‑VSSB、CA‑VSSB）捕获多尺度空间与通道感知的运动特征；通过 **Spatial‑Temporal Interaction Module** 与记忆库建模正常模式。  
- **优势**：参数量与计算成本显著低于 CNN/Transformer 基线，且在三大异常检测数据集上实现 **竞争或领先** 的 AUC。  

### 13) **SyncDiff: Synchronized Motion Diffusion for Multi‑Body Human‑Object Interaction Synthesis**  
- **任务**：合成 **多人体 + 多对象** 的交互动作，需同步多体运动。  
- **技术**：  
  - 单一 **Diffusion** 模型捕获整体动作分布。  
  - **频域运动分解** + **对齐得分** 强化不同体之间的时间同步。  
- **实验**：在四个多体交互数据集上超过现有 SOTA，尤其在长序列同步误差上降低 **30%**。  

### 14) **Injecting Explainability and Lightweight Design into Weakly Supervised Video Anomaly Detection Systems**  
- **系统**：**TCVADS** 两阶段框架  
  1. **教师模型**（时序分析）→ **知识蒸馏** → 轻量 **学生 CNN** 进行快速二分类。  
  2. 检测到异常后触发 **CLIP‑驱动的跨模态对比学习**，输出细粒度异常类别并提供文字解释。  
- **结果**：在边缘设备上实现 **实时** 检测，同时解释性（文字标签）优于传统黑盒模型。  

### 15) **Mining Platoon Patterns from Traffic Videos**  
- **目标**：从城市级摄像头网络中挖掘 **车队/编队** 运动模式，帮助智慧交通管理。  
- **创新**：放宽传统模式要求（不必连续出现），提出 **MaxGrowth** 枚举框架，直接在 **簇序列** 层面进行最大化搜索，省去后验验证，速度提升 **10–100×**。  

---

## Ⅵ. 轻量化、实时跟踪与嵌入式视觉系统  
### 16) **Learning an Adaptive and View‑Invariant Vision Transformer for Real‑Time UAV Tracking**  
- **AVTrack**：通过 **Activation Module** 动态激活 ViT 块，实现 **自适应计算**；采用 **互信息最大化** 学习视角不变特征。  
- **AVTrack‑MD**：引入 **多教师蒸馏**（基于互信息），在噪声 / 视角变化下提升鲁棒性。  
- **实测**：相较原始模型 **Computational cost ↓ 17%**，帧率提升，精度保持在 SOTA 水平。  

### 17) **MAIR: A Locality‑ and Continuity‑Preserving Mamba for Image Restoration**  
- **问题**：传统 Mamba 将图像展平为独立的行/列序列，破坏局部空间连续性。  
- **解决方案**  
  - **Nested S‑shaped Scanning (NSS)**：条纹区域 + S‑形遍历保持局部邻接。  
  - **Sequence Shuffle Attention (SSA)**：跨不同扫描路径的特征通过注意力加权融合。  
- **性能**：在 **14** 项图像恢复基准（SR、去噪、去雾等）上全部超越 40+ SOTA 方法。  

### 18) **MambaVO & MambaVO++ (Deep Visual Odometry Based on Sequential Matching Refinement and Training Smoothing)**  
- **核心**：结合 **Geometric Initialization Module** 与 **Geometric Mamba Module** 对关键帧匹配进行递进细化；使用 **Trending‑Aware Penalty** 平滑梯度方差。  
- **结果**：在公开 VO 基准（KITTI、TUM‑RGBD）上实现实时运行且姿态误差领先当前最优。  

### 19) **VELoRA: A Low‑Rank Adaptation Approach for Efficient RGB‑Event based Recognition**  
- **任务**：多模态 **RGB + Event** 感知，需兼顾高效微调与跨模态协同。  
- **方法**：为 **ViT** 添加 **Modality‑specific LoRA**，再在高层 Transformer 中使用 **共享 LoRA** 融合两类特征；加入 **帧差骨干** 捕捉运动信息。  
- **贡献**：首次在 **RGB‑Event** 场景实现 **参数‑高效** 适配，代码即将开源。  

### 20) **MMD‑LoRA: Multi‑Modality Driven LoRA for Adverse Condition Depth Estimation**  
- **场景**：自动驾驶在夜间、雨雾等恶劣光照下的深度估计。  
- **机制**  
  1. **Prompt‑Driven Domain Alignment (PDDA)**：利用语言提示将源/目标视觉特征对齐。  
  2. **Visual‑Text Consistent Contrastive Learning (VTCCL)**：将 CLIP 文本特征与 **diffusion** 视觉特征对齐，提升跨域一致性。  
- **实验**：在 **nuScenes**、**Oxford RobotCar** 上取得 SOTA，且 LoRA 参数增幅仅数千。  

---

## Ⅶ. 大规模基准、数据集与评估体系  
### 21) **DAVE: Diverse Atomic Visual Elements Dataset**  
- **特色**：专注 **易受伤路使用者 (VRU)**，包含 **16** 类参与者、**16** 种复杂行为，标注 13 M+ 框，动作细粒度高。  
- **统计**：VRU 占实例 **41.13%**（显著高于 Waymo 23.71%）。  
- **用途**：可用于 **Tracking、Detection、Spatiotemporal Action Localization、Language‑Visual Moment Retrieval、Multi‑label Action Recognition**。  
- **基线**：现有 SOTA 方法在 DAVE 上出现显著性能下降，凸显该数据集对提升真实世界感知的价值。  

### 22) **Comprehensive Review of EEG‑to‑Output Research**  
- **内容**：系统
