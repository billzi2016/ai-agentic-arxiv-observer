# 2026-02-16 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑16 cs.CV 研究动态报告  
**共计 54 篇论文（第 1/1 部分）**  

> 本报告严格依据各摘要撰写，保持所有模型、数据集、方法名称的原始英文写法，对每篇论文的核心贡献、技术要点、实验场景与结果进行完整披露；在同一研究方向下先概览共性，再逐篇指出差异与亮点。报告面向非专业读者，尽可能使用通俗语言阐释技术意义，同时保持信息密度，避免空洞描述。

---

## 1. 本日热点概览

| 主题 | 涉及论文（序号） | 研究焦点 |
|------|-------------------|----------|
| 医疗影像公平、生成与不确定性 | 1、2、16、19、42、52 | 通过生成式数据增强、全局不确定性建模、可扩展的生成骨干，实现皮肤癌、类风湿关节炎、CT 病灶、4D Flow MRI 超分辨率等任务的精度提升与偏差消除。 |
| 生成扩散模型的可控性与防护 | 4、12、13、20、30、33、47、48 | 关注 “从要素到全局”的控制（VG、矢量图、Sketch、层级 adapter），以及面向安全的通用免疫（Universal Immunization）和高效实时编辑（EditCtrl）。 |
| 视觉‑语言模型（VLM）安全、评估与跨模态推理 | 5、11、14、29、38、39、41、46 | 多轮 Prompt 攻击、误信息融合、细粒度视觉推理、幻觉检测、热感知基准、去中心化的扫描路径评价等。 |
| 联邦学习、个性化与测试时自适应 | 6、35、21、23 | 在 VLN、LiDAR 语义分割、灾害后建筑损伤、跨视角点云上通过结构感知的个性化融合或参数高效的 test‑time adaptation，提升跨设备、跨域鲁棒性。 |
| 3D 几何感知、全局优化与长序列一致性 | 3、31、44、53 | 事件相机‑帧融合、全局求解器综述（BnB、CR、GNC）、局部几何记忆（AnchorWeave）以及运动捕获的相机虚拟化。 |
| 大规模目标检测与变形 ViT | 27、28、45、50 | YOLO26 结构细节、可变尺寸 ViT（VariViT）、部件化可动对象生成（PAct）、冻结特征的弱监督子宫癌亚型分类。 |
| 持续学习、数据质量审计 | 36、51、22 | 基于 SAM 的无增量学习（SAILS）、基于累计损失轨迹的标注错误检测、历史 OCR 中的结构性错误分析。 |
| 动作、运动与时序推理 | 24、34、45、53 | 通过强化学习的 Motion‑Reasoning（MoRL）、长时序运动表征的三大经验教训、部件驱动的 3D 动作生成、相机虚拟化的时间存档。 |

> **整体趋势**：  
1. **生成式 AI 成为偏差校正与数据增广的核心手段**（① Generative AI for skin‑tone bias, ② Synthetic RA inflamation, ③ MedVAR）。  
2. **跨模态推理的安全与解释性需求激增**（MAPA、D‑SECURE、VIGIL、ThermEval）。  
3. **从全局到局部的可控生成**（VG‑guided、层级 Adapter、EditCtrl）和 **防御‑生成对抗**（Universal Immunization）形成并行研发路线。  
4. **“几何‑学习”模块化思路得到验证**（Learning‑proposes & Geometry‑disposes、AnchorWeave、CVGC），显示几何约束仍是提升鲁棒性的关键。  
5. **高效的参数‑自适应与联邦学习**（LoRA‑Adaptation、CAPA、pFedNavi）在资源受限或隐私敏感场景中快速落地。  

以下章节将逐主题展开，并对每篇论文进行细致解读。

---

## 2. 医疗影像公平、生成与不确定性

