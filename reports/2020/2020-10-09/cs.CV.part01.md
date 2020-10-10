# 2020-10-09 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑10‑09 cs.CV 当日研究动态报告  

**总览**  
本日共计 34 篇论文，覆盖 **医疗图像、图像恢复、对抗安全、跨模态学习、模型压缩与高效推理、细粒度分割、城市规划、目标跟踪、视频预测、三维重建、生成式符号、少样本/零样本学习、可解释性等** 多个热点方向。总体来看，**“从任务专用向统一框架迁移”“从高精度向资源受限设备适配”“从单一模态向多模态、跨域学习”** 是当日最显著的趋势。以下按照技术主题逐篇展开，先概括共性，再对每篇论文的核心贡献、方法细节、实验设置与结果进行概述，力求让非专业读者也能把握要点。

---

## 1. 医疗影像中的类别不平衡与评估框架  
### 代表性工作  
- **[1] Addressing the Real‑world Class Imbalance Problem in Dermatology**  

### 关键贡献  
1. **真实世界类别不平衡评估体系**：作者指出在皮肤科实际诊疗中，某些稀有疾病的出现频率极低，传统的准确率/召回率指标容易被常见类别掩盖。提出 **基于真实分布的评估协议**（包括宏观F1、rare‑class recall 等），为后续方法提供统一基准。  
2. **对比少样本学习 vs. 传统不平衡技术**：实验覆盖 **few‑shot** 方法（ProtoNets、Matching Nets 等）与 **重采样/代价敏感** 技术（SMOTE、类别加权交叉熵）。结果表明，在皮肤疾病数据集上，传统不平衡技巧的整体表现仍优于现有few‑shot方案。  
3. **新型集成策略**：作者创新性地将 **两类模型的预测结果** 进行 **Bagging‑style ensemble**，显著提升稀有类别的召回率（提升约 12%），验证了“组合多元策略”在真实医疗场景中的价值。  

### 实验亮点  
- 使用公开的 **Derm7pt** 数据集以及自行收集的真实门诊照片，分别在 **5‑shot**、**10‑shot** 环境下评测。  
- 评估报告中加入 **模型推理时延** 与 **轻量化可部署性** 讨论，呼吁未来工作兼顾临床可靠性与实时性。

---

## 2. 统一的图像背景恢复框架  
### 代表性工作  
- **[2] Deep‑Masking Generative Network: A Unified Framework for Background Restoration from Superimposed Images**  

### 关键贡献  
1. **统一任务视角**：将 **去反射、去雨、去雾** 三类传统上独立的背景恢复任务统一为 “从叠加噪声层恢复干净背景”。  
2. **Coarse‑to‑Fine 生成流程**：网络首先并行生成 **粗糙背景图** 与 **噪声图**；随后利用 **噪声图作为对比线索** 对背景进行细化。该设计显式利用噪声信息而非仅对抗噪声。  
3. **Residual Deep‑Masking Cell**：核心单元通过 **gate‑mask 学习** 控制信息流，强化有用特征、抑制负面噪声。重复堆叠可实现 **逐步提升** 的生成质量。  
4. **双路利用噪声图**：① 作为 **refinement guidance**；② 通过 **对比损失** 强化背景细节恢复。  

### 实验结果  
- 在 **三大公开数据集**（RealWorld（去反射）、Rain800、RESIDE（去雾））上，DMGN 对比最强单任务基线分别提升 **+3.2%、+2.5%、+2.8%** 的 PSNR。  
- 通过消融实验验证 **Residual Deep‑Masking Cell** 与 **双路噪声利用** 对性能的独立贡献。  

---

## 3. 对抗攻击在真实道路标志识别中的新方法  
### 代表性工作  
- **[3] Targeted Physical‑World Attention Attack on Deep Learning Models in Road Sign Recognition**  

### 关键贡献  
1. **基于注意力的像素筛选**：利用 **soft attention map** 只在对分类决定贡献大的像素上施加扰动，显著降低扰动能量并提升自然度。  
2. **通用扰动生成**：在 **攻击训练集** 上一次性优化 **统一扰动图**（Universal Perturbation），省去每帧迭代的计算开销，适用于 **快速移动的车辆**。  
3. **轻量目标函数**：仅针对 **目标类别** 的 softmax 概率做最大化，避免复杂的多目标优化。  

