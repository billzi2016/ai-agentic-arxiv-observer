# 2025-03-08 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑08 cs.CV 每日研究动态报告**  
（共 67 篇论文，全文基于摘要，未进行任何推断）

---

## Ⅰ. 本日热点研究方向概览  

| 序号 | 主题 | 关键技术/模型 | 代表性论文（标题） |
|------|------|----------------|-------------------|
| 1 | **视觉‑语言/多模态大模型** | 频域+LoRA、低秩适配、Prompt‑Tuning、跨模态蒸馏、因果分析、语言模型奖励建模 | ① *Integrating Frequency‑Domain Representations with Low‑Rank Adaptation in Vision‑Language Models* ② *Towards Ambiguity‑Free Spatial Foundation Model* ③ *Multi‑Layer Visual Feature Fusion in Multimodal LLMs* ④ *X2I* ⑤ *Treble Counterfactual VLMs* ⑥ *RedDiffuser* ⑦ *Your Large Vision‑Language Model Only Needs A Few Attention Heads For Visual Grounding* |
| 2 | **3D 重建与 Gaussian Splatting** | 3D‑GS、Gaussian‑Splatting‑蒸馏、特征蒸馏、动态瞬态场、可视化安全隐写 | ① *SecureGS* ② *GSV3D* ③ *ForestSplats* ④ *StreamGS* ⑤ *Feature‑EndoGaussian* ⑥ *SplatTalk* |
| 3 | **视频生成与时空一致性** | 大规模运动相机数据、Mixture‑of‑Experts LoRA、全帧率流式 LLM、隐式相机运动控制 | ① *DropletVideo* ② *A Novel Trustworthy Video Summarization Algorithm Through a Mixture of LoRA Experts* ③ *StreamMind* ④ *Get In Video* ⑤ *Scene‑Action Prompt Fusion for Coherent Text‑to‑Video Storytelling* |
| 4 | **人‑对象交互 & 动作/姿态生成** | Transformer‑图结构、Biomechanics‑Guided VAE、Egocentric Transformer、跨域少样本检测 | ① *End‑to‑End HOI Reconstruction Transformer with Graph‑based Encoding* ② *BioVAE* ③ *Fish2Mesh Transformer* ④ *From Dataset to Real‑world: General 3D Object Detection via Generalized Cross‑domain Few‑shot Learning* |
| 5 | **高精度分割与深度/拓扑先验** | Depth‑integrity Prior、双流适配、视觉提示可解释、跨层特征融合、医学 CT 文本分割 | ① *Improving SAM for Camouflaged Object Detection via Dual Stream Adapters* ② *High‑Precision Dichotomous Image Segmentation via Depth Integrity‑Prior* ③ *Exploring Interpretability for Visual Prompt Tuning with Cross‑layer Concepts* ④ *OpenVocabCT* |
| 6 | **自监督 / continual learning / domain adaptation** | Pathological Prior‑MIL、视觉感知多模态 Prompt、Active Discriminative DA、Semi‑Supervised Tabular‑Image | ① *Pathological Prior‑Guided Multiple Instance Learning For Mitigating Catastrophic Forgetting* ② *Vision‑aware Multimodal Prompt Tuning for Uploadable Multi‑source Few‑shot Domain Adaptation* ③ *NeuroADDA* ④ *STiL* |
| 7 | **安全、对抗与审计** | 对抗转移增强、Diffusion‑timestep 组合、上下文‑条件安全审计、KAN 对抗转移 | ① *Boosting the Local Invariance for Better Adversarial Transferability* ② *Explainable Synthetic Image Detection through Diffusion Timestep Ensembling* ③ *RedDiffuser* ④ *Exploring Adversarial Transferability between Kolmogorov‑Arnold Networks* |
| 8 | **NAS 与高效模型搜索** | 零阶近似、size‑variable 搜索、稀疏 max、医学影像搜索 | *ZO‑DARTS++* |
| 9 | **跨模态生成与 3D → 2D/2D → 3D** | 3D‑GS → LLM、JSD Score Distillation、文本‑驱动 3D 生成、光学幻觉隐藏图 | *Text‑to‑3D Generation using Jensen‑Shannon Score Distillation* ② *Zero‑AVSR* ③ *PTDiffusion* ④ *SplatTalk* |
| 10 | **其他具影响力的专项突破** | 视觉定位 NeRF → 关键点、全局‑局部注意力、移动平台视觉、细粒度数学推理、视觉‑语言安全认证 | *NeuraLoc*、*DOFA‑CLIP*、*Can Atomic Step Decomposition Enhance the Self‑structured Reasoning of Multimodal Large Models?*、*CeTAD* |

