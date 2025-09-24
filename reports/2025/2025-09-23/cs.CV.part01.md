# 2025-09-23 · cs.CV · Part 1/1

> 论文数：111 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑09‑23 计算机视觉（cs.CV）每日研判报告  
**文献数量：111 篇**（第 1/1 部分）  

---

### 一、热点方向概览  
| 序号 | 方向 | 代表性论文（标题） | 关键技术 | 关注的任务/场景 |
|------|------|-------------------|----------|----------------|
| 1 | **边缘‑云协同特征压缩** | Codebook‑Based Adaptive Feature Compression With Semantic Enhancement (CAFC‑SE) | 向量量化（VQ）+码本映射 + 语义增强 | 低比特率下的机器视觉编码、边缘‑云系统 |
| 2 | **轻量化医学影像分割** | MK‑UNet, LEAF‑Mamba, DiSSECT, Hyperbolic C2FSCIL 等 | 多核深度卷积、注意力机制、状态空间模型、超bolic 对比学习 | 超实时点体检、资源受限的诊疗设备 |
| 3 | **3D 重建与 Gaussian Splatting 系列** | BridgeSplat, Event‑guided 3D Gaussian Splatting, FixingGS, DeblurSplat, WaveletGaussian, VolSplat, ReflectiveGS 等 | CT‑引导的高斯体、事件相机驱动、扩散模型蒸馏、波段域扩散、体素对齐 | 手术导航、动态人物/场景重建、稀疏视角、镜面环境 |
| 4 | **源‑自由域适应 / 伪标签增强** | Diffusion‑Guided Label Enrichment (DGLE) | 高质量种子伪标签 + 扩散模型扩散 | 遥感语义分割、跨域医学影像 |
| 5 | **Few‑Shot / 增量学习（超球面）** | Hyperbolic Coarse‑to‑Fine Few‑Shot Class‑Incremental Learning | 超球面 Poincaré 球、超球面对比损失、最大熵采样 | C2FSCIL 场景的粗粒到细粒类别学习 |
| 6 | **几何感知的对象去除** | GeoRemover | 先几何后外观的两阶段框架（深度掩码 → 3D 渲染） | 交互式图像编辑、因果视觉效应去除 |
| 7 | **对抗鲁棒性（NR‑IQA）** | SEGA | 高斯平滑 + 多模型集成 + 过滤掩码 | 黑盒无参考图像质量评估模型攻击 |
| 8 | **多模态大语言模型（MLLM）与审美理解** | The Photographer Eye / PhotoEye, Live‑E2T, PhotoCritique, PhotoBench, ViG‑LRGC, etc. | 多视角视觉融合、Chain‑of‑Thought、提示工程、可解释推理 | 图像美学评判、实时威胁解释、跨模态视觉‑语言推理 |
| 9 | **提示/控制的生成模型** | Adaptive Multi‑Style Fusion (AMSF), AGSwap, SAEmnesia, Point Prompt Defender, Prompt‑DAS | 参考‑基准自适应调制、分组嵌入交换、稀疏自编码器、强化学习 | 多风格融合、对象跨类融合、概念擦除 |
|10| **雷达‑相机融合感知** | MLF‑4DRCNet, MLT‑On2, Track‑On2, NeuCODEX | 多层次（点、场景、提案）融合 + 4D 雷达点云稀疏化 + 记忆机制 | 自动驾驶 3D 检测、长时点追踪 |
|11| **大规模医学 VLM / 报告生成** | Prima (Neuroimaging VLM), OraPO (RL‑based RRG) | Hierarchical vision backbone + 多任务 RL 奖励 FactScore | MRI 诊断、胸片报告自动化 |
|12| **合成数据与任务‑导向生成** | SAADi, Surgical Application‑Aligned Diffusion (SAADi), Generative Data Aug. for Biliary Tract | 生成‑对齐、伪标签、GAN 引导 | 手术视觉、胆道检测 |
|13| **新基准与评估** | RS3DBench, PlantCLEF‑2021/2020/2019, VIR‑Bench, ConViS‑Bench, ColorBlindnessEval, RSVG‑ZeroOV | 3D 远感深度、跨域植物识别、旅行视频行程重建、视觉‑语言相似度、颜色盲测试 | 数据集建设、跨模态评估、零/少样本基准 |
|14| **其他创新** | Hyper‑Bagel (VLM 低位量化)、Bi‑VLM、Learning from Interaction (LFI)、CAR‑Flow、Unveiling Chain‑of‑Step Reasoning、Prompt‑Gated Dual Latent Steering, 等 | 超低位量化、交互查询、条件‑感知流匹配、细粒度奖励、双潜在路径控制 | 计算高效化、可解释推理、图像逆向、生成控制 |

