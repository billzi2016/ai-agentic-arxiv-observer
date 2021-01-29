# 2021-01-28 · cs.CV · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑01‑28 cs.CV 每日研究动态报告**  
（共 19 篇论文，覆盖目标检测、视觉 Transformer、少样本学习、语义分割、三维点云、隐私保护、跨模态生成、图匹配、域适应、跟踪、CNN 位置编码以及遥感城市活力预测等热点方向）

---

## Ⅰ. 目标检测与检测流程的简化

### 1. 关键共性
- **去除传统后处理**：多篇工作尝试在 **端到端** 框架中摆脱 **NMS（Non‑Maximum Suppression）**，直接让网络输出唯一的正样本，从而降低推理复杂度并提升速度。  
- **单样本选择机制**：通过 **one‑to‑one** 或 **one‑to‑many 与 one‑to‑one 交叉标签** 的方式，让网络自行决定每个目标对应的唯一预测框。  
- **引入新型回归损失**：针对**旋转框**的几何不连续性，使用 **Gaussian Wasserstein Distance (GWD)** 替代传统 IoU 损失，以实现平滑可导且对小目标仍有效的学习。

### 2. 代表性工作

| 论文 | 方法亮点 | 任务/数据集 | 实验结果 |
|------|----------|--------------|----------|
| **Object Detection Made Simpler by Eliminating Heuristic NMS** (①) | 在 **FCOS** 基础上添加 **Compact PSS head**，通过 **stop‑gradient** 处理 **one‑to‑many / one‑to‑one** 标签冲突，实现 **NMS‑free** 检测。 | COCO（目标检测） | 检测精度 ≥ FCOS baseline，且推理速度几乎不变。 |
| **Augmenting Proposals by the Detector Itself** (②) | 提出 **APDI** 训练流程，利用已训练的检测器产生更高质量的 **RoI proposals**，进而可将 **IoU head** 并入 **RoI box head**，且无需额外超参数。 | COCO，使用 **Faster RCNN**、**Cascade RCNN** 等骨干 | 在 Faster RCNN 上提升 **AP ≥ 2.7**，对高级 RPN（如 **GA‑RPN**、**Cascade RPN**）同样带来增益。 |
| **Rethinking Rotated Object Detection with Gaussian Wasserstein Distance Loss** (⑧) | 将旋转框映射为 **2‑D Gaussian**，采用 **GWD** 作为回归 loss，克服传统 R‑IoU 的 **边界不连续** 与 **方形‑等价** 问题；即使两框不相交也能提供梯度。 | 五个公开旋转检测数据集（包括小目标） | 与现有最先进的旋转检测器相比，在各数据集上均取得显著提升；代码已开源。 |

### 3. 趋势点评
- **端到端学习取代手工后处理** 正在成为主流，尤其在对实时性要求高的自动驾驶、视频监控等场景。  
- 通过 **网络内部的单样本选择**（如 PSS head）和 **几何度量学习**（如 GWD），可以在保持或提升精度的同时显著简化系统流水线。

---

## Ⅱ. 视觉 Transformer 与网络结构搜索

### 1. 共同议题
- **从语言模型迁移到视觉**：Vision Transformer（ViT）在大规模数据上表现优异，但 **从零开始在中等规模数据（如 ImageNet）训练** 时仍不如 CNN。  
- **结构与 token 化的改进**：通过 **局部特征聚合**、**深窄网络** 等手段提高样本效率。  
- **NAS（Neural Architecture Search）** 领域出现 **无需真实标签** 的新思路，验证了 **网络收敛速度本身** 可以作为搜索信号。

### 2. 代表性工作

| 论文 | 创新点 | 任务/数据集 | 实验亮点 |
|------|--------|------------|----------|
| **Tokens-to-Token ViT: Training Vision Transformers from Scratch on ImageNet** (⑨) | - **T2T‑Transformation**：递归把相邻 Tokens 合并，保留局部结构；<br>- **深‑窄** 主干设计 inspired by CNN，提升特征表达效率。 | ImageNet（从零训练） | 参数/MAC 降 50%，Top‑1 **83.3%**（与 ResNet‑50 大小相当），在不使用大规模预训练的前提下超过大多数 CNN。 |
| **Neural Architecture Search with Random Labels** (④) | 提出 **RLNAS**：先用 **随机标签** 训练 SuperNet，再挑选 **权重变化最大的子网**（即易收敛子网）。基于 **收敛难易假设**，不依赖真实标签。 | NAS‑Bench‑201、ImageNet；搜索空间包括 **DARTS‑like** 与 **MobileNet‑like** | 在多个基准上表现可比甚至优于 **PC‑DARTS、Single Path One‑Shot** 等有标签 NAS 方法，证明 “标签信息” 并非唯一搜索信号。 |

