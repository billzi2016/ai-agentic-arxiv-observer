# 2017-11-16 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2017‑11‑16 计算机视觉（cs.CV）研究动态报告**  
（共 36 篇论文，全文基于摘要，未做任何杜撰）

---

## 1. 引言  

本日的 arXiv 投稿涵盖了 **图神经网络、无监督/弱监督学习、模型压缩、对抗鲁棒性、三维视觉、少/零样本学习、生成模型、跨模态学习以及视频高阶交互** 等多个前沿方向。许多工作在 **“少标注”“跨领域”“高效推理”** 的共同需求下，提出了新颖的网络结构、损失函数或训练范式，并在公开基准上取得了显著提升。以下按照主题对热点进行梳理，并对每篇论文的核心贡献、方法细节、实验任务和数据集进行完整阐述，帮助非专业读者快速把握当日研究趋势。

---

## 2. 热点方向概览  

| 方向 | 关键技术/方法 | 代表论文（编号） |
|------|----------------|-------------------|
| **图神经网络在生物医学** | Graph CNN + Relation Network，基因表达图结构学习 | 1 |
| **无监督 / 弱监督视觉学习** | 光流‑遮挡建模、深度特征学习、自由空间弱标注、手部自动标注 | 2、5、10、14 |
| **模型压缩与高效推理** | Neuron Importance Score Propagation (NISP)、低标注的 Free‑Space 分割、SUPRA 超声软件栈 | 3、14、26 |
| **对抗鲁棒性（防御 & 攻击）** | Perturbation Rectifying Network、改进的白盒/黑盒攻击 | 6、7 |
| **三维人脸/姿态重建** | 大规模 3D 人脸数据、Light‑Field 曲线恢复、Skeleton‑based 动作表示 | 8、9、11 |
| **少样本 / 零样本学习** | Relation Network (Few‑Shot)、Adaptive Embedding (Zero‑Shot) | 18、29 |
| **生成模型的创新** | Localized GAN、Iterative GAN、ConceptGAN、帧插值 GAN、序列 inpainting GAN | 17、20、24、25、28 |
| **跨模态 / 多视角学习** | Deep Matching Autoencoders、低维流形正则 (LDMNet)、语言驱动图像编辑 | 21、31、32 |
| **视频理解与高阶对象交互** | Higher‑order object interaction (SINet), 视频字幕生成 | 34、35 |
| **评估方法论提升** | 重新评估 Deep Hashing、感知‑失真权衡、VQA 鲁棒性度量 | 16、23、30 |

> **总体趋势**：从 **“大数据‑大模型”** 转向 **“少标注‑高效‑可解释”**；**图结构和流形几何** 成为连接生物医学、三维重建与网络正则的桥梁；**对抗安全** 与 **评估严谨性** 受到前所未有的关注。

---

## 3. 代表性工作（按主题逐篇解析）

### 3.1 图神经网络在医学子类型分类  
**[1] Hybrid Approach of Relation Network and Localized Graph Convolutional Filtering for Breast Cancer Subtype Classification**  

- **任务**：基于基因表达数据的 PAM50 乳腺癌亚型分类，兼顾患者生存分析。  
- **方法**：  
  - **Graph CNN** 负责在基因交互网络（由共同表达的基因社群组成）上学习局部特征。  
  - **Relation Network (RN)** 对每个图卷积得到的特征向量之间的关联进行建模，捕捉跨基因社区的高层次关系。  
- **创新点**：首次将 **两层级的图结构深度学习**（局部图卷积 + 全局关系网络）用于人类疾病亚型划分，突破了传统需要手工构建疾病网络的限制。  
- **实验**：在 PAM50 数据集上，分类准确率显著高于传统机器学习和纯 CNN 方法；生存分析的风险分层也更具区分度。  

### 3.2 无监督 / 弱监督视觉学习  

