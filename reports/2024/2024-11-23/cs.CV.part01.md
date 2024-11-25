# 2024-11-23 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑23 cs.CV 研究动态报告  
（共 66 篇论文，按技术主题归类并逐篇梳理核心贡献、方法亮点、实验场景与数据集）

---

## 一、热点方向概览  

| 主题 | 涉及论文（序号） | 研究动机与趋势 |
|------|----------------|----------------|
| **医学影像分割 / 注册** | 1, 9, 21, 53 | ① 超高分辨率结构（claustrum）自动分割与对比/分辨率无关；② 融合 **Latent Diffusion Model（LDM）** 语义特征提升配准精度；③ 结合检索‑增强生成（RAG）提升报告事实性；④ 自动调参的**Learn2Synth** 降低合成数据的人工调参成本。 |
| **视觉‑Transformer 轻量化与能耗降低** | 4, 13, 14, 54, 55, 57 | ① **Visual‑Word Tokenizer (VWT)** 通过视觉子词聚类实现在线推理能耗 47% 下降；② **freePruner**、**Importance‑Based Token Merging**、**ASTRA** 等训练‑无关或推理‑阶段的加速/安全方案；③ 通过注意力抑制（CMAI）提升多模态指令遵循能力；④ 中间层注意力分析用于检测与缓解 **Hallucination**。 |
| **生成模型（Diffusion / NeRF / Gaussian Splatting）** | 3, 10, 11, 16, 17, 18, 29, 30, 31, 34, 36, 58, 62, 65 | ① **Gradient‑free Classifier Guidance (GFCG)**、**Autoguidance (ATG)** 兼容提升图像保真度；② **Scene‑Bench** 与 **SGScore** 带来基于 LLM 的场景图评估与反馈；③ **ConsistentAvatar**、**EmotiveTalk** 引入时序约束，提高视频/说话头一致性；④ **Diptych Prompting** 将零‑Shot 目标驱动映射为 **inpainting**；⑤ **SplatSDF**、**SplatFlow**、**EMD**、**SplatSDF** 使用 **3D Gaussian Splats** 加速收敛；⑥ **FLD+** 以 **Normalizing Flow** 替代 FID；⑦ **Revelio** 揭示 diffusion 模型内部语义单元；⑧ **Classifier‑Free Guidance in the Attraction Basin** 提出防记忆策略；⑨ **FollowGen** 将 diffusion 用于汽车跟随轨迹预测。 |
| **视觉‑语言模型（VLM）解释、指令、对齐** | 5, 6, 14, 15, 22, 23, 42, 43, 44, 46, 52, 56, 59, 60, 71（无） | ① **FINECAPTION** 与 **COMPOSITIONCAP** 引入细粒度区域组合式描述；② **FG‑CXR** + **Gen‑XAI** 让模型的注意力与放射科医生视线同步；③ **VMTC** + **CMAI** 通过压缩视觉冗余提升指令遵循；④ **MambaVLT** 用 **State‑Space Model (Mamba)** 实现时序视觉‑语言追踪；⑤ **OphCLIP** 通过层次化检索‑增强学习提升眼科手术视频‑语言对齐；⑥ **DyEval** 用 LLM 实现交互式评估；⑦ **GIFT** 将局部 Counterfactual 合并为全局自然语言解释；⑧ **Knowledge Transfer (KT)** 从文本描述直接注入新视觉概念；⑨ **FOCUS** 通过用户语言指引实现细粒度开箱即用检测；⑩ **ACE** 用同义词增强提升对程序动作的概念理解；⑪ **Semantic Shield** 用外部语言知识约束注意力防止后门/投毒；⑫ **Active Prompt Learning** 通过类‑导向聚类实现预算‑友好的提示学习；⑬ **EmotiveTalk** 通过音频‑表情解耦和情感扩散提升说话头表达力。 |
| **少标注 / 半监督 3D 重建** | 7, 50, 61 | ① **SS‑MP** 融合多形状先验与自注意力，实现 1%‑20% 标注比例下的单视图 3D 重建；② **OVM3D‑Det** 只用 RGB、伪 LiDAR 与大语言模型先验完成开箱即用的单目 3D 检测；③ **SAM‑Road++** 在全球尺度卫星路网数据上验证节点‑导向重采样的有效性。 |
| **对抗安全、后门与可解释** | 12, 25, 47, 52, 55, 57 | ① **Twin Trigger Generative Networks** 在频域生成隐形/可见触发器；② **MUNBa** 将机器‑忘记问题转化为 Nash 博弈，实现忘记‑保持的均衡；③ **Orthogonal Subspace Decomposition** 用 SVD 保持高秩特征空间提升 AIGI 检测；④ **Semantic Shield** 通过外部知识约束对比学习防止后门/投毒；⑤ **ASTRA** 利用激活 Steering 向量在推理时把模型“赶离”攻击方向；⑥ **Devils in Middle Layers** 通过注意力镜头定位并抑制视觉层的幻觉。 |
| **数据合成 / 增强** | 2, 22, 28, 40, 45, 64, 71（无） | ① **Hatching‑Box** 自动监测果蝇发育，降低实验人工成本；② **AeroGen** 产出可控布局的遥感合成图像；③ **HCANet** 用层次交叉注意力提升虚拟试衣逼真度；④ **Synthetic Data for Autonomous Vehicles** 证明合成数据可显著提升检测指标；⑤ **Flow Cytometry MRD** 通过局部/全局特征学习提升残余病检测；⑥ **DocHaystack / InfoHaystack** 开辟千图文档检索基准，推动 LMM 在大规模多图推理的应用。 |
| **持续学习、元学习** | 18, 33 | ① **Mamba‑CL** 通过对 Mamba 参数的 null‑space 投影实现任务间不忘记；② **Semantically Guided Action Anticipation** 用语义几何结构对齐实现跨域动作适应。 |
| **高效卷积 / 推理加速** | 51, 58, 59, 60, 61 | ① **SMM‑Conv** 通过标量‑矩阵乘法降低 im2col 开销；② **Revelio** 解析 diffusion 内部语义单元；③ **EmotiveTalk** 引入情感扩散提升说话头表达；④ **信息‑理论正则化** 为神经图像压缩提供更稳健的目标函数；⑤ **Global‑Scale 路网数据集** 为大尺度空间理解提供新基准。 |

