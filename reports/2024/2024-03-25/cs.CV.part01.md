# 2024-03-25 · cs.CV · Part 1/1

> 论文数：87 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑25  cs.CV 每日研究动态报告**  
（共 87 篇论文）  

---

## 一、整体热点概览

| 主题 | 代表性论文 | 关键趋势 |
|------|------------|----------|
| **扩散模型与生成‑认知** | FlashEval、SDXS、Isolated Diffusion、Bounded Attention、Glyph‑Enhanced IR、SD‑DiT、RLCM | ① 评估/加速 → 只取子集或单步/多步压缩；② 多概念/多主体保真 → 通过“隔离”“边界约束”等抑制概念漂移；③ 语义先验（SAM、文本）注入提升图像复原、融合、纹理细节；④ 生成‑3D（NeRF、Gaussian Splatting）与跨模态（Vision‑Mamba）融合。 |
| **大模型跨模态感知** | SAM 系列（3、4、8）、Open‑Set Recognition in VLMs、UrbanVLP、Visual CoT、ElysiumTrack‑1M | 大模型（SAM、VLM、LLM）正从 **零样本/少标注** 向 **特定任务微调/知识蒸馏** 转型；出现 **教师‑助教**（GoodSAM）或 **多模态 In‑Context 学习**（SegICL）等新框架。 |
| **3D 场景与多传感器融合** | Elite360D、RCBEVDet、V2X‑PC、Spike‑NeRF、INPC、DOCTR、CVT‑xRF | ① 360°深度、全景畸变校正持续深化；② 雷达＋相机、点云‑聚类、稀疏‑NeRF 等 **多源信息融合** 成为主流；③ 用 **Transformer / Mamba** 处理稀疏或大范围空间，提高效率和一致性。 |
| **医学影像与基础模型适配** | Dia‑LLaMA、PathoTune、CMViM、Self‑Supervised Anatomy‑oriented PL、CT‑Bound、ASDF、Clustering‑Prop S2VNet | LLM/ViT 大模型逐步渗透到 **报告生成、跨模态对齐、分割、配准**，重点在 **不均衡数据、语义‑几何解耦、少标注自监督**。 |
| **自动驾驶/机器人感知** | MAPNet、TwinLiteNet+、RCBEVDet、CurbNet、HANDs23、CALR、Place3D | **轻量化+高精度**（MAPNet 多注意力匹配、TwinLiteNet+ 多任务轻量分割）已成为实际部署的关键； **跨视角/协同感知**（V2X‑PC、Place3D）与 **域差异校准**（CALR）得到加强。 |
| **边缘/实时计算** | Block Selective Reprogramming、FlashEval、REFRAME、SDXS、SD‑DiT、Pixel Processor Array、V2X‑PC | 通过 **参数冻结、蒸馏、块级微调、硬件‑特化算子**（CUDA‑ModeT、SPU）提升 **算力/内存效率**，并兼顾 **模型可迁移性**。 |
| **可解释/安全/评估** | Open‑Set VLM、AIGVDet、LOTUS、RL‑for‑Consistency‑Model、PropTest、dpStyler、HPL‑ESS | 对 **开放集、后门、伪造检测、视觉程序测试** 等风险的系统性评估与防护方法开始出现统一基准。 |

---

## 二、生成模型与扩散模型的最新进展

### 1. 评估与加速（评价子集、单步推理、知识蒸馏）

| 论文 | 主要贡献 | 方法要点 | 适用场景 |
|------|----------|----------|----------|
| **FlashEval** (6) | 通过子集选择把 COCO / DiffusionDB 的评估数据从 500 条降到 50 条，保持排名一致性，实现 10×评估加速。 | 迭代搜索的子集选择算法；对 **文本‑图像指标**（CLIPScore、FID）均有效。 | 模型训练监控、开发阶段快速评估。 |
| **SDXS** (36) | 轻量化 & 单步/少步潜在扩散，速度 30–100 FPS，显著低于 SD‑XL/SD‑v1.5。 | 知识蒸馏压缩 U‑Net 与解码器；**特征匹配 + 分数蒸馏** 单步训练技巧。 | 实时图像‑图像翻译、移动端推理。 |
| **SD‑DiT** (65) | 将自监督判别信息注入 Diffusion Transformer，解耦 encoder/decoder 训练，缓解 mask‑reconstruction训练‑推理不匹配。 | 教师‑学生框架、概率流 ODE 对齐、判别 loss 覆盖全局特征对齐。 | 高质量图像生成的 **训练效率** 提升。 |
| **RLCM** (85) | 对一致性模型（Consistency Model）进行强化学习微调，直接优化 **奖励函数**（美学、压缩度等），推理只需 1–2 步。 | 将一致性模型的单步推理视作 RL 环境；奖励驱动的策略梯度。 | 任务‑特定生成（如审美、压缩）及 **超高速** 推理。 |
| **FlashFace** (69) | 虽重点在 **身份保真**，但同样采用 **特征图编码** 对人脸进行细粒度保留，实现单张/少图快速个性化。 | 多特征图而非单一 token；**去耦合**的文本‑图像融合。 | 个性化图像生成、社交媒体快速生成。 |

