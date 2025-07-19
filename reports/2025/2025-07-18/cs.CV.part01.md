# 2025-07-18 · cs.CV · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑18 cs.CV 当日研究动态报告  

**文献总数：60 篇**  
本文在严格遵守每篇摘要原意的前提下，对当日全部稿件进行梳理、归类与点评，力求清晰呈现热点方向、代表性工作、技术新颖点以及可能的研究趋势。文中专有名词、模型、数据集均保留英文原词。

---

## Ⅰ 热点方向概览  

| 方向 | 涉及篇数 | 关键关键词 |
|------|----------|------------|
| **3D 重建 / 神经场 (NeRF、SDF、Gaussian Splatting)** | 9 | NoiseSDF2NoiseSDF、EPSilon、PCR‑GS、TimeNeRF、DreamScene、3D Gaussian Splatting、Hybrid‑based Avatar、Neural Radiance Fields、Gaussian Splatting |
| **扩散模型在图像/视频恢复与生成** | 12 | Diffusion‑FSCIL、DynFaceRestore、PoemTale Diffusion、DiViD、EVS、One‑step Burst SR、PW‑FNet、MaskHOI、Learning Deblurring Texture Prior、Hallucination Score、DreamScene、Diffusion‑FSCIL |
| **视频大语言模型（Video‑LLM）与交互式推理** | 5 | CoTasks、Team of One、ClearVQA、Document Haystack、Video‑LLM 交互（Chain‑of‑Thought） |
| **多模态协同感知（V2X、跨传感器、IoT）** | 5 | HeCoFuse、GRAM‑MAMBA、SkySense V2、Enhancing LiDAR Point Features、Quantum‑assisted Building Segmentation |
| **自监督 / 基础模型（Foundation / SSL）** | 6 | SkySense V2、Franca、SuperCM、SuperCM、GOSPA/T‑GOSPA、Feature‑Engineering Revived |
| **隐私保护 & 安全** | 4 | Evaluation of Human Visual Privacy Protection、Tackling fake images in cybersecurity、Unmasking Performance Gaps (anonymization vs. anomaly detection)、VLA‑Mark (Watermarking) |
| **医学/生物/工业应用** | 5 | Localized FNO for Hemodynamic Upsampling、Deep Learning for Tunnel Crack Detection、Plant Nutrient Deficiency via Multi‑Spectral Imaging、Deep Learning for Scoliosis Assessment、QuantEIT (EIT 耦合量子电路) |
| **其他创新** | 14 | 经典机器学习特征融合、Quantum‑assisted Attention U‑Net、Transformer‑based buoy‑chart fusion、Meta‑learning for Re‑ID, 3D Hand‑Object Interaction, GOSPA/T‑GOSPA, etc. |

> **总体趋势**  
1. **扩散模型从 “单一生成” 向 “多任务协同、感知提升、质量控制” 方向快速渗透**，包括去模糊、超分、纹理先验、 hallucination 抑制以及在少样本增量学习中的特征 replay。  
2. **神经场（NeRF、SDF）在噪声鲁棒、实时推理、跨时空建模上出现一系列轻量化、噪声自适应的方案**，如 NoiseSDF2NoiseSDF、EPSilon、TimeNeRF 等。  
3. **视频大语言模型（Video‑LLM）开始关注细粒度、链式推理（CoT）和交互式澄清**，CoTasks、Team of One、ClearVQA 对“可解释推理”提供了新的基准。  
4. **跨模态 V2X 与 IoT 感知向 “异构传感器自适应融合” 与 “轻量化注意力” 迁移**（HeCoFuse、GRAM‑MAMBA），兼顾高效与鲁棒。  
5. **自监督/基础模型在遥感、多模态、医学等领域继续统一统一大模型框架**（SkySense V2、Franca），并通过专用的 patch‑merge 与 modality‑prompt 解决分辨率、特征稀疏等遥感难点。  
6. **隐私评估、假图像检测、模型防篡改的系统性基准开始出现**（HR‑VISPR、StyleGAN 剖析、VLA‑Mark），提供了衡量安全性的统一尺度。  

下面按上述方向展开详细介绍。每篇都列出 **核心贡献**、**方法亮点**、**实验对象/数据集** 与 **意义**，便于非专业读者快速把握技术要点。

---

## Ⅱ 3D 重建与神经场系列  

