# 2026-03-13 · cs.CV · Part 1/1

> 论文数：126 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑13 计算机视觉（cs.CV）每日研究动态报告**  
（共 126 篇最新论文，全部基于摘要原文撰写，未进行任何推测或增补）

---

## Ⅰ. 热点方向概览

| 方向 | 代表性议题 | 近期突破点 |
|------|-----------|------------|
| **多模态大语言模型（Multimodal Large Language Model，MLLM / Vision‑Language Model，VLM）** | 手势指向、空间推理、负向语义、隐私安全、鲁棒性与对抗防御、跨模态检索 | ① **Hand Intent Tokens (HINT)** 将 3D 手部关键点映射为离散 token，显著提升第一人称视频问答精度。<br>② **Spatial‑Reasoning 控制实验** 揭示 CLIP‑style 编码器与 1‑D 位置嵌入是空间推理瓶颈。<br>③ **Neural Gate** 通过神经元层级梯度门实现对隐私相关提问的高拒答率，且不影响常规任务。<br>④ **R‑Adapt** 将对抗鲁棒性局限于浅层，兼顾干净准确率。 |
| **跨视角几何定位（Cross‑View Geo‑Localization, CVGL）** | 街景 ↔ 航拍匹配、视角极端变化、鲁棒性、因果特征、拓扑融合 | - **CLGT** 引入因果特征提取与 BEV 拓扑融合，显著提升在 CVUSA‑C‑ALL / CVACT‑C‑ALL 的鲁棒表现。<br>- **MRGeo** 通过空间‑通道增强块与几何对齐，实现在多种腐蚀（模糊、天气）下的统一提升。 |
| **三维重建与点云/高效渲染** | Gaussian Splatting、LiDAR‑辅助、几何一致性、实时渲染 | - **LR‑SGS** 将 LiDAR 反射率嵌入 Gaussian，提升在复杂光照下的 PSNR。<br>- **VGGT‑World** 直接对 frozen Geometry‑Foundation‑Model（VGGT）特征做时序预测，票价 3‑5× 加速。 |
| **医学影像分割与通用视觉模型** | Decoder‑中心设计、跨模态一致性、深度监督、元学习 | - **Deco‑Mamba** 把 Decoder 设计成 Transformer‑CNN‑Mamba 三段式，加入 Co‑Attention Gate 与分布感知 KL 损失，实现跨 2D 医学数据的统一高效分割。<br>- **VFM‑Recon** 通过尺度对齐与轻量适配器，将通用视觉基金模型的特征迁移到体素场重建，显著提升室外 T&T 数据集 F1。 |
| **视频/时空世界模型** | 预测‑感知闭环、4D Embodied World, 动态推理基准 | - **Prediction‑as‑Perception (PAP)** 将未来位置预测作为查询送入下帧感知，提升 UniAD 目标追踪 10% 与推理速度 15%。<br>- **RoboStereo** 双塔 4D 世界模型实现几何一致性，提供统一的策略优化框架（TTPA、IEPL、OEPL）。 |
| **扩散模型加速与质量提升** | 空间‑时间感知稀疏、审美聚焦、分布对抗防御 | - **AccelAes** 通过审美焦点掩码（AesMask）与 SkipSparse 进行时空稀疏计算，实现 2.11× 加速并提升 ImageReward 11.9%。<br>- **LADR** 利用空间马尔可夫属性在生成前沿局部恢复，加速 4×，且在空间推理任务中提升质量。 |
| **数据集 / 基础设施** | 大规模 CAD BRep 注释、全景标注、跨模态检索基准、医学 stain 转换 | - **A2Z‑10M+** 发布 10M 条多模态 BRep 注释，支撑 CAD 逆向工程及检索。<br>- **CM‑Bench** 建立 30 种跨模态特征匹配算法的统一基准，并提供 IR‑Sat 新数据集。<br>- **VTON‑IQ A** 收集 62 688 条虚拟试穿图像的人工质量标注，提供参考评估。 |

---

## ��Ⅱ. 代表性工作深度剖析

以下对每篇论文的核心贡献、技术特点、实验对象或应用场景进行逐条说明，按主题归类，便于快速定位。

### 1. 手势‑驱动的第一人称视频问答  
**论文**：*Do You See What I Am Pointing At? Gesture‑Based Egocentric Video Question Answering*  
- 新建 **EgoPointVQA** 数据集：4000 条合成 + 400 条真实 egocentric 视频，覆盖 6 种指向推理任务。  
- 提出 **Hand Intent Tokens (HINT)**：使用离线 3D 手关键点重建模型，将关键点转化为离散 token，插入语言模型输入序列，实现显式的空间‑时间上下文。  
- 在多种后端（14B‑InternVL3、其他）上实验，HINT‑14B 达 68.1% 平均准确率，领先 6.6%（相对 InternVL3‑14B）。  
- 代码、模型、数据均计划开源。

