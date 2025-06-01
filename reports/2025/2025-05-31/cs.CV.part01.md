# 2025-05-31 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑31 cs.CV 研究动态报告**  
（共 39 篇论文，全文基于摘要内容撰写，未加入任何未出现的信息）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 研究热点 | 关键技术 / 方法 | 代表性论文 |
|------|----------|----------------|-----------|
| 1 | **视频理解与多模态大语言模型** | 单阶段“Chain‑of‑Frames”推理、帧级别显式定位、COF‑DATA 数据集 | 【1】 |
| 2 | **Diffusion‑模型的多元化应用** | NR‑IQA 引导、超高分辨率 Wavelet 掩码、文本‑↔‑3D‑CT、跨模态 S2I、分布匹配蒸馏、序列化面部编辑、个性化 CFG 控制 | 【4】【9】【13】【16】【19】【21】【24】【25】【28】【30】【33】 |
| 3 | **鲁棒性与安全防御** | 对抗性追踪的 Diffusion 去噪、LoRA‑based 安全补丁、并行重标度 CFG、隐式视频水印、上下文异常检测 | 【3】【22】【25】【26】【31】 |
| 4 | **提示 / 词汇自适应与测试时适配** | Vocabulary Adapter、Memory‑Infused Prompt（MINT）、Self‑Supervised Association Modeling（SSAM）、Incremental 医疗检测 Prompt、并行重标度、Test‑time Prompt Tuning | 【5】【8】【12】【22】【35】 |
| 5 | **多模态检测与跨域融合** | RGB‑thermal 融合+知识蒸馏、第一人称‑第三人称视角关联、跨域少样本手写识别、点云语义分割的边界感知图注意力、异步相机 3D 轨迹重建、实时 6‑DoF 目标定位 | 【6】【7】【10】【11】【14】【20】 |
| 6 | **轻量化/边缘计算与能源效率** | 多目标检测轻量化、两步模型压缩（剪枝+蒸馏）、多目标视频处理的贝叶斯能耗优化、可变形相位板的局部像差校正 | 【32】【34】【29】【31】 |
| 7 | **新数据集与基准** | COF‑DATA、TF2025、ViVo、SEED、VIGOR++、SACap‑1M、XYZ‑IBD、CORTEX 代码库、COinCO、EcoLens 配置库 | 【1】【7】【15】【16】【21】【19】【20】【28】【31】【34】 |

---

## Ⅱ. 代表性工作详解（按热点方向归类）

### 1. 视频理解与多模态 LLM  
| 论文 | 核心贡献 | 方法亮点 | 任务与实验 |
|------|----------|----------|------------|
| **[1] Chain‑of‑Frames** | 首个在 **单阶段** 推理中显式引用关键帧的多模态 LLM，实现帧级别时间定位，显著提升视频问答等基准。 | - 直接在 LLM 输出中嵌入 “frame‑grounded reasoning traces”。<br>- 构建 **COF‑DATA**（大规模帧‑问答‑推理三元组，覆盖自然 & 合成视频）。<br>- 只需一次前向，无需额外帧筛选或字幕生成模块。 | 在多个视频理解基准（如 MS‑VQA、ActivityNet‑QA）上均取得 **显著提升**；合成数据单独使用已带来明显增益。 |
| **[27] Scene Detection & Keyframe Extraction** | 提出统一自适应框架，根据视频时长自动切换 **阈值、混合、区间** 三种分段策略；轻量帧评分结合清晰度、亮度、时间分散度。 | - 无需复杂视觉显著性模型。<br>- 已在商业平台大规模部署，覆盖短视频、电影、监控等多域。 | 用于 **视频检索、摘要、UI 预览**，提升了处理吞吐率与可解释性。 |
| **[14] 3D Trajectory Reconstruction (异步相机)** | 同时求解 **相机同步+轨迹重建**，突破传统三角化对同步要求的限制。 | - 将轨迹交叉法扩展至 **异步** 相机。<br>- 联合优化 **相机旋转、时间偏置、目标运动模型**；采用更紧密的约束提升鲁棒性。 | 在 15‑20 km 观测距下实现 **112.95 mm** 定位误差，验证了在 UAV 长距离测量中的可行性。 |
| **[25] Video Signature (隐式水印)** | 在 **视频扩散模型** 的生成过程中嵌入不可察觉水印，几乎不增加推理时延。 | - 只微调 **latent decoder**，冻结感知敏感层（PAS）。<br>- 引入 **Temporal Alignment** 模块保持帧间一致性。 | 在多种质量与攻击场景下保持 **高提取准确率 + 高视觉质量**，对商业 AIGC 视频版权保护具有直接落地价值。 |
| **[31] COinCO** | 通过 Diffusion‑inpainting 替换 COCO 中的目标，生成 **上下文一致 / 不一致** 两类图像，构建 97 722 张控制式数据。 | - 使用大语言模型自动判别 “in‑/out‑of‑context”。<br>- 支持 **上下文推理、对象补全、伪造检测** 三大任务。 | 为 **上下文感知视觉理解** 与 **图像取证** 提供前所未有的测试基准。 |

