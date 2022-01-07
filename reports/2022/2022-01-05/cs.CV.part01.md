# 2022-01-05 · cs.CV · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑01‑05 cs.CV 研究动态报告**  

**全文概览**  
本日 arXiv cs.CV 版块共收录 30 篇论文，涉及 **自监督与零样本学习、模型鲁棒性、室内/多视角定位、注意力/Transformer 加速、计算资源感知、数据不平衡与异常检测、多模态分割、手语交互、应急无人机视觉、点云处理、跨文化图像迁移、图像生成与匹配、表格解析、身份识别与生物特征、生成模型诊断、以及自动化评测** 等十余个子方向。下面按主题划分，详细梳理每篇工作的核心贡献、技术要点、实验设置以及可能的影响。

---

## 1. 自监督 与 零样本学习（Zero‑Shot Learning）  

### 1.1 主题热点  
- **自监督预训练** 已成为提升视觉模型通用性的主流手段。  
- **零样本学习** 侧重在没有目标类图像的情况下完成识别，常借助语义描述或生成式特征合成。  

### 1.2 代表性工作  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Self‑Supervised Approach to Addressing Zero‑Shot Learning Problem** | 首次在**昆虫学（bumblebee）**上使用 **Siamese 网络 + 对比损失** 进行自监督学习，以区分极其相似的物种。 | - 采用 **相似/不相似对** 作为预文本任务，学习将同种嵌入拉近、异种嵌入拉远。<br>- 通过 **zero‑shot** 测试评估，取得 **61% F1**，比基线提升 **11%**。 | 采用专门采集的蜂类图像，零样本实例为未见物种。 |
| **[25] Learning Semantic Ambiguities for Zero‑Shot Learning** | 为 **条件生成式 ZSL** 引入 **语义正则化**，在仅使用类原型的情况下生成区分度更强的特征。 | - 在任何 **conditional generative ZSL** 框架上可直接挂载的正则化项。<br>- 仅利用 **semantic class prototypes**，不需要额外属性或描述。 | 在四个公开 ZSL/GZSL 数据集（包括 inductive / transductive）上，与最新方法持平或超越。 |

### 1.3 趋势与洞察  
- **自监督任务的设计正从“显而易见的相似/不相似”转向** 细粒度、生物学上难以区分的对比，例如昆虫种类。  
- **生成式零样本框架正向语义正则化靠拢**，表明纯语义信息仍是驱动跨类泛化的关键。  

---

## 2. 模型鲁棒性 与 对抗攻击防御  

### 2.1 主题热点  
- 对 **细微扰动（Adversarial Perturbation）** 的敏感性仍是深度视觉模型的主要短板。  
- 近期研究倾向 **在推理前对输入进行恢复**，而非直接强化网络本身。  

### 2.2 代表性工作  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **[2] Corrupting Data to Remove Deceptive Perturbation** | 提出 **先对图像进行强侵扰再恢复** 的两步流程，使用 **SARGAN**（基于 GAN 的去噪网络）去除对抗噪声。 | - 通过显著的“损坏”操作（如噪声、模糊）把对抗扰动“隐藏”。<br>- 使用 **SARGAN** 进行端到端恢复，恢复后再送入原始分类器。 | 在常见对抗攻击数据集上验证，恢复后分类精度显著提升（具体数值未披露）。 |
| **[27] On the Real‑World Adversarial Robustness of Real‑Time Semantic Segmentation Models for Autonomous Driving** | 大规模评估 **实时语义分割模型** 在 **数字、模拟、实物对抗贴片** 下的鲁棒性，并提出改进的 **Loss** 与 **攻击策略**。 | - 设计 **新型对抗贴片 loss** 提升攻击强度。<br>- 基于 **Expectation Over Transformation (EOT)** 优化贴片放置，提升物理世界攻击成功率。<br>- 提出 **实时检测对抗贴片的改进方案**。 | 在 Cityscapes、BDD100K 等公开自动驾驶数据集上进行实车实验，发现攻击影响局限在贴片邻近区域。 |