### 2. 表达‑感知的指代图像分割  
**论文**：*Spatio‑Semantic Expert Routing Architecture with Mixture‑of‑Experts for Referring Image Segmentation*  
- 引入 **SERA‑Adapter**（表达‑条件适配器）与 **SERA‑Fusion**（几何保持专家变换），在冻结的视觉‑语言骨干上实现轻量化专家路由。  
- 只更新归一化层与 bias（<1% 参数），显著提升对需精确空间定位与边界的表达。  
- 在 RefCOCO、RefCOCO+ 等基准上 consistently 超越强基线。

### 3. 视觉‑语言空间推理基准诊断  
**论文**：*Spatial Reasoning is Not a Free Lunch: A Controlled Study on LLaVA*  
- 对比 CLIP‑style 编码器 VS 通过更密集/生成目标训练的编码器，以及 2D 位置嵌入的影响。  
- 结果显示：所有前沿模型在相对位置、布局、计数等空间任务上仍有显著差距，说明仅提升模型规模不足以解决空间推理瓶颈。

### 4. 医学图像分割的解码器‑中心方案  
**论文**：*Decoding Matters: Efficient Mamba‑Based Decoder with Distribution‑Aware Deep Supervision for Medical Image Segmentation*  
- 采用 **U‑Net‑like** 结构：Encoder = CNN + Transformer，Decoder = **Co‑Attention Gate (CAG)** + **Vision State Space Module (VSSM)** + 可变形卷积细化块。  
- 引入 **Windowed Distribution‑Aware KL‑Divergence** 深层监督，帮助多尺度特征对齐。  
- 在多个医学分割基准（如 BraTS、LiTS 等）上获得 SOTA，且模型复杂度保持中等。

### 5. 因果学习 + 几何拓扑的跨视角定位  
**论文**：*CVGL: Causal Learning and Geometric Topology*  
- **Causal Feature Extractor (CFE)**：通过因果干预抑制混淆因子，使特征聚焦于稳定的任务语义。  
- **Geometric Topology Fusion (GT Fusion)**：将 BEV 道路拓扑嵌入街景特征，缓解极端视角差异。  
- **Data‑Adaptive Pooling (DA Pooling)** 强化语义丰富区域的表示。  
- 在 CVUSA、CVACT 与其鲁棒增强变体上均创下新纪录。

### 6. 鲁棒跨视角定位（考虑图像腐蚀）  
**论文**：*MRGeo: Robust Cross‑View Geo‑Localization of Corrupted Images via Spatial and Channel Feature Enhancement*  
- 核心 **Spatial‑Channel Enhancement Block** 包括：<br>① **Spatial Adaptive Representation Module**（全局‑局部并行建模 + 动态门控融合）<br>② **Channel Calibration Module**（多粒度通道依赖建模）。  
- **Region‑level Geometric Alignment Module** 防止严重腐蚀下的空间错位。  
- 在 CVUSA‑C‑ALL、CVACT‑C‑ALL 三套鲁棒基准上提升 R@1 ≈ 2.9%，并在跨区域评估中保持领先。

### 7. 结构感知的光学‑SAR 船舶再识别  
**论文**：*SDF‑Net: Structure‑Aware Disentangled Feature Learning for Optical‑SAR Ship Re‑identification*  
- 基于 ViT，加入 **结构一致性约束**（从中间层提取尺度不变梯度能量统计），对齐光学与 SAR 之间的几何结构。  
- 最终层将 **模态不变身份特征** 与 **模态特定特征** 进行参数无关的加性残差融合。  
- 在 HOSS‑ReID 数据集上超过所有已有方法。

### 8. 大型视觉‑语言模型的隐私防护  
**论文**：*Neural Gate: Mitigating Privacy Risks in LVLMs via Neuron‑Level Gradient Gating*  
- 通过学习特征向量定位与隐私概念相关的神经元，并对这些神经元施加 **梯度门**，显著提升模型对隐私提问的拒答率（包括未见过的敏感查询），且保持原有功能。  
- 在 MiniGPT 与 LLaVA 上完成实验验证。

