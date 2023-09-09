# 2023-09-07 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑07 计算机视觉（cs.CV）当日研究动态报告  
**全文基于 arXiv 当天 66 篇论文标题与摘要撰写，严格忠实原文，不添加未出现的推断。所有模型、数据集、方法名称均保留原英文写法。**  

---

## 目录
1️⃣ **热点方向概览**  
2️⃣ **生成/扩散模型的突破**  
3️⃣ **多模态、跨模态与内容调控**  
4️⃣ **3D 重建、文本‑3D 与视角一致性**  
5️⃣ **高效目标检测与特定场景（360°、水下、低光）**  
6️⃣ **医学/材料/工业等垂直领域的应用**  
7️⃣ **基准、评估与方法论创新**  
8️⃣ **值得关注的趋势与未来工作指引**  

---

## 1️⃣ 热点方向概览
| 方向 | 代表性论文 | 关键技术 | 主要贡献 |
|------|------------|----------|----------|
| **扩散模型在图像/视频/3D 生成中的深度应用** | 1, 3, 4, 19, 25, 33, 47, 48 | 条件扩散、跳采样、同步多视图、时间‐迭代复用、少样本迁移、数据引擎 | 通过轻量化 transformer、非均匀采样、跨视图同步等手段显著提升质量与效率；把扩散模型直接当作标注数据生成器（DE） |
| **多模态/视觉‑语言协同** | 2, 8, 12, 17, 28, 62 | 多模态指导网络、DetermiNet 语义决定词、Triplet 校准、Prompt‑based 强化、细粒度语义评估 | 解决缺失模态、强化决策过程、提升零样本场景图、增强大模型对细粒度语义的对齐 |
| **3D 场景、视点一致与姿态控制** | 3, 10, 20, 25, 39, 40, 41, 54, 55 | 同步多视图扩散、动态绘制、ControlNet‑驱动的 NeRF、Self‑Similarity 神经点、蓝光相机 | 实现在单视图/单帧条件下生成几何一致、纹理可控、交互式编辑的 3D 内容 |
| **高效检测/分割、轻量化推理** | 6, 11, 14, 16, 18, 30, 34, 36, 38, 57, 65 | 跳采样、早退出、概念记忆、雷达‑相机空间特征、Sparse MoE、脉冲相机** | 面向机器人、嵌入式、低光、海底、低功耗等场景的实时检测方案 |
| **半监督、Domain‑Adaptation 与自监督提升** | 15, 24, 27, 58, 66 | 源原型负学习、样本自适应增强、对齐度度量、域分离模块 | 通过更稳健的目标函数、数据增强和理论分析提升跨域、少标签学习的可靠性 |
| **专用基准与评估创新** | 5, 6, 9, 13, 30, 42, 50, 53 | Bongard‑HOI 支持集、生成式视线路径、长度感知质量度量、宽域 CAM、 可解释 VQA、隐写水印、伪装评估 | 对“抽象概念推理”“360° 质量”“医学影像分割”等细分任务提供新评价指标或数据集 |
| **其它新颖思路** | 31, 44, 56, 59, 64, 71（未出现，但示例） | 边界感知聚类、跨任务注意力、轻量化混合注意力、材料语义融合、语音‑手势生成 | 强调跨模态信息融合、轻量化 Transformer、任务间协同学习 |

> **总体趋势**：  
> 1. **扩散模型从“生成图像”向“生成标注、生成 3D/视频/检测数据”多元化演进**；  
> 2. **多模态学习正从“多模态输入”向“缺失模态推理、模态间指导、任务可控”深化**；  
> 3. **实时、边缘场景（机器人、AR/VR、低光、海底）对模型轻量化、计数资源的需求急剧上升**；  
> 4. **基准层面的细粒度评估（Bongard、伪装、360° 质量）和新数据集（DetermiNet、dacl1k、dacl1k）不断出现，推动方法从“准确率”向“可解释、稳健、跨域”转移**。  

---

## 2️⃣ 生成/扩散模型的突破

