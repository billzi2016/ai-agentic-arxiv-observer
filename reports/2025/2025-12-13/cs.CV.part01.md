# 2025-12-13 · cs.CV · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑13 cs.CV 研究动态报告  
**共 46 篇论文**（第 1/1 部分）  
报告采用 **中文** 撰写，所有专有名词、模型、数据集、方法名称均保留原英文形式。报告分为 **热点方向**、**代表性工作**、**新颖方法**、**值得关注的趋势** 四大板块，力求覆盖每篇论文的核心贡献、技术亮点、实验任务与评估结果，兼顾非专业读者的可读性。

---

## 1️⃣ 热点方向概览  

| 方向 | 涉及篇数 | 主要技术/应用 | 研究动机 |
|------|----------|----------------|----------|
| **医学/生物影像多模态与诊断** | 1、2、12、46、5（冰川遥感） | YOLO v8 / MobileNetV3L、Vision‑Language Model（EchoVLM）、图卷积网络、双分支 CNN、深度学习与物理模型融合 | ① 自动化病理/生理特征检测；② 解决跨模态标注稀缺；③ 提高诊断可解释性；④ 通过高分辨率时空下采样补足遥感观测缺口 |
| **多模态视觉语言模型（VLM）与推理** | 2、14、15、19、20、42、28（检索式检测） | 对比学习、否定感知对比、属性‑专家混合、元学习提示调优、视觉抽取奖励 | ① 强化模型对图像细节的忠实感知；② 解决零样本/细粒度属性迁移难题；③ 通过语言链路提升可解释性 |
| **开放世界、零‑Shot、持续学习** | 6、8、15、21、24、28、44、45、43（零‑Shot息肉） | 开放集识别、少样本增量学习、LoRA 微调、图注意力、缓存‑适配、成本敏感 RL | ① 在未知类别出现时保持靠谱判别；② 通过高效微调或缓存机制在极少标注下快速适应新任务 |
| **大规模数据集与基准** | 4、5、10、23、25、34、38、30 | sUAS 灾后道路、融化水基准、街灯漂移、RealDrag、Intention‑Drive、M4Human、ViInfographicVQA、Daylily‑Leaf | ① 为特定场景（灾害、气候、城市基础设施、医学、机器人）提供真实、标注完整的长期或跨模态数据；② 为评测新方法提供统一基准 |
| **高效模型、架构搜索与轻量化** | 22、24、35、18、41 | LLM‑驱动架构合成、渐进子网训练、速度‑优化 Diffusion Transformer、浅层编码‑扩散解码、Gaussian Photon Field | ① 减少计算/内存开销，实现边缘或实时部署；② 通过自动化搜索或知识蒸馏提升性能/效率比 |
| **3D 感知、渲染与视频理解** | 27、31、33、37、40、41、36、30、39 | 可微渲染、层次记忆代理、价值 warping、图注意力重建、无限长 3D‑aware 视频、光子场、关节运动生成、全局‑局部注意、Bokeh 深度 | ① 探索模型对真实 3D 场景的内在表征；② 提供长时序视频的记忆、控制与一致性；③ 融合物理渲染约束提升生成质量 |
| **跨域感知与灾害/安全应用** | 4、7、9、11、30、34、37、43 | 视觉‑音频相机位姿、热‑RGB 融合、微型 UAV 火灾跟踪、IR‑UWB 驾驶员活动、植被病害检测、mmWave 人体网格、激光束恢复、适应性检测 | ① 在极端、噪声、带宽受限或隐私约束的环境下保持感知可靠性；② 将新传感（声音、雷达、热成像）与视觉深度融合，提高鲁棒性 |

> **总体趋势**：  
> 1. **多模态融合**（光学+声学、光学+雷达、光学+物理模型）成为提升感知鲁棒性的重要手段。  
> 2. **大规模、长时序、真实场景基准**的发布——尤其是灾后道路、街灯漂移、mmWave 人体等——为模型的实用化评估提供了新标准。  
> 3. **可解释/可信学习**（视觉忠实性、逻辑一致性、解释性风险预测）在医学和安全领域的需求显著提升。  
> 4. **轻量化与边缘部署**（浅层编码、GAN‑增强、浅层 Diffusion、图注意力）正被系统化为“AI‑for‑edge”的技术路线。  

下面按方向展开，逐篇给出 **核心贡献**、**方法要点**、**实验任务/数据集** 与 **关键数值**（均直接摘自摘要，未做推断）。

---

## 2️⃣ 代表性工作细分  

### 2.1 医学/生物影像多模态与诊断  

