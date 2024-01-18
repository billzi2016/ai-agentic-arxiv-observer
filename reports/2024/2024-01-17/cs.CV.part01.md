# 2024-01-17 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑17 cs.CV 每日研究动态报告  
**类别**：计算机视觉（Computer Vision）  
**文献数量**：共 52 篇（第 1/1 部分）

---

## 一、当日热点概览  

| 热点方向 | 涉及篇数 | 代表性工作 | 关键创新点 |
|----------|----------|------------|------------|
| **1. 对抗安全 & 可信检测** | 4 | Adv‑Pruning、AG‑FAS、Stochasticity‑aware No‑Reference PCQA、Instance‑Segmentation 纹理偏差分析 | 同时兼顾 impersonation 与 dodging 的 **双向对抗生成**；利用 **De‑fake Face Generator** 提供跨域真实‑伪 cue；通过 **CVAE** 对主观 MOS 的随机性建模；大规模评测揭示 **模型纹理偏差** 与 **网络深度/动态结构** 对鲁棒性的影响。 |
| **2. 边缘/分布式推理的高效可靠** | 5 | Fluid DyDNN、Dynamic DNN + Runtime Management、Vision Mamba、LadaGAN、Fluid Dynamic DNNs | **嵌套增量训练** 让子网络独立/组合运行，实现容错；**动态超网络 + 硬件资源调度** 在 Jetson Xavier NX 上实现 2.4× 速度提升；**双向 State‑Space Model (Mamba)** 取代自注意力，显著降低显存与计算；**线性加性注意力 Transformer** (LadaGAN) 在生成对抗网络中削减均方复杂度。 |
| **3. Diffusion 与生成模型的突破** | 9 | VideoCrafter2、Compose & Conquer、PADS、SceneVerse、Vlogger、TextureDreamer、Consistent3D、UniVG、LadaGAN | **分层/双阶段微调**（VideoCrafter2）将低质量视频的时空模块与高质量图像解耦；**深度‑3D 位置控制**（Compose & Conquer）引入深度解耦训练与软引导；**任务无关的 3D 姿态先验**（PADS）实现“一键式”姿态分析；**百万级 3D‑V‑L 数据**（SceneVerse）推动统一预训练框架 GPS；**长篇 Vlog 生成**（Vlogger）把 LLM 当导演、扩展 Diffusion 为 ShowMaker；**几何‑感知 Score‑Distillation**（TextureDreamer）实现 few‑shot 纹理迁移；**确定性 ODE 采样**（Consistent3D）缓解 SDS 随机崩塌；**统一模态视频生成**（UniVG）通过 **Biased Gaussian Noise** 与 **Multi‑condition Cross‑Attention** 支持多任务。 |
| **4. 3D 感知、NeRF 与开放词汇** | 7 | ICON、IPR‑NeRF、GARField、POP‑3D、Tri²‑plane、Consistent3D、SceneVerse | **增量置信度 (ICON)** 通过相机运动平滑自适应权重，实现 **无姿态初始化** 的 NeRF 训练；**扩散水印**（IPR‑NeRF）为 NeRF 版权提供黑盒/白盒双模保护；**尺度条件 3D 亲和特征场**（GARField）实现层次分组；**开放词汇体素占据**（POP‑3D）通过 **三模自监督** 学习 2D‑3D‑语言共享表征；**多尺度 tri‑plane**（Tri²‑plane）提升体积头像细节；**确定性 ODE 采样**（Consistent3D）提升文本‑3D 生成质量。 |
| **5. 多模态遥感 & 大语言模型** | 5 | Remote‑Sensing ChatGPT、Cloud‑Snow Detection with Noisy Labels、Hearing‑Loss Detection from Facial Expressions、COCO‑ALL IFT、SMDNet | **ChatGPT 作为任务规划器** 通过视觉提示调用遥感模型实现端到端指令；**课程学习+噪声标签** 对云/雪检测提升鲁棒性；**自监督表情预训练+对抗去年龄偏差** 检测听力障碍；**更丰富指令的 COCO‑derived IFT 数据** 改善多轮对话；**SMDNet** 将 **Siam‑U2Net** 与 **Diffusion Implicit Model** 融合，提升高分辨遥感变化检测。 |
| **6. 点云 / 激光雷达时序建模** | 4 | Stochasticity‑aware No‑Reference PCQA、Enhancing Lidar‑based Object Detection in Adverse Weather、CrossVideo、Continuous Piecewise‑Affine Motion Model | **CVAE‑驱动的概率 PCQA** 捕捉 MOS 随机性；**时间偏移增强** 对点云序列提升雨/雾下检测；**跨模态对比学习**（CrossVideo）利用点云视频 ↔ 图像视频实现自监督；**CPAB 变形** 为图像动画提供连续分段仿射运动模型。 |
| **7. 医学影像、特殊场景检测** | 5 | Cross‑modality Guidance‑aided Multi‑modal MRI Tumor Grading、Generalized Face Liveness Detection via De‑fake Generator、Objects With Lighting、PixelDINO、Dental Radiography Segmentation Review | **双注意力 + 跨模态引导** 在多序列 MRI 上实现高效肿瘤分级；**De‑fake Face Generator** 为活体检测提供异常 cue；**真实‑光照数据集** 支持对象重照明评估；**PixelDINO** 用半监督提升永久冻土滑坡监测；**系统性文献综述** 总结 CNN 在牙科影像分割的最新进展。 |
| **8. 其他理论与应用探索** | 9 | PADS、P²OT、Deep Imbalanced Clustering (P²OT)、On‑Off Pattern & PathCount Encoding、Groebner Basis Solver Stability、Event‑Based VO for Non‑Holonomic Vehicles、Tight Fusion of Events & IMU, etc. | **Diffusion‑驱动的 3D 姿态先验**（PADS）实现任务无监督适配；**渐进部分最优传输**（P²OT）解决深度不平衡聚类； **On‑Off / PathCount** 为网络可解释性提供新视角； **变量重排 + 分类器** 在几何求解中实现在线求解器选择； **基于 Ackermann 运动约束的纯事件 VO** 实现无光照限制的稳健估计； **事件‑IMU 融合** 用三视张量直接估计速度。 |