### 实验验证  
- 在 **美国交通标志库（GTSRB）** 的真实拍摄视频上，TAA 的成功率提升约 **10%**，相对 RP2 方法显著下降 **≈25%** 的扰动 L2 范数。  
- 进一步展示 **跨模型转移**（从 ResNet‑50 到 MobileNet‑V2）的 **可迁移性** 与 **场景通用性**。  

---

## 4. 多模态与跨域学习  

### 4.1 多模态形状描述与对应匹配  
- **[4] MMGSD: Multi‑Modal Gaussian Shape Descriptors for Correspondence Matching in 1D and 2D Deformable Objects**  
  - 通过 **高斯分布** 表示像素级形状特征，学习对称对应的 **heatmap + uncertainty**。  
  - 在 **仿真布料** 与 **尼龙绳** 数据上实现 **RMSE≈31–32**，比基于 **对比学习 (SPCL)** 提升 **≈48%**。  

### 4.2 跨模态情感/幽默分析  
- **[15] gundapusunil at SemEval‑2020 Task 8: Multimodal Memotion Analysis**  
  - 结合 **CNN（图像）+ LSTM（文本）** 对 **网络 meme** 进行 **情感、幽默类型、情感强度** 三维标注。  
  - 在官方基线上 **F1 提升 6%**，展示了 **视觉+语言** 融合在细粒度情感任务中的优势。  

### 4.3 跨光谱虹膜匹配  
- **[34] Cross‑Spectral Iris Matching Using Conditional Coupled GAN**  
  - 构建 **Conditional Coupled GAN (CpGAN)**，分别对 **VIS** 与 **NIR** 虹膜图像进行映射，学习 **共享低维嵌入**。  
  - 在 **PolyU** 数据集上，验证比传统特征（e.g., BSIF、DCT）提升 **≈12%** 的验证率，推动 **跨光谱生物特征** 的实际落地。  

---

## 5. 模型压缩、量化与边缘推理  

### 5.1 极低位宽架构搜索  
- **[5] Once Quantization‑Aware Training: High Performance Extremely Low‑bit Architecture Search**  
  - 将 **NAS** 与 **量化感知训练 (QAT)** 融合，通过 **共享 step size** 同时搜索架构与量化参数。  
  - 引入 **bit‑inheritance**：先在较高位宽（4‑bit）训练后逐层迁移至 **2‑bit**，显著降低搜索时间并提升量化精度。  
  - **OQAT‑2bit‑M** 在 **ImageNet Top‑1 61.6%**，超越 **MobileNetV3‑2bit** 9% 以上且 **计算量降低 10%**。  

### 5.2 Edge TPU 实时口罩检测  
- **[14] Real‑time Mask Detection on Google Edge TPU**  
  - 采用 **MobileNetV2 + SSD** 结构，配合 **整数‑only量化** 在 **Coral Dev Board**（Edge TPU）上实现 **≈5 ms** 推理时延，精度保持在 **≥95%**（与 Float 同差距 <1%）。  
  - 适用于 **隐私本地化** 的疫情防控场景。  

### 5.3 轻量化自蒸馏与对抗知识传递  
- **[18] Be Your Own Best Competitor! Multi‑Branched Adversarial Knowledge Transfer**  
  - 在单一网络内部构造 **多分支子模型**，通过 **对抗判别器** 与 **四种蒸馏损失** 实现 **自蒸馏**，无需额外参数开销。  
  - 在 **ImageNet**、**COCO** 上，轻量模型在相同 FLOPs 下提升 **≈2–3%** 准确率，显示 **内部知识交互** 的有效性。  

### 5.4 对全局统计偏倚的校正  
- **[31] Permuted AdaIN: Reducing the Bias Towards Global Statistics in Image Classification**  
  - 通过在 **batch** 内随机 **Permutation**，随后在 **AdaIN** 过程中交换 **均值/方差**，破坏全局统计依赖，迫使网络关注 **局部/形状** 信息。  
  - 在 **CIFAR‑100、ImageNet** 上对多种网络结构均提升 **1–2%** 准确率，并在 **ImageNet‑C**、**Cityscapes→GTAV** 迁移实验中实现 **SOTA**。  