### 2.3 趋势与洞察  
- **“先破坏后恢复”** 的思路为对抗防御提供了新的思路，尤其在系统已有的 **自然训练模型** 上可直接叠加。  
- 对 **实时语义分割** 的对抗评估表明 **空间鲁棒性**（攻击影响局部化）仍有提升空间，暗示后处理检测与局部校正是后续重点方向。  

---

## 3. 室内定位、深度估计 与 3D 人体/场景重建  

### 3.1 主题热点  
- **图像‑驱动的 6‑DoF 定位** 正在向 **几何约束 + 深度学习** 融合方向发展。  
- **多视图立体（MVS）** 与 **NeRF** 体系在 **子像素深度** 与 **表面对齐** 上不断突破。  

### 3.2 代表性工作  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **[3] Fusing Convolutional Neural Network and Geometric Constraint for Image‑based Indoor Localization** | 将 **CNN** 与 **几何约束** 融合，实现在 **小数据量** 环境下的高精度定位。 | - **Siamese** 网络学习图像描述子，检索相似训练图像。<br>- 使用 **几何约束**（相对姿态）进行局部几何定位。<br>- 引入 **概率运动模型**（匀速假设）融合两种位姿估计。 | 在仿真和真实室内数据集上，定位误差显著低于仅 CNN 方法。 |
| **[10] Rethinking Depth Estimation for Multi‑View Stereo: A Unified Representation** | 提出 **“Unification”** 表征，将 **回归** 与 **分类** 的优点统一，实现 **子像素深度预测** 与 **成本体约束** 双赢。 | - 设计 **Unified Focal Loss** 解决样本不均衡。<br>- 构建 **UniMVSNet**（粗到细的双尺度框架）。 | 在 **DTU** 与 **Tanks & Temples** 基准上排名第一，显示出强泛化性。 |
| **[20] Surface‑Aligned Neural Radiance Fields for Controllable 3D Human Synthesis** | 在 **NeRF** 基础上将场景表示 **绑定到网格表面点**，提供 **姿态/服装** 可控的 3D 人体合成。 | - 使用 **网格表面 + 最近点投影**（带改进的顶点法线）避免 **最近点映射歧义**。<br>- 支持 **形状、服装** 的显式控制。 | 在 **ZJU‑MoCap**、**Human3.6M** 数据集上实现更佳的 novel‑view / novel‑pose 合成质量。 |

### 3.3 趋势与洞察  
- **几何信息的显式引入**（如运动模型、代价体约束）已被证实能够在 **数据稀缺** 场景中提升定位/深度精度。  
- **NeRF 与表面对齐的混合** 让隐式表示更易控制，预示着 **可编辑 3D 内容生成** 将进一步渗透到 AR/VR 与数字孪生领域。  

---

## 4. 注意力机制、Transformer 与高效自注意力  

### 4.1 主题热点  
- **自注意力** 在视觉任务中展示强大长程建模能力，但 **计算成本** 与 **张量结构破坏** 成为瓶颈。  
- **视觉 Transformer (ViT)** 通过 **大窗口注意力** 与 **金字塔池化** 兼顾 **多尺度** 与 **效率**。  

### 4.2 代表性工作  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **[4] Synthesizer Based Efficient Self‑Attention for Vision Tasks** | 提出 **Synthesizing Tensor Transformations (STT)**，直接在 **tensor 形式** 上进行注意力加权，**无需 Q‑K‑V 点积**。 | - **Tensor 变换** 学习合成注意力权重。<br>- 保持 **特征图内部结构**，避免 reshape 带来的信息破坏。 | 在 **图像分类** 与 **图像字幕生成** 两项任务上，性能与传统自注意力相当且更稳健。 |
| **[16] Lawin Transformer: Improving Semantic Segmentation Transformer with Multi‑Scale Representations via Large Window Attention** | 在 **ViT** 中引入 **Large Window Attention** 与 **Spatial Pyramid Pooling (LawinASPP)**，实现 **多尺度感受野** 与 **计算高效** 的语义分割。 | - 调整 **查询‑上下文比例**，使每个局部窗口能跨更大范围感知。<br>- **LawinASPP** 将大窗口注意力与金字塔池化解耦。 | 在 **Cityscapes, ADE20K, COCO‑Stuff** 上取得 **SOTA**（Cityscapes 84.4% mIoU），且显著提升推理效率。 |

