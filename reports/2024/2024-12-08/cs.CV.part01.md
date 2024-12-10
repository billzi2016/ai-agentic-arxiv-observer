# 2024-12-08 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑08 cs.CV 日度研究动态报告  

**共计 45 篇论文（第 1/1 部分），涉及多模态大模型、扩散生成、三维重建、医学影像、鲁棒安全、数据标注等热点方向。**  
以下报告按照主题划分，对每一方向的共性进行概括，再逐篇指出具体贡献、方法特色、实验任务与数据集。报告全部使用中文，保留所有英文专有名词、模型与数据集名称。

---

## 一、热点主题概览

| 主题 | 代表性论文（编号） | 核心关注点 |
|------|-------------------|-----------|
| 1️⃣ 扩散模型效率与质量提升 | 2, 3, 4, 9, 16, 20, 22, 31, 36, 35, 37 | 计算成本、感知感知‑感知步数预测、算子加速、Token 稀疏、层次潜变量、视频/3D 生成、量化、控制相机轨迹 |
| 2️⃣ 多模态大模型（MLLM / LMM）对齐与自监督 | 6, 7, 12, 24, 30, 42, 44, 45 | 文本‑图像对齐、组合生成、训练‑自由视觉 token 压缩、持续学习、细粒度概念标注、专家‑专家协作、解释性反馈 |
| 3️⃣ 三维重建、Gaussian Splatting 与压缩 | 1, 5, 8, 21, 27, 28, 31, 45?（不直接）| 多视图立体、3DGS 大小感知压缩、视觉别名消除、稀疏视图下的 Bundle Refinement、遥感点云语义 Splatting、轻量占据预测 |
| 4️⃣ 医学影像与跨模态预训练 | 15, 17, 39, 41, 45?（不直接）| 3D 医学 VLP、轻量 SAM、单目深度估计、脑肿瘤分割、可解释视觉解释 |
| 5️⃣ 数据集、标注与任务扩展 | 11, 13, 14, 18, 32, 38, 43 | 点监督微小目标、运动强度估计、海事船舶 OBB 数据、自然语言指令驾驶、稻田病害移动端、光谱‑空间特征、理论层面的序列学习 |
| 6️⃣ 鲁棒性、安全与不确定性 | 19, 25, 29, 40 | 生成图像检测、对抗转移性分析、参考图像防护、置信度的后验估计（Conformal Prediction） |
| 7️⃣ 其他创新方法 | 23, 33, 34, 43 | 2D 编辑驱动 3D 生成、AR 图像质量评估、后验不确定性、秩理论在 NN 中的应用 |

> **整体趋势**：  
> 1. **“计算‑感知”驱动的扩散模型**：从硬件层面的算子加速（Winograd、SparseDiT）到感知层面的步数预算（BudgetFusion）再到模型层面的极端量化（BiDM），展示了在保持或提升生成质量的前提下，大幅压缩算力与存储的多维探索。  
> 2. **多模态大模型的自监督闭环**：通过 **Self‑Improving（SILMM）**、**训练‑免费压缩（VTC‑CLS）**、**Label‑Vector‑Pool（LVP‑CLIP）** 等方式，实现了在 **少标注、无微调** 条件下的对齐、持续学习和推理效率提升。  
> 3. **三维/稀疏视图的高保真重建**：从 **Prism** 的半监督 MVS 到 **GBR**、**SizeGS**、**Doppelgangers++** 的几何/语义强化，表明在 **视角稀缺、数据噪声** 场景下，通过 **结构先验、混整数规划、Transformer‑3D 特征** 的组合可以显著提升重建鲁棒性。  
> 4. **医学/遥感/农业等垂直领域的跨模态预训练**：如 **MG‑3D**、**MCP‑MedSAM**、**LightOcc**、**TPCA** 等，凸显了 **大规模弱标注（报告、语义） + 专业数据（CT、超光谱）** 的协同学习路径。  
> 5. **安全与不确定性**：**Epistemic Uncertainty**、**Anti‑Reference**、**Conformal Prediction** 等工作把 **生成模型的社会风险** 与 **模型可解释性** 拉进了主流研究视野。