| 序号 | 标题 | 核心贡献 & 方法亮点 | 实验对象 / 数据集 | 评述 |
|------|------|----------------------|-------------------|------|
| **1** | **NoiseSDF2NoiseSDF: Learning Clean Neural Fields from Noisy Supervision** | 将 2D 图像领域的 **Noise2Noise** 思路迁移到 3D **神经 SDF**；对噪声点云仅用 **MSE** 在 **noisy SDF** 之间进行监督，网络自我去噪。 | ShapeNet、ABC、Famous、Real（点云噪声基准） | 解决低价扫描仪导致的噪声点云问题，在不需要干净标签的情况下提升表面重建精度。 |
| **6** | **EPSilon: Efficient Point Sampling for Lightening of Hybrid‑based 3D Avatar Generation** | 提出 **Empty Ray Omission (ERO)** 与 **Empty Interval Omission (EIO)** 两步剔除空点；仅保留衣物/网格占据空间的采样点，显著降低 **NeRF** 变形成本。 | 人体动画（单目视频） | 在保持细节的同时实现 **≈20×** 推理加速、**≈4×** 训练收敛提升，对实时 Avatar 生成意义重大。 |
| **33** | **PCR‑GS: COLMAP‑Free 3D Gaussian Splatting via Pose Co‑Regularizations** | 两路正则：① **DINO** 特征再投影约束；② **小波频率** 约束用于旋转校正；在 **无姿态** 情况下实现高质量 **3D‑GS**。 | 多场景非结构化图像/视频 | 解决基于 **3D‑GS** 对相机路径剧烈变化的鲁棒性问题，提出的共同正则显著提升姿态估计。 |
| **35** | **TimeNeRF: Building Generalizable Neural Radiance Fields across Time from Few‑Shot Input Views** | 将 **多视图立体**、**NeRF** 与 **时序解耦** 结合，使用 **Few‑Shot** 跨时间推理；实现 **日夜、季节** 等时间维度的隐式场。 | 多场景真实数据（无专门时序数据集） | 为元宇宙、AR/VR 中 **时变 3D 场景** 的快速构建提供了通用框架。 |
| **40** | **DreamScene: 3D Gaussian‑based End‑to‑end Text‑to‑3D Scene Generation** | 完整流水线：**GPT‑4** 产生对象及空间约束 → **Hybrid‑graph** 布局 → **FPS** 多时刻采样 + 重建优化 → **Progressive Camera Sampling** 保证全局一致。 | 文本‑到‑3D（公开示例） | 通过 **Gaussian Splatting** 与 **语言规划** 结合，突破了过去 “单对象‑文本‑3D” 的限制，实现可编辑、动态的完整场景生成。 |
| **9** | **MaskHOI: Robust 3D Hand‑Object Interaction Estimation via Masked Pre‑training** | 基于 **MAE** 的领域预训练；**Region‑specific Mask Ratio Allocation** 与 **Skeleton‑driven hand masking** 让手部几何信息更易恢复；**Masked SDF** 预测帮助跨 2D‑3D 桥接。 | 手‑对象交互（单目 RGB） | 通过细粒度掩码策略克服手部遮挡与几何歧义，在同类任务中显著提升姿态估计精度。 |
| **10** | **HeCoFuse: Cross‑Modal Complementary V2X Cooperative Perception with Heterogeneous Sensors** | **层级融合**（channel‑wise + spatial attention） + **自适应分辨率** 调节；针对 **Camera/LiDAR/Camera+LiDAR** 任意组合实现统一感知。 | TUM‑Traf‑V2X（真实道路） | 在 9 种异构配置中均保持 **21.7‑43.4%** 3D mAP，展示了跨模态协同感知的鲁棒性。 |
| **34** | **Enhancing LiDAR Point Features with Foundation Model Priors for 3D Object Detection** | 引入 **DepthAnything** 预测的稠密深度作为 **LiDAR** 的额外属性；**双路径 RoI**（体素全局 + 点细粒度） + **双向门控融合**。 | KITTI（自动驾驶） | 在稀疏 LiDAR 数据上注入视觉深度先验，显著提升检测精度。 |
| **22** | **Localized FNO for Spatiotemporal Hemodynamic Upsampling in Aneurysm MRI** | **Localized Fourier Neural Operator (LoFNO)** 融合 **Laplacian eigenvector** 几何先验 + **EDSR** 上采样，实现血流场与壁面剪切应力的高分辨率预测。 | 脑动脉瘤 MRI（临床流场） | 解决医学 MRI 低分辨率、噪声大的痛点，提供诊断级别的血流分析。 |

> **技术趋势**：  
- **噪声自适应学习**（NoiseSDF2NoiseSDF）与 **空点剔除**（EPSilon）共同指向“只在信息密集区域计算”，显著削减渲染/变形开销。  
- **无姿态/跨时间的通用化**（PCR‑GS、TimeNeRF）展示了 **NeRF** 系列正在摆脱对高质量相机轨迹的依赖，迈向更灵活的现场部署。  
- **跨模态感知**（HeCoFuse、DepthAnything + LiDAR）表明 **视觉基础模型** 正在向 **稀疏感知（LiDAR）** 注入密集语义，提升传统点云检测。  

---

## Ⅲ 扩散模型在图像/视频恢复、生成与质量控制  