> 以上热点相互交叉：例如 3D GS 既是 **3D 重建** 的核心，也在 **安全隐写**（SecureGS）与 **跨模态 VQA**（SplatTalk）中出现；视觉‑语言模型的 **因果消除**（Treble Counterfactual VLMs）与 **安全审计**（RedDiffuser）共同指向对模型可信度的深度关注。

---

## Ⅱ. 代表性工作细分解读  

### 1. 视觉‑语言模型的全新范式  

| 论文 | 任务/场景 | 方法亮点 | 实验/数据 |
|------|-----------|----------|-----------|
| **Integrating Frequency‑Domain Representations with Low‑Rank Adaptation in Vision‑Language Models** | Caption 生成、VQA（噪声环境） | 将 **离散傅里叶变换 (DFT)** 的低秩特征并入预训练空间特征，配合 **LoRA** 实现高效适配；在噪声与低可视度场景（RealSense+UGV）下保持 CLIP、SigLIP 同量级表现 | 在公开噪声基准上量化指标几乎持平；定性展示对应噪声图像的更细致答复 |
| **Towards Ambiguity‑Free Spatial Foundation Model: Rethinking and Decoupling Depth Ambiguity** | 多层深度估计（透明/多层场景） | 提出 **MD‑3k** 基准与 **Laplacian Visual Prompting (LVP)**：不需再训练，通过对 RGB 输入做拉普拉斯谱变换，直接从已有模型中“挖掘”多层深度；实现 **zero‑shot** 多层深度并提升几何‑条件生成、3D 推理等任务 | 在新建的多层深度指标上显著超越单层基线；代码将在 GitHub 公布 |
| **Multi‑Layer Visual Feature Fusion in Multimodal LLMs** | 多模态 LLM 的视觉特征融合策略 | 大规模系统性实验：① 组合多层视觉特征总体提升泛化；② 同层多特征堆叠产生负面效应；③ **直接在输入阶段融合多层特征**（而非层后融合）始终最稳健 | 代码开源；提供融合策略的最佳实践指南 |
| **X2I: Seamless Integration of Multimodal Understanding into Diffusion Transformer via Attention Distillation** | 为 Diffusion Transformer（DiT）注入 **多模态理解** 能力 | 只使用 **100K** 英文语料 + 160 GPU h（约 1 天）进行 **Attention Distillation**；构建轻量 **AlignNet** 作为教师‑学生桥梁；支持 **多语言、文档、图像、视频、音频** 五模态输入到图像生成 | 与教师 DiT 性能差距 < 1 % 且实现跨模态生成；开源代码与 checkpoint |
| **Treble Counterfactual VLMs: A Causal Approach to Hallucination** | 减少 VLM 的 **幻觉**（生成与视觉不符） | 采用 **结构因果图** 区分 “正确的多模态融合路径” 与 “直接视/文直接影响的捷径”；通过 **自然直接效应 (NDE)** 估计并在 **test‑time** 动态干预降低不合理单模态影响 | 在 VQA、图像描述等 5 项基准上显著降低幻觉率且保持原有精度 |
| **RedDiffuser: Auditing Multimodal Safety Failures in Vision‑Language Models via Reinforced Diffusion** | 评估 VLM 在 **有害视觉上下文** 下的安全表现 | 基于 **Diffusion** 生成具备**语义一致性**的危险视觉提示（强化学习 + 贪婪 prompt 搜索），实现 **黑盒** 安全审计；在 LLaVA、Gemini 等多模型上发现 **上下文驱动的安全漏洞** | 安全失效率提升 **10.69 %**（原始）与 **8.91 %**（hold‑out）；代码、数据集同样开源 |
| **Your Large Vision‑Language Model Only Needs A Few Attention Heads For Visual Grounding** | 零‑finetune **视觉定位** | 发现冻结 LVLM 中 **少量（3 个）注意力头** 能直接提供文本‑图像对齐的定位信息；基于这些 “localization heads” 构建 **training‑free** 定位框架，效果媲美需要全模型微调的最新方法 | 只使用 3‑head 即可达到同等 mAP；实现了“模型即定位器”的概念 |

