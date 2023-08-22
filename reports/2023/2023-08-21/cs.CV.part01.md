# 2023-08-21 · cs.CV · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑21 计算机视觉（cs.CV）每日研究动态报告**  
（共 84 篇论文，约 3500 字，信息密度高，兼顾非专业读者的可读性）

---

## 一、今日热点概览  

| 方向 | 论文数量 | 关键词 |
|------|----------|--------|
| **交互式/多模态视频检索与理解** | 9 | 视频检索、Question‑Answering、Embodied Captioning、Video‑MAE、Temporal Action Detection、Video Localization |
| **Vision‑Language 与文本驱动** | 9 | CLIP、文本提示、Zero‑Shot GAN、文本检测、文本‑2‑3D 编辑、跨模态适配 |
| **3D 感知、自动驾驶与多模态自监督** | 8 | MAE、LiDAR‑Image 融合、BEV、点云、三维重建、NeRF、车辆重建 |
| **医学影像、病理与生物实验自动化** | 9 | 病灶分割、CT‑CT PHE、隐私保护、光照自监督、组织切片、耳疾诊断 |
| **自监督、预训练与大规模数据压缩** | 7 | Masked AutoEncoder、Dataset Quantization、单视角深度、Dataset Distillation |
| **模型压缩、剪枝与量化** | 6 | 层自适应剪枝、量化感知蒸馏、进化搜索、ViT‑Pruning、权重量化 |
| **增量/持续学习与少样本** | 7 | Prompt‑Based Incremental、Adaptive Prompt Generator、Few‑Shot Text Spotting、Zero‑Shot GAN、持续 Re‑ID |
| **大规模合成 / 多模态数据集** | 6 | UAV Synthetic 数据、手‑持对象交互、医学 CT 基准、 Bengali OCR、Hand‑Action 数据、VPR 数据 |
| **新颖网络结构与 Transformer 演进** | 6 | Patch‑Free Transformer、Patternformer、ViT‑Pruning、Quanti‑loss‑Landscape、CoNe 对比学习、SAM‑Graph |
| **细分任务创新（计数、文本检测、姿态等）** | 12 | 对象计数、Lane‑Detection、手势识别、手‑部姿态、手‑持对象重建、姿态‑基 Gait、手动动作、Manhattan‑VP、视觉‑VPR、关键点检测 |

> **总览**：本日研究聚焦在“多模态交互与自监督预训练”以及“模型压缩、量化”的交叉进展；医学影像仍保持高热度；与此同时，大规模合成数据集与跨任务学习工具链持续扩展。

---

## 二、交互式/多模态视频检索与理解

### 1. 共同点与技术趋势  

- **交互式检索**：利用 **VideoQA** 模型来模拟用户与检索系统的对话（[1]），突破传统“一次性查询”框架。  
- **主动探索**：**Embodied Captioning**（[9]）让模型在 3D 环境中自主导航获取多视角信息，再生成完整段落描述。  
- **自监督视频表征**：在 **VideoMAE** 基础上加入 **Motion Guided Masking**（[60]），提升时间一致性；**MGMAE** 通过光流驱动的掩码在时域上保持连贯性。  
- **Temporal Action Detection**：通过 **Self‑DETR**（[33]）利用解码器的交叉注意力恢复自注意力的多样性，解决“Temporal Collapse”。  
- **统一视频定位**：**UnLoc**（[77]）使用 CLIP 图像/文本塔与视频‑文本融合模块，实现 **Moment Retrieval、Temporal Localization、Action Segmentation** 三任务“一体化”。  

这些工作共同表现出 **“从被动检索/单帧理解向主动交互、时空统一”的转变**，并且 **自监督掩码策略、跨模态融合（视觉‑语言‑动作）** 成为提升性能的关键。

### 2. 代表性论文深度解读  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | Simple Baselines for Interactive Video Retrieval with Questions and Answers | 首次系统性评估 **question‑based 交互** 对文本检索的提升；使用现成 VideoQA 模型进行“模拟对话”。 | 只需 **VideoQA** 作为交互器，无需真实对话数据；对 **MSR‑VTT、MSVD、AVSD** 均有显著提升。 |
| **[9]** | Explore and Tell: Embodied Visual Captioning in 3D Environments | 构建 **ET‑Cap** 数据集（10K 3D 场景、3 条段落），提出 **Cascade Embodied Captioning（CaBOT）**：导航器 + 逐句生成器。 | 通过 **导航器** 预测动作，**captioner** 基于完整轨迹生成段落；在 **Kubric** 环境取得 SOTA。 |
| **[27]** | Joint learning of images and videos with a single Vision Transformer | 将 **IV‑ViT** 同时接受 **batch‑of‑images** 与 **video‑frame‑set**（后期特征聚合），实现 **单模型跨模态学习**。 | 通过 **Late Fusion** 进行时序聚合；在 **ImageNet、Kinetics‑400** 上均有提升。 |
| **[33]** | Self‑Feedback DETR for Temporal Action Detection | 发现 **Self‑Attention** 在 TAD 中出现 “Temporal Collapse”，提出 **Self‑DETR** 用 **Cross‑Attention** 重建自注意力。 | 在 **THUMOS14、ActivityNet** 上显著提升 mAP，验证了注意力恢复的有效性。 |
| **[60]** | MGMAE: Motion Guided Masking for Video Masked Autoencoding | 使用 **optical flow** 生成 **motion‑consistent 掩码体积**，保证未遮挡区域在时间上连贯。 | 在 **Something‑Something V2、Kinetics‑400** 上比原始 VideoMAE 提升约 **2%**。 |
| **[77]** | UnLoc: A Unified Framework for Video Localization Tasks | 将 **CLIP** 的图像/文本塔与 **video‑text 融合模块** 结合，输出 **多尺度特征金字塔**供三个定位任务使用。 | 在 **THUMOS14、ActivityNet、Charades** 中均创下 SOTA，且 **无需动作 proposal**。 |
| **[79]** | Temporal‑Distributed Backdoor Attack Against Video Based Action Recognition | 设计 **时域分布式后门**（在频域+时间维度植入微弱触发），对 **UCF101、HMDB51、GSL** 均高成功率且难以防御。 | 攻击不依赖单帧触发器，突破现有防御的假设。 |
| **[80]** | TeD‑SPAD: Temporal Distinctiveness for Self‑supervised Privacy‑preservation for video Anomaly Detection | 用 **Temporal‑Distinct Triplet Loss** 学习时间区分特征，并在 **自监督** 框架下 **匿名化** 视频内容。 | 在 **UCF‑Crime、XD‑Violence、ShanghaiTech** 里隐私泄露下降 32.25%，检测性能仅损失 3.69%。 |
| **[82]** | Long‑Term Prediction of Natural Video Sequences with Robust Video Predictors | 引入 **Perceptual+Uncertainty 损失**、**Attention Skip‑Connections**、**自我纠错迭代**，实现 **长序列自然视频** 生成。 | 在 **Kinetics‑600** 长时预测实验显示显著视觉质量提升。 |