| 编号 | 任务 | 方法亮点 | 数据集 / 结果 |
|------|------|----------|---------------|
| **[2] Occlusion Aware Unsupervised Learning of Optical Flow** | 光流估计（无标注） | 显式遮挡模型 + 大运动的分层 warping 机制 | 在 Flying Chairs、MPI‑Sintel、KITTI 上均超越同类无监督方法，KITTI 上甚至优于监督基线。 |
| **[5] Learning Deeply Supervised Good Features to Match for Dense Monocular Reconstruction** | 单目稠密 SLAM 特征学习 | 多层深度监督、匹配代价体积 loss、特征回归代替光度误差 | 将学习特征嵌入 DTAM 框架，深度误差降低 30%+，实时性能未受影响。 |
| **[10] HandSeg: An Automatically Labeled Dataset for Hand Segmentation from Depth Images** | 双手深度分割 | 利用彩色手套 + RGB‑D 同步生成像素级标注，自动化数据管线 | 数据集规模显著大于现有单手集合，实验表明仅凭该数据即可训练出区分两只手的分割网络。 |
| **[14] Minimizing Supervision for Free‑space Segmentation** | 自动驾驶自由空间分割（弱标注） | 以“纹理均匀 + 位置信息”构建伪标签，几乎无需像素标注 | 在 Cityscapes / KITTI 免费空间子任务上，准确率超过多数弱监督基线，标注成本削减 90% 以上。 |

### 3.3 模型压缩与高效推理  

**[3] NISP: Pruning Networks using Neuron Importance Score Propagation**  

- **核心思想**：不只看单层或相邻两层的重构误差，而是 **最小化最终响应层（FRL）** 中重要神经元的误差传播。  
- **实现步骤**：  
  1. 在 FRL 上使用特征排序（如 L1‑norm）得到 **Neuron Importance Score**。  
  2. 将重要性逆向传播到所有前层，形成 **全网络重要性图**。  
  3. 将重要性得分最低的神经元剪枝，随后微调恢复性能。  
- **实验**：在 VGG‑16、ResNet‑50、AlexNet 等主流网络上，在 ImageNet、CIFAR‑10/100 上实现 **2–4× 加速、<1% 精度下降**。  

**[26] SUPRA: Open Source Software Defined Ultrasound Processing for Real‑Time Applications**  

- **贡献**：提供完整的 **从波束形成到 B‑mode 成像** 的软实现，全部基于 GPU，支持 2D/3D 实时。  
- **优势**：克服了超声成像代码版权和专用硬件的壁垒，促进科研复现与快速算法原型。  

### 3.4 对抗鲁棒性（防御 & 攻击）  

| 编号 | 目标 | 方法 | 关键实验 |
|------|------|------|----------|
| **[6] Defense against Universal Adversarial Perturbations** | 防御图像无关扰动 | 训练 **Perturbation Rectifying Network (PRN)** 作为前置层；同步训练 **扰动检测器**（基于 PRN 输入‑输出差的 DCT 特征） | 在 ImageNet、CIFAR‑10 上对未知 UAP 攻击，成功率 97.5%；同一 PRN 对不同目标网络仍保持高防御率。 |
| **[7] Enhanced Attacks on Defensively Distilled Deep Neural Networks** | 攻击防御蒸馏网络 | **ε‑neighborhood attack**（白盒）+ **region‑based attack**（黑盒）+ **bypass attack** | 在 MNIST、CIFAR‑10、ImageNet 上，对蒸馏模型 100% 成功率；黑盒 attack 仍保持 >80% 成功率，展示蒸馏防御的脆弱性。 |

### 3.5 三维人脸与姿态重建  

