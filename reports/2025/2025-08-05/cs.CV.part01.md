# 2025-08-05 · cs.CV · Part 1/1

> 论文数：124 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑05  cs.CV 当日研究动态报告**  
（共 124 篇论文，全文基于摘要原文撰写，未作任何捏造）

---

## Ⅰ. 本日研究热点概览

| 热点方向 | 关键技术点 | 代表性工作（题目） |
|----------|------------|-------------------|
| **鲁棒图像去噪与尺度等变性** | 引入**Scale‑Equivariance**、异构归一化、交互门控 | 1. *Towards Robust Image Denoising with Scale Equivariance* |
| **扩散模型的负采样与 prompt 优化** | 负提示（negative prompting）与 classifier‑free guidance（CFG）结合、无外部资源的自适应负采样 | 2. *Diffusion Models with Adaptive Negative Sampling Without External Resources* |
| **多域/跨域学习与适配** | LoRA 子空间分离、边缘‑RGB 跨域适配、动态特征校准、互补模态对齐 | 3‑5、7‑8、14‑15、18‑19 |
| **大模型安全与对抗攻击** | 针对 Transformer 检测器的注意力攻击、隐私保护的对抗扰动、NSFW 生成过程中的即时检测 | 5、39、41、44 |
| **视觉基础模型（VFM）在下游任务的层次校准** | 多粒度特征校准、跨模态对齐、对齐‑分离策略 | 7、13、15、21、34、36、57 |
| **3D Gaussian Splatting（3DGS）压缩、鲁棒与实时渲染** | 自适应重要度评分、稀疏特征增强、Order‑Independent Transparency、鲁棒特征增强 | 9‑10、17‑18、23‑24、33、36 |
| **长时视频理解与多模态大语言模型（MLLM）** | 场景局部化帧分组、跨视频人物桥接、视频问答、长视频生成规划 | 8、11、12、20、28、58、60、114 |
| **数据集、基准与任务标注** | 新的多模态遥感、建筑火灾、人体交互、医学报告、统计报告等 | 24、26、30‑31、43、45、56、95 |
| **少样本 / 零样本学习** | 因果 disentanglement、基于 LLM 的概念生成、跨模态对齐、低位量化 | 22、52、63、70、81、92 |
| **模型压缩、量化与高效推理** | 训练‑免费采样加速、可分离注意力、参数‑高效 LoRA、FPGA‑友好稀疏网络 | 29、38、40、45、48、64、66、71、78、86、99 |

> **总体趋势**：① **跨模态协同**（VFM ↔ LLM ↔ 视觉）成为提升鲁棒性与可解释性的核心手段；② **高效推理**（量化、稀疏化、插件‑式模块）在大模型部署上持续突破；③ **安全与伦理**（对抗攻击、隐私保护、NSFW 检测）日益受到关注，形成完整的检测‑防御体系。

---

## Ⅱ. 关键技术进展细分

### 1. 鲁棒图像去噪与尺度等变性
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Towards Robust Image Denoising with Scale Equivariance** | 提出 **Scale‑Equivariance** 作为 OOD 噪声鲁棒性的归纳偏置 | 两大模块：**Heterogeneous Normalization Module (HNM)** 对不同噪声强度的特征分布进行自适应校正；**Interactive Gating Module (IGM)** 用门控机制在信号路径与特征路径间高效信息调度 | 在合成与真实噪声基准（包括空间非均匀噪声）上全面超越 SOTA，代码即将开源 |
| **[34] Monocular Depth Estimation with Global‑Aware Discretization and Local Context Modeling**（虽聚焦深度，但同样强调尺度感知） | 引入 **Global Bin Prediction Module (GBPM)** 通过全局深度箱分布引导局部回归；使用 **GLKAM** 捕获大感受野局部结构 | 在 NYU‑V2、KITTI 两大深度基准取得竞争或领先性能，展示尺度感知对深度/去噪的通用价值 |

> **共性**：均通过**全局‑局部协同**（尺度/箱/门控）提升网络对 **空间异质噪声** 或 **深度尺度** 的适应性；**差异**在于去噪使用特征归一化与门控，而深度估计采用离散化箱预测。

---