---

## 二、主题详解与代表性工作

### 1️⃣ 扩散模型效率与质量提升

| 编号 | 方法名称 | 关键技术 / 损失 | 主要实验 / 数据 | 重要结论 |
|------|----------|-------------------|-------------------|----------|
| **2** | **BudgetFusion** | 预测多层感知指标 → 动态决定扩散步数；基于 **Stable Diffusion** 的感知层级指标预测 | 数值分析 + 人类主观实验（节省 5 s/提示） | 在不显著降低感知相似度的前提下，实现显著推理加速，提出“每瓦能源下人类感知增益”新视角 |
| **3** | **stable‑diffusion.cpp** 加速版 | **Winograd** 2D 卷积加速；依赖依赖图/独立图的局部性与并行性分析 | SDv1.4/v1.5/v2.1/SDXL/SDXL‑Turbo on M1 Pro | 单层卷积提速 2.76×、整体推理加速 4.79×，保持端到端正确性 |
| **4** | **TexTok**（Text‑Conditioned Image Tokenization） | 通过 **caption** 条件化 tokenization，提升压缩率；在 **DiT** 中直接替换 tokenizer | ImageNet‑256/‑512（不同 token 数量） | 重建 FID 提升 29.2%→48.1%；生成 FID 提升 16.3%→34.3%；仅 32 token 时实现 93.5× 推理加速并取得 SOTA FID (1.46/1.62) |
| **9** | **Self‑Guidance (SG)** / **SG‑prev** | 基于噪声水平密度下降检测低质量样本；不需额外训练，仅使用原模型的 **score function** | 多种文本‑图像（Stable Diffusion 3.5、FLUX）与文本‑视频模型 | 在 FID 与 Human Preference 上超越现有指导；SG‑prev 以 50% 更低计算量获得相近/更好效果；对手部/面部等人体结构有显著改善 |
| **16** | **3D‑Consistent Image Inpainting with Diffusion Models** | 将同一场景的 **图像对** 作为额外上下文；在 **2D** 去噪时引入 **视角交叉** 产生 3D 先验 | 1 个合成 + 3 个真实数据集 | 生成的填补保持 3D 一致性，超越现有方法 |
| **20** | **Accelerating Video Diffusion via Distribution Matching** | **Diffusion distillation + 2D score distribution matching + video‑GAN**；目标在 **4 步** 采样内保持或提升质量 | 使用 **AnimateDiff** 作为 teacher | 在 4 步采样下实现显著性能提升，展示视频扩散的 **distillation‑+‑matching** 框架可行 |
| **22** | **BiDM**（Binarized Diffusion Models） | **Timestep‑friendly Binary Structure (TBS)** + **Space Patched Distillation (SPD)**，实现 **W1A1**（权重+激活 1‑bit） | LDM‑4 on LSUN‑Bedrooms 256×256 | FID 22.74（比普通二值化 59.44）并实现 28× 存储、52.7× OPs 节省，首次实现 **全二值化** 扩散模型 |
| **31** | **Nested Diffusion Models** | 多层次 **latent priors**（层级潜变量），每层条件于上层输出；使用预训练视觉编码器抽取语义向量并降维+噪声注入 | 多数据集（ImageNet 等）| 在保持或略提升图像质量的同时，仅在抽象层使用低维表示，几乎不增加计算 |
| **36** | **SparseDiT** | **Token sparsification** 在空间（分层 Poolingformer / SDTM / dense）和时间（逐步增密）两维度；动态控制 token 数 | DiT‑XL (512×512 ImageNet) 与视频生成数据集 | FLOPs 降 55%，推理速度提升 175%（图像）/ 56%（视频），FID 轻微下降 0.24 |
| **35** | **Track4Gen** | 在 **Stable Video Diffusion** 上加入 **点追踪** 监督，作为特征层级的空间约束 | 多种视频生成基准 | 明显抑制出现的外观漂移，实现更稳定的时序一致性 |
| **37** | **Latent‑Reframe** | 在 **采样阶段** 通过 **时序点云** 与 **latent‑inpainting+harmonization** 实现摄像机路径控制，无需微调 | 与现有相机控制方法对比 | 兼顾控制精度与生成质量，且不需要额外数据集微调 |