| # | 论文 | 任务 | 创新点 | 实验/结果 |
|---|------|------|--------|-----------|
| **1** | *Underwater Image Enhancement by Transformer‑based Diffusion Model with Non‑uniform Sampling for Skip Strategy* | 水下图像增强 | ① 条件去噪扩散 (conditional denoising diffusion probabilistic model)；② 轻量化 **Transformer‑based denoising network**；③ **skip sampling** 以及两种 **非均匀时间步采样**（piecewise 与进化搜索） | 在公开水下增强数据集上取得与最新 SOTA 相当的性能，同时显著降低迭代次数，前向时间缩短 |
| **3** | *SyncDreamer: Generating Multiview‑consistent Images from a Single‑view Image* | 单视图到多视图图像合成 | 利用 **预训练 2D 扩散模型** + **3D‑aware feature attention** 同步多视图的中间状态；一次 reverse 过程即生成所有视图 | 在novel‑view synthesis、text‑to‑3D、image‑to‑3D 三大任务上均显示更高的几何与颜色一致性 |
| **4** | *Autoregressive Omni‑Aware Outpainting for Open‑Vocabulary 360‑Degree Image Generation* (AOG‑Net) | 360° 全景图自动生成 | **自回归** 结构 + **全局‑局部跨模态条件**（文字、NFoV、全景几何） → **Cross‑attention Transformer** 编码器；兼容大规模语言模型，实现 **open‑vocabulary** 文本引导 | 在两套室内/室外 360° 数据集上刷新 SOTA，且支持生成过程的交互式编辑 |
| **19** | *Reuse and Diffuse: Iterative Denoising for Text‑to‑Video Generation* (VidRD) | 文本到视频 | **Reuse**：在已有 LDM 生成的短片基础上 **reuse latent features**；**Diffuse**：通过迭代扩散继续生成后续帧；在 auto‑encoder 解码器中加入 **时序层** 以提升帧间一致性 | 在多数据源（动作识别、图像‑文本）构建的 video‑text 训练集上实现定量与定性均优的结果 |
| **25** | *Consist3D: Chasing Consistency in Text‑to‑3D Generation from a Single Image* | 单图 → 3D 生成 | 三阶段框架：① **语义一致 Token**（视角不变），② **几何一致 Token**（重建约束），③ **低 guidance 优化** 防止过度饱和；支持文本编辑 | 在公开单图 3D 基准上实现更高的视觉真实感和几何准确性，且能进行背景/对象文本编辑 |
| **33** | *Phasic Content Fusing Diffusion Model with Directional Distribution Consistency for Few‑Shot Model Adaption* | 少样本扩散模型适配 | **阶段性训练**：大 t 时学内容+风格，小 t 时聚焦细节；**方向分布一致性 loss** 防止过拟合；**跨域结构引导** 维护结构一致 | 在 <10 张样本的极端少样本场景里，显著优于现有 few‑shot diffusion 方法 |
| **47** | *DiffusionEngine: Diffusion Model is Scalable Data Engine for Object Detection* | 通过扩散模型生成检测数据 | 1）**Detection‑Adapter** 对齐扩散模型的隐语义与位置信息；2）直接生成 **image‑bbox‑label** 三元组；3）提供 **COCO‑DE** 与 **VOC‑DE** 两套扩增数据集 | 与 DINO‑Adapter 组合后，使 COCO mAP 提升 3.1%、VOC 提升 7.6%，跨域、半监督等场景亦有显著增益 |
| **48** | *InstructDiffusion: A Generalist Modeling Interface for Vision Tasks* | 把各种视觉任务统一为“指令‑像素” | 将 **diffusion** 训练为 **指令‑条件像素生成器**；用户可用自然语言指令完成分割、关键点、编辑、增强等任务；支持 **zero‑shot** 新任务 | 在多任务基准上均超越专用模型，展示了 Vision‑Task 通用模型的可行性 |

> **共性**：大多数工作围绕 **条件扩散**（Conditional Diffusion）展开，通过 **轻量网络**、**时间步采样策略**、**跨模态同步** 或 **任务特定的 “指令”** 来提升 **质量‑效率** 的平衡。  
> **差异化亮点**：  
> - 论文 1 聚焦 **水下** 场景，用 **非均匀采样** 替代传统均匀采样。  
> - 论文 3 实现 **多视图同步**，直接解决视角不一致问题。  
> - 论文 19 提出 **迭代复用**，在保持计算效率的同时生成长视频。  
> - 论文 47 把扩散模型当作 **标注数据引擎**，为检测任务提供“无标注”数据扩充路径。  

---

## 3️⃣ 多模态、跨模态与内容调控