---

## 二、专题详解  

### 1️⃣ 对抗攻击与可信检测  
1. **Rethinking Impersonation and Dodging Attacks on Face Recognition Systems**  
   - 传统对抗攻击只关注 **impersonation**（目标攻击），忽视 **dodging**（逃避）在黑盒场景下的成功率。  
   - 提出 **Adv‑Pruning**：在已有对抗样本上 **Priming → Pruning → Restoration** 三阶段细化。  
   - 通过 **Adversarial Priority Quantification** 量化扰动区域优先级，剔除对模型输出变化最小的区域；随后 **Biased Gradient Adaptation** 在保留关键特征的同时增强 dodging 能力。  
   - 实验表明在多种 FR 系统上同时提升两类攻击成功率，优于最新攻击基线。  

2. **Generalized Face Liveness Detection via De‑fake Face Generator (AG‑FAS)**  
   - 解决活体检测跨域泛化差的问题，利用大规模真实人脸数据训练 **De‑fake Face Generator (DFG)** 学习“真实”人脸的分布。  
   - 将输入人脸与 DFG 生成的“真实版”做差异，得到 **anomalous cue**，用于 **Off‑real Attention Network (OA‑Net)** 聚焦伪造区域。  
   - 在 9 大公开数据集上实现跨域最先进的防欺骗性能，且提供理论分析支撑异常 cue 的有效性。  

3. **Stochasticity‑aware No‑Reference Point Cloud Quality Assessment**  
   - 传统 PCQA 将 MOS 看作确定映射，忽视主观评分的随机性。  
   - 引入 **Conditional Variational Auto‑Encoder (CVAE)**，实现 **Prior → Posterior → Quality Rating Generator** 三模块，模拟不同评测者的评分分布并综合为最终预测。  
   - 在多个 PCQA 数据集上显著超越已有方法，并表现出跨数据集的鲁棒性。  