### 9. 预测‑驱动的 3D 目标检测框架  
**论文**：*A Prediction‑as‑Perception Framework for 3D Object Detection*  
- 采用 **prediction‑perception 循环**：先预测 ego‑vehicle 与周围参与者的未来位置，再将其作为 query 输入下一帧感知模块。  
- 在 UniAD + nuScenes 上提升目标跟踪精度 10%，推理速度提升 15%。  
- 体现生物学“预测‑感知”机制对实时感知的帮助。

### 10. CAD 逆向工程的大规模 BRep 注释  
**论文**：*A2Z‑10M+: Geometric Deep Learning with A‑to‑Z BRep Annotations for AI‑Assisted CAD Modeling and Reverse Engineering*  
- 规模化 **1M** CAD 模型、**10M** 多模态（网格、手绘草图、BRep 拓扑、文本）注释。  
- 评价指标利用 GPT‑5、Gemini 与大规模人工反馈，确保注释质量。  
- 基于 150K 训练模型在 BRep 共边与顶点检测任务上设立基准，代码、数据即将公开。

### 11. 负向语义在视觉‑语言定位中的利用  
**论文**：*Mastering Negation: Boosting Grounding Models via Grouped Opposition‑Based Learning*  
- 发布 **D‑Negation** 数据集，提供正向与负向语义描述的双向标注。  
- 提出 **Group‑Opposition‑Based Learning**：将相对的正负描述组织成组，利用两种互补 loss 引导模型学习否定推理。  
- 在基于语言的定位模型上，仅微调 <10% 参数，即可在正负语义评测上分别提升 4.4 与 5.7 mAP。

### 12. 基于 SAM 的铁路车辆故障检测  
**论文**：*Prompt‑Driven Lightweight Foundation Model for Instance Segmentation‑Based Fault Detection in Freight Trains*  
- 在 **Segment Anything Model (SAM)** 基础上加入 **自生成 Prompt** 模块，实现任务专属提示的自动化生成。  
- 使用 **Tiny Vision Transformer** 作为骨干，保持实时性。  
- 在真实铁路检查数据集上达 74.6 AP<sup>box</sup> / 74.2 AP<sup>mask</sup>，显著优于现有方法。

### 13. 具备几何一致性的 4D 具身世界模型  
**论文**：*RoboStereo: Dual‑Tower 4D Embodied World Models for Unified Policy Optimization*  
- **双塔对称 4D 模型**：利用双向跨模态增强保证时空几何一致性，抑制物理幻觉。  
- 首次提出 **Test‑Time Policy Augmentation (TTPA)**、**Imitative‑Evolutionary Policy Learning (IEPL)**、**Open‑Exploration Policy Learning (OEPL)** 三大统一策略，实现对细粒度操作任务的 >97% 相对提升。

### 14. 基于 LiDAR 反射率的 Gaussian Splatting  
**论文**：*LR‑SGS: Robust LiDAR‑Reflectance‑Guided Salient Gaussian Splatting for Self‑Driving Scene Reconstruction*  
- **Salient Gaussian** 表示加入 LiDAR 反射率（校准后）的材质通道，提升在高动感与复杂光照下的重建质量。  
- 与 OmniRe 在复杂光照场景上 PSNR 提升 1.18 dB，且所需 Gaussian 更少、训练时间更短。

### 15. 多视图 GRPO 用于 Text‑to‑Image 流模型  
**论文**：*From Sparse to Dense: Multi‑View GRPO for Flow Models via Augmented Condition Space*  
- 将 **Group Relative Policy Optimization (GRPO)** 扩展为 **Multi‑View GRPO (MV‑GRPO)**，通过 **Condition Enhancer** 自动生成语义相邻的多视图描述，形成稠密奖励映射。  
- 在不重新生成样本的情况下，将新 Caption 融入概率分布，显著提升文本‑图像对齐。

### 16. Geometry‑World‑Model：VGGT‑World  
**论文**：*VGGT‑World: Transforming VGGT into an Autoregressive Geometry World Model*  
- 冻结 **VGGT**（几何基础模型）特征作为世界状态，使用轻量化 **Temporal Flow Transformer** 进行自回归预测。  
- 通过 **z‑prediction** 参数化提升信噪比，结合两阶段 **latent flow‑forcing** curriculum，克服曝光偏差。  
- 在 KITTI、Cityscapes、TartanAir 上深度预测显著优于最强基线，推理速度提升 3.6‑5×。

### 17. 跨域场景级体积重建（VFM‑Recon）  
**论文**：*VFM‑Recon: Unlocking Cross‑Domain Scene‑Level Neural Reconstruction with Scale‑Aligned Foundation Priors*  
- 首个将视觉基金模型（VFM）特征对齐尺度后接入体素融合管线的方案。  
- 轻量尺度对齐层恢复多视图尺度一致性，随后