| 序号 | 标题 | 关键技术 | 实验任务 / 数据集 | 主要结果 |
|------|------|----------|-------------------|----------|
| **2** | **Learning Deblurring Texture Prior from Unpaired Data with Diffusion Model** | 基于 **Diffusion Model** 学习 **纹理先验**；关键部件：**Texture Prior Encoder (TPE)**、**TTformer** 中 **FM‑MSA**；加入 **Wavelet‑based adversarial loss**。 | 无配对模糊‑清晰图像（真实模糊） | 在常用去模糊基准上超越 SOTA，尤其在高频纹理保留上表现突出。 |
| **3** | **Efficient Burst Super‑Resolution with One‑step Diffusion** | **一次性 diffusion** + **高阶 ODE 采样器** + **知识蒸馏**；显著压缩运行时间至 **1.6%** 基线。 | Burst LR 图像（多帧） | 在 PSNR、LPIPS 上保持与完整 diffusion 相当的质量。 |
| **4** | **CoTasks: Chain‑of‑Thought based Video Instruction Tuning Tasks** | 将 **CoT** 分解成四个实体级子任务（帧定位、实体跟踪、空间‑时间关系），嵌入视频‑LLM 输入。 | NeXT‑QA、STAR（视频 QA） | LLaVA‑video‑7B **+3.3**，Qwen2.5‑VL‑3B **+17.4** GPT‑4 评测分。 |
| **13** | **PoemTale Diffusion: Minimising Information Loss in Poem‑to‑Image Generation** | **多阶段 Prompt Refinement** + **Consistent Self‑Attention** 多图一致性生成；新增 **P4I**（1111 首诗）数据集。 | 诗歌‑图像对（创意文本） | 人工与量化评估均显示对抽象诗意的捕捉提升明显。 |
| **16** | **Can Synthetic Images Conquer Forgetting? Diffusion‑FSCIL** | 将 **文本‑到‑图像 Diffusion** 作为 **冻结骨干**，抽取多尺度特征做 **latent replay**；配合轻量 **feature distillation**。 | CUB‑200、mini‑ImageNet、CIFAR‑100（Few‑Shot 类增量） | 在保持旧类表现的同时，新类精度有显著提升，超越现有 FSCIL SOTA。 |
| **17** | **Encapsulated Composition of Text‑to‑Image and Text‑to‑Video Models (EVS)** | **Training‑free** 通过 **T2I diffusion** 对低质 T2V 视频帧进行 **Out‑of‑Distribution** 优化；利用 **Temporal‑only T2V** 确保运动一致。 | 多文本‑视频基准 | 图像质量提升 **1.6‑4.5×** 推理加速，显著抑制帧间闪烁。 |
| **18** | **Learning Spectral Diffusion Prior for Hyperspectral Image Reconstruction** | **Spectral Diffusion Prior (SDP)** + **Spectral Prior Injector Module (SPIM)** 对 HSI 重建进行细节增强。 | MST、BISRNet（两种 HSI 方法） | 提升约 **0.5 dB** PSNR，细节恢复更好。 |
| **23** | **DynFaceRestore: Diffusion‑Guided Blind Face Restoration with Dynamic Blur‑Level Mapping** | 动态映射 **blur‑level → diffusion start‑step**；**closed‑form guidance** + **局部自适应 guidance scaling**。 | 多种未知降解人脸数据 | 在定量指标与视觉质量上均达到 SOTA，兼顾身份保真和细节生成。 |
| **28** | **A Quantum‑assisted Attention U‑Net for Building Segmentation over Tunis using Sentinel‑1 Data** | **Quanvolution** 预处理 → **Attention U‑Net**；在 SAR 数据上实现参数大幅削减。 | Sentinel‑1（突尼斯） | 参数相同情况下精度持平，计算效率提升。 |
| **57** | **Hallucination Score: Towards Mitigating Hallucinations in Generative Image Super‑Resolution** | 基于 **MLLM** 的 **Hallucination Score (HS)**，提供对生成细节是否“凭空”产生的评估；提出 HS 近似函数用于 **diffusion GSR** 微调。 | 多种 GSR 基准 | HS 与人工评价高度相关；使用 HS 代理微调后 hallucination 大幅下降。 |
| **36** | **DiViD: Disentangled Video Diffusion for Static‑Dynamic Factorization** | **DDPM** 编码器分离 **global static token** 与 **per‑frame dynamic tokens**；引入 **时间变 KL‑瓶颈** 与 **正交正则** 防止信息泄漏。 | 多视频基准（运动分离） | 在静态保真与动态迁移任务上均领先已有 VAE/GAN 方法。 |
| **55** | **CLIPTTA: Robust Contrastive Vision‑Language Test‑Time Adaptation** | **软对比损失** 与 **Batch‑aware** 梯度，针对 CLIP 预训练目标；扩展至 **Open‑Set** 场景的 **Outlier Contrastive Exposure (OCE)**。 | 75 数据集（跨域） | 在多数数据集上超过基于熵的 TTA，尤其在防止类崩塌方面表现稳健。 |

> **整体观察**  
- **“无监督/自监督 + 扩散”** 成为主流思路：如 **Diffusion‑FSCIL**、**Learning Deblurring Texture Prior**、**Spectral Diffusion Prior**，通过大模型的 **预训练知识** 来补足真实标签缺失。  
- **质量控制**（Hallucination Score、DynFaceRestore 的动态步长、DiViD 的信息泄漏抑制）显示社区