### 2. 扩散模型的负采样与 Prompt 优化
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[2] Diffusion Models with Adaptive Negative Sampling Without External Resources (ANSWER)** | 揭示 **负 Prompt** 与 **CFG** 的内在关联，提出 **ANSWER** 只依据单一 Prompt 自动生成负采样 | 训练‑免费、统一适用于任何支持 CFG 的模型；通过内部负向信息提升正向 Prompt 的遵循度 | 在多项图像生成基准（包括人类偏好评测）上，显著优于已有负 Prompt 方法，用户偏好提升 2 倍 |
| **[65] Diffusion Once and Done (DOD)** | 将 **LoRA** 与多降解特征调制结合，实现 **一次采样** 完成全谱图像恢复 | 参数‑高效的条件 LoRA 接入 Stable Diffusion，加入高保真细节增强模块 | 在多种图像恢复任务（去噪、去模糊、去雨）上比传统多步扩散快约 4‑5 倍且保持更好视觉质量 |
| **[78] MAMBO‑G** | 通过 **Guidance‑Magnitude 动态调节** 解决 CFG 前期过大更新导致的收敛缓慢 | 只需统计 “更新/预测” 比例，无需额外训练；兼容 Stable Diffusion v3.5 与 Lumina | 在文本‑图像与文本‑视频生成上实现 2‑4× 加速，保持原始FID/SSIM 基准 |

> **共性**：均围绕 **CFG** 或 **LoRA** 进行 **采样/引导** 优化，目标是 **降低计算成本** 同时 **提升遵循度**；**差异**在于负采样（[2]）侧重“负向信息”，而[DOD] 与 MAMBO‑G 则侧重“一步采样”与 **guidance magnitude** 动态调节。

---

### 3. 多域 / 跨域学习与适配
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[3] Separating Shared and Domain‑Specific LoRAs for Multi‑Domain Learning** | 明确 **共享 LoRA** 与 **域专属 LoRA** 各自所在子空间（列空间 vs. 左零空间） | 通过子空间约束确保两类 LoRA 不相互干扰；在 **UCF101、Kinetics‑400、HMDB51** 三大动作识别数据集上验证 | 在某些数据集上提升显著，且对 LoRA 维度的分析提供新视角 |
| **[4] MoExDA: Domain Adaptation for Edge‑based Action Recognition** | 将 **RGB ↔ Edge** 跨模态适配视作轻量 **MoExDA** 方案，抑制动作识别的静态偏差 | 只需在特征层加入边缘帧，计算边缘‑RGB 互换的对齐损失，实现 **低算力** 高鲁棒 | 在多个动作基准上实现比传统静态偏差校正更高的准确率 |
| **[7] Multi‑Granularity Feature Calibration via VFM for Domain Generalized Semantic Segmentation** | **MGFC** 通过 **粗‑中‑细** 三层特征校准，将视觉基础模型（VFM）层级特征逐层对齐到目标域 | ① 粗粒度捕获全局场景；② 中粒度提升类别判别；③ 细粒度增强高频细节 | 在 DGSS 基准（ImageNet‑A、Cityscapes‑Coarse等）上显著超越 SOTA |
| **[14] CHARM: Collaborative Harmonization across Arbitrary Modalities for Modality‑agnostic Semantic Segmentation** | 引入 **Mutual Perception Unit (MPU)** 实现 **模态间交叉注意**，并采用 **CoL / InE** 双路优化分别学习互补融合与单模态增强 | 对 **弱模态**（如红外、深度）实现大幅性能提升 | 多数据集、不同 backbone 下均表现领先 |
| **[15] CORE‑ReID** | 在 **Person ReID** 的 UDA 场景中融合 **CycleGAN 生成**、**Teacher‑Student 多视图聚类** 与 **Ensemble Fusion** | 引入 **Efficient Channel Attention Block** 与 **Bidirectional Mean Feature Normalization** 进一步提升特征表达 | 在 MSMT‑17、Market‑1501、DukeMTMC‑reID 三大 UDA 基准上取得显著 MAP/Top‑K 增益 |

> **共性**：围绕 **特征空间分离/对齐** 与 **跨模态/跨域适配**；**差异**体现在：① LoRA 子空间约束（[3]）侧重 **参数层面**；② Edge‑RGB 轻量适配（[4]）侧重 **输入模态**；③ VFM 多粒度校准（[7]）强调 **层次细化**；④ CHARM 强调 **互补协作而非同质化**；⑤ CORE‑ReID 将 **生成对抗 + 聚类** 融合至 UDA。

---

