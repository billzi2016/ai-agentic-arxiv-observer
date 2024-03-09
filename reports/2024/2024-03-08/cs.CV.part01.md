# 2024-03-08 · cs.CV · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑08 计算机视觉（cs.CV）当日研究动态报告**  
（共计 83 篇论文，本文依据标题与摘要逐条归纳，未进行任何推断或添改，仅在保持原文信息的前提下对技术细节进行解释性展开）

---

## Ⅰ. 研究热点概览

| 热点方向 | 代表性技术 | 关键趋势 |
|----------|------------|----------|
| **① Diffusion‐驱动的生成与编辑** | StereoDiffusion、PrimeComposer、InstructGIE、Face2Diffusion、ELLA、XPSR、STIG、VideoElevator、CogView3、Improving Diffusion via AOT、DiffuLT | - 训练‑free 或轻量化的 **latent‑diffusion** 改造（StereoDiffusion、PrimeComposer）<br>- **多模态/语言引导** 的编辑与高层语义对齐（InstructGIE、ELLA、XPSR）<br>- **质量提升** 通过频谱校正或最优传输（STIG、AOT）<br>- **生成效率** 与 **分辨率层级** 的级联或继承（CogView3、VideoElevator） |
| **② 3D 结构重建、点云处理与可视化** | DITTO、CRM、REPS、UFORecon、ERASOR++、PU‑VoxelNet、GSEdit、MUC、LanePtrNet、DualBEV、DiffSF、OccFusion | - **双潜在空间** (点+网格) 以兼顾细节与稳健性（DITTO）<br>- **卷积‑U‑Net** 结合三视图生成 triplane（CRM）<br>- **基于重构评分** 的点云抽样保持细粒结构（REPS）<br>- **视角/相机无标定** 的多人捕获（MUC）<br>- **自适应稀疏/动态路由** 促进跨视角一致（UFORecon） |
| **③ 协同感知、自动驾驶感知与多模态融合** | ActFormer、DyRoNet、RadarDistill、DualBEV、LVIC、DyRoNet、RadarDistill、DualBEV、DyRoNet、DualBEV、DyRoNet | - **Transformer‑based 主动查询** 让机器人只接收相关摄像头信息（ActFormer）<br>- **低秩+动态路由** 使感知在流式场景下保持低延迟（DyRoNet）<br>- **跨模态知识蒸馏** 将 LiDAR 特征迁移至稀疏 Radar（RadarDistill）<br>- **统一的视角变换** 融合 3D‑2D/2D‑3D两种 BEV 架构（DualBEV） |
| **④ 跨域适应、通用化与大模型迁移** | Agile Multi‑Source‑Free DA、Bi‑ATEN、XPSR、ELLA、ELLA、CLIP‑Gaze、PromptIQA、PromptIQA、LLM‑驱动的 OOD 生成（Beyond Finite Data） | - **无源数据** 多源域适配只调节少量瓶颈层（Bi‑ATEN）<br>- **跨模态先验**（MLLM）帮助超分辨率时保持语义一致（XPSR）<br>- **Prompt‑based 任务适配**（PromptIQA）实现 IQA 的需求快速切换<br>- **语言模型推理** 用作 OOD 域外推（Beyond Finite Data） |
| **⑤ 多模态大语言模型（MLLM）在视觉任务中的协同** | ELLA、CLIP‑Gaze、Debiasing MLLM、PromptIQA（利用提示库）、VLM‑PL、Vision‑Language 对齐（VCM‑PL） | - **LLM 与 Diffusion** 的时序语义对齐（ELLA）<br>- **视觉‑语言跨模态提示** 强化凝视估计（CLIP‑Gaze）<br>- **后处理去偏** 通过无训练校准抑制 LLM 先验导致的幻觉（Debiasing MLLM） |
| **⑥ 医疗/生物/专业视觉** | Med3DInsight、ContrastDiagnosis、APPLE、PEEB、HistGen、Micro‑action‑52、Face2Diffusion、SynthPrivInfo、AI‑Assist for Fungal Art, etc. | - **3D 医学图像 + 2D MLLM** 通过 Plane‑Slice‑Aware Transformer 跨模态提升分割/分类（Med3DInsight）<br>- **对比学习** 在肺结节诊断中提供案例推理解释（ContrastDiagnosis）<br>- **隐私‑感知扰动** 在分割网络 latent 中实现公平性（APPLE）<br>- **可解释 / 可编辑** 的 CLIP‑驱动部件分类（PEEB） |
| **⑦ 细粒任务与评价** | PromptIQA、SMOT、SMOTer、BenSMOT、Semantic MOT、Audio‑Synchronized Visual Animation、Feature CAM、FDD、STIG、VideoElevator | - **“何”和“何处”** 的统一（SMOT）引入轨迹 + 语义描述/交互 caption<br>- **对生成图像频谱** 的专门优化（STIG）<br>- **基于对比学习的频谱度量**（FDD）更匹配结构合理性<br>- **音频驱动动画** 通过跨模态同步实现动态内容（ASVA） |