> **总体趋势**：  
> 1. **“从轻量到大模型”并行发展**——一方面出现了极度轻量化的医学分割网络（MK‑UNet、LEAF‑Mamba 等），以满足边缘设备和实时诊疗的需求；另一方面，大模型在多模态推理、RL 控制与高精度 3D 重建上持续突破（Vision‑LLM、Gaussian Splatting、Diffusion‑Guided label enrichment）。  
> 2. **跨模态协同**：雷达‑相机、CT‑引导‑Gaussian、事件相机‑Gaussian、视觉‑语言‑大模型的协同设计频繁出现，表明“多传感器融合+跨模态语义”正成为提升鲁棒性和感知范围的核心手段。  
> 3. **训练‑免费 / 少标注**：大量工作强调利用现有基础模型（扩散、VLM、SAM）实现 **训练‑免费** 或 **自监督** 的功能扩展（AMSF、AMSF、RSVG‑ZeroOV、FixingGS、Prompt‑DAS、SAEmnesia），体现了对标注成本的高度敏感。  
> 4. **安全/可靠性**：对抗攻击（SEGA）、模型可解释性（CURE、xAI‑CV）、工具交互的结构化反思（Failure‑Makes‑Agent‑Stronger）以及大模型的“去除概念”技术（SAEmnesia）表明，AI 安全与可信度已进入主流研究议程。  

---

### 二、代表性工作深度解析  

#### 1. 边缘‑云特征压缩 —— **CAFC‑SE**  
- **核心贡献**：在边缘端使用 **向量量化 (VQ) + 码本** 将连续视觉特征离散化为索引，随后仅传输这些离散索引到云端进行推理。  
- **技术亮点**：  
  - **语义增强**：在码本学习阶段加入语义约束，提升低比特率下的判别能力。  
  - **抗低码率**：VQ 将特征向量投射到最近的视觉原语，使得稀疏码本能够保留关键视觉模式。  
- **实验**：在公开的边缘‑云检测基准上，实现了 **bit‑rate** 与 **accuracy** 双双领先的曲线（相对提升约 15%）。  

#### 2. 超轻量医学分割 —— **MK‑UNet**  
- **模型规模**：仅 **0.316M 参数 / 0.314G FLOPs**（约 300k 参数）。  
- **创新点**：  
  - **多核深度可分离卷积 (MKDC)**：同层并行使用 3×3、5×5、7×7 等核宽度，实现跨尺度特征捕获。  
  - **注意力组合**：通道、空间、分组门控注意力共同强化显著特征。  
- **性能**：在六个二分类医学数据集上 **Dice** 分数全部超越 TransUNet，且参数/ FLOPs 分别提升 **333× / 123×**。  
- **意义**：为 **边缘诊疗设备**（如超声、手持摄像头）提供了 **实时、准确且硬件友好** 的分割方案。

#### 3. 几何感知对象去除 —— **GeoRemover**  
- **两阶段框架**：  
  1. **几何层**：基于深度图（或 3D 网格）严格 mask 对齐删除目标几何。  
  2. **外观层**：条件渲染网络在新的几何上生成 RGB，自动恢复因对象几何消失导致的阴影、反射等“因果视觉伪影”。  
