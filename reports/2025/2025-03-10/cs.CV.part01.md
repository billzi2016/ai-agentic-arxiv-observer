# 2025-03-10 · cs.CV · Part 1/1

> 论文数：173 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑10 计算机视觉（cs.CV）当日研究动态报告**  
（共 173 篇 arXiv 预印本，全文摘要已在下文依据中给出）

---

## 1. 研究热点概览

| 方向 | 主要研究议题 | 代表性工作（论文编号） |
|------|--------------|------------------------|
| **3D 重建与点云渲染** | 大尺度高分辨率 3D 重建、Gaussian Splatting、BEV（Bird‑Eye‑View）映射、点云配准 | 1、3、9、19、44、48、71、123、159 |
| **视频理解与细粒度问答** | 多对象/多演员视频 QA、时空关系建模、动作生成、视频差异检测 | 2、30、165 |
| **人体轨迹 & 动作 / 运动生成** | 基于 LLM 的轨迹预测、链式思考、跨模态运动生成、姿态图谱 | 4、17、27、31、108 |
| **大规模人脸/零样本识别** | 注意力全连接层、噪声过滤的文档监督、属性级哈希 | 5、7、64 |
| **低层视觉（图像增强、超分、光流等）** | 低光增强、低功耗超分、光流、光学流、光学流 | 18、16、56、41、84、94 |
| **视觉‑语言模型（VLM）评估与鲁棒性** | 多模态专家任务基准、计数能力、Illumination 攻击、Curriculum RL、Prompt‑tuning、VLM 推理安全 | 12、13、21、60、20、24、36、124 |
| **专项领域应用** | 农业（作物病害、玉米光效）、医学（病理描述、手术深度、心脏重建）、海事、无人机检测、遥感 | 14、15、26、35、38、39、45、138 |
| **Diffusion / 生成模型** | 计数瓶颈、概念擦除、加速（TaylorSeer、FEB‑Cache）、控制、图像/视频风格迁移 | 12、34、22、23、43、49、94、115 |
| **新基准与数据集** | VideoQA、ProBench、ALLVB、Griffin、MOMA‑QA、MEMA、MiCo、VLM‑Bench 等 | 2、13、93、39、55、53、62、124、143 |

---

## 2. 细分方向深度解读

### 2.1 3D 重建、点云渲染与配准
| 论文编号 | 关键贡献 | 方法亮点 | 适用场景 |
|----------|----------|----------|----------|
| **[1] Sub‑Image Recapture (SIR)** | 提出把超大分辨率图像切分为子图像处理的通用框架，显著降低显存需求，使现有 3D 重建网络可在单卡上训练 | 仅在数据前处理阶段进行切分，后端网络无需改动 | 大规模高分辨率场景（航空、遥感、文化遗产） |
| **[3] HierDAMap** | 首个针对 BEV 映射的 **多层级视角先验**（全局‑稀疏‑实例）适配无监督领域自适应 | ① SGPS 用 Vision Foundation Model 生成伪标注 ② DACL 通过深度不确定性生成动态 BEV 标签 ③ CDFM 用视锥掩码混合跨域视角图像 | 自动驾驶 BEV 语义分割、高清地图、向量化道路图 |
| **[9] ActiveInitSplat** | 主动挑选训练图像以提升 Gaussian Splatting 的初始化与收敛，采用 **密度‑占用准则** 保证视角多样性 | 在稀疏或稠密视图下均显著提升 LPIPS、SSIM、PSNR | 实时场景渲染、XR、游戏内容生成 |
| **[19] DirectTriGS** | 将 **三平面 (triplane)** 表达用于 Gaussian Splatting，转化为类图像的连续场，配合可微 TriRenderer 与 VAE‑latent diffusion 完成 3D 对象生成 | 只需 2D 监督即可训练完整的几何‑纹理模型，支持文本到 3D 的扩散生成 | 3D 内容创作、虚拟现实、游戏资产生产 |
| **[44] Frequency‑Aware Density Control** | 明确定义 **密度 ↔ scale** 的映射关系，通过重新参数化约束高频区域的 Gaussians 规模，实现更少 Gaussians 的高质量渲染 | 动态阈值驱动的 densify 与 delete 双策略 | 大规模户外渲染、城市建模 |
| **[48] HybridReg** | 首次在点云配准中显式建模 **刚性‑非刚性混合运动**，引入不确定性 mask 并用负对数似然优化 | 新数据集 **HybridMatch** 包含可控的变形前景，配合 mask‑learning 提升鲁棒性 | 室内外动态场景配准、AR/VR、机器人导航 |
| **[71] Controllable 3D Outdoor Scene Generation** | 用 **Scene Graph → BEV Embedding Map → 条件 Diffusion** 完成大规模户外 3D 场景生成，支持交互式图谱编辑 | 首个公开的图谱‑到‑3D 生成基准 | 城市规划、自动驾驶仿真、数字孪生 |
| **[123] SOGS** | 引入 **二阶锚点 (Second‑Order Anchors)** 以在保持低特征维度的同时提升渲染质量，采用协方差统计与选择性梯度约束 | 减少模型体积且减少渲染伪影 | 移动端 3D 渲染、VR/AR 实时应用 |
| **[159] P‑Optimality for Next‑Best‑View** | 将 **最优实验设计** (T‑Optimality / D‑Optimality) 引入 3D‑GS，提供查询式信息增益度量，支持主动视图规划 | 通过块对角协方差近似估计不确定性 | 机器人探测、SLAM、3D 重建采集优化 |