4. **Trapped in texture bias? A large scale comparison of deep instance segmentation**  
   - 通过系统评测 68 种实例分割模型（Mask RCNN, Swin‑Transformer, YOLACT++ 等）在 **Texture OOD** 基准上的表现，探讨模型对纹理偏差的鲁棒性。  
   - 发现 **YOLACT++、SOTR、SOLOv2** 对纹理外扰更稳健；**模型深度与动态结构** 是提升鲁棒性的关键，而训练 schedule、数据增强、预训练影响相对有限。  

> **趋势**：对抗安全与跨域鲁棒性正从单一方向（仅针对攻击或仅针对噪声）向 **多目标、概率建模、跨域先验** 方向演进，尤其是将大规模真实数据或生成模型作为 **知识源**（如 DFG、CVAE）来提升系统泛化。  

---

### 2️⃣ 边缘/分布式推理的高效可靠  
1. **Fluid Dynamic DNNs for Reliable and Adaptive Distributed Inference on Edge Devices**  
   - 引入 **Fluid DyDNN**：通过 **嵌套增量训练** 使子网络能够 **独立或组合** 运行。  
   - 在 Arm CPU 上针对 MNIST 场景验证：单设备失效时仍可继续推理；全体设备正常时可在 **High‑Accuracy** 与 **High‑Throughput** 两种模式切换，分别匹配静态 DNN 与动态 DNN 的精度/速度上限。  

2. **Dynamic DNNs and Runtime Management for Efficient Inference on Mobile/Embedded Devices**  
   - 将 **Dynamic Super‑Network** 与 **层级运行时资源调度** 同时优化。  
   - 在 Jetson Xavier NX 上对 ImageNet 推理实现 **2.4×** 加速（同等 Top‑1）或 **5.1%** 精度提升（等时延）。  
   - 通过 **DVFS+网络动态子结构** 实时调节，在单模型部署时降低 19% 能耗，在双模型并发时降低 89% 能耗。  

3. **Vision Mamba: Efficient Visual Representation Learning with Bidirectional State Space Model**  
   - 采用 **Mamba** 结构（基于 State‑Space Model）取代自注意力，加入 **双向** 递归与 **位置嵌入**，构建通用视觉骨干 **Vim**。  
   - 在 ImageNet、COCO、ADE20K 上均超越 DeiT，且 **2.8×** 推理加速、GPU 显存节省 86.8%（1248×1248 输入）。  

4. **Efficient generative adversarial networks using linear additive‑attention Transformers (LadaGAN)**  
   - 设计 **Ladaformer**：线性加性注意力每个 head 只产生 **一个注意力向量**，降低二次复杂度。  
   - LadaGAN 在生成器与判别器均使用 Ladaformer，兼顾 **训练稳定性** 与 **资源高效**，在多分辨率基准上跑赢传统卷积 GAN 与 Transformer‑GAN，同时耗费的算力仅为 Diffusion Model 的几个百分点。  

5. **Fluid Dynamic DNNs (重复出现)** – 已在 1 中说明。  

> **趋势**：在资源受限的 Edge 场景，**可拆解子网络、动态超网络 + 硬件感知调度** 成为提升可靠性与吞吐的主流思路；**新型序列建模（Mamba、线性注意力）** 正在取代传统自注意力，显著降低显存/算力壁垒，为“大模型+边缘”生态奠定基础。  

---

### 3️⃣ Diffusion 与生成模型的突破  

| 论文 | 关键技术 | 任务/场景 | 实验亮点 |
|------|----------|-----------|----------|
| **VideoCrafter2** | **时空模块耦合度调控**：仅 fine‑tune 空间模块 (使用高质量图像) → 将低质量视频的时序特性保留，同时提升画质 | 文本‑到‑视频生成 | 在画质、运动、概念组合三项指标上显著超越仅用 WebVid‑10M 训练的模型 |
| **Compose and Conquer (CnC)** | **Depth‑disentanglement training** + **Soft guidance**；使用 **synthetic image triplets** 学习相对深度 | 条件 Diffusion（多对象、三维布局） | 能在不同深度平面上精准定位对象，且无需额外定位标注 |
| **PADS: Plug‑and‑Play 3D Human Pose Analysis via Diffusion** | **任务无关的 3D Pose
