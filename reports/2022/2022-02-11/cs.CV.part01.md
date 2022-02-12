# 2022-02-11 · cs.CV · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑02‑11 cs.CV 当日研究动态报告**  
（共收录 19 篇论文，覆盖增量/持续学习、跨模态生成与检索、Transformer + 轻量化、弱监督/少标注学习、细粒度/小目标视觉等多个热点）

---

## 一、热点方向概览

| 序号 | 方向 | 关联论文（标题） |
|------|------|-------------------|
| 1 | **增量/持续学习（Incremental / Continual Learning）** | ① *Incremental Learning of Structured Memory via Closed‑Loop Transcription*、⑤ *Exemplar‑free Online Continual Learning* |
| 2 | **轻量化/参数高效的 Transformer 与生成模型** | ② *ACORT: A Compact Object Relation Transformer for Parameter Efficient Image Captioning*、①（使用单一自编码网络） |
| 3 | **跨模态检索 / 跨域语义对齐** | ③ *WAD‑CMSN: Wasserstein Distance based Cross‑Modal Semantic Network for Zero‑Shot Sketch‑Based Image Retrieval*、⑫ *Patch‑NetVLAD+: Learned patch descriptor and weighted matching strategy for place recognition* |
| 4 | **多模态感知与传感器融合** | ⑥ *Multi‑Modal Fusion for Sensorimotor Coordination in Steering Angle Prediction*、⑧ *Video‑driven Neural Physically‑based Facial Asset for Production* |
| 5 | **弱监督/少标注文本检测与识别** | ⑦ *Towards Weakly‑Supervised Text Spotting using a Multi‑Task Transformer* |
| 6 | **小目标（Tiny Object）跟踪与检测** | ⑨ *Tiny Object Tracking: A Large‑scale Dataset and A Baseline* |
| 7 | **医学/皮肤病不平衡分类** | ⑩ *SuperCon: Supervised Contrastive Learning for Imbalanced Skin Lesion Classification* |
| 8 | **视频/时序语义生成** | ⑪ *Deep soccer captioning with transformer*、⑬ *Borrowing from yourself: Faster future video segmentation with partial channel update* |
| 9 | **多语言/跨语言图像字幕** | ④ *Bench‑Marking And Improving Arabic Automatic Image Captioning Through The Use Of Multi‑Task Learning Paradigm* |
|10| **情感/多模态情绪分析** | ⑱ *On the Complementarity of Images and Text for the Expression of Emotions in Social Media* |
|11| **几何不变特征学习** | ⑯ *Deep Signatures – Learning Invariants of Planar Curves* |
|12| **生成模型的可控性与多层 Truncation** | ⑮ *Multi‑level Latent Space Structuring for Generative Control* |
|13| **医学成像运动校正** | ⑭ *Motion Correction and Volumetric Reconstruction for Fetal Functional Magnetic Resonance Imaging Data* |
|14| **异常/上下文违背检测** | ⑰ *Detecting out‑of‑context objects using contextual cues* |
|15| **视觉‑语言大模型的实验资源** | ⑪（SoccerNet 视频字幕数据集） |

> **总体趋势**：  
> - **增量学习向“无记忆、低算力”演进**（①、⑤），强调单网络、无显式存储的记忆结构。  
> - **Transformer 继续渗透各类生成任务**，但**模型压缩（Radix Encoding、跨层共享）**成为关键（②），以适配移动/嵌入式场景。  
> - **跨模态对齐越来越依赖对抗/距离度量**（Wasserstein、对抗训练），用于 **零样本检索**（③）或 **场景记忆**（⑫）。  
> - **弱监督成为提升标注效率的主要路线**，尤其在 **文本检测**（⑦）和 **多语言字幕**（④）上。  
> - **细粒度/小目标**仍是未充分解决的难点，**大规模标注数据集**（⑨）和 **知识蒸馏**（MKDNet）提供新基准。  
> - **可解释/可控生成**（⑮）与 **高保真3D资产**（⑧）显示视觉合成正向“艺术化+可编辑”方向迈进。

---

## 二、代表性工作深度解读

### 1. 增量/持续学习

#### (1) **Incremental Learning of Structured Memory via Closed‑Loop Transcription (i‑CTRL)**
- **核心贡献**：提出 **Closed‑Loop Transcription**（闭环转录），将每一类别映射到 **线性判别子空间**（Linear Discriminative Representation），并通过 **单一固定容量自编码器** 同时完成 **判别（编码）** 与 **生成（解码）**。  
- **方法亮点**：  
  - **单网络**：与传统的需要额外记忆库或生成器的增量学习不同，仅用一个 autoencoder。  
  - **率约简（Rate‑reduction）目标**：在最小化信息率的同时保持类间可分性，形成 **约束性极小化‑极大化**（constrained minimax）博弈。  
  - **全局无结构调度**：无需在网络结构上做增删，只通过参数更新实现新类加入。  