### 4.3 趋势与洞察  
- **摆脱点积的注意力**（如 STT）正在探索 **张量原生操作**，有望在 **高分辨率** 场景中保持细粒度特征。  
- **大窗口注意力 + 金字塔** 的组合有效解决 **Transformer 对多尺度场景的感受野不足**，为 **实时分割** 奠定基础。  

---

## 5. 计算资源感知、模型压缩 与 高效推理  

### 5.1 主题热点  
- 随着 **移动端、边缘设备** 的普及，**降低计算/数据消耗** 成为重要研究方向。  
- 关注 **模型压缩对公平性**、**多摄像头系统协同**、**目标检测框架改进** 等实际应用场景。  

### 5.2 代表性工作  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **[5] Problem‑dependent attention and effort in neural networks with applications to image resolution and model selection** | 两种 **ensemble‑based策略**：① 低分辨率‑高置信度过滤，② 简单模型‑高置信度过滤，显著降低 **数据使用** 与 **计算成本**。 | - 在 **低分辨率像素化** 图像上先做快速推断，置信度低时才使用 **全分辨率**。<br>- 通过 **模型置信度** 决定是否调用更复杂模型。 | 在 **MNIST, KMNIST, FashionMNIST, SVHN, ImageNet, ImageNet‑V2** 上实现 **61%–86%** 计算/数据削减，精度降幅 <5%。 |
| **[19] Evaluation of Thermal Imaging on Embedded GPU Platforms for Application in Vehicular Assistance Systems** | 将 **YOLO‑v5** 系列在 **低功耗 Edge GPU（Jetson Nano / Xavier NX）** 上进行 **TensorRT** 优化，实现 **实时**（11–60 FPS）热成像目标检测。 | - 收集 **35k+ 帧** 的 **LWIR** 数据（多天气、多场景）。<br>- 使用 **SGD** 训练四种公开数据集 + 自建热图数据。<br>- **TensorRT** 加速推理，提升 3.5×FPS。 | 在 **Jetson Nano** 达 11 FPS，在 **Xavier NX** 达 60 FPS，满足车载实时性需求。 |
| **[23] The Effect of Model Compression on Fairness in Facial Expression Recognition** | 系统性评估 **模型压缩（剪枝、量化）** 对 **表情识别公平性** 的影响，发现 **不同数据集** 表现差异显著。 | - 在 **CK+DB** 与 **RAF‑DB** 上分别进行 **剪枝、量化** 实验。<br>- 衡量 **模型体积、整体精度、性别/种族/年龄偏差**。 | 在 **RAF‑DB** 上压缩未放大偏差；在 **CK+DB** 上压缩导致 **性别偏差放大**。 |
| **[28] Multi‑Grid Redundant Bounding Box Annotation for Accurate Object Detection** | 提出 **多网格标注**（每目标对应多个网格）及 **离线 copy‑paste 增强**，显著提升 **YOLOv3** 边界框拟合精度。 | - 通过 **数学模型** 为每目标分配 **冗余网格**，降低单网格定位误差。<br>- 在训练阶段使用 **copy‑paste** 增强样本多样性。 | 与其他 SOTA 检测器对比，指标提升显著（具体数值未披露）。 |

### 5.3 趋势与洞察  
- **自适应分辨率/模型选择** 已成功在大规模数据集（ImageNet）上实现 **大幅算力削减**，说明 **动态推理** 在实际部署中具有可行性。  
- **模型压缩对公平性的影响** 非一致，提示在 **安全关键或社会敏感** 应用中，压缩前需进行 **公平性审计**。  
- **边缘GPU（Jetson）** 与 **TensorRT** 的结合展示了 **热成像** 在车载辅助系统的 **实用化** 潜力。  

---

## 6. 数据不平衡、异常检测 与 医学分割  

### 6.1 主题热点  
- **不平衡数据** 是异常检测、医学分割等任务的普遍难点，尤其 **少数类**（异常/小器官）样本稀缺。  
- **自适应损失** 与 **特征扩张** 被用于提升模型对少数类的区分能力。  

### 6.2 代表性工作  

| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------