> **总体趋势**：  
> 1. **跨模态对齐与检索**（如 OphCLIP、OphVL、RAG‑augmented 报告生成）正成为提升专业领域（手术、医学报告）模型可靠性的关键。  
> 2. **训练‑无关或轻量化加速**（VWT、freePruner、Token Merging、SMM‑Conv）在工业级实时部署需求下逐渐取代大量 fine‑tuning 方法。  
> 3. **Diffusion 与 NeRF 生态继续扩展**：从图像生成的 **GFCG / ATG** 到 3D 场景的 **SplatSDF / EMD / SplatFlow**，方向从**质量提升**转向 **速度收敛、几何一致性、可控布局**。  
> 4. **可解释性与安全性** 并行化：通过 **GIFT、Semantic Shield、ASTRA、Twin Trigger, Orthogonal Subspace** 等手段，系统化地在训练/推理阶段加入对抗防护和模型解释。  
> 5. **少标注 / 半监督 3D 重建** 正在突破传统依赖昂贵 3D 标注的瓶颈，融合形状先验、伪 LiDAR 与语言模型先验成为新范式。  

---

## 二、代表性工作细分（共性 → 差异 → 亮点）

### 1. 医学影像分割与配准  
**共性**：均围绕 **高分辨率、跨模态鲁棒** 与 **语义丰富特征** 三大需求展开，利用 **合成训练**、**自监督** 或 **跨域检索** 以缓解标注稀缺。  

| 序号 | 方法概览 | 创新点 | 关键实验 & 数据 |
|------|----------|--------|-------------------|
| 1 | **Contrast‑Agnostic Claustrum Segmentation**（基于 SynthSeg） | - 仅用标签地图训练，合成随机对比度/分辨率图像；<br>- 在 0.35 mm 超高分辨率以及常规 1 mm T1 加上 T2、PD、qT1 等多模态上均表现稳健。 | 6‑fold CV：Dice 0.632、MSD 0.458 mm、VolSim 0.867；代码已开源，集成于 **FreeSurfer**。 |
| 9 | **LDM‑Morph**（Latent Diffusion‑Guided Deformable Registration） | - 将 **LDM** 语义特征注入配准；<br>- **LGCA** 跨注意力融合局部 LDM 与全局自注意力；<br>- **层次相似度** 同时衡量像素与潜在特征相似度，防止折叠。 | 四个公开 2D 心脏数据集：在 Dice、HD 以及拓扑保持指标上均超越 CNN / Transformer 基线。 |
| 21 | **PIRTA**（Paired Image‑Domain Retrieval & Text‑Domain Augmentation） | - 将 **检索增强（RAG）** 用于 3D DWI‑报告生成；<br>- 通过检索相似实例的报告来 **缓解跨模态映射困难**。 | 在内部与公开 AIS DWI 数据集上，报告事实性提升 **≈15%**（BLEU‑4、ROUGE‑L），并显著降低医学误诊风险。 |
| 53 | **Learn2Synth**（超参数自学习的合成数据生成） | - 使用 **超参数的 hyper‑gradient** 自动调节合成引擎，使合成数据在 **下游 segmentation** 上达到最佳；<br>- 只需少量真实标注即可驱动大量合成数据的有效利用。 | 在合成脑 MRI 与真实 ADNI、MICCAI 2012 数据上，SegNet 在 Dice 上提升 **3‑5%**，且无需真实数据直接训练。 |

