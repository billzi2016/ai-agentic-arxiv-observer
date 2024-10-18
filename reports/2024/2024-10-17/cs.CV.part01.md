# 2024-10-17 · cs.CV · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑10‑17 cs.CV 日度研究动态报告**  
（共 90 篇论文，约 6 k 字，信息密度高，兼具科普解读）

---

## Ⅰ 引言

10 月中旬的 cs.CV 版块再次呈现出**多模态视觉、三维高效渲染、数据稀缺自监督**三大交叉热点。与此同时，**安全与可解释**、**大模型高效微调**以及**行业垂直应用（医疗、遥感、自动驾驶）**的探索也在加速。以下报告先概括整体趋势，再按技术方向逐篇梳理核心贡献、方法亮点、实验设置与结果，并对同类工作进行对比，最后给出值得关注的前沿趋势。

---

## Ⅱ 热点方向概览

| 方向 | 代表性关键词 | 核心议题 |
|------|--------------|----------|
| **视觉‑语言模型（VLM）评估与安全** | PROVE、H2OVL‑Mississippi、LocateBench、VLM‑Grounder、LLM‑Guided Augmentation | *客观量化 VLM 的真实度/帮助度、对抗鲁棒、跨模态定位能力* |
| **生成式对抗/扰动 & Diffusion‑强化** | SD‑MIAE、MM‑...、Diffusion Curriculum、MM‑...、MagicTailor、M‑FINE | *利用扩散模型实现高隐蔽对抗、利用动量/课程学习提升对抗/生成质量* |
| **Masked Generative Models (MGM) 与自导采样** | Self‑Guidance、L3DG、Latent‑3D Gaussian Diffusion | *通过自导或潜空间技巧提升离散 token‑based 生成效率与质量* |
| **AI‑生成图像检测（少样本）** | FAMSeC、LoLDU、LoRA‑变体、M‑DATM | *在训练样本极度稀缺的情况下保持检测/蒸馏/微调的泛化* |
| **三维/四维 Gaussian Splatting 与新视角渲染** | UniGS、Hybrid Bundle‑Adjusting 3D Gaussians、GlossyGS、DN‑4DGS、MEGA、L3DG、DepthSplat、DriveDreamer4D、4DGS 系列 | *从稀疏视角到大规模室内/道路场景的高效、真实、时空一致重建* |
| **多模态大语言模型（MLLM）个人化、解耦与高效** | RAP、Arcana、Janus、PUMA、Victor、γ‑MoD、γ‑MoD‑ARank、γ‑MoD‑Router | *在保持通用性的前提下加入用户记忆、模块化视觉编码、计算稀疏化* |
| **数据稀缺/自监督/域适应** | Dataset Distillation (M‑DATM)、SiamSeg、DyNA、SemSim、Adaptive Augmentation (LLM‑Feedback)、Adaptive Augmentation Policy、Contrastive UDA、Source‑Free Adaptation | *通过伪标签、对比学习、元学习等手段在少标数据上实现高效学习* |
| **垂直行业生成与分析** | Fundus2Video、MedVLP (纯合成)、RescueADI、Railway LiDAR Seg、Road‑Marking Contrast, ADAS, Radar‑Point‑Cloud GAN, Satellite‑QoE (SatQA) | *医学影像、遥感、自动驾驶、卫星流媒体等特定领域的生成、检测与评价* |
| **视频生成/编辑、时空一致** | MovieGen、DreamVideo‑2、DAWN、VidPanos、Temporal‑Enhanced Transformer (TenRMOT) | *从单帧到多帧、从指令到动作的长视频合成与跨模态检索* |
| **其他创新** | Rotating‑star 校准、Road‑Marking Contrast, ADAS, 360U‑Former、Glow‑GS、MM‑...等 | *硬件校准、HDR 照明、光学材料重建、光学特征指纹等细分技术* |

> **总体趋势**：  
> 1) **“可验证的 VLM”**成为新基准——从 *PROVE* 的程序化评估到 *LocateBench*、*VLM‑Grounder* 的定位准确度。  
> 2) **Gaussian Splatting** 从静态渲染演进到 **4D 动态、光照、材质**（GlossyGS、MEGA、DN‑4DGS、DriveDreamer4D）。  
> 3) **大模型的高效微调/解耦**（LoLDU、Arcana、Janus、γ‑MoD）和 **合成数据驱动**（MedVLP、Diffusion Curriculum）正逐步替代传统大规模标注。  
> 4) **自监督与少样本学习** 在跨域、跨模态任务（SiamSeg、DyNA、SemSim）中展现强大鲁棒性。  

---

## Ⅲ 代表性工作详解（按技术方向）

### 1️⃣ 程序化 VLM 评价与可解释基准

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[1]** | *Trust but Verify: Programmatic VLM Evaluation in the Wild* | 首个 **PROVE** 基准：通过 **scene‑graph** + **程序化 QA** 验证 VLM 的 **helpfulness‑truthfulness** 权衡。 | - LLM 生成 10.5k 多样化 QA；- 同时生成验证程序（可在 scene‑graph 上执行）。<br>- 统一衡量“有帮助程度”和“真实度”。 | 多个主流 VLM（如 GPT‑4V、LLaVA）在 **helpfulness‑truthfulness** 之间呈现明显 trade‑off，少数模型达成平衡。 |
| **[41]** | *H2OVL‑Mississippi* | 发布 **0.8 B / 2 B 小规模 VLM**，专注 **文字识别**（OCRBench）与通用多模态任务。 | - 仅 37 M 图文对，240 h 8 × H100 训练。<br>- 基于 **H2O‑Danube** 语言模型的视觉投射层。 | 0.8 B型号在 OCRBench 文本识别上 **超越 5× 更大模型**；2 B型号在多任务基准上保持竞争。 |
| **[88]** | *LocateBench* | 提供 **定位能力**（object grounding）评估，覆盖 **GPT‑4o** 等 7 大 VLM。 | - 通过自然语言指令定位图中目标框。 | 最强模型仍比人类低 **>10 %**，显示定位仍是 VLM 瓶颈。 |
| **[69]** | *VLM‑Grounder* | **Zero‑shot 3D Grounding**：仅使用 2D 图像与 VLM，结合 **多视图投影** 与 **feedback Stitching**。 | - 动态拼接图像序列；- 语言‑guided 检索 + 多视图投影；- 生成 3D 包围盒。 | 在 ScanRefer、Nr3D 上分别取得 **51.6 % / 48.0 %** Acc@0.25，显著领先同类零样本方法。 |