| # | 论文 | 贡献要点 |
|---|------|----------|
| **[1]** | *AI‑Augmented Pollen Recognition in Optical and Holographic Microscopy for Veterinary Imaging* | • 构建光学 + 数字原位内联全息显微（DIHM）双模态数据集，使用 **YOLOv8s** 检测、**MobileNetV3L** 分类。<br>• 对光学图像检测 mAP50=91.3 %，分类 97 %；对 DIHM 图像仅 8.15 % / 50 %，表现差距显著。<br>• 引入 **Wasserstein GAN with Spectral Normalization (WGAN‑SN)** 生成合成 DIHM，FID=58.246，真实+合成 (1 : 1.5) 提升检测至 15.4 % mAP50。|
| **[2]** | *EchoVLM: Measurement‑Grounded Multimodal Learning for Echocardiography* | • 首个 **EchoGround‑MIMIC**（19 065 对图文）数据集，含标准视图、结构化测量、测量‑驱动描述、指南标签。<br>• 提出 **EchoVLM**，加入 **view‑informed contrastive loss** 与 **negation‑aware contrastive loss**。<br>• 在 36 项任务上取得 **86.5 % AUC**（零样本疾病分类）和 **95.1 %**（视图分类）等 SOTA。|
| **[12]** | *A Hybrid Deep Learning Framework for Emotion Recognition in Children with Autism During NAO Robot‑Mediated Interaction* | • 收集 15 名印度 ASD 儿童约 **5 × 10⁴** 脸部帧，标注 7 类情感。<br>• **ResNet‑50** CNN 与 **3‑层 GCN**（基于 MediaPipe FaceMesh）混合；软标签由 **DeepFace** 与 **FER** 加权生成。<br>• 使用 **KL 散度** 融合嵌入，实现对微小情感变化的鲁棒识别。|
| **[46]** | *NystagmusNet: Explainable Deep Learning for Photosensitivity Risk Prediction* | • 双分支 CNN 在合成/增强数据上训练，输出 **光敏风险分数**（基于亮度、眼动方差）。<br>• 采用 **SHAP** 与 **Grad‑CAM** 提供解释性热点，验证集 75 % 准确率。|
| **[5]** | *MeltwaterBench: Deep learning for spatiotemporal downscaling of surface meltwater* | • 融合 **SAR、PMW、DEM** 与 **RCM** 输出，构建 **UNet** / **DeepLabv3+** 融合模型，实现每日 100 m 冰面熔水图。<br>• 与仅用 RCM（Acc = 83 %）或仅用 PMW（72 %）相比，显著提升至 **95 %**。提供 **MeltwaterBench** 基准供后续方法对比。|

### 2.2 多模态视觉语言模型（VLM）与推理  

| # | 论文 | 关键创新 |
|---|------|----------|
| **[14]** | *Journey Before Destination: On the importance of Visual Faithfulness in Slow Thinking* | • 定义 **视觉忠实度**（perception step 是否真实对应图像），并提供 **reference‑free** 评估框架，利用现成 VLM judge 对每一步做二分类。<br>• 轻量自反射（self‑reflection）模块在不训练的情况下检测并局部重生成不忠实的感知步骤，显著降低 **Unfaithful Perception Rate**。|
| **[15]** | *Fine‑Grained Zero‑Shot Learning with Attribute‑Centric Representations* | • **Attribute‑Centric Representation (ACR)**：两层专家混合——**Mixture of Patch Experts (MoPE)**（对 patch 进行属性路由）与 **Mixture of Attribute Experts (MoAE)**（生成稀疏属性图）。<br>• 在 CUB、AwA2、SUN 上实现显著的 **SOTA** 零样本细粒度分类。|
| **[19]** | *Moment and Highlight Detection via MLLM Frame Segmentation* | • 将 **Multimodal LLM** 输出强制为 “0/1” 序列（每帧对应），并在语言层面加入 **分割损失**，兼具语言推理与帧级概率。<br>• 只采样 25 帧即可在 QVHighlights 上得到 **HIT@1 = 56.74**，优于基线 MAP = 35.28。|
| **[20]** | *MetaTPT: Meta Test‑time Prompt Tuning for Vision‑Language Models* | • 双循环 **meta‑learning**：内部学习自监督视图生成任务（可参数化数据增强），外部通过 **prompt tuning** 强制跨视图一致性。<br>• 在域迁移基准上取得 **SOTA**。|
| **[42]** | *More Than the Final Answer: Improving Visual Extraction and Logical Consistency in Vision‑Language Models* | • **PeRL‑VL** 两阶段：① 用 VLM 自生成描述进行 **感知奖励**；② 用文本‑only **Reasoning SFT** 训练逻辑链路。<br>• 在多模态基准上 Pass@1 从 63.3 %提升至 **68.8 %**。|
| **[28]** | *WeDetect: Fast Open‑Vocabulary Object Detection as Retrieval* | • 检索式 **dual‑tower** 架构，无跨模态融合层，实现 **实时** 开放词检测并在 15 个基准上居 **SOTA**。<br>• 通过 **WeDetect‑Uni** 只调节 “objectness” Prompt 生成通用提案；**WeDetect‑Ref** 结合 LMM 做指代目标检索。|

### 2.3 开放世界、零‑Shot、持续学习  

| # | 论文 | 亮点 |
|---|------|------|
| **[6]** | *Open Horizons: Evaluating Deep Models in the Wild* | • 在 CIFAR‑10 上统一评测 **OSR**（MSP、Energy、Mahalanobis、kNN）与 **FSCIL**（SPPR、OrCo、ConCM）。<br>• **CLIP‑ViT‑B/16** + **Energy** 在未知检测上始终最优；**ConCM** 在 10‑shot FSCIL 达 **84.7 %**。|
| **[8]** | *SMRABooth: Subject and Motion Representation Alignment for Customized Video Generation* | • 自监督编码器 + 光流编码器提供 **对象级别** 主体与运动表征；通过 **稀疏 LoRA** 注入在 LoRA‑fine‑tuning 中实现 **subject‑motion 解耦**。|
| **[21]** | *Feature Aggregation for Efficient Continual Learning of Complex Facial Expressions* | • 融合 **CNN** 特征 + **Facial Action Units**（FACS），使用 **Bayesian GMM** 进行概率记忆，防止灾难性遗忘。<br>• 在 CFEE 数据集上实现 **更高准确率** 与 **低遗忘率**。|
| **[24]** | *GrowTAS: Progressive Expansion from Small to Large Subnets for Efficient ViT Architecture Search* | • 采用 **渐进子网训练**：先训练小子网，再逐步加入大子网，显著减轻权重干扰。<br>• 在 ImageNet、CIFAR‑10/100、Flowers、CARS、INAT‑19 上均优于现有 TAS。|
| **[28]**（已在 2.2