---

## Ⅱ. 代表性工作深度拆解（按热点分组）

### 1. Diffusion‑驱动的生成、编辑与提升

| 论文 | 关键贡献 | 主要方法细节 | 实验与效果 |
|------|----------|---------------|------------|
| **StereoDiffusion** | **训练‑free** 立体图像生成，直接在 Stable Diffusion latent 中完成左‑右视差构造 | - 使用左图生成 disparity map，随后通过 **Stereo Pixel Shift** 与 **Symmetric Pixel Shift Masking Denoise** 生成右图 latent<br>- 修改 self‑attention 以同步左右视图 | 在多项量化指标上实现 **SOTA**，且不需要 Fine‑tuning 或后处理 |
| **PrimeComposer** | 训练‑free **图像合成**，针对“前景‑背景”局部编辑 | - **Correlation Diffuser** 将主题自注意力层与参考对象/背景交互<br>- **Region‑constrained Cross‑Attention** 限制主题 token 的影响范围，减少边缘伪影<br>- **Progressive噪声层** 采用多噪声层级快速推理 | 以 **最快的推理速度** 超越现有方法，量化指标（FID、LPIPS）显著提升 |
| **InstructGIE** | 提升 **图像编辑** 的通用化能力，利用 **VMamba Block** 与 **editing‑shift matching** | - 增强 **in‑context learning**，通过 **编辑‑shift** 对齐图像内部结构<br>- **Selective area‑matching** 纠正人脸等细节的生成错误<br>- **语言统一** 将文本嵌入与编辑语义对齐 | 在自建 **视觉‑指令** 数据集上训练后，对未见任务依然保持高质量编辑 |
| **Face2Diffusion (F2D)** | 同时兼顾 **身份相似度** 与 **编辑可控性** 的面部个性化 | - **多尺度身份编码器** 分离身份与姿态特征<br>- **Expression guidance** 解耦表情<br>- **Class‑guided denoising regularization** 提升背景文本对齐 | 在 FaceForensics++ 上显著提升身份保持和文本一致性指标 |
| **ELLA** | 为 **文本‑图像 Diffusion** 注入 **大型语言模型（LLM）**，提升对长、复杂提示的对齐 | - **Timestep‑Aware Semantic Connector (TSC)** 动态抽取 LLM 在不同去噪时间步的语义向量<br>- **Efficient Large Language Model Adapter** 实现 无需微调的 LLM‑Diffusion 融合 | 在 **DPG‑Bench**（1000 条密集提示）上显著超过 SOTA，尤其在多物体属性/关系的忠实度上 |
| **Improving Diffusion via Approximated Optimal Transport (AOT)** | 将 **Optimal Transport** 近似嵌入扩散训练，降低 ODE 曲率和采样截断误差 | - 训练阶段加入 **AOT** 正则化，使 denoiser 输出更接近真实分布<br>- 同时用于 **diffusion 判别器的引导** | 仅 **27‑29 NFEs** 即实现 FID ≈ 1.7，显著领先同等采样步数的模型 |
| **STIG** | 通过 **对比学习 + 频谱滤波** 消除 GAN / Diffusion 生成图像的频谱异常 | - 将生成图像映射到 **频谱空间**，使用 **contrastive loss** 强迫其接近真实频谱分布<br>- 兼容 GAN 与 Diffusion | 在 8 大生成数据集上 FID 与 **log‑frequency distance** 均大幅下降；对抗检测器对该处理后图像的识别率下降 |
| **DiffuLT** | **长尾识别** 中首次使用 Diffusion 生成平衡 Proxy，代替传统重采样/加权 | - 用 **仅在长尾数据上训练的随机 Diffusion** 生成少数类样本<br>- 通过 **过滤机制** 去除“有害”生成图像 | 在 CIFAR‑10/100‑LT、ImageNet‑LT 上实现 **SOTA**，且无需外部数据或预训练模型 |
| **CogView3** | **级联 Diffusion**：低分辨率→高分辨率，首次引入 **Relay Diffusion** | - 第一阶段生成低分辨率图像，第二阶段通过 **relay‑based super‑resolution** 放大<br>- 训练/推理成本均约为 SDXL 的 **1/2** | 人类评估提升 77%，蒸馏版推理时间仅 **1/10** SDXL |
| **VideoElevator** | **训练‑free** 利用强大的 T2I Diffusion 来提升 T2V 视频质量 | - **Temporal motion refining** 用 T2V 恢复帧间一致性<br>- **Spatial quality elevating** 将噪声重新映射至 T2I，以获得更清晰细节 | 在多种 T2V/T2I 组合下显著提升帧质量并支持风格化生成 |