### 3. 趋势与潜在方向  

- **交互式检索** 将从 “模拟对话” 向 **真实用户反馈**（如眼动、语音）迁移；  
- **主动探索（Embodied）** 与 **大规模 3D 环境** 的结合，预期带来 **机器人/AR** 场景的闭环感知系统；  
- **自监督掩码** 越来越关注 **时间/运动信息**，未来可能与 **光流‑预训练** 深度结合；  
- **统一定位框架** 表明 **多任务共享 backbone**（CLIP‑style）在视频领域的可行性，后续可进一步加入 **跨模态检索** 与 **视频问答**。  

---

## 三、Vision‑Language 与文本驱动的跨模态技术

### 1. 共同技术脉络  

- **CLIP 预训练模型** 继续被 **改造为专用视觉 backbone**（[2]）、**文本驱动的GAN 适配**（[28]）和 **域适配校准**（[11]）。  
- **文本提示 (Prompt)** 与 **视觉提示 (Visual Prompt)** 组合，提升 **Scene Text Spotting**（[2]）以及 **Zero‑Shot Classification**（[35]）的鲁棒性。  
- **文本特征 + 视觉特征的对齐**（如 **Bimodal Similarity Matching**、**COCA**）在 **少样本/源‑免费迁移** 中发挥关键作用。  

### 2. 代表性论文  

| 编号 | 题目 | 贡献要点 |
|------|------|----------|
| **[2]** | Turning a CLIP Model into a Scene Text Spotter | 将 **CLIP‑CR50** 通过 **Visual Prompt Learning** 与 **Cross‑Attention** 生成 **FastTCM‑CR50**，提升 Text Detection/Spotting **+1.7%**，且 **48.5%** 推理加速；实现 **少样本** 与 **Out‑of‑Distribution** 的鲁棒性。 |
| **[11]** | COCA: Classifier‑Oriented Calibration via Textual Prototype for Source‑Free Universal Domain Adaptation | 采用 **文本原型（textual prototype）** 与 **few‑shot VLM** 对 **SF‑UniDA** 场景的 **分类器** 进行校准，显著超越已有 UniDA 方法。 |
| **[28]** | Improving Diversity in Zero‑Shot GAN Adaptation with Semantic Variations | 在 **CLIP 语义空间** 搜索 **semantic variations**，采用 **方向矩** 损失与 **弹性权重合并**，解决 Zero‑Shot GAN 的 **模式崩溃**，在 **StyleGAN3** 上刷新多样性指标。 |
| **[35]** | Image‑free Classifier Injection for Zero‑Shot Classification | **ICIS** 通过 **encoder‑decoder 重建** 将 **类描述** 转换为 **分类权重**，实现 **无图像** 添加新类别；在 **CUB、AwA2** 上取得 **70%+** 的 ZSL 性能。 |
| **[36]** | Improving the Transferability of Adversarial Examples with Arbitrary Style Transfer | 将 **任意风格迁移** 产生跨域扰动，配合 **随机噪声混合**，显著提升对 **普通/对抗训练模型** 的迁移率。 |
| **[45]** | Foundation Model‑oriented Robustness: Robust Image Model Evaluation with Pretrained Models | 使用大模型 **Foundation Model** 生成 **语义保持的扰动样本**，对比目标模型与“oracle”，提供 **超越 benchmark 的鲁棒性评估**。 |
| **[69]** | Diffusion Model as Representation Learner | 将 **Diffusion Probabilistic Model** 的中间噪声特征作为 **学生网络监督**（通过 RL 选时刻），在 **分类、分割、关键点** 上超越 SOTA。 |
| **[71]** | SupEuclid: Extremely Simple, High Quality OoD Detection with Supervised Contrastive Learning and Euclidean Distance | 证明 **ResNet‑18 + SCL** 直接用 **欧氏距离** 即可实现 **领先的 OOD 检测**，无需额外数据或复杂模型。 |

### 3. 趋势洞察  

- **文本原型 & 视觉‑文本对齐** 正成为 **源‑免费、少样本** 迁移的核心手段；  
- **Prompt‑Based 细粒度调节**（视觉提示、语言提示
