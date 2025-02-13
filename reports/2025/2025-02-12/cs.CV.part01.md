# 2025-02-12 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑12 计算机视觉（cs.CV）每日研究动态报告**  
*共计 59 篇论文（第 1/1 部分）*  

---

## 一、当天热点研究方向概览  

| 方向 | 涉及论文 | 关键技术关键词 |
|------|----------|----------------|
| 大模型与多模态交互 | 1、2、3、16、29、30、39、40、41、48、53 | Knowledge Swapping、Meticulous Adversarial Attack、ID‑Cloak、UniCoRN、mmE5、ViLa‑MIL、Spatial457、CineMaster、SwiftSketch、BBQ‑V、Bidirectional Diffusion Bridge |
| 自监督 / 对比学习 / 预训练 | 4、5、11、21、31、46、47、51 | 数据对正/负对策、HPDNet、Channel‑Adaptive Semantic Comm., Hi‑End‑MAE、Image Quality Assessment Survey、CAPI、Test‑Time Adaptation、CSMAE |
| 生成模型与视频合成 | 8、15、25、38、40、41、55 | AnyCharV、FloVD、DS4D、Light‑A‑Video、CineMaster、SwiftSketch、SAM2‑Refiner |
| 医学影像 & 病理分析 | 5、19、20、21、35、37、45、58 | HPDNet、Screener、Foundation‑Models in Pathology、Hi‑End‑MAE、Brain Latent Progression、Ultrasound Diffusion、HistoSmith、Latent‑Diffusion Phenotype |
| 三维感知 & 空间几何 | 5、17、22、24、27、33、34、36、42、43、59 | Riemannian HPD、Fully‑Geometric Cross‑Attention、Sat‑DN、AdvSwap、Handwritten‑Text Survey、Copula‑Mixture, Human‑Centric FM, Multimodal Emotion, Poly‑AR, COutfitGAN, Meta‑INR |
| 安全 & 隐私 / 对抗 | 1、2、3、10、12、24、28、32、44、49、50 | Knowledge Swapping、MAA、ID‑Cloak、Deepfake Detection、TRISHUL、AdvSwap、Composite Sketch+Text Retrieval、Negative‑Aware VMR、Weed‑Detection, Anxiety via Head Motion, DejAIvu |
| 数据集、评测 & 基准 | 4、13、18、27、31、39、48、52、54、56、57、60 | 对比学习数据策划、Plantation Drone Dataset、Team‑OR OR‑Communication, Handwritten‑Text Survey, IQA Survey, Spatial457, BBQ‑V, Reflection‑Removal Survey, Digital‑Twin Heat Forecast, DiffEx, Conformal Super‑Resolution, BBQ‑V (again) |
| 跨模态检索 & 视觉语言 | 16、28、30、34、42 | UniCoRN, STNET, ViLa‑MIL, Human‑Centric FM, Poly‑AR |

> **总体趋势**：  
> 1. **大模型的可控性、可解释性与公平性** 成为主流研究热点，围绕“生成‑检索‑解释‑评估”形成完整闭环。  
> 2. **自监督与对比学习** 正在向 **层次化、几何保持** 方向深化，尤其在医学影像、极端长尾分布的任务上表现突出。  
> 3. **生成式视频/3D 内容** 通过 **光流、深度、相机控制** 等物理信号实现细粒度可控，迈向真实影视制作水平。  
> 4. **安全、隐私与鲁棒性** 不再是单一对抗攻击，而是融合 **忘记/记忆调节、身份级别防护、跨模态协同** 的全链路防护体系。  
> 5. **大规模、跨域数据集和评测基准**（如 Spatial457、BBQ‑V、Team‑OR 等）为模型能力提供细粒度量化，推动公平、可解释与通用能力的统一评估。  

---

## 二、热点方向详解与代表性工作

### 1. 大模型与多模态交互  