---

## 6. 细粒度分割、超像素与边缘提升  

- **[6] Refining Semantic Segmentation with Superpixel by Transparent Initialization and Sparse Encoder**  
  - **Transparent Initialization (TI)** 使得 **新增全连接层** 在微调时不破坏预训练特征；**Sparse Encoder** 通过稀疏矩阵运算降低显存与计算。  
  - 在 **PASCAL VOC 2012、ADE20K、PASCAL Context** 上的 **边缘F‑measure** 超过前沿方法 **+2.4%**，说明 **超像素约束** 对细节恢复仍然关键。  

---

## 7. 城市街网生成与规划智能  

### 7.1 深度街网自动生成  
- **[7] DeepStreet: A deep learning powered urban street network generation module**  
  - 使用 **CNN** 从 **OpenStreetMap** 中学习局部道路特征，生成 **未来街网扩展**。在 **巴塞罗那 Eixample** 区实验，能够区分 **网格化** 与 **非规则** 两种布局，预测误差在 **≤5%**。  

### 7.2 规划智能辅助  
- **[21] Incorporating planning intelligence into deep learning: A planning support tool for street network design**  
  - 在生成模型中加入 **规划要素（交叉口类型、邻里尺度）** 作为条件，提升 **街网预测的城市规划一致性**。用户可交互式调节，产生 **多方案对比**，为快速城市化提供决策参考。  

---

## 8. 目标跟踪与不确定性估计  

- **[8] Robust Instance Tracking via Uncertainty Flow**  
  - 将 **稠密光流** 与 **光流不确定性估计** 融合到跟踪框架中。通过 **不确定性掩码** 抑制误导性流信息，使得在 **遮挡、快速运动** 场景下的 **成功率提升 6%**，刷新 **OTB‑2015**、**LaSOT** 的最佳记录。  

---

## 9. 视频预测与动作预判  

- **[9] Deep Sequence Learning for Video Anticipation: From Discrete and Deterministic to Continuous and Stochastic**  
  - 论文分两阶段：① **离散动作标签预测**（基于 Transformer‑style 编码器），② **连续运动轨迹生成**（采用 **conditional VAE** 进行多模态采样）。  
  - 在 **Epic‑Kitchens** 与 **Human3.6M** 上分别实现 **Top‑1 提升 4%** 与 **多样性指标（Diversity）提升 18%**，展示了从 **确定性** 向 **随机过程** 迁移的可行路径。  

---

## 10. 三维人脸与通用 3D 表示  

### 10.1 人脸重建  
- **[10] Learning 3D Face Reconstruction with a Pose Guidance Network**  
  - 利用 **3D 关键点** 估计姿态，设计 **Pose Guidance Network (PGN)** 为 **3DMM 参数回归** 提供约束。  
  - 通过 **自监督帧间几何一致性**，在 **AFLW2000‑3D**、**Florence**、**FaceWarehouse** 三大基准上取得 **平均误差下降 12%** 的结果。  

### 10.2 通用辐射场  
- **[24] GRF: Learning a General Radiance Field for 3D Representation and Rendering**  
  - 将 **2D 像素特征** 投影至 **3D 点**，采用 **注意力聚合** 融合多视角信息，生成 **稠密辐射场**。  
  - 对 **未见类别** 与 **真实室外场景** 均实现 **PSNR 提升 2.3 dB**，证明 **无类别约束的通用 3D 表示** 已具备实际渲染能力。  

---

## 11. 生成式符号与时尚设计  

### 11.1 无数据字形生成  
- **[11] Generating Novel Glyph without Human Data by Learning to Communicate**  
  - 通过 **generator–classifier** 双方在 **visual symbol** 上的 **通信游戏**，让生成器学会产生区分度高且具备 “可读性” 的字形。  
  - 生成的字形在 **结构相似度** 与 **辨认准确率** 上接近人类手写字形，暗示 **沟通约束**