### 2.1 共性概述
- **任务**：皮肤癌分割/分类、类风湿关节炎炎症检测、医学图像分割、跨模态（影像+报告）诊断、超分辨率/生成。  
- **技术手段**：在真实数据上 **生成式数据增强**（Stable Diffusion + LoRA）、**跨模态注意力**、**不确定性感知损失**、**大规模自回归生成骨干**、**跨域对齐**。  
- **实验验证**：大多数工作均在公开医学基准（ISIC、CT‑Bench、QATA‑COVID19、MosMed++、Kvasir‑SEG、4DF MRI）以及自建数据集上进行消融，报告 IoU/Dice、分类准确率或 F1/G‑Mean 等指标显著提升（5%–30% 甚至更高）。

### 2.2 逐篇亮点

| 编号 | 题目 | 核心贡献 | 方法细节 | 关键实验结果 |
|------|------|----------|----------|--------------|
| 1 | **A Generative AI Approach for Reducing Skin Tone Bias in Skin Cancer Classification** | 首个通过 **Stable Diffusion + LoRA** 在暗肤色子集上进行微调、生成合成皮肤镜图像以平衡 ISIC 数据集的种族分布。 | ① LoRA 低秩适应暗肤数据 ② 条件生成（病灶类型 + 皮肤色） ③ 在 **EfficientNet‑B0** 分类与 **SegNet** 分割上分别评估。 | 分割 IoU、Dice、边界精度均有一致提升；分类准确率提升至 **92.14%**；生成图像经人工核验真实感良好。 |
| 2 | **Image‑based Joint‑level Detection for Inflammation in Rheumatoid Arthritis from Small and Imbalanced Data** | 构建首个 **RGB 手部图像** 数据集，提出 **Global‑Local Encoder** 与 **自监督预训练 + 不平衡感知训练** 的组合。 | 大规模健康手部图像做自监督预训练 → 用加权交叉熵和 focal loss 处理正负样本不平衡。 | 与基线相比 **F1** 提升 **0.2**，**G‑Mean** 提升 **0.25**，表明微小但统计显著的改进。 |
| 16 | **Uncertainty‑Aware Vision‑Language Segmentation for Medical Imaging** | 引入 **MoDAB + SSMix** 进行跨模态特征融合，并提出 **Spectral‑Entropic Uncertainty (SEU) Loss**，同时捕捉空间重叠、光谱一致性与不确定性。 | MoDAB 中的 **State Space Mixer** 负责长程依赖；SEU Loss 通过熵正则化抑制模糊预测。 | 在 **QATA‑COVID19、MosMed++、Kvasir‑SEG** 三大数据集上分别取得 **SOTA** 分割指标且推理时间显著低于已有跨模态方法。 |
| 19 | **MedVAR: Towards Scalable and Efficient Medical Image Generation via Next‑scale Autoregressive Prediction** | 首个 **自回归** 医疗图像生成骨干，采用 **next‑scale预测**（粗‑细层次）实现 **高效可扩展** 合成。 | 1）收集 **≈440k** CT/MRI 多器官数据 2）层次化预测 → 多尺度特征可直接用于下游微调。 | 在 **FID、LPIPS、MS‑SSIM** 上均优于基于 GAN、VAE 的同类模型；并展示在稀缺任务（如病灶合成）中的迁移优势。 |
| 42 | **CT‑Bench: A Benchmark for Multimodal Lesion Understanding in Computed Tomography** | 首个提供 **20,335** 病灶图像 + 元数据 + 2,850 QA 对的 **CT** 多模态基准，涵盖定位、描述、尺寸估计、属性分类。 | 对 **Vision‑Language**、**Medical‑CLIP** 等 10 余 SOTA 模型进行评估，与 **放射科医生** 的标注进行对照。 | 细粒度任务（如属性分类）上模型仍远低于放射科医生；在 **Lesion Image + Metadata** 子集微调后可提升 **10‑15%** 的整体得分。 |
| 52 | **Distributional Deep Learning for Super‑Resolution of 4D Flow MRI under Domain Shift** | 将 **分布式学习** 引入 4D Flow MRI 超分辨率，先用 CFD 模拟数据预训练，再在少量真实 4D Flow‑MRI 上微调，实现 **跨域鲁棒**。 | 采用 **分布式估计器**（输出分布而非点估计），并给出理论误差界。 | 在真实临床 4D Flow 数据上相较于传统 L2‑super‑resolution提升 **PSNR** ≈ 3 dB、血流场误差下降 **20%**。 |

