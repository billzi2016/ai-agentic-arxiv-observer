# 2026-02-18 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑18   cs.CV 领域每日研究动态报告**  
（共 39 篇论文，依据摘要严格撰写，未添加任何推断信息）

---

## 一、热点方向概览  

| 方向 | 涉及论文（序号） | 研究动机与核心挑战 |
|------|-------------------|-------------------|
| 医学影像大模型 / 多模态融合 | 1, 8, 9, 10, 36 | ① CT、MRI 等高维体数据的切片‑体积统一理解；② 多模态（CT/MRI、光谱+3D）信息的高效融合；③ 大模型在临床资源受限环境的训练/部署；④ 精细几何测量（如眼镜框）对亚毫米精度的需求。 |
| 大规模跨模态语言模型（LVLM / MLLM） | 1, 3, 15, 18, 27, 28, 29 | ① 视觉‑语言推理的歧义消解（眼动、意图分辨）; ② 长视频理解的高效运动表示; ③ 多模态记忆的可靠性与可信度评估; ④ 观察者中心的情境感知; ⑤ 对象中心表征在组合泛化中的优势。 |
| 文本‑到‑视频 / 视频生成加速 | 2, 15, 24, 30 | ① 通过缓存/稀疏帧降低扩散模型采样成本；② 采用压缩运动表示实现线性时空复杂度；③ 引入语义桥接提升无配对图‑图翻译质量。 |
| 视觉任务的效率提升（轻量化、动态推理） | 5, 7, 9, 11, 12, 30, 31, 33, 34, 35, 38 | ① Transformer 视觉跟踪的深度自适应；② 基于生成模型的边缘检测控制；③ 用稀疏激活、层次合并等方式在桌面 GPU 上预训练；④ 自监督特征提升检测；⑤ 参数‑高效隐式神经表示（SMN、TeCoNeRV）等。 |
| 自动化数据处理平台 / 检索系统 | 6, 25, 31, 32, 34, 35 | ① 多维语义分析与检索（DataCube）；② 在线 HD 矢量地图构建（PredMapNet）；③ 多维视频质量评估（UltraVQA+ASO）；④ 基于离散扩散的 OCR 加速（DODO）；⑤ 语义覆盖不平衡（SemCovNet）。 |
| 鲁棒性、对抗防御、隐私/机器遗忘 | 19, 37, 38, 39 | ① 目标检测对抗鲁棒性统一基准；② 机器遗忘的表示层分析；③ 通过全局优化解决景深‑散焦问题；④ 统一评估手语翻译的公平性。 |
| 计算机视觉在工业与消费领域的落地 | 13, 14, 16, 20, 21, 22, 23, 24, 40, 41 | ① 航拍惯性系统的卫星自标定（SCAR）；② 可穿戴 3D 场景完备辅助盲人（AMAA）；③ 多语言 OCR（Chitrapathak、Parichay）；④ 服装裁剪图生成（DressWild）；⑤ 零样本细粒度视频分类编辑（Category‑Splitting）；⑥ 身份保持的人脸 Morph（Arc2Morph）；⑦ 街景属性细粒度分类（CLIP‑MHAdapter）；⑧ 语义桥接的无配对图‑图翻译（SSB）。 |

下面按 **方向** 进一步展开，先概述共性贡献，再对每篇论文的独特创新、实验设置与结果进行逐条说明。

---

## 二、详细论文拆解  

### 2.1 医学影像大模型与多模态融合  

#### 1. **OmniCT: Towards a Unified Slice‑Volume LVLM for Comprehensive CT Analysis**  
- **核心贡献**：提出统一切片‑体积的大模型 **OmniCT**，同时兼顾微观局部特征与宏观体积空间一致性。  
- **技术要点**  
  1. **Spatial Consistency Enhancement (SCE)**：使用体积切片组合 + 三轴位置嵌入，确保跨切片的空间一致；引入 **MoE hybrid projection** 使模型在切片与体积输入间高效切换。  
  2. **Organ‑level Semantic Enhancement (OSE)**：在分割与 ROI 定位上强制对齐解剖区域，提升器官层级语义辨识。  
  3. **MedEval‑CT**：构建迄今最大规模的切片‑体积 CT 基准，提供微观（slice）与宏观（volume）两类评估指标。  
- **实验**：在多任务临床场景（结节检测、肿瘤浸润、跨器官关系）中相较于现有 slice‑only、volume‑only LVLM 提升 **显著**，兼顾细粒度灵敏度与宏观空间推理。  