> **趋势**：从单纯的几何重建向 **视角先验、频率感知、主动采样** 以及 **跨模态（图-文）控制** 迁移。Gaussian Splatting 已成为高效实时渲染的核心技术，研究重点在 **稀疏化、可解释性、主动采集**。

---

### 2.2 视频理解、细粒度 VideoQA 与差异检测
| 论文编号 | 贡献概述 | 数据/模型创新 | 评测结果 |
|----------|----------|----------------|----------|
| **[2] MOMA‑QA + SGVLM** | 发布 **MOMA‑QA**（多对象‑多演员）数据集，提供场景图与时间区间标签，解决已有 VideoQA 数据集的时空粒度缺失 | SGVLM 集成 **Scene Graph Predictor**, **Efficient Frame Retriever**, **LLM** 进行时空定位与关系推理 | 在 MOMA‑QA 与公开数据集上创下新纪录 |
| **[30] Motion Anything** | 用 **Attention‑based Mask Modeling** 兼顾关键帧与关键部位的空间‑时间控制，支持文字与音乐多模态条件 | 新数据集 **TMD**（Text‑Music‑Dance）规模是 AIST++ 的两倍 | 在 HumanML3D 上 FID 提升 15%，在 AIST++ 与 TMD 上均有显著提升 |
| **[165] Video Action Differencing (VidDiff)** | 首次提出 **视频动作差异** 任务并构建 **VidDiffBench**（549 对视频、4470 条细粒度差异标注） | 对比现有 LMM（GPT‑4o、Qwen2‑VL）发现两大挑战：关键子动作定位、细粒帧对比 | Baseline 仅达到 30% 精度，展示任务难度，为细粒时空推理提供新基准 |
| **[165] (续) VidDiff 方法** | 采用 **三阶段专家工作流**（差异提案 → 关键帧定位 → 帧级对比）分别使用专门的基础模型，显著提升准确率 | — | 在 VidDiffBench 上相较于直接 LMM 输入提升 > 2× |

> **趋势**：视频理解正从 **“全局动作识别”** 向 **“细粒度时空关系、跨模态交互、差异定位”** 转变，数据集规模和标注质量同步提升，驱动了基于 **Scene Graph** 与 **Chain‑of‑Thought** 的新型模型。

---

### 2.3 人体轨迹、姿态与动作生成
| 论文编号 | 主要创新 | 方法细节 | 实验亮点 |
|----------|----------|----------|----------|
| **[4] GUIDE‑CoT** | 将 **目标导向视觉 Prompt** 与 **链式思考 LLM** 结合，实现对行人终点的精准预测并生成可控的轨迹 | 视觉 Prompt 通过预训练视觉编码器生成目标特征；CoT LLM 负责逐步生成轨迹点 | 在 ETH/UCY 基准上取得 SOTA，兼具高精度与强交互性 |
| **[17] HiSTF Mamba** | 通过 **Dual‑Spatial Mamba** + **Bi‑Temporal Mamba** + **Dynamic Spatiotemporal Fusion** (DSFM) 打破传统空间‑时间堆叠的冗余，实现细粒度关节级运动生成 | DSFM 去除时间冗余、提取互补特征 | HumanML3D 上语义对齐度高、姿态保真度好 |
| **[108] PersonaBooth** | 定义 **Motion Personalization** 任务，提出 **Persona Token** 与对比学习提升同一人物的动作一致性 | 多模态微调预训练运动扩散模型 | 在 PerMo 数据集上对比 SOTA 运动风格迁移提升 12% |
| **[108] (续) Multi‑modal finetuning** | 通过 **Context‑aware Fusion** 将多段人物动作信息融合，提升 Persona 表达一致性 | — | — |