**差异化亮点**：  
- 1️⃣ **完全对比度/分辨率无关**（SynthSeg）是医学分割首次实现的 **无感知差异**；  
- 9️⃣ **跨特征空间相似度**（像素+潜在）首次在配准中加入 **语义层级约束**；  
- 21️⃣ **检索‑增强** 把 “相似病例检索 + 文本增强” 视为 **跨模态记忆**；  
- 53️⃣ **元学习式合成** 把 **超参数优化** 与 **合成渲染** 严格耦合，为 “合成‑驱动标注” 提供可重复的自动化流程。  

---

### 2. 视觉‑Transformer 能耗/推理加速  
**共性**：针对 **大模型在线推理** 的能耗与存储瓶颈，提出 **训练‑无关**、** token‑层次** 或 **注意力抑制** 等轻量化策略。  

| 序号 | 方法 | 创新细节 | 实验/指标 |
|------|------|----------|-----------|
| 4 | **Visual‑Word Tokenizer (VWT)** | - 统计 **intra / inter‑image** 视觉子词频率；<br>- 将常用子词聚为 “visual words”，保留稀有子词；<br>- 完全 **training‑free**，仅在推理阶段做 token 合并。 | 能耗下降最高 **47%**，而 **top‑1 accuracy** 下降 < 1%（ImageNet）。 |
| 13 | **freePruner** | - 两阶段 token 选择：**贡献度 metric** + **attention pattern**；<br>- **无需微调**，直接裁剪开源 LMM；<br>- 与 **后训练量化** 可叠加。 | VQA‑v2、GQA 等 5 项基准 **≈2×** 加速，性能下降 < 0.5%。 |
| 14 | **VMTC + CMAI** | - **视觉冗余压缩**：聚类合并冗余 token；<br>- **Cross‑Modality Attention Inhibition**：抑制低 relevance 的视觉‑文本注意力。 | 在 VQA‑V2、GQA、TextVQA 上 **F1 提升 2‑4%**，且 **指令遵循**（MMLU）大幅提升。 |
| 54 | **Importance‑Based Token Merging** | - 基于 **classifier‑free guidance** 中的 **importance score** 决定保留哪些 token；<br>- 对 **Stable Diffusion / AnimateDiff / PixArt‑α** 均有效。 | 对比随机合并，图像质量提升 **0.2‑0.4 dB**（PSNR）且推理速度提升 **≈30%**。 |
| 55 | **ASTRA** | - 在 **攻击特征方向** 上构造 **Steering Vectors**，推理时投影去除；<br>- 仅在 **激活层** 做线性操作，几乎无额外延迟。 | 在 7 种 jailbreak 攻击上 **成功防御率 85‑95%**，对普通输入的 **Top‑1** 下降 < 0.3%。 |
| 57 | **Devils in Middle Layers** | - 用 **Attention Lens** 分析中层注意力，定位 **visual enrichment** 与 **semantic refinement** 两阶段；<br>- 提出 **Inference‑time attention re‑weighting**，抑制 hallucination token。 | 在 **LLaVA‑1.5 / MiniGPT‑4** 上 hallucination 错误率降低 **≈40%**，不影响自然语言生成质量。 |

**差异化亮点**：  
- VWT、freePruner、Importance‑Merging 均 **训练无关**，适用于 **闭源** 大模型（如 GPT‑4‑V、Claude‑Vision）。  
- VMTC + CMAI 把 **视觉冗余** 与 **跨模态注意力抑制** 结合，直接提升指令遵循而非仅提升速度。  
- ASTRA 与 Devils 通过 **推理层面** 的向量投影/注意力重加权，实现 **安全防护** 与 **幻觉抑制** 的轻量化解决方案。  

---

### 3. 生成模型（Diffusion / NeRF / Gaussian Splatting）  
**共性**：从 **图像质量**、**空间几何一致性**、**可控布局**、**记忆防泄漏** 四个维度推动生成技术升级。  

| 序号 | 方法 | 创新点 | 关键实验 |
|------|------|--------