### 2. Diffusion 模型的多元化应用  

| 论文 | 任务 / 场景 | 创新技术 | 关键实验 |
|------|------------|----------|----------|
| **[4] Latent Guidance for NR‑IQA** | 无参考图像质量评估 | 提出 **Perceptual Manifold Guidance (PMG)**：在预训练的 **latent diffusion** 上采样感知特征，生成多尺度、多时步 “超特征”。 | 在多套 IQA 数据集上刷新 **SOTA**，证实 diffusion 隐空间对感知质量的高度关联性。 |
| **[9] Latent Wavelet Diffusion (LWD)** | 2K‑4K 超高分辨率图像生成 | **频率感知遮罩** 基于 **小波能量图**，在潜空间训练时聚焦细节；配合 **scale‑consistent VAE** 目标确保频谱忠实。 | 对多种强基线模型均带来 **FID** 显著下降，且推理 **无额外开销**。 |
| **[13] SenseFlow** | 文本‑to‑image 扩散模型蒸馏（SD 3.5、FLUX） | - **Implicit Distribution Alignment (IDA)** 限制生成分布与 “伪分布” 的散度。<br>- **Intra‑Segment Guidance (ISG)** 将时间步重要性从教师模型迁移。<br>- 采用 **VFM‑based 判别器** 扩展规模。 | 在 **SDXL、SD 3.5 Large、FLUX.1 dev** 上实现 **前所未有的蒸馏收敛** 与图像质量提升。 |
| **[16] SEED** | **序列化面部属性编辑** | 大规模生成的 **Sequentially Edited Face** 数据集，配套 **FAITH**（频率感知 Transformer）捕捉细微编辑痕迹。 | 在 90 k+ 形象编辑对上实现 **最高编辑追踪准确率**，显示对细粒度变化的强感知。 |
| **[19] Seg2Any** | 开放集合 **Seg‑to‑Img**（空间布局控制） | - 将分割掩码拆解为 **语义** 与 **高频形状** 两个条件；<br>- **Semantic Alignment Attention Mask** 与 **Entity Contour Map** 融入 **FLUX‑style diffusion transformer**。<br>- **Attribute Isolation Attention** 防止属性泄漏。 | 在 **SACap‑1M** 与 **SACap‑Eval** 上显著领先，特别是细粒度形状与属性一致性。 |
| **[21] SatDreamer360** | 从卫星影像生成 **全方位 360°** 地面全景 | 采用 **triplane** 结构编码全景特征 + **ray‑based pixel attention** 检索视角特征；引入 **panoramic epipolar‑constrained attention** 保证跨帧几何一致。 | 在新建的 **VIGOR++** 基准上，明显优于单帧生成方法的 **对齐误差** 与 **多视图一致性**。 |
| **[24] Text‑to‑CT via 3D Latent Diffusion** | 文本驱动的 **体积 CT** 合成 | - 3D **contrastive vision‑language pre‑training**（CLIP‑style 双编码器）对齐文本‑CT；<br>- 通过 **volumetric VAE** 将 CT 压入潜空间实现高效 3D 扩散。 | 在 **CT‑RATE** 数据集上达到 **业界最佳** 图像真实性、临床一致性，并成功提升下游诊断模型精度。 |
| **[25] Video Signature**（已在视频方向列出） | 同时属于 **Diffusion + 安全** | - **PAS** 冻结感知敏感层，**Temporal Alignment** 维持帧一致性。 | 兼顾 **水印可提取性、视觉质量、实时性**。 |
| **[28] CORTEX** | 解释 **VQ‑GM** 中的离散 token 与概念关系 | 两层解释框架：**样本级**（token 重要性）与 **码本级**（全局概念 token）。 | 在多个预训练 VQ‑GM 上验证 **解释性优势**，并支持 **目标编辑** 与 **shortcut 检测**。 |
| **[30] Gestalt Emergence in Self‑Supervised Vision** | 研究 **ViT/MAE** 等自监督模型是否具备 **Gestalt** 效应 | - 建立 **DiSRT** 测试集评估全局空间感知；<br>- 发现 **MAE、CLIP** 等自监督模型在闭合、凸性等律上表现优于监督模型。 | 提出 **Top‑K 稀疏激活** 机制可恢复因微调导致的全局感知退化。 |
| **[33] ArtiScene** | 文本驱动 **3D 场景** 自动生成（无需 3D 训练） | - 先用 **text‑to‑image** 生成 2D 场景图；<br>- 自动提取 **形状、外观、位姿** 生成 3D 模型并拼装。 | 在布局与美学指标上超越 SOTA，**用户调查 74.89%** 首选，GPT‑4o 评价 **95.07%** 通过。 |

