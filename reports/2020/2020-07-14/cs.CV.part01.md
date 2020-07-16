# 2020-07-14 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑07‑14 cs.CV 当日研究动态报告  

> 本报告基于 arXiv 7 月 14 日同一天公开的 **58 篇** 计算机视觉论文摘要撰写，严格遵循原文信息，不做任何捏造或推断。报告按照 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 四个层次展开，兼顾学术深度与面向非专业读者的科普解释，全文保留所有模型、数据集、方法的英文原名。

---

## Ⅰ. 当日热点研究方向

| 序号 | 方向 | 关键挑战 | 主要技术路线（出现频次） |
|------|------|----------|--------------------------|
| 1 | **多模态融合 & 半监督学习** | 多模态标注成本高、不同模态之间信息不对齐 | 信息论‑最大相关增益（TCGM）<br/>教师‑学生网络（MTSS、Vehicle‑Trajectory）<br/>特征选择 + 双流 VGG（DeepMSRF） |
| 2 | **3D 人脸 / 场景重建 & 深度估计** | 需要在移动/边缘设备上保持高精度、处理拓扑变化 | Joint‑based rig + Neural skinning（JNR）<br/>非流形体素网格（Topology‑Change‑Aware Fusion）<br/>多视角鱼眼/球面深度（CrownConv） |
| 3 | **轻量化、量化与安全推理** | 低位宽导致性能骤降、对医疗隐私的严格要求 | 全整数量化对象检测（AQD）<br/>基于同态加密 + 乱码电路的安全 UNet（BUNET）<br/>代表性过滤器剪枝（REPrune） |
| 4 | **对抗攻击 & 鲁棒性提升** | 攻击的可迁移性、保持原始视觉质量 | Patch‑wise 迭代攻击（Patch‑wise Attack）<br/>图像去噪中嵌入对抗扰动（Pasadena）<br/>多任务学习提升对抗鲁棒性（Multitask‑Robustness） |
| 5 | **少样本/元学习 & 自监督** | 数据稀缺、类别不平衡、跨域泛化 | Top‑C 分类损失 + 类别分组（Few‑Shot Detection）<br/>Transductive Meta‑Learner for rPPG（Meta‑rPPG）<br/>自监督深度估计 + 语义遮挡（SGDepth） |
| 6 | **人体运动、姿态、轨迹预测** | 需要同时捕获全局轨迹与局部骨架变化、社交/场景上下文 | 社会‑情境感知的运动+姿态联合预测（Socially‑aware Motion&Pose）<br/>多目标协同图记忆网络用于视频分割（Episodic Graph Memory） |
| 7 | **医疗/文档图像的高层语义学习** | 病灶/文档结构细粒度标注昂贵、需兼顾隐私 | 语义‑Guided自监督（Semantic Genesis）<br/>三方对抗框架的无监督文档二值化（UDBNET）<br/>基于层次嵌入的消费预测（Face‑to‑Purchase） |
| 8 | **新兴应用场景** | 实时性、跨模态传感、灾害响应 | 社交媒体图像水位预测（DeepFlood）<br/>多传感器无人机检测（Visible+Thermal+Acoustic）<br/>姿态‑RGBD 生成（Pose2RGBD） |

> **总体趋势**：在 **数据稀缺** 与 **边缘部署** 双重压力下，研究者倾向于 **弱监督 / 半监督**、**跨模态信息最大化** 与 **模型压缩/安全推理** 的组合方案；同时，对 **对抗鲁棒性** 与 **多任务协同学习** 的关注逐渐升温。

---

## Ⅱ. 代表性工作细览（按方向划分）

### 1. 多模态融合 & 半监督学习  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|----------|-------------|
| **8** | **TCGM: An Information-Theoretic Framework for Semi‑Supervised Multi‑Modality Learning** | 首个利用 **Total Correlation Gain Maximization** 的信息论框架，理论上保证可恢复 **贝叶斯分类器**。 | 同时最大化跨模态 TC，利用少量标注点实现联合分类；给出完整的 **Bayesian 等价类** 分析。 | 在新闻分类、情感识别、疾病预测等三类多模态任务上均取得 **SOTA**。 |
| **9** | **DeepMSRF: A novel Deep Multimodal Speaker Recognition framework with Feature selection** | 将 **音频** 与 **人脸图像** 双流 VGGNet 融合，实现说话人 **性别+身份** 双层识别。 | 两流特征经 **特征选择模块** 融合，显著提升单模态基准 **≥3%** 精度。 | 使用 **VoxCeleb2 + VGGFace2** 融合数据集。 |
| **51** | **COBE: Contextualized Object Embeddings from Narrated Instructional Video** | 通过 **自动转录的口述** 为对象学习 **上下文嵌入**，解决长期稀疏标注难题。 | 采用 **语言语义结构** 引导视觉检测器预测 **上下文化词向量**，实现 **few‑shot / zero‑shot** 检测。 | 在真实教学视频上验证，显著提升少样本学习性能。 |

> **共同点**：都在 **“少标注 + 多模态”** 组合上作探索，使用 **教师‑学生**、**信息论** 或 **语言驱动** 的方式让模型从“弱信号”中提取最大信息。