> **趋势**：从“全模型评估”转向“子集/单步推理”，并通过 **蒸馏+RL** 强化生成质量；评价基准（FlashEval）也同步出现，形成闭环。

### 2. 多概念/多主体生成的语义保真

| 论文 | 关键问题 | 创新方案 | 效果 |
|------|----------|----------|------|
| **Isolated Diffusion** (53) | **概念漂移**（concept bleeding），多主体相互干扰。 | 将每个概念‑附件 **分离** 到独立的文本/布局，并使用检测‑分割模型生成 **布局图**，独立合成后再拼接。 | 在 SDXL、Stable Diffusion 上显著提升 **OCR‑F1** 与视觉一致性。 |
| **Bounded Attention** (56) | 注意力层在多主体去噪时产生 **语义泄漏**。 | **训练‑无**的注意力屏蔽（Bounding）机制，在采样阶段限制不同主体之间的信息流。 | 在多主体布局任务中提升 **文本-图像对齐**，避免视觉混合。 |
| **Glyph‑Enhanced IR** (15) | 长/稀有文字生成错误，**视觉文字**缺失。 | **Training‑free** “Glyph‑enhancement” 框架，基于 **LenCom‑Eval**/MARIO‑Eval 进行后处理，改进文字排版与 OCR 指标。 | 对 TextDiffuser 提升 23% OCR‑F1（LenCom）/13.5%（MARIO）。 |
| **Distilling Semantic Priors from SAM** (3) | SAM 语义先验效果好，但 **计算成本** 高。 | **语义先验融合（SPF）** + **自蒸馏（SPD）**，通过 **语义引导关系（SGR）** 保持特征空间一致。 | 在去雨、去模糊、去噪任务上显著提升 PSNR/SSIM，且不增加推理成本。 |
| **GoodSAM** (4) | 将 SAM 零样本分割能力迁移至 **全景语义分割**，面临 **语义标签缺失** 与 **容量差距**。 | 引入 **教师助理（TA）** + **Distortion‑Aware Rectification（DAR）** + **多层知识适配（MKA）**，实现 3.75% mIoU 增益，模型仅 3.7 M 参数。 | 轻量级全景分割的 **零标注学习** 基准。 |

> **趋势**：**语义先验蒸馏+注意力约束** 成为提升多概念/多主体生成质量的主要手段；并辅以 **高效评估子集**（FlashEval）形成完整研发闭环。

### 3. 文本‑驱动 3D/NeRF 系列

| 论文 | 目标 & 关键难点 | 创新点 | 结果 |
|------|----------------|--------|------|
| **Spike‑NeRF** (13) | 用 **高频 spike 相机** 替代普通帧，面临 **不稳定、稀疏** 数据。 | 将 **spike mask** 与专属 **损失** 融入 NeRF，使用 **连续 spike 流** 进行 3D 重建。 | 在 Blender 合成数据上比基准更清晰、细节更保真。 |
| **CVT‑xRF** (48) | 稀疏输入导致 NeRF 稠密不一致。 | **体素内部 Transformer** + **对比损失**，提升 **3D 空间一致性**。 | 在少视角稀疏条件下显著提升 PSNR/SSIM。 |
| **INPC** (47) | 需要兼顾 **几何体积** 与 **视点纹理**，且不依赖外部点云。 | **Octree‑概率场** + **多分辨率 hash‑grid**，可直接渲染 **显式点云** 并保持细节。 | 在常用 NeRF 基准上实现 **交互式帧率** 渲染。 |
| **VP3D** (64) | SDS 只能靠文本指导，导致 **纹理/视角不一致**。 | 先用 2D Diffusion **生成高质量视觉提示**（图