> **综合趋势**：从 **频域/低秩适配** → **因果消除** → **注意力蒸馏** → **训练‑free 定位**，可以看出研究正从“提升模型表现”转向“解释模型内部机制并直接利用其固有能力”，并且 **安全审计** 正在成为不可或缺的评估维度。

---

### 2. 3D 重建、Gaussian Splatting 与跨模态 3D‑VQA  

| 论文 | 任务 | 方法要点 | 关键实验 |
|------|------|----------|----------|
| **SecureGS** | 3D GS **隐写**（保密、抗窃取） | **Hybrid Decoupled Gaussian Encryption**，将偏移/尺度/旋转/颜色信息写入 **anchor point**；使用 **density‑region aware anchor growing/pruning** 自动定位隐藏区；解码仅对授权网络可见 | 与先前 GS 隐写方案相比渲染保真提升 **> 10 %**，加密/解密速度均显著提升 |
| **GSV3D** | 单张图像 → **3D 对象**（多视图一致） | 将 **Gaussian Splatting Decoder** 与 **Stable Video Diffusion** 结合，使用 2D 扩散提供隐式 3D 推理，GS 解码保证几何一致性；不依赖显式 3D 数据集 | 在多视图一致性指标上领先 SOTA，且生成的 3D 模型可直接用于实时渲染 |
| **ForestSplats** | 处理 **野外场景** 中的瞬态物体与遮挡 | **可变形瞬态场** + **超像素感知掩码**，无需 Vision Foundation Model（VFM）特征；通过 **不确定性‑感知 densification** 防止在遮挡区生成 Gaussians | 与 VFM‑依赖方法相比显存占用降低 **≈ 40 %**，仍保持或提升渲染质量 |
| **StreamGS** | **无姿态**（unposed）图像流的**在线** 3D‑GS 重建 | 通过 **per‑frame Gaussian 预测 + 跨帧特征聚合** 实现高效增量式建模；**内容自适应 refinement** 通过像素对应提升跨帧一致性 | 相比传统优化‑based 方法 **快 150×**，且在 OOD 场景下仍保持竞争质量 |
| **Feature‑EndoGaussian (FE‑4DGS)** | 手术内镜 **实时 4D 重建 + 语义分割** | 将 **预训练 2D 语义嵌入** 蒸馏进 **4D Gaussian Splatting**；语义随组织变形同步更新，单帧 **61 FPS** 渲染 | 在 EndoNeRF、SCARED 上 PSNR 超过所有基线，分割 DSC 与 2D 强基线相当 |
| **SplatTalk** | **3D VQA**（语言驱动的 3D 场景问答） | 采用 **3D‑GS** 生成 **3D tokens**，直接喂入预训练 LLM，实现 **zero‑shot** 3D‑VQA；只需 2‑D 图像即可构建 3D 场景 | 在多个 3D‑VQA 基准上超过专用 3D‑VQA 模型，且接近使用 3D 输入的最先进 LLM |

> **总体趋势**：**Gaussian Splatting** 已从**渲染**扩展到**隐写、跨模态生成、实时重建、医学语义**等多元应用；配合 **Diffusion** 与 **LLM**，实现 **2D→3D** 的闭环。

---

### 3. 视频生成、时空一致性与流式交互  

| 论文 | 目标 | 创新点 | 成果 |
|------|------|-------|------|
| **DropletVideo** | 构建 **完整时空一致** 视频生成基准 & 模型 | 1. **DropletVideo‑10M** 数据集（10 M 视频，平均 206 词描述）<br>2. **DropletVideo** 模型：在 **摄像机运动 + 物体动作** 双维度上保持长程一致性 | 在 4 项基准上显著提升帧间一致性和剧情连贯性 |
| **MiLoRA‑ViSum** | **视频摘要** 的高效、低成本实现 | 将 **LoRA**