### 2. 3D 人脸 / 场景重建与深度估计  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|----------|-------------|
| **2** | **JNR: Joint‑based Neural Rig Representation for Compact 3D Face Modeling** | 用 **关节（joint）‑based rig** 替代传统 **blendshape**，实现 **10‑20×** 参数压缩，仍匹配 **FLAME / FaceWarehouse**。 | 通过 **皮肤权重生成对抗网络** 学习紧凑的 **skin‑ning** 权重，仅用 **<100** 3D 扫描即可训练。 | 在 **高质量 3D 扫描、噪声深度图、RGB 图像** 上对齐实验。 |
| **14** | **Topology‑Change‑Aware Volumetric Fusion for Dynamic Scene Reconstruction** | 引入 **非流形体素网格 (Non‑Manifold Volumetric Grid)**，支持 **拓扑变化** 的 4D 重建。 | 在 TSDF 与 EDG 中加入 **单元拆分/复制** 机制，使网格连通性可动态更新。 | 与最新方法对比，重建 **拓扑改变** 场景表现显著提升。 |
| **22** | **360° Depth Estimation from Multiple Fisheye Images with Origami Crown Representation of Icosahedron** | 提出 **CrownConv**——基于 **二十面体**（icosahedron）展开的 **Origami Crown** 结构，用于 **全景深度估计**。 | 通过 **球面扫荡** 在二十面体上生成代价体积，3D CrownConv 对 **相机外参** 鲁棒。 | 四路鱼眼输入 **≤1 s** 完成深度预测，适用于机器人。 |
| **31** | **Pose2RGBD: Generating Depth and RGB images from absolute positions** | 直接学习 **Pose → RGBD** 的映射，构成 **隐式神经渲染**，无需显式网格/点云。 | 两套数据集：**合成全光真值** 与 **无人机 GPS+视频** 实际采集；提供 **完全无监督** 的数据生成方案。 | 代码与数据已公开。 |

> **共同点**：**结构先验**（人脸 rig、体素网格）与 **多视角/多模态**（鱼眼 + 深度、姿态 + RGB）相结合，以 **极低参数** 或 **无监督** 的方式完成 **高质量三维重建**，凸显了 **边缘设备** 与 **实时性** 的需求。

### 3. 轻量化、量化与安全推理  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|----------|-------------|
| **23** | **AQD: Towards Accurate Fully‑Quantized Object Detection** | 实现 **全层 2‑bit/低位宽** 量化的目标检测，无需浮点运算。 | 对 **卷积、BN、skip‑connection** 全面整数化；在 **RetinaNet / FCOS** 上验证。 | 在 **MS‑COCO** 上保持或超过 FP32 基准。 |
| **15** | **BUNET: Blind Medical Image Segmentation Based on Secure UNET** | 首个基于 **同态加密 + 乱码电路** 的 **隐私保护 UNet**，实现安全分割。 | 通过 **GC‑加速搜索** 大幅降低激活函数的加密开销，推理速度提升 **14×**，精度几乎不受影响。 | 在医学分割基准上验证。 |
| **26** | **REPrune: Filter Pruning via Representative Election** | 用 **聚类选代表** 替代传统 **norm‑based** 剪枝，提升压缩效率。 | 只保留每类最具代表性的过滤器，兼顾 **压缩率** 与 **精度恢复速度**。 | 在 **ResNet‑110/CIFAR‑10** 与 **ResNet‑18/ImageNet** 上显著降低 FLOPs。 |
| **30** | **Improving Face Recognition by Clustering Unlabeled Faces in the Wild** | 通过 **极值理论** 进行 **身份分离**，解决大规模无标签人脸的 **标签噪声**。 | 基于 **OOD 检测** 将同一身份的样本聚为一簇，并在 **cosine loss** 中加入 **不确定性调制**。 | 在 **IJB‑A** 上提升 **11.6%** 验证精度。 |

> **共同点**：在 **资源受限**（移动端、边缘）或 **隐私敏感**（医疗）场景，研究者通过 **位宽量化、结构化剪枝、密码学保护** 等硬件友好手段，大幅降低计算/存储成本，且大多数工作在 **公开基准** 上保持或提升精度，展示了 **可部署的视觉 AI** 正快速成熟。

### 4. 对抗攻击与鲁棒性  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|----------|-------------|
| **4** | **Patch‑wise Attack for Fooling Deep Neural Network** | 提出 **Patch‑wise 迭代** 黑盒攻击，将噪声从像素层升至 **块（patch）** 级别，提高 **迁移性**。 | 引入 **放大因子** 与 **投影核** 将超出 $\epsilon$ 的梯度分配到相邻区域，可与任意梯度攻击结合。 | 在 **防御模型** 上提升成功率 **9.2%**，在普通模型上 **3.7%**。 |
| **39** | **Pasadena: Perceptually Aware and Stealthy Adversarial Denoise Attack** | 首次将 **图像去噪** 与 **对抗攻击** 融合，生成 **视觉更佳且具攻击性的去噪核**。 | 将攻击建模为 **核预测**，并通过 **感知区域定位** 强化语义相关区域的攻击力度。 | 在 **NeurIPS‑17** 与 **ImageNet** 对抗赛上实现高成功率与转移性。 |
| **45** | **Multitask Learning Strengthens Adversarial Robustness** | 理论 & 实验表明 **任务数量** 与 **鲁棒性** 成正相关，更多任务的模型更难被单任务攻击。 | 通过 **多任务共享特征** 增强梯度冲突，使对抗扰动难以同时影响所有任务。 | 在两个数据集上验证，攻击难度随任务数线性提升。 |

> **共同点**：从 **攻击手段**（Patch, Kernel）到 **防御思路**（多任务共享），研究者正从 **攻击-防御对抗** 的完整闭环出发，探索 **视觉质量保留** 与 **安全性** 的平衡。

### 5. 少样本 / 元学习 & 自监督  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|----------|