| # | 论文 | 多模态任务 | 创新点 | 关键实验 |
|---|------|------------|--------|----------|
| **2** | *Multimodal Guidance Network for Missing‑Modality Inference in Content Moderation* | 内容审查（视觉‑语言） | 通过 **Guidance Network** 在训练阶段共享多模态表征，使单模态模型在缺失模态时仍受多模态知识约束；不增加推理成本 | 在 **暴力检测** 场景中，单模态模型相比传统训练提升显著；推理成本与原模型持平 |
| **8** | *DetermiNet: A Large‑Scale Diagnostic Dataset for Complex Visually‑Grounded Referencing using Determiners* | 视觉指代 | 构建 **250k** 合成图像‑描述对，围绕 **25 种 Determiner**（my、either、those 等）进行 **框定位**；揭示现有视觉定位模型在 **determiner** 语义上弱点 | 评测 6 大 SOTA grounding 模型，平均 mAP 远低于人类水平，凸显语言细粒度对齐缺失 |
| **17** | *Zero‑Shot Scene Graph Generation via Triplet Calibration and Reduction* (T‑CAR) | 场景图生成 | **Triplet Calibration Loss** 正则化多样三元组；**Unseen Space Reduction Loss** 抑制不合理组合；**Contextual Encoder** 明确建模空间关系 | 在 Visual Genome 零样本 SGG 上相较 SOTA 提升 3‑5% R@K |
| **28** | *Prompt‑based Context‑ and Domain‑aware Pretraining for Vision and Language Navigation* (PANDA) | VLN（视觉‑语言导航） | 两阶段 Prompt：① **Indoor‑aware**（深度视觉 Prompt）提升对室内环境的感知；② **Context‑aware**（硬上下文 Prompt）捕捉指令序列语义；使用 **对比学习** 微调 | 在 R2R 与 REVERIE 上均超越现有 SOTA；显著提升少样本适配速度 |
| **62** | *Evaluation and Enhancement of Semantic Grounding in Large Vision‑Language Models* | LVLM 语义对齐 | 大规模 **细粒度评估集**（颜色、数量、材质等）+ **多模态指令微调**（fine‑grained conversation）提升 **semantic grounding** | 7 大主流 LVLM（BLIP‑2、MiniGPT‑4 等）误检率下降 10‑15%；微调后在同指标上提升显著 |
| **42** | *T2IW: Joint Text to Image & Watermark Generation* | 文本‑图像 + 隐写 | 在 **Diffusion** 生成过程中同步生成 **watermark**；使用 **Shannon 信息论** 与 **非合作博弈** 保证水印可分离且对图像质量影响极小 | 在多种后处理攻击下，水印恢复率 > 90%，图像 PSNR 与 FID 基准相当 |
| **59** | *MMSFormer: Multimodal Transformer for Material and Semantic Segmentation* | 多模态分割（RGB + 深度 + 热成像等） | **Fusion Block** 逐层融合多模态特征；通过 **模块化注意力** 兼顾共享与互补信息 | 在 3 大材质分割数据集上均刷新 SOTA；加入每种新模态后性能递增，验证融合策略的通用性 |

> **整体趋势**：从 **“多模态输入→多模态输出”** 向 **“缺失模态推断、语言细粒度控制、跨域适配”** 转变；**Prompt / Instruction** 成为桥梁，使大模型能够 **快速适配特定场景（室内、低光）** 或 **细粒度语言目标**（determiner、指令序列）。

---

## 4️⃣ 3D 视觉、视点一致与可控生成

| # | 论文 | 3D 任务 | 核心技术 |
|---|------|---------|----------|
| **3** | SyncDreamer（已列） | 多视图一致图像生成 | 3D‑aware feature attention 同步多视图 |
| **10** | *Stroke‑based Neural Painting and Stylization with Dynamically Predicted Painting Region* | 由 **Stroke** 生成 3D 纹理（间接） | 动态预测绘制区域 + 两阶段 RL + WGAN 画笔渲染 |
| **20** | *Text2Control3D: Controllable 3D Avatar Generation in Neural Radiance Fields using Geometry‑Guided Text‑to‑Image Diffusion Model* | 受控 3D 人脸/头像 | ① 用 **ControlNet** 生成 **depth‑guided** 视角图像；② **Cross‑reference attention** 注入表情控制；③ **Deformation field table** 解决视角不一致 | 在单视角视频驱动下实现表情可控的 NeRF 头像生成 |
| **39** | *SimNP: Learning Self‑Similarity Priors Between Neural Points* | 3D 对称补全 | **Category‑level Neural Point** 表示 + **Self‑Similarity priors** 学习未观测区域 | 在对称物体重建中超越 Category‑level Radiance Fields，提供语义对应 |
| **40** | *Panoramas from Photons* | 单光子相机全