### 3. 趋势点评
- **局部信息的 token 化** 与 **结构紧凑化** 将进一步缩小 ViT 与 CNN 之间的性能差距，尤其在 **资源受限** 场景（移动端、嵌入式）更具吸引力。  
- **标签‑无关 NAS** 打开了 **低成本、快速搜索** 的可能性，为 **跨领域迁移**（如医学影像、遥感）提供了新工具。

---

## Ⅲ. 少样本（Few‑Shot）学习与可解释的组合表征

| 论文 | 方法概览 | 关键创新 | 实验与效果 |
|------|----------|----------|------------|
| **CORL: Compositional Representation Learning for Few‑Shot Classification** (⑥) | 在 **meta‑learning** 期间学习 **组件字典** 与 **空间激活图**，所有训练类共享这些字典；测试时利用组件组合与注意力机制快速适配新类。 | - 将 **人类对物体的组合认知** 形式化为可学习的字典；<br>- 引入 **组件激活图** 捕获空间布局。 | 在 **miniImageNet、tieredImageNet、CIFAR‑FS、FC100** 四个 benchmark 均达到与最先进方法可比的精度，并提供可解释的组件可视化。 |

### 趋势点评
- **显式组合表征** 正在成为提升少样本学习可解释性与迁移效率的有力手段。  
- 与 **自监督、对比学习** 的融合有望进一步提升跨域少样本泛化能力。

---

## Ⅳ. 语义分割中的跨图像像素对比

| 论文 | 方法核心 | 与现有框架的关系 | 实验规模 |
|------|----------|------------------|----------|
| **Exploring Cross‑Image Pixel Contrast for Semantic Segmentation** (⑦) | 将 **像素级对比学习** 引入全监督语义分割：同类像素在不同图像间拉近，异类像素拉远。 | 作为 **plug‑and‑play** 插件，可直接加入 **DeepLabV3、HRNet、OCR** 等模型，**不增加测试时开销**。 | 在 **Cityscapes、PASCAL‑Context、COCO‑Stuff、CamVid** 上均带来 **显著 mIoU 提升**。 |

### 趋势点评
- 传统分割只关注 **单图像内部上下文**，而 **跨图像像素对齐** 能更好捕捉全局语义分布，未来可能与 **自监督预训练**、**多尺度融合** 深度结合。

---

## Ⅴ. 三维点云与 LiDAR 感知

| 论文 | 任务 | 方法要点 | 数据集 | 结果 |
|------|------|----------|--------|------|
| **PIG‑Net: Inception based Deep Learning Architecture for 3D Point Cloud Segmentation** (⑩) | 点云分割 | 使用 **Inception** 模块提取局部特征，随后 **feature‑transform** 对齐，**global average pooling** 聚合全局信息，再经卷积层输出分割。 | **ShapeNet、PartNet** | 在两大基准上均优于同类结构，且通过 **ablation** 证明每个模块的贡献。 |
| **Deep 3D LiDAR Odometry (D3DLO)** (⑰) | LiDAR 位姿估计（里程计） | 端到端 **point‑cloud → 6‑DOF pose** 网络；使用 **plane point extraction** 减小输入规模；参数量仅 **DeepCLR** 的 **3.56%**。 | **KITTI** | 与 DeepCLR 相当的定位误差，同时显著降低模型体积。 |

### 趋势点评
- **轻量化点云网络** 与 **端到端学习** 的组合正在快速提升在 **自动驾驶** 与 **机器人** 中的实用性。  
- **Inception‑style 局部特征聚合** 与 **平面抽取** 成为提升精度/效率的常用手段。

---

## Ⅵ. 隐私保护下的 CNN 计算加速

| 论文 | 传统瓶颈 | 提出方案 | 成果 |
|------|----------|----------|------|
| **Reducing ReLU Count for Privacy‑Preserving CNN Speedup** (⑤) | 在 **Secure Multi‑Party Computation / Homomorphic Encryption** 中，**ReLU** 的逐像素非线性是通信开销的主要来源。 | **共享 ReLU 判定**：将一组激活共享同一 ReLU 判断（不同 grouping 与判定策略均实验）。 | 在多个数据集上 **ReLU 次数降低至千分之一** 级别，通信带宽下降 **>50%**，而分类精度基本保持。 |

### 趋势点评
- **操作级别的结构重构**（如 ReLU 共享）为 **隐私保护机器学习** 提供了新的 **系统层** 优化思路，可与已有密码学工具无缝结合。

---

## Ⅶ. 跨模态生成：文档→幻灯片、视频→文本、可玩视频

### 1. 文档到幻灯片