> **趋势**：**LLM‑链式思考** 与 **Mamba 状态空间模型** 成为细粒度运动预测、生成的主流，并通过 **Prompt/Token** 机制实现 **可控交互**。

---

### 2.4 大规模人脸识别与零样本分类
| 编号 | 创新点 | 方法要点 | 实验结论 |
|------|--------|----------|----------|
| **[5] AttFC** | 用 **Attention Loader** 生成 **Generative Class Center (GCC)**，并通过 **Dynamic Class Container** 只在显存中存储子集，实现大规模人脸识别单卡训练 | 大幅降低 FC 层参数量，解决 OOM 问题 | 在 MegaFace、WebFace‑260M 上与 SOTA 方法持平或更好 |
| **[7] MADS** | 引入 **多属性文档监督**，使用 LLM‑驱动的 Prompt 自动过滤非视觉描述并补全属性，加入 **Focus Loss** 强化视觉显著特征 | 文档层面去噪、特征层面交互 | 在 ZSL/GZSL 基准上分别提升 7.2% / 8.2% |
| **[64] FaceID‑6M** | 首个公开的 **600 万对文本‑图像** 人脸定制数据集，完整清洗流程确保高质量人脸与文本描述 | 数据公开、代码、模型全部开源 | 训练得到的模型在工业级 FaceID 任务上略胜一筹 |

> **趋势**：从 **显存瓶颈** 转向 **注意力‑驱动的类中心**，并结合 **大语言模型** 对文本进行噪声过滤，推动 **大规模、可解释** 的人脸/零样本识别。

---

### 2.5 低层视觉（图像增强、超分、光流、去噪等）
| 编号 | 核心成果 | 关键技术 | 评测 |
|------|----------|----------|------|
| **[18] TFFormer (Low‑Light Smartphone Dataset)** | 采集 4K+ 超高分辨率低光图像 6425 对，提出 **LC‑分离编码 + Cross‑Attention Joint Decoder** | 亮度‑色度分支、LC‑refinement、LC‑guided loss | 在 LSD 上 PSNR 提升 2.45 dB，Low‑light 目标检测 mAP +6.80 |
| **[16] CATANet** | **Content‑Aware Token Aggregation** 共享跨所有图像的 token 中心，仅在训练阶段更新，以捕获长程相似性 | intra‑group self‑attention + inter‑group cross‑attention | PSNR 比 SPIN 提升 0.33 dB，推理速度近 2× |
| **[56] MambaFlow** | 首个将 **Mamba**（卷积‑递归混合）用于光流端到端估计，配合 **PolyMamba**（双 Mamba）与 **PulseMamba**（自回归解码） | Self‑Mamba + Cross‑Mamba + Attention‑Guided Aggregator | 在 Sintel 超越 SEA‑RAFT，保持轻量 |
| **[41] Bridge Frame‑Event Fusion** | 引入 **共通时空梯度** 与 **运动相关性融合**，在帧‑事件共同空间桥接，高动态光学流显著提升 | 边界定位 + 运动相关融合 | 多数据集上领先现有方法 |
| **[44] Frequency‑Aware Density Control** | 通过 **密度‑尺度重新参数化** 强化高频区域的 Gaussians 密度，动态阈值驱动 densification 与删除 | 与 3DGS 无缝耦合 | 在多个渲染基准上定量/定性均优于 SOTA |
| **[94] AttenST (训练‑免费风格迁移)** | 通过 **Style‑guided Self‑Attention** 替换 Query/Key/Value，实现不需要微调的扩散风格迁移 | 采用 **Style‑Preserving Inversion** 与 **Content‑aware AdaIN** | 在多风格视频上保持结构一致性、风格平滑 |
| **[82] Text‑Image SR (Diffusion)** | 进阶 **Progressive Data Sampling** + **SR Prior** + **Cross‑Attention 文本对齐** 以强化文字图像超分 | 动态置信度调节文本特征权重 | 在真实文本 SR 数据集上显著提升文字结构保真度 |

> **趋势**：**信息分离 (亮度/色度、频率/密度、内容/风格)** 成为提升低光、超分、光流等任务的常用思路；**Mamba** 系列模型在高效捕获长程依赖上表现突出。

---

### 2.6 视觉‑语言模型（VLM）评估、鲁棒性与适配
| 编号 | 研究焦点 | 方法/基准 | 关键发现 |
|------|----------|----------|----------|
| **[12