#### 1.1 代表性工作  
| 编号 | 论文标题 | 任务/场景 | 主要贡献 |
|------|----------|-----------|----------|
| **1** | **Knowledge Swapping via Learning and Unlearning** | 在已有预训练模型上 **忘记特定信息、保留核心知识并同步学习新知** | 首次定义 *Knowledge Swapping* 任务；提出 **Learning‑Before‑Forgetting** 策略；在图像分类、目标检测、分割三个下游任务上验证有效性。 |
| **2** | **MAA: Meticulous Adversarial Attack against Vision‑Language Pre‑trained Models** | 提升 **VLP** 模型在多模态任务中的对抗攻击 **可迁移性** | 开发 **RScrop**（Resize‑&‑Sliding‑Crop）和 **MGSD**（Multi‑Granularity Similarity Disruption）两大技术，使攻击在多模型、多数据集上表现显著提升。 |
| **3** | **ID‑Cloak: Crafting Identity‑Specific Cloaks Against Personalized Text‑to‑Image Generation** | 保护 **特定身份** 在 *personalized text‑to‑image* 生成模型中的隐私 | 引入 **identity subspace** 与 **全局通用 cloaks**；在多种姿态/背景下均能有效抑制模型生成身份图像，首次实现“身份级别”隐私防护。 |
| **16** | **UniCoRN: Unified Commented Retrieval Network with LMMs** | 将 **检索** 与 **语言生成** 融合，解决复合查询的“检索‑生成”瓶颈 | 通过 **entity adapter** 将检索到的多模态实体注入冻结的 LMM；提出 **Commented Retrieval (CoR)** 任务及数据集，显著提升检索 Recall 与生成 METEOR/BLEU。 |
| **29** | **mmE5: Improving Multimodal Multilingual Embeddings via High‑quality Synthetic Data** | 多语言、多模态 **嵌入** 训练 | 通过 **single‑pass multimodal LLM** 合成 **高质量**、**跨任务**、**跨语言** 数据；在 **MMEB** 与 **XTD** 基准上刷新 SOTA。 |
| **39** | **Spatial457: A Diagnostic Benchmark for 6D Spatial Reasoning of Large Multimodal Models** | 评估 **LMM** 在 **6D（位置+姿态）空间推理** 能力 | 构建 4‑维度 457 条合成问答，提出 **RPDR**（Relative Performance Dropping Rate）衡量模型在 3D/6D 任务上的退化程度；揭示当下 LMM 在空间推理上的显著不足。 |
| **40** | **CineMaster: A 3D‑Aware and Controllable Framework for Cinematic Text‑to‑Video Generation** | 文本‑驱动 **电影级** 视频合成 | 两阶段流程：**交互式 3D 条件信号构建** + **文本‑视频扩散模型**；自行搭建 **3D‑box & 相机轨迹** 自动标注流水线，实现行业领先的 3D‑aware 生成质量。 |
| **41** | **SwiftSketch: A Diffusion Model for Image‑to‑Vector Sketch Generation** | **向量草图** 的快速生成 | 使用 **Transformer‑Decoder** 直接预测离散笔画控制点；通过 **ControlSketch**（深度‑ControlNet）生成高质量合成草图训练集，单张推理时间 < 1 s。 |
| **48** | **BBQ‑V: Benchmarking Visual Stereotype Bias in Large Multimodal Models** | 评估 **LMM** 在 **社会刻板印象** 上的偏差 | 14 144 张真实多演员图像 + 9 类偏见问答，覆盖 50 子类；实测 19 种 SOTA 开源/闭源模型，发现 **思考链**（Chain‑of‑Thought）模型更易放大偏见。 |
| **53** | **Bidirectional Diffusion Bridge Models** | **双向图像‑图像翻译**（I2I） | 将 **Chapman‑Kolmogorov** 桥接视角与 **Doob’s h‑transform** 结合，单网络实现 **前向/后向** 翻译，训练与推理成本均比传统双模型大幅降低。 |