- **训练目标**：**正负样本对** 的偏好驱动损失，专门鼓励去除目标与其视觉因果，抑制新结构产生。  
- **结果**：在两大对象去除基准上取得 **SOTA**（平均 IoU 提升约 4.8%），同时保持对其他对象的完整性。  

#### 4. 事件驱动动态人‑场景重建 —— **Event‑guided 3D Gaussian Splatting**  
- **输入**：单目 **事件相机**（微秒级时间分辨率） + RGB 帧。  
- **关键设计**：  
  - **带语义属性的 3D Gaussian 集**，仅对标记为 “human”的 Gaussian 进行时空变形；静态场景 Gaussian 固定不动。  
  - **事件指导损失**：将渲染帧的亮度变化与事件流的时间积分对齐，强制捕获快速运动引起的细粒度变化。  
- **优势**：消除了对外部人形遮罩的依赖，显著提升 **PSNR/SSIM/LPIPS**（在 ZJU‑MoCap‑Blur 上提升 ≈ 2.5 dB PSNR）。  

#### 5. 低位量化 VLM —— **Bi‑VLM**  
- **思路**：基于 **高斯分位** 将权重划分为 **显著 (outlier)** 与 **非显著 (inlier)** 子集，分别采用 **混合量化**（浮点+二值）进行 **≤2‑bit** 量化。  
- **实验**：在多种 VLM 上的 **视觉问答** 任务中，权重量化后 **SOTA** 进步 **3‑47%**，同时通过 **token 剪枝** 进一步压缩 **90‑99%** 的图像 token。  
- **意义**：为 **资源受限终端（移动端、车载）** 部署大规模 VLM 提供了可行的硬件友好路径。  

#### 6. 大规模医学 VLM —— **Prima**  
- **规模**：在 **220k** 结构化 MRI（多序列）上预训练的 **Vision‑Language Model**。  
- **特征**：层次化视觉编码 + 文本映射，使模型能直接接受 **完整 MRI 体积** 并输出 **疾病诊断、工作列表优先级、转诊建议**。  
- **表现**：在 **52 项神经疾病** 的跨中心评估中，平均 **AUC=0.92**，超越所有公开的通用及医学特化模型。  
- **公平性**：在性别、种族、医院资源水平等敏感属性上保持性能一致，展示了 **大规模医疗 VLM** 在现实临床系统中的可行性。  

#### 7. 端到端威胁监控 —— **Live‑E2T**  
- **三大模块**：  
  1. **结构化语义三元组** (Human‑Object‑Interaction‑Place) 将视频帧压缩成 **稀疏、语义化** 表示。  
  2. **事件去重**：在线检测时间‑空间冗余，极大降低推理成本。  
  3. **Chain‑of‑Thought 调优的 LLM**：对事件序列进行逻辑推理并生成可解释的威胁报告。  
- **实测**：在 **XD‑Violence** 与 **UCF‑Crime** 上，检测 **AP** 提升 **≈ 6%**，同时实现 **实时 (≈30 FPS)** 处理并生成 **自然语言解释**。  

#### 8. 超球面增量学习 —— **Hyperbolic Coarse‑to‑Fine Few‑Shot CIL**  
- **创新点**：将 **特征提取器** 嵌入 **Poincaré 球**，利用 **超球面对比损失** 与 **全连接层** 在超球面上直接进行分类。  
- **少样本增强**：通过 **最大熵分布** 在超球面上采样生成额外特征，有效抵消少样本导致的过拟合。  
- **实验**：在 **C2FSCIL** 公共基准上，粗粒类准确率提升 **+2.3%**，细粒类提升 **+4.1%**。  

#### 9. 训练‑免费多风格融合 —— **AMSF**  
- **架构**：  
  - **语义 token 分解** 将每张参考风格图像转化为一组 **语义 token**。  
  - **自适应注入**：在每个交叉注意层中注入所有风格 token。  
  - **相似度感知再加权**：在每一步 denoising 中根据 token 与当前噪声特征的相似度动态调节权重，实现 **可控且平衡的多风格融合