> **研究意义**：这些工作证明 **生成模型 + 低秩适应** 能直接补救医学数据中的种族/尺度不平衡；**不确定性感知** 与 **跨模态对齐** 可提升在噪声、低质量影像下的诊断可靠性；**大规模自回归生成** 为医学影像合成提供了可扩展的基石。

---

## 3. 生成扩散模型的可控性与防护

### 3.1 共性概述
- **可控生成**：从 **层级 Adapter**（Nexus）、**向量图**（Vec2Pix）、**草图‑到‑逼真**（SketchingReality）到 **局部‑全局混合**（EditCtrl），目标是将用户意图（形状、颜色、对象）映射到**高质量像素**，同时降低计算成本。  
- **安全防护**：**Universal Immunization** 通过一次性通用扰动阻止 **Diffusion‑based** 编辑（如深度伪造），突破以往每图单独优化的局限。  
- **效率突破**：**Sphere Encoder** 将图像映射到球面 latent，单次解码即可生成，步数降至 < 5；**EditCtrl** 通过 **Masked‑Only** 局部注意将计算量缩至编辑区域的 1/10。  

### 3.2 逐篇亮点

| 编号 | 题目 | 关键创新 | 细节实现 | 实验/指标 |
|------|------|----------|----------|-----------|
| 4 | **Adapting VACE for Real‑Time Autoregressive Video Diffusion** | 将 **VACE** 的双向注意改为 **因果注意 + KV 缓存**，实现流式生成，保持结构控制（参考、inpainting、延长） | 参考帧从 latent 迁移至并行 conditioning，固定 chunk 大小；无额外训练 | 在 **1.3B/14B** 规模上结构控制的 **latency** 增加 20‑30%，但 **VRAM** 开销几乎不变；对比批处理 VACE 参考‑视频保真度显著下降（说明因果限制的权衡）。 |
| 12 | **Controlling Your Image via Simplified Vector Graphics** | **层级 VG 解析 → 结构化控制**：先将图像解析为层次化向量图，再用该结构做 **噪声预测条件**，实现形状、颜色、对象的自由编辑。 | 解析层次化语义‑几何图形 → 通过噪声预测网络注入 | 在 **图像编辑、对象级操作、细粒度内容创作** 三大场景中均优于基于 raster‑only 的方法；用户实验显示编辑直觉性提升 45%。 |
| 13 | **CoCoDiff: Correspondence‑Consistent Diffusion Model for Fine‑grained Style Transfer** | **像素‑级语义对应** 通过挖掘 **Diffusion 中间特征** 构建稠密对齐图；**循环一致性** 保证内容几何不偏移。 | 零训练（使用已有 LDM）+ 密集对应模块 + 循环约束 | 相比传统全局风格迁移在 **LPIPS、结构保真度** 上提升 10‑15%，且无需额外标注。 |
| 20 | **Efficient Text‑Guided Convolutional Adapter for the Diffusion Model** | **Nexus Prime / Slim** 两种 **轻量 Adapter**：在每个 **Nexus Block** 中加入 **Prompt‑aware cross‑attention**，实现结构与文本的协同感知。 | ① 只增 8 M 参数（Prime） ② Slim 甚至比 T2I‑Adapter 参数少 18 M | 在 **T2I‑Adapter** 基线上分别取得 **+4.2%** 与 **+3.8%** 的 FID 改善；推理时间几乎不增。 |
| 30 | **SketchingReality: From Freehand Scene Sketches To Photorealistic Images** | **Modulation‑