- **实验**：在 **MNIST、CIFAR‑10、ImageNet‑50** 上显著降低 **灾难性遗忘**，且模型大小、显存、计算量均低于基于 **生成回放（generative replay）** 的最先进方法。  
- **应用场景**：移动端增量学习、边缘 AI、需要频繁追加新类别的工业视觉系统。

#### (2) **Exemplar‑free Online Continual Learning**
- **核心贡献**：在 **online** 场景（每条样本仅见一次）下，完全 **不使用任何 exemplar**，采用 **Nearest‑Class‑Mean（NCM）** 分类器，实时更新类别均值（online mean update）。  
- **方法亮点**：  
  - **类均值估计**：使用累计样本均值取代显式记忆，极大降低存储需求，符合 **隐私‑安全** 规定。  
  - **纯分类器**：不依赖生成模型或对抗网络，训练过程更稳定。  
- **实验**：在 **CIFAR‑100**、**Food‑1k** 上，以 **0‑20** 个 exemplar/类的基准协议对比，取得 **显著超越** 当时最先进的 exemplar‑based 方法；在 **100** exemplar/类时仍保持竞争力。  
- **意义**：证明 **“不存储”** 也可以实现高效持续学习，为实际部署（如智能摄像头、车载系统）提供了更轻量的方案。

> **共性与差异**  
> - 两篇均强调 **模型体积与存储的极致压缩**。  
> - i‑CTRL 通过 **生成‑判别闭环** 同时保持记忆功能，侧重 **跨类别结构化记忆**；  
> - Exemplar‑free 方法侧重 **统计均值** 的在线更新，强调 **无需任何额外数据**，更适合严格的在线流式场景。

### 2. 参数高效的 Transformer 与图像字幕

#### **ACORT: A Compact Object Relation Transformer for Parameter Efficient Image Captioning**
- **创新点**：三大压缩技术  
  1. **Radix Encoding**：对词嵌入进行基数分解，降低词表维度；  
  2. **跨层参数共享**（Cross‑layer sharing）：不同 Transformer 层共享同一组权重；  
  3. **注意力参数共享**（Attention sharing）：同一注意力矩阵在不同层之间复用。  
- **效果**：相比基线模型，参数 **降低 3.7×‑21.6×**，在 **MS‑COCO** 上仍保持 **CIDEr ≥ 126**。  
- **意义**：为 **移动端/嵌入式** 图像字幕系统提供了 **轻量化但性能不降** 的实现思路。

#### **Benchmarking Arabic Automatic Image Captioning Through Multi‑Task Learning**
- **任务背景**：英文数据集已相对成熟，阿拉伯语缺少统一 benchmark。  
- **工作内容**：构建 **统一数据集与评测平台**，并通过 **多任务学习（Multi‑Task Learning）** 同时学习 **图像特征抽取** 与 **语言生成**。  
- **技术细节**：尝试多种 **词向量（Word Embedding）**（包括预训练的阿拉伯语嵌入）及 **视觉特征**（CNN、Transformer）组合。  
- **实验发现**：**多任务学习 + 预训练词向量** 能显著提升阿拉伯语字幕质量，但仍 **落后于英文** 水平。  
- **价值**：为非英语视觉语言研究提供了 **数据与基线**，推动语言多样性。

> **同向比较**  
> - 两篇均聚焦 **图像字幕**，但 **语言** 与 **模型规模** 两端不同：ACORT 侧重 **参数压缩**，服务资源受限场景；Arabic Captioning 注重 **跨语言数据建设** 与 **任务协同学习**，提供了 **中文/阿拉伯语多语言扩展** 的思路。

### 3. 跨模态检索与语义对齐

#### **WAD‑CMSN: Wasserstein Distance based Cross‑Modal Semantic Network for Zero‑Shot Sketch‑Based Image Retrieval**
- **任务**：在 **零样本** 条件下，用 **手绘草图** 检索自然图像。  
- **技术路线**：  
  - **Wasserstein 对抗对齐**：将 **草图特征** 与 **图像特征** 同时映射到 **共享语义子空间**，对抗训练提升跨域一致性。  
  - **身份匹配损失（Identity Matching Loss）**：挑选最具辨识度的特征，抑制 **过拟合**。  
- **数据**：在 **Sketchy (Extended)** 与 **TU‑Berlin (Extended)** 两大基准上取得领先。  
- **创新点**：首次在 ZSSBIR 中引入 **Wasserstein 距离** 与 **对抗式学习** 的组合，显著缓解 **草图‑图像跨域分布差异**。

#### **Patch‑NetVLAD+: Learned patch descriptor and weighted matching strategy for place recognition**
- **任务**：在 **视觉定位（VPR）** 中，解决 **全局特征容易被相似场景混淆** 的问题。  
- **方法**：  
  - 对 **NetVLAD** 进行 **patch‑level微调**（Triplet loss），得到 **局部 Patch 描述子**。  
  - **加权匹配**：为出现频率低的 **局部关键区域（LSR）** 赋予更高权重，提升对细节的利用。  