#### 1.2 方法共性与亮点  
- **可控性 & 可解释性**：Knowledge Swapping、ID‑Cloak、UniCoRN 均在模型内部加入 **显式调节模块**（如实体适配器、子空间约束），实现 “何时忘、何时记”。  
- **跨模态一致性**：MAA、mmE5、Spatial457 坚持 **模型独立特征**（RScrop、MGSD）或 **高质量合成跨模态对齐**（synthetic data），提升 **迁移鲁棒性** 与 **推理一致性**。  
- **任务联合**：UniCoRN、CineMaster、SwiftSketch 等展示 **检索‑生成‑控制** 一体化思路，预示未来 **多任务统一框架**（统一的大模型 API）将成为标准。  
- **评测体系升级**：Spatial457、BBQ‑V 引入 **多维度、真实场景** 基准，推动模型从 **单一准确率** 向 **公平性、空间推理、偏见抑制** 多维评估转向。  

#### 1.3 发展趋势  
- **“记忆‑忘记”双向调节** 将渗透到更多生成模型（文本、图像、视频），配套的 **评估框架**（如 Knowledge‑Swap Benchmark）预计在下半年正式发布。  
- **跨语言、跨模态合成数据** 将成为提升多语言 LMM 表现的关键，尤其是 **synthetic‑first** 的训练范式（mmE5）正快速成熟。  
- **公平性基准** 如 BBQ‑V 将催生 **去偏见微调**（Debias‑FineTune）与 **可解释推理链**（Explain‑Chain）技术的快速迭代。  

---

### 2. 自监督、对比学习与预训练  

| 编号 | 论文 | 任务 | 创新点 |
|------|------|------|--------|
| **4** | **A Survey on Data Curation for Visual Contrastive Learning** | 对比学习正负样本构造 | 完整 **taxonomy**，聚焦 **正负对策** 对表示质量、收敛速度的影响。 |
| **5** | **Riemannian Complex Hermit Positive Definite Convolution Network for PolSAR Image Classification** | 极化 SAR 分类（HPD 矩阵） | **HPDNet**：在 **黎曼流形** 上直接卷积，Complex‑LogEig 层投影到切空间；提供 **并行特征分解** 加速。 |
| **11** | **Take What You Need: Flexible Multi‑Task Semantic Communications with Channel Adaptation** | 语义通信多任务适配 | 基于 **Masked Auto‑Encoder** 的 **多任务感知评分** 与 **通道感知抽取器**，在 **图像恢复/目标检测** 上实现资源受限情况的鲁棒传输。 |
| **21** | **Hi‑End‑MAE: Hierarchical encoder‑driven masked autoencoders are stronger vision learners for medical image segmentation** | 医学图像分割的 MAE 预训练 | **Encoder‑driven 重建**、**层次密集解码** 两大改进；在 10 k CT 预训练后，七大分割基准均显著提升。 |
| **31** | **A Survey on Image Quality Assessment** | IQA 综述 | 对 **统计、机器学习、深度学习** 三大类方法进行细致对比，提出 **失真‑专用 IQA** 的未来需求。 |
| **46** | **Cluster and Predict Latent Patches for Improved Masked Image Modeling** | MIM 目标提升 | 引入 **潜在聚类预测** 损失，使用 **ViT‑L** 骨干，实现 **ImageNet 83.8%**、ADE20K 32.1% mIoU，接近 DINOv2。 |
| **47** | **Exploring Test Time Adaptation for Subcortical Segmentation of the Fetal Brain in 3D Ultrasound** | 胎儿脑部子结构分割的 TTA | 通过 **规范化解剖图谱先验** 引入新 TTA 方法，显著提升在真实/模拟迁移场景下的分割鲁棒性。 |
| **51** | **$\mathsf{CSMAE}$: Cataract Surgical Masked Autoencoder based Pre‑training** | 白内障手术视频分析 | **空间‑时间重要性掩码** 取代随机遮挡，预训练后在 **step‑recognition** 两大数据集上超越 SOTA 自监督与适配器方法。 |

#### 2.1 方法共性