| 编号 | 任务 | 创新点 | 数据规模 & 结果 |
|------|------|--------|-----------------|
| **[8] Skepxels: Spatio‑temporal Image Representation of Human Skeleton Joints for Action Recognition** | 骨架动作识别 | 将时空骨架序列映射为 “Skepxels” 图像，最大化 **距离度量** 以保持关节排列信息；后接 **Inception‑ResNet** + **Fourier Temporal Pyramid** | 在 NTU RGB‑D（大规模）上提升 4.4%（到 94%+），在 N‑UCLA / UTH‑MHAD 上分别提升 5.7% / 9.3%。 |
| **[9] Learning from Millions of 3D Scans for Large‑scale 3D Face Recognition** | 大规模 3D 人脸识别 | **生成 3.1M 3D 扫描（100K 身份）** + **专用 3D 人脸 CNN**；测试集 1,853 类 + 31K 探针 | 未微调即比最先进方法高 10%；微调后进一步提升，验证在 **开放世界** 场景中的可行性。 |
| **[11] 3D Face Reconstruction from Light Field Images: A Model‑free Approach** | 从单张光场图像恢复 3D 人脸 | 使用 **水平/垂直 EPIs**，训练 **FaceLFnet**（密集连接）分别回归 3D 曲线；仅 14K 图像（80 人） → 11M 曲线 | 在 BU‑3DFE、BU‑4DFE 上 **误差下降 >20%**，且对姿态、表情、光照具鲁棒性。 |

### 3.6 少样本 / 零样本学习  

**[18] Learning to Compare: Relation Network for Few‑Shot Learning**  

- **框架**：在每一次 **episode** 中，一个 **Relation Module** 学会对 query 与 support 样本之间的特征进行 **深度度量**，输出关系分数直接决定分类。  
- **特点**：端到端、无需二次微调，亦可直接用于 **Zero‑Shot**（通过类别描述生成 support 向量）。  
- **效果**：在 Omniglot、mini‑ImageNet 等 5‑way 1‑shot/5‑shot 基准上显著超过 Matching Nets、Prototypical Nets。  

**[29] Zero‑Shot Learning via Category‑Specific Visual‑Semantic Mapping**  

- **问题**：传统全局视觉‑语义映射在 **Projection Domain Shift** 下对未见类表现差。  
- **方案**：为每个未见类别学习 **自适应映射**（基于该类别与所有已见类别的相似度）；进一步提出 **AEZSL‑LR**（半监督标签细化）和 **Deep AEZSL**（一次性训练、可扩展）。  
- **结果**：在 AwA、CUB、SUN、ImageNet‑Zero 全部数据集上刷新 SOTA，尤其在大规模设置下保持高效。  

### 3.7 生成模型的多样创新  

| 编号 | 生成任务 | 关键技术 |
|------|----------|----------|
| **[17] Global versus Localized Generative Adversarial Nets** | 局部几何建模 | **Localized GAN (LGAN)**：对每个数据点学习局部生成器，附加 **正交性先验** 防止局部塌陷；正则化等价于 **Laplace‑Beltrami**。 |
| **[20] Frame Interpolation with Multi‑Scale Deep Loss Functions and Generative Adversarial Networks** (FIGAN) | 视频帧插值 | **多尺度残差估计** + **感知‑对抗 loss**（内容 + 对抗）→ 速度提升 47×，视觉质量居领先。 |
| **[24] Two Birds with One Stone: Transforming and Generating Facial Images with Iterative GAN** | 跨属性人脸生成 & 转换 | **Iterative GAN**：在每一步加入 **感知 loss**，实现 **属性编辑 + 新图像生成** 双任务；在 CelebA 上属性分类、图像质量均领先。 |
| **[25] Improving Consistency and Correctness of Sequence Inpainting using Semantically Guided GAN** | 视频/序列图像修复 | **语义条件 GAN**：在生成器输入中加入姿态/语义向量，实现 **跨帧一致性**；在 CelebA、YouTube‑Faces 上 PSNR 与主观评分均显著提升。 |
| **[28] Learning Compositional Visual Concepts with Mutual Consistency** (ConceptGAN) | 跨概念组合生成 | 多 GAN 通过 **循环一致性** 在 **不同概念子空间**（如光照、几何）保持 **相互一致**，实现 **数据增强** 与 **一次性人脸验证**。 |

### 3.8 跨模态 / 多视角学习  

| 编号 | 目标 | 方法 |
|------|------|------|
| **[21]