### 4. 大模型安全、对抗攻击与隐私保护
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[5] Adversarial Attention Perturbations for Large Object Detection Transformers** | **AFOG**：可学习注意力引导的对抗梯度，**统一** 针对 Transformer 与 CNN 检测器 | 两类 **feature loss** + 可迭代注入的注意力更新，使扰动在 **多框检测** 中更具针对性 | 在 COCO 上对 12 种大型检测 Transformer 攻击成功率提升至 83%，且对 CNN 提升 30.6% |
| **[39] GeoShield** | 首次针对 **VLM** 的 **地理位置泄露** 进行对抗防御，提出 **特征解耦** + **曝光元素定位** + **尺度自适应增强** 三模块 | 在高分辨率、低扰动预算下仍能保持图像语义完整性 | 在多个 VLM（GPT‑4o、LLaVA 等）基准中实现最高的隐私保护成功率 |
| **[41] AVATAR** | 通过 **离策略 (off‑policy) 训练** + **Temporal Advantage Shaping (TAS)** 提升多模态视频 RL 的样本效率与信用分配 | 实现对 **Audio‑Video 对齐** 与 **长程推理** 的强鲁棒性 | 在 MMVU、OmniBench、Video‑Holmes 三大基准上分别提升 5.4、4.9、4.5 分 |
| **[44] FFHQ‑Makeup** | 合成 **高质量、身份保持** 的化妆前后配对数据，为 **美妆相关生成/编辑** 提供安全、可控的训练集 | 基于 **身份‑妆容解耦** 的改进化妆迁移模型，确保 **身份不泄露** | 18K 身份、5 种妆容共 90K 对图像，已开放下载 |
| **[62] WaMo** | 利用 **小波分解** 捕获动作细粒度，提升 **文本‑动作检索** 的语义对齐 | 支持 **多分辨率** 与 **时序重排** 预测，提高 R‑sum 18% 以上 | 在 HumanML3D、KIT‑ML 等数据集上领先 |

> **共性**：围绕 **注意力/特征调制** 或 **对抗噪声** 进行 **攻击/防御**；**差异**在于 **攻击目标**（检测器 vs. VLM）与 **防护层面**（对抗扰动 vs. 隐私保密）。

---

### 5. 视觉基础模型（VFM）在下游任务的层次校准与跨模态对齐
| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|-----------|
| **[7] MGFC**（见上） | 多粒度特征校准提升 **DGSS** | 粗‑中‑细层级校准 | 多域语义分割 |
| **[13] FaceMat** | 首创 **trimap‑free、uncertainty‑aware** 脸部 matting，解决 occlusion | 两阶段教师‑学生训练，**不确定性引导** 蒸馏 | 人脸滤镜、真实视频 |
| **[21] AVATAR**（见上） | 多模态强化学习，**音视频对齐** | Off‑policy + TAS | 视频推理 |
| **[30] ChartCap** | 规模化 **真实图表** 数据集 + **Visual Consistency Score** 评估 | 四阶段自动生成 + 人工验证 | 图表 captioning |
| **[31] SAVER** | 针对 **风格化图像** 的 **视觉‑早期修正**，通过 token‑level 注意力抑制幻觉 | 风格‑感知注意力调节 | 13 大 LVLM 基准 |
| **[36] MTG‑Net** | 通过 **Multilateral Interaction Graph Reasoning** 同时捕获 **区域‑血管** 结构 | 融合多任务图卷积 + 不确定性加权损失 | OCTA CNV 分割 |
| **[57] LRDD‑v2** | 增加 **目标距离信息**，提供 **长程无人机检测** 基准 | 39k 标注图像、8k 带距离标注 | 长距离 UAV 检测 |
| **[71] KAN‑CFD** | 使用 **Kolmogorov‑Arnold Networks** 的局部可塑性实现 **无忘记** 的人脸伪造检测 | 通过 **Domain‑Group KAN Detector** 与 **Feature Separation** | 连续伪造检测 |
| **[73] SlotMatch** | 用 **slot‑attention** 进行 **无监督视频分割**，通过 **知识蒸馏** 实现 3.6× 参数压缩 | 仅使用 **cosine similarity** 对齐 teacher‑student slots | 多视频分割基准 |
| **[86] LRQ‑DiT** | 针对 **Diffusion Transformers** 的 **log‑rotation + Twin‑Log Quantization**，解决低位量化退化 | 针对 **权重长尾** 与 **激活异常** 设计 | 文本‑图像/视频生成 |
| **[99] Beyond Meme Templates** | 通过 **segment‑wise 相似度** 与 **LLM‑prompt** 检验 **meme** 匹配的局