#### 8. **HyPCA‑Net: Advancing Multimodal Fusion in Medical Image Analysis**  
- **核心贡献**：针对 **MRI/CT** 多模态融合提出 **Hybrid Parallel‑Fusion Cascaded Attention Network**。  
- **技术要点**  
  - **Residual Adaptive Learning Attention**：轻量化模块，捕获每种模态的细粒度特征。  
  - **Dual‑View Cascaded Attention**：在同层级并行学习跨模态共享表征，降低级联信息丢失风险。  
- **实验**：在 10 个公开医学数据集（皮肤癌、痴呆、脑肿瘤等）上 **提升至多 5.2%** 的精度，计算成本下降 **73.1%**。  

#### 9. **AFFMAE: Scalable and Efficient Vision Pretraining for Desktop Graphics Cards**  
- **核心贡献**：针对 **MAE** 与 **层次降采样** 的不兼容，引入 **Adaptive Off‑grid Token Merging**，使高分辨率自监督预训练能够在单张 RTX 5090 上完成。  
- **技术要点**  
  - 只在 **可见 token** 上进行合并，摆脱密集网格假设。  
  - 采用 **Flash‑style Cluster Attention** 的混合精度实现。  
  - 通过 **深度监督** 防止稀疏阶段特征退化。  
- **实验**：在高分辨率电子显微镜分割任务上 ** FLOPs 降至 1/7**，显存减半，训练速度提升约 **2×**，而精度与 ViT‑MAE 持平。  

#### 10. **Breaking the Sub‑Millimeter Barrier: Eyeframe Acquisition from Color Images**  
- **核心贡献**：利用多视角彩色图像实现 **亚毫米级** 眼镜框轮廓测量，完全去除传统机械追踪设备。  
- **技术要点**  
  - **InVision 系统** 捕获多视角 RGB；  
  - **框体分割 → 深度估计 → 多视角融合** 完成 3D 轮廓复原。  
- **实验**：与商业光学追踪仪对比，在实际光学店铺数据上误差 **≤ 0.8 mm**，流程大幅简化。  

#### 36. **HS‑3D‑NeRF: 3D Surface and Hyperspectral Reconstruction From Stationary Hyperspectral Images Using Multi‑Channel NeRFs**  
- **核心贡献**：将 **多光谱（HSI）** 与 **NeRF** 结合，实现 **静止相机** 条件下的 **3D+光谱** 重建，面向高通量农业表型。  
- **技术要点**  
  - 对象在 **Teflon 成像舱** 中旋转，利用 **ArUco** 标记获取姿态。  
  - **Multi‑channel NeRF** 通过复合光谱损失同步学习几何与光谱；两阶段训练先几何后光谱。  
- **实验**：对三种水果在 **可见+近红外** 波段进行重建，空间误差 < 1 mm，光谱 PSNR > 40 dB，满足农业自动化需求。  

---

### 2.2 大规模跨模态语言模型（LVLM / MLLM）  

#### 3. **IRIS: Intent Resolution via Inference‑time Saccades for Open‑Ended VQA**  
- **核心贡献**：**训练无** 方式利用**实时眼动轨迹** 消除 VQA 歧义。  
- **技术要点**  
  - 通过用户实验发现 **提问瞬间前的凝视点** 最具信息性。  
  - 将该凝视点映射为额外视觉提示，喂入任意 **large vision‑language model**。  
- **实验**：在 500 对图像‑问题对上，对歧义问句的准确率从 **35.2% → 77.2%**，对不歧义问句无负面影响。  

#### 15. **ReMoRa: Multimodal Large Language Model based on Refined Motion Representation for Long‑Video Understanding**  
- **核心贡献**：提出 **稀疏关键帧 + 运动表示** 的压缩方式，使 **MLLM** 能在 **线性** 复杂度下处理长视频。  
- **技术要点**  
  - 保留少量 RGB 关键帧用于外观；  
  - 用 **块基运动代理**（近似 optical flow）捕获时序动态；  
  - 通过 **噪声去除模块** 提升运动表示细度。  
- **实验**：在 **LongVideoBench、NExT‑QA、MLVU** 上均超越基线，特别是对时序推理的 **BLEU / METEOR** 提升显著。  

#### 18. **MMA: Multimodal Memory Agent**  
- **核心贡献**：为长程多模态代理引入 **动态可靠度评分**，兼顾源可信度、时间衰减与冲突感知，以实现 **自我校准的记忆检索**。  
- **技术要点**  
  - 记忆项的可靠度 = **source credibility × temporal decay × conflict‑aware consensus**。  
  - 依据该分数 **重新加权证据**，必要时 **弃答**（abstain）。  
- **实验**：在 **MMA‑Bench**（专门构造的信度/冲突基准）上实现 **41.18%** 的 Type‑B 正确率；在 **FEVER** 与 **LoCoMo** 上保持基线准确率的同时显著降低方差。  