> **科普解释**：Diffusion 模型通过逐步向噪声添加再逆向去噪来生成图像。上述工作要么在**latent 空间**直接操作以实现立体视差、快速编辑；要么把 **语言模型** 的丰富语义注入去噪过程，让模型更懂长文本；要么借助 **最优传输/频谱对齐** 让生成图像在统计属性上更接近真实图片；还有把 **生成模型当作数据增强**（DiffuLT），帮助解决少样本类别的学习难题。

---

### 2. 3D 重建、点云与视图融合

| 论文 | 关键贡献 | 方法要点 | 实验亮点 |
|------|----------|----------|----------|
| **DITTO** | **双潜在拓扑**（点 + 网格）用于 **噪声/稀疏点云** 的隐式 3D 重建 | - **Dual latent encoder**：并行并递归交互点、网格 latent<br>- **Dynamic sparse point transformer** 在 dual layer 中细化点 latent<br>- **Integrated implicit decoder** 融合两种 latent 输出 | 在对象级与场景级数据集上对 **细薄结构**（如椅子腿）恢复显著优于单一 latent 方法 |
| **CRM** | **卷积‑U‑Net** + **triplane** 直接从单图生成高保真 3D 纹理网格，10 s 推理 | - 将单张图像投射为六张正交视图，输入 U‑Net 生成高分辨率 triplane<br>- 使用 **Flexicubes** 进行端到端的纹理网格优化 | 与 LRM、Transformer‑based 生成对比，纹理细节和几何一致性更好 |
| **REPS** | **基于重构的点云采样**：通过**点/形状重构**评估每个点的重要性，避免聚类失真 | - **Global‑Local Fusion Attention (GLFA)** 融合全局与局部特征<br>- 两阶段重构：**点级** 与 **形状级** | 在多任务（分类、检测）上保持原始结构，采样后性能下降最小 |
| **UFORecon** | **视图组合鲁棒**：即使输入视角组合不佳仍能恢复高质量隐式表面 | - **Cross‑view matching transformer** 捕获全局视图关联<br>- **Correlation frustums** 与 **pairwise similarity priors** 编码视图一致性 | 在 **任意视组合** 场景下均超越传统方法，且在有利视图条件下仍保持最佳 |
| **ERASOR++** | **动态目标剔除**：改进基于 **Egocentric Ratio** 的点云动态对象过滤 | - **Height Coding Descriptor** 将高度差与层次信息融合<br>- **Height Stack / Ground Layer / Surrounding Point Tests** 精细判别动态体素 | 在公开数据集上精度、效率均优于前代，适用于后续 SLAM、导航 |
| **PU‑VoxelNet** | **任意尺度点云上采样**：基于 **Voxel** 表示和 **密度引导重采样** | - Voxel 为网格空间提供 **预定义格点**，预测每格的点密度<br>- **Density‑guided grid resampling** 消除采样离群 | 在固定与任意倍率上均超过 SOTA，尤其在细粒度曲面保留上表现突出 |
| **GSEdit** | **Gaussian Splatting** 为核心的 **3D 对象编辑**，配合 Diffusion 进行风格/外观修改 | - 通过 **SDS loss** 将文本指令映射到 Gaussian 体素的外观<br>- 支持 **三角网格** 与 **DreamGaussian** 生成的 Gaussians 作为输入 | 与 NeRF‑MLP 方法相比，编辑速度提升至分钟级，且视角一致性保持良好 |
| **MUC**