| 论文 | 任务 | 方法 | 数据集 |
|------|------|------|--------|
| **DOC2PPT: Automatic Presentation Slides Generation from Scientific Documents** (③) | 将学术文档自动转化为 **演示幻灯片** | **层次化 Seq2Seq**；利用文档结构引导 **段落‑摘要‑关键图像** 抽取；加入 **paraphrasing** 与 **layout prediction** 子模块。 | 约 **6K** 对 **文档‑幻灯片** 配对数据 | 在多个指标上超越强基线，生成的幻灯片拥有丰富内容与匹配图像。 |

### 2. 视频＋多模态 → 文本

| 论文 | 输入 | 关键技术 | 亮点 |
|------|------|----------|------|
| **VX2TEXT: End‑to‑End Learning of Video‑Based Text Generation From Multimodal Inputs** (⑫) | 视频 + 任意 **text / speech / audio** | 将每种模态 **tokenize** 为语言嵌入 → **Transformer encoder** 融合 → **autoregressive decoder** 生成文本 | 单一架构兼容 **视频字幕、视频问答、视听对话** 三任务，整体性能 **显著领先** SOTA。 |
| **Playable Video Generation** (⑯) | 未标注视频 | **自监督** 编码‑解码框架；**动作标签** 作为隐向量瓶颈；主要损失为 **重构**，驱动网络学习 **离散动作空间**。 | 多种环境视频 | 能在 **用户指定动作** 下生成连贯视频，展示了 **可交互生成** 的可能性。 |

### 3. 趋势点评
- **统一语言空间的跨模态融合**（如 **VX2TEXT**）正逐步取代传统的 **跨模态注意力/融合模块**，实现 **“一体化”** 端到端训练。  
- **文档自动化** 与 **可玩视频** 表明 **生成模型** 正从纯粹的文字或图像扩展到 **复杂多模态交互**，为教育、媒体制作提供新工具。

---

## Ⅷ. 图匹配与优化

| 论文 | 方法 | 贡献 | 实验 |
|------|------|------|------|
| **Fusion Moves for Graph Matching** (⑬) | 将 **fusion moves**（多标签离散 MRFS 中的高效合并策略）引入 **图匹配（quadratic assignment）**；结合最新的 **dual 方法**（如 **IPFP, SMAC** 等） | 在 **速度** 与 **解的质量** 上显著优于单一对策；在多种公开图匹配基准上创下 **新 SOTA**。 | 大规模视觉与生物成像匹配数据集 | 证明了 **融合技术** 在组合优化任务中的普适性。 |

### 趋势点评
- **跨任务的算法迁移**（如 fusion moves 从 MRF 到图匹配）展示了 **离散优化** 的通用框架潜力，可能进一步促进 **结构化预测**（如姿态估计、配准等）领域的突破。

---

## Ⅸ. 域适应中的拓扑正则化

| 论文 | 核心思路 | 实验 |
|------|----------|------|
| **Domain Adaptation by Topology Regularization** (⑭) | 在 **Domain‑Adversarial CNN** 中加入 **persistent homology**（持久同调）特征；对 **持久度（persistence）** 与 **特征寿命（lifetime）** 进行正则化，使源、目标数据的 **拓扑结构** 对齐。 | 在多个 DA 基准上验证：仅对齐持久度不足，需结合 **寿命信息** 才能提升迁移性能。 |

### 趋势点评
- **拓扑数据分析（TDA）** 与 **深度学习** 的结合为 **分布对齐** 提供了全局几何视角，未来可与 **对抗学习**、**信息瓶颈** 等方法进一步融合。

---

## Ⅹ. 多目标跟踪与外观模型

| 论文 | 创新点 | 数据集 | 成果 |
|------|--------|--------|------|
| **Discriminative Appearance Modeling with Multi‑track Pooling for Real‑time Multi‑object Tracking** (⑮) | **Multi‑track pooling**：在记忆更新时一次性考虑所有目标的外观，生成更具区分性的特征；配套 **hard‑track episode** 训练策略。 | 主流 MOT 基准（如 MOT16、MOT17） | 采用 **贪心关联** 即可实现 **实时**（>30FPS）且 **SOTA** 的跟踪精度。 |

### 趋势点评
- 通过 **全局视角** 对所有轨迹进行联合特征更新，显著提升了对 **相似外观目标** 的区分度，为 **边缘计算** 场景提供了 **轻量且准确** 的解决方案。

---

## Ⅺ. CNN 中的位置信息

| 论文 | 研究问题 | 关键发现 | 实验 |
|------|----------|----------|------|
| **Position, Padding and Predictions: A Deeper Look at Position Information in CNNs** (⑱) | 探索 **卷积网络内部是否编码绝对位置信息**，以及 **padding** 对此的影响。 | - **Zero