### 3. 鲁棒性与安全防御  

| 论文 | 防御目标 | 方法核心 | 成效 |
|------|----------|----------|------|
| **[3] DiffDf** | 对抗攻击下的 **视觉跟踪** | 基于 **Denoise Diffusion Probabilistic Model**，多尺度像素‑重建、语义‑一致、结构‑相似损失；实时 **>30 FPS**。 | 在多种追踪基准上显著提升鲁棒性，兼容不同追踪器结构。 |
| **[22] Parallel Rescaling** | **个性化 Diffusion** 中的 **身份‑文本冲突** | 将 **Consistency Guidance** 与 **Classifier‑Free Guidance (CFG)** 正交分解；仅对 **平行分量** 重标度，避免干扰 CFG。 | 在少量参考图像下实现更好 **身份保真 + Prompt 对齐**，无需额外训练数据。 |
| **[25] Video Signature**（已列） | 视频内容的 **版权追踪** | 隐式在生成噪声中嵌入水印，利用 **PAS** 与 **Temporal Alignment** 保护质量。 | 兼顾 **提取准确率、视觉质量、鲁棒性**，可用于商业 AIGC 版权保护。 |
| **[26] ELYTRA** | 大型视觉模型的 **对抗补丁** | 使用 **LoRA** 对预训练模型进行 **低秩适配**，实现轻量安全补丁，可在新出现的攻击出现时快速部署。 | 在多种对抗样本下提升分类准确率最高 **24.09%**。 |
| **[31] COinCO**（上下文异常检测） | 检测 **上下文不一致** 的图像伪造 | 通过替换对象生成 **out‑of‑context** 样本，训练模型进行 **上下文推理** 与 **伪造检测**。 | 在现有伪造检测模型上无需微调即可提升 **检测召回**。 |

### 4. 提示 / 词汇自适应与测试时适配  

| 论文 | 场景 | 方法 | 关键成果 |
|------|------|------|----------|
| **[5] Test‑time Vocabulary Adaptation (VocAda)** | Open‑vocabulary