- **实验**：在 **Pittsburgh30k** 与 **Tokyo247** 上相较于已有 patch‑based 方法提升 **6.35%**。  
- **意义**：突出了 **局部稀有特征** 在城市/室内定位中的决定性作用，为 **机器人导航**、**AR** 提供更稳健的匹配策略。

> **共性**：两篇均通过 **距离度量+对抗/加权机制** 来 **桥接跨域/跨模态差异**，但 **应用场景** 与 **特征粒度** 不同——前者是 **草图→图像**（极度抽象），后者是 **图像→图像**（局部细节）。

### 4. 多模态感知与传感器融合

#### **Multi‑Modal Fusion for Sensorimotor Coordination in Steering Angle Prediction (DRFuser)**
- **任务**：端到端预测 **自动驾驶转向角**，在 **光照变化、运动模糊** 场景下提升鲁棒性。  
- **数据**：自建 **event + RGB + 车辆控制** 数据集；另外使用 **Davis Driving Dataset (DDD)** 与 **Carla Eventscape**。  
- **网络**：双支路 **卷积编码器‑解码器**，分别处理 **帧式 RGB** 与 **事件相机**，并在 **自注意力层** 中进行特征融合。  
- **结果**：在 **RMSE、MAE** 上均优于当前 **SOTA**（如 **Event‑Net**），验证 **事件相机** 对低光与高速场景的补充价值。  
- **应用**：可直接嵌入 **ADAS** 与 **无人车** 系统，实现 **多传感器协同感知**。

#### **Video‑driven Neural Physically‑based Facial Asset for Production**
- **目标**：从 **普通视频** 自动生成 **高保真 3D 动态人脸**（几何 + 物理材质），并提供 **可编辑的显式控制**。  
- **数据采集**：**多视角 + 光度测量（photometric）** + **超高速摄像**，得到高质量 **3D 人脸资产**。  
- **模型**：使用 **三套 VAE**（表情、几何、纹理）并在 **全局 MLP** 上对三者的潜空间进行 **共享映射**，保持属性一致性；**皱纹映射** 作为 **delta 纹理**，实现 **4K 动态纹理**。  
- **成果**：实现 **表情迁移、跨身份重定向**，并在 **野外（in‑the‑wild）视频** 上展示可快速适配。  
- **意义**：让 **艺术家** 能在 **神经网络生成的资源** 上进行 **细粒度编辑**，填补了 **“黑盒”生成与** **可控创作** 之间的空白。

### 5. 弱监督文本检测 & 端到端文字识别

#### **Towards Weakly‑Supervised Text Spotting using a Multi‑Task Transformer (TextTranSpotter, TTS)**
- **任务**：统一 **文字检测 + 文字识别**（text spotting），并支持 **弱监督**（仅文字转录，无定位框）。  
- **核心技术**：  
  - **单一 latent 表征** 为每个单词检测提供统一向量。  
  - **Hungarian Loss**（同样用于 DETR）用作 **匹配损失**，直接对齐预测文字序列与真实转录。  
- **实验**：在 **弱监督** 条件下，仅使用 **转录** 标注即可达到 **接近** 传统 **全监督** 方法的水平；在 **全监督** 场景下刷新多项 **benchmark**（ICDAR、Total‑Text）记录。  
- **价值**：大幅降低 **文字检测/识别** 的标注成本，对 **实时 OCR** 与 **文档自动化** 有直接促进作用。

### 6. 小目标（Tiny Object）跟踪

#### **Tiny Object Tracking: A Large‑scale Dataset and A Baseline (MKDNet)**
- **数据**：**434** 条视频序列、**217K** 帧，专为 **tiny object**（尺寸极小）标注；提供 **12** 种挑战属性（光照、遮挡、运动模糊等）。  
- **基线模型**：**Multilevel Knowledge Distillation Network (MKDNet)**，在 **三个层级**（特征、判别、定位）进行 **知识蒸馏**，强化对弱特征的捕获。  
- **结果**：在该数据集上显著超越所有 **SOTA** 跟踪器（如 **SiamRPN++、DaSiamRPN**），验证 **知识蒸馏** 在 **tiny object** 场景的有效性。  
- **影响**：为 **监控、无人机、自动驾驶** 中的 **小目标**（行人、动物、远距车辆）追踪提供了 **标准基准** 与 **强基线**。

### 7. 医学影像 – 类别不平衡学习

#### **SuperCon: Supervised Contrastive Learning for Imbalanced Skin Lesion Classification**
- **难点**：皮肤病数据天然 **类别不平衡**（恶性 melanoma 极少）。  
- **策略**：**两阶段训练**  
  1. **表征学习**：使用 **Supervised Contrastive Loss**，把同类样本拉近，不同类样本拉远，形成 **类内紧凑、类间分离** 的特征空间。