> **解读**：VLM 正从“生成答案”转向“可验证、可定位”，PROVE 的程序化评估为后续安全审计提供了标准化手段；而 LocateBench 与 VLM‑Grounder 则展示了 **空间推理** 仍是尺度扩大的软肋。

### 2️⃣ 对抗样本与鲁棒生成（基于 Stable Diffusion）

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[2]** | *Boosting Imperceptibility of Stable Diffusion‑based Adversarial Examples Generation with Momentum* | 首次利用 **Stable Diffusion** 生成 **高隐蔽对抗图**，并引入 **Momentum** 控制优化轨迹。 | - 通过 **token embedding** 在 latent 空间调控文字‑图对应关系。<br>- 两阶段：① 初始对抗优化；② Momentum‑refinement。 | 对 **79 %** 的误分类率提升 **35 %**（相对），且视觉不可感知度（SSIM、LPIPS）保持优秀。 |
| **[85]** | *MM‑AD‑Purify* | 将 **Diffusion Distillation** 与 **Precision‑Optimized Noise Predictor** 融合，实现 **多模态对抗攻击**（图像、视频、超分等）。 | - 提取 Diffusion 主干的 **蒸馏噪声预测器**；- 通过精细噪声控制提升攻击成功率并降低计算。 | 在多模态任务上 **成功率提升 12‑18 %**，且计算成本降低约 **45 %**。 |
| **[72]** | *Fluid* | 大规模 **连续 token** 随机‑order autoregressive T2I 模型，展示 **连续 token > 离散 token** 在视觉质量上的优势。 | - 连续 VAE‑latent + **随机遍历** 生成顺序（非 raster）。<br>- 采用 **GPT‑like Transformer**。 | 10.5 B 参数模型在 **COCO zero‑shot FID 6.16**（最佳）和 **GenEval 0.69**（最高）上抢占榜首。 |

> **解读**：传统对抗样本生成依赖像素微调，现已转向 **潜空间、扩散模型 + 动量/课程** 的高级控制策略，兼顾 **高成功率** 与 **视觉自然度**。  

### 3️⃣ Masked Generative Models 与自导采样

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[3]** | *Unlocking the Capabilities of Masked Generative Models for Image Synthesis via Self‑Guidance* | 为 **MGMs** 引入 **self‑guidance**（在 token‑space 进行语义平滑），显著提升 **质量‑多样性** 权衡。 | - 通过 **auxiliary semantic smoothing**（类似 Gaussian blur 于 token 空间）。<br>- 参数高效微调 + 高温采样。 | 在 ImageNet‑1K、CIFAR‑10 上的 **FID/IS** 超越传统 MGM 采样，且采样步数保持 **10‑x** 以内。 |
| **[31]** | *L3DG: Latent 3D Gaussian Diffusion* | 首个 **3D Gaussian** 生成模型使用 **VQ‑VAE + 稀疏卷积** 编码 **latent diffusion**，实现 **room‑scale** 场景快速渲染。 | - 将 3D Gaussians 编码到稀疏 latent；- 通过 **latent diffusion** 生成。 | 与原始 3D‑GS 相比 **FID 提升 30 %**，渲染帧率保持 **实时**（>30 fps）。 |
| **[71]** | *DepthSplat* | **联动** 单视深度估计与 **3D Gaussian Splatting**，实现 **互利**：深度提升渲染，Gaussians 为深度提供无监督监督。 | - 用 **预训练单目深度特征** 进行 multi‑view depth 融合。<br>- 通过 Gaussians 重建提供 **无监督深度先验**。 | 在 ScanNet、RealEstate10K 上同时刷新 **Depth** 与 **Novel‑view** 指标（RMSE ↓, PSNR ↑）。 |

> **解读**：MGM 与 3D‑GS 的交叉融合开启了 **低采样步‑高质量** 的新可能；自导采样（Self‑Guidance）提供了 **可控的语义平滑**，而 **Latent Diffusion** 为 3D 场景的大规模生成提供了可扩展框架。

### 4️⃣ AI‑生成图像检测（Few‑Shot → General）

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[4]** | *FAMSeC* | 通过 **LoRA‑based Forgery Awareness Module** + **Semantic‑feature Contrastive learning**，在 **0.56 %** 训练样本下实现 **14.55 %** 分类提升。 | - LoRA‑微调保持预训练特征不变；- 对比学习聚焦 **真实/伪造差异**。 | 在多模型混合数据集（Stable Diffusion、Midjourney 等）上领先 **SOTA**。 |
| **[45]** | *LoLDU* | 采用 **Lower‑Diag‑Upper 分解** 初始化 LoRA， 参数量下降 **2600×**，收敛更快。 | - 只优化 **Diagonal** 矩阵；- 兼容各类模型（LLaMA2、ViT、Stable Diffusion）。 | 在 4 N