> **技术趋势**：  
> - **感知‑驱动步数调度**（BudgetFusion） + **层次‑潜变量**（Nested Diffusion）形成了 “从宏观步数到微观潜变量” 的全链路效率提升。  
> - **算子层面加速**（Winograd、SparseDiT）与 **极端量化**（BiDM）并行发展，展示了硬件‑算法协同的可能性。  
> - **无训练 Guidance**（Self‑Guidance）强调了对已有模型 **score function** 的直接利用，降低了二次训练成本。

---

### 2️⃣ 多模态大模型（MLLM / LMM）对齐、压缩与自监督

| 编号 | 方法 | 关键创新 | 任务/实验 | 实验亮点 |
|------|------|----------|-----------|----------|
| **6** | **SILMM**（Self‑Improving Large Multimodal Models） | 迭代自反馈 + **Direct Preference Optimization (DPO)**；对 **离散视觉 token** 直接算概率；为 **连续特征** 提出 **kernel‑based continuous DPO** 与 **多样性机制** | 组合文本‑图像生成（T2I‑CompBench++、DPG‑Bench） | 在组合生成基准上提升 >30%（T2I‑CompBench++）和 ~20%（DPG‑Bench） |
| **7** | **VTC‑CLS** | 使用 **视觉 encoder 的 [CLS] token** 关注度作为 **visual token importance**；可 **training‑free** 剪枝；层级聚合提升信息捕获 | 多任务 MLLM（如 VQA、图像‑文本检索） | 在计算与内存成本上显著下降，且在多任务上达到 SOTA，无需再训练 |
| **12** | **LVP‑CLIP** | **Label Vector Pool**：用训练图像特征取代文本标签；提供 3 种 LVP 变体；任务顺序不影响学习 | 类增量、域增量 CLIP‑based continual learning | 相比最优基线提升 **40.7%**，且几乎无忘记，计算/存储开销低 |
| **24** | **MMGiC**（Multimodal Multi‑Grained Concept） | 建立 **多粒度概念标注**（粗粒度 caption + 细粒度 object/region）；系统化数据 recipe 与模板；在 **12** 视觉‑语言基准上验证 | POPE、SEED‑Bench 等 | 细粒度 + 粗粒度组合带来 **3.95% / 2.34%** 绝对提升，证明细粒度标注提升概念对齐 |
| **30** | **Chimera** | **Generalist‑Specialist Collaboration Masking (GSCM)**；逐层 **progressive training** 将 **domain‑specific expert features** 注入通用 LMM；保持 **task‑order invariance** | 多模态推理（表格、图表、数学、文档） | 在所有专业领域均达到 SOTA，多模态推理和内容提取显著提升 |
| **42** | **GraPE**（Generate‑Plan‑Edit） | 将 **文本‑图像生成 → 计划（MLLM 检错） → 编辑** 三段流水线化；采用 **Composable editing model** 实现计划驱动的纠错 | 3 大基准、10 + SOTA 生成模型（DALLE‑3、SD‑3.5‑Large）| 在复杂组合提示上提升 **≈3 pts**，并缩小弱强模型间差距 |
| **44** | **PEIFG**（Pedagogical Expert Instructed Feedback Generation） | 使用 **GPT‑4** 生成解释性反馈（VCR‑DF 数据集），并通过 **learnable expert prompts** 引导 LMM 纠错 | VCR（视觉常识推理） | 在错误辨识与解释生成上显著优于现有 LMM，开启 LMM “教师‑学生”