#### 27. **Learning Situated Awareness in the Real World**  
- **核心贡献**：推出 **SAW‑Bench**，专注于 **观察者‑中心**（egocentric）空间推理，填补仅关注对象‑对象关系的评估空白。  
- **技术要点**  
  - 包含 **786 条 Ray‑Ban Meta (Gen 2)** 实拍视频，覆盖室内外多场景。  
  - 6 类 **observer‑centric** 任务（如“我面向的方向”“我的手指是否触碰”等）。  
- **实验**：最强模型 **Gemini 3 Flash** 仍落后人类 **37.66%**；错误主要来自 **相机几何推断不足**。  

#### 28. **Are Object‑Centric Representations Better At Compositional Generalization?**  
- **核心贡献**：系统评估 **object‑centric (OC)** 与 **dense** 表征在 **视觉问答** 组合泛化上的差异。  
- **技术要点**  
  - 使用 **CLEVRTex、Super‑CLEVR、MOVi‑C** 三套控制世界。  
  - 对比 **DINOv2 / SigLIP2** 与其 **OC 变体**（在同样的下游 VQA 框架中使用）。  
- **实验**：在 **更困难的组合** 场景下，OC 表征 **显著优于** dense；在数据量、下游 compute 足够时，两者可收敛到相近水平。  

#### 29. **Saliency‑Aware Multi‑Route Thinking: Revisiting Vision‑Language Reasoning**  
- **核心贡献**：提出 **Saliency‑Aware Principle (SAP)**，在 **VLM** 推理阶段 **动态召回视觉证据**，并支持 **多路径并行推理**，解决长文本推理中视觉信息“淡化”的问题。  
- **技术要点**  
  - SAP 依据 **高层推理原则**（而非 token‑level）在关键步骤 **重新检索视觉特征**。  
  - 通过 **多路**（parallel）探索不同推理路线，实现 **更低响应延迟** 与 **更少幻觉**。  
- **实验**：在多个 VQA/视觉常识基准上，SAP 在保持相同 token 预算的情况下显著降低 **object hallucination**，推理时延比传统 **CoT** 更低。  

---

### 2.3 文本‑到‑视频 / 视频生成加速  

#### 2. **CHAI: CacHe Attention Inference for text2video**  
- **核心贡献**：通过 **Cache Attention** 将跨推理的共享对象/场景 **缓存**，在 **8 步** 去噪时仍保持高质量。  
- **技术要点**  
  - **Cache Attention** 只对跨推理潜在相同的 latent 进行注意，从而实现 **高缓存命中率**。  
- **实验**：相较于 **OpenSora 1.2**，整体推理速度提升 **1.65×‑3.35×**，画质保持不变。  

#### 30. **TeCoNeRV: Leveraging Temporal Coherence for Compressible Neural Representations for Videos**  
- **核心贡献**：在 **Hypernetwork** 预测 INR 权重的框架下，引入 **空间‑时间分块**、**残差存储** 与 **时间一致性正则化**，显著提升视频压缩质量与效率。  
- **技术要点**  
  - 将 1‑秒短片切成 **patch‑tubelet**，大幅降低预训练显存 (20×)。  
  - **Residual‑based 存储** 只记录相邻片段的差异，压缩比提升。  
  - **Temporal‑coherence 正则化** 使权重变化与视频内容同步。  
- **实验**：在 **UVG** 480p/720p 上分别提升 **2.47 dB / 5.35 dB** PSNR，码率降低 **36%**，编码速度提升 **1.5‑3×**；首次实现 1080p 大规模 hypernetwork 编码。  

#### 24. **Self‑Supervised Semantic Bridge (SSB)**  
- **核心贡献**：在 **无配对图‑图翻译** 中加入 **自监督语义先验**（不依赖目标域判别器），实现 **空间保真** 的翻译，尤其适用于 **医学图像合成** 与 **文本引导编辑**。  
- **技术要点**  
  - 使用自监督视觉编码器学习 **外观不变、几何保持** 的共享潜空间。  
  - 该潜空间作为 **diffusion bridge** 的条件，引导翻译过程。  
- **实验**：在 **医学图像合成** 的 **in‑domain / out‑of‑domain** 设置上超越最强对抗 & diffusion‑inversion 基线；同样可迁移至高质量 **text‑guided editing**。  

---

### 2.4 效率提升与轻量化（动态推理、边缘检测、特征强化）  

| 论文 | 任务 | 关键技术 | 主要成果 |
|------|------|----------|----------|
| 5 | **Transformer‑Based Visual Tracking** | **Uncertainty‑guided 动态深度截断**；随机深度训练 + 知识蒸馏 | **GFLOPs ↓12%**，**Latency ↓8.9%**，精度几乎不变（≤0.2%）
