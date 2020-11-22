# 2020-11-20 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑11‑20 cs.CV 每日研究动态报告**  
（共 38 篇论文）

---

## 一、当日热点方向概览  

| 热点方向 | 主要关注点 | 代表性工作（本日） |
|----------|------------|-------------------|
| **模型效率与压缩** | 训练/推理成本削减、混合精度、结构化剪枝、NAS、抗混叠 | ClickTrain、Efficient Conditional Pre‑training、Large‑Scale NAS with Polyharmonic Splines、An Effective Anti‑Aliasing Approach for ResNets、HAWQV3 |
| **视频理解与合成** | 帧预测、时空特征聚合、对象中心表示、全景/360° 视频、注意力引导 | ConvTransformer、TM‑VoD、Learning Object‑Centric Video Models, Contrasting Sets、SalSum、ATSal、3D Attention for Table‑Tennis Strokes |
| **自监督 / 无监督表征学习** | 对比学习、信息论约束、伪标签、无标注生成 | SimSiam、Shuffle and Learn、SLADE、Born Identity Network、Intrinsic Image Decomposition using Paradigms |
| **医学影像与生物信息** | 部分标注、多器官/肿瘤分割、弱信号、众包标注 | DoDNet、OWPSNet、Recovering the Imperfect (Cell Segmentation)、Crowdsourcing Airway Annotations |
| **鲁棒性与跨域泛化** | OOD（out‑of‑distribution）评估、不确定性建模、弱监督 | Assessing out‑of‑domain generalization for robust building damage detection、Consistency‑Aware Graph Network、Open‑Vocabulary Object Detection、Probabilistic Object Detection Review |
| **高效硬件实现** | 端侧推理、低功耗量化、移动端深度学习 | MobileDepth、On‑Device Text Image Super‑Resolution、HAWQV3、Efficient Conditional Pre‑training |
| **其他新兴应用** | HDR 快照、结构光束恢复、情绪/健康评估、体育玩家检测 | Deep Snapshot HDR、RidgeSfM、DeepPhaseCut、Combining Deep Transfer Learning with Signal‑image Encoding、Self‑Supervised Small Soccer Player Detection、3D Attention for Table‑Tennis Strokes |

---

## 二、代表性工作细读  

### 1. 模型效率与压缩  

#### 1.1 ClickTrain  
- **核心贡献**：提出 **ClickTrain**，一种在 **CNN** 训练阶段即可完成细粒度、保持结构的剪枝方法。  
- **技术要点**：  
  - **Pattern‑based pruning**：通过 **accurate weight importance estimation** 与 **dynamic pattern generation/selection** 实现层内模式化稀疏。  
  - **编译器助力的计算优化**：在训练循环中直接生成可部署的稀疏模型，无需额外的后处理。  
- **实验与效果**：在常见数据集（如 ImageNet、CIFAR‑10）上，压缩率与精度均优于同类 **pruning‑during‑training** 方法，端到端训练时间缩减 **最高 2.3×**。  
- **意义**：解决了“模型压缩仅在推理阶段有效” 的局限，为资源受限场景的 **训练‑部署一体化** 提供新思路。

#### 1.2 Efficient Conditional Pre‑training  
- **核心贡献**：在大规模预训练阶段通过 **数据子集过滤** 与 **低分辨率训练** 大幅降低算力需求。  
- **技术要点**：  
  - 设计 **过滤器**（基于类别分布、图像质量等）挑选与目标任务更相关的 ImageNet 子集。  
  - 降低分辨率（如 224 → 112）进行 **监督/无监督** 预训练，随后在全分辨率上微调。  
- **实验**：在 7 个下游任务（包括目标检测、语义分割）上，成本降低 **约 2‑3 倍**，精度仍有 **1‑3%** 的提升。  
- **意义**：提供了 **成本‑效益平衡** 的预训练范式，可直接迁移到其他视觉任务。

#### 1.3 Large Scale Neural Architecture Search with Polyharmonic Splines  
- **核心贡献**：首次在 **ImageNet‑22K**（14 M 图像、21 842 类）上直接进行 **NAS**，使用 **polyharmonic spline** 作为搜索代理函数，避免传统的代理子集。  
- **技术要点**：  
  - 采用 **polyharmonic spline** 对候选架构的性能进行平滑插值预测，支持 **大规模不平衡数据**。  
  - 在 **ResNet / Big‑Little Net‑ResNeXt** 搜索空间中直接搜索，得到的模型在 **top‑1 40.03%**，比前沿方法提升 **3.13%**。  
- **意义**：突破了“NAS 必须依赖小规模代理集” 的限制，为 **大规模、真实分布** 的网络搜索提供可行路径。

#### 1.4 An Effective Anti‑Aliasing Approach for Residual Networks  
- **核心贡献**：在 **ResNet** 等主流网络的关键位置加入 **非可训练的模糊滤波器** 与 **平滑激活函数**，显式抑制 **频率混叠**。  
- **实验**：在 **ImageNet‑C**（自然扰动）以及 **Meta‑Dataset**（few‑shot）上，未增加可训练参数的情况下显著提升 **OOD** 与 **few‑shot** 性能。  
- **意义**：通过 **频域先验** 改善网络的 **泛化能力**，为对抗分布漂移提供新思路。

#### 1.5 HAWQV3 – Dyadic Neural Network Quantization  
- **核心贡献**：提出 **整数‑only混合精度量化** 框架，所有运算仅使用整数乘/加/位移，消除浮点‑整数来回转换的开销。  
- **技术要点**：  
  - 将 **位宽分配** 表述为 **整数线性规划**，在 **模型扰动** 与 **内存/延迟** 之间做全局优化。  
  - 在 **TVM** 中实现 4‑bit/8‑bit 混合精度，针对 **ResNet‑50** 在 T4 GPU 上实现 **1.45×** 加速。  
- **实验**：INT8 量化后精度 **77.58%**（比前沿整数‑only模型高 **2.68%**），混合 INT4/8 仍保持 **76.73%**。  
- **意义**：为 **边缘设备** 上的高效推理提供 **硬件感知** 的量化方案。

### 2. 视频理解、合成与预测  

| 论文 | 任务 | 方法亮点 | 数据集 & 结果 |
|------|------|----------|---------------|
| **ConvTransformer** | 视频帧合成（未来帧外推） | **多头卷积自注意力 (multi‑head convolutional self‑attention)** 替代 ConvLSTM，Encoder‑Decoder 结构捕获长时依赖；并行度高。 | 在 **UCF101** 等未来帧预测基准上，视觉质量优于 ConvLSTM，帧生成更平滑。 |
| **TM‑VoD** | 视频目标检测 | 两阶段 **层次化时间特征聚合**（像素级注意力门 + 盒子对齐校准） + **运动特征**（像素增量 + 盒子级运动）形成 **联合表征**。 | 在 **ImageNet‑VID** 上超越同类方法，接近 SOTA。 |
| **Learning Object‑Centric Video Models by Contrasting Sets** | 对象中心视频表示学习（自监督） | **集合级对比损失**：先聚合 slot 表征再进行对比，避免单 slot 对比的 “同对象多次对比” 问题；引入 **注意力编码器** 提供可解释的对象掩码。 | 在 **CATER** 与 **CLEVR‑VID** 合成数据集上，重建、未来预测及对象分离均优于以往对比方法。 |
| **SalSum** | 视频摘要 | 基于 **GAN** 的生成器在 **人眼注视映射** 上预训练，融合 **颜色注意力** 与 **时空视觉注意**，采用多种 **融合策略** 提升鲁棒性。 | 在 **VSUMM** 数据集上 **F‑measure** 最高，超越所有已发布方法。 |
| **ATSal** | 360° 视频显著性预测 | **全局静态注意力** + **局部帧块学习** 的双层注意力模块；针对全景投影的 **视域拼接** 进行专门设计。 | 在 **Salient360!** 与 **VR‑EyeTracking** 两大全景数据集上表现领先，整体 **AUC** 超过 0.89。 |
| **3D attention mechanism for fine‑grained classification of table tennis strokes** | 细粒度动作识别（低类间差异） | **Twin 3D‑CNN**（RGB + 光流）加入 **3D 注意力块**，显式聚焦运动关键部位；训练加速 约 15%。 | 在自建 **Table‑Tennis** 数据集上分类准确率提升 **5%**，注意力图与运动轨迹高度吻合。 |

#### 综合趋势  
- **卷积‑Transformer** 结构正逐步取代传统 **ConvLSTM**，在保持时序建模能力的同时提升并行度。  
- **多层次时间特征聚合**（如 TM‑VoD）以及 **运动‑语义融合** 成为提升 **视频目标检测** 的关键。  
- **集合对比学习** 为 **对象‑中心** 表示提供更强的区分性，尤其在合成视频中表现突出。  
- **全景视频显著性** 与 **视频摘要** 正在向 **人眼注视** 与 **GAN** 融合的方向发展，展示了跨模态注意力的潜力。

### 3. 自监督 / 无监督表征学习  

| 论文 | 任务 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **SimSiam** | 无监督图像表征 | **无负样本、无动量、无大批次**，仅依赖 **stop‑gradient** 防止崩塌；结构极简（两支路 + 投影头）。 | 在 **ImageNet** 上线性评估 Top‑1 **71.3%**，接近 SimCLR/MoCo；在 **VOC**、**COCO** 等下游任务上保持竞争力。 |
| **Shuffle and Learn** | 无监督哈希 | 通过 **最小化互信息** 的 **Shuffle** 过程，使用 **近似导数** 与 **ε‑收敛** 理论保证，解除二进制码冲突。 | 在 **CIFAR‑10**, **NUS‑WIDE**, **ImageNet** 三大检索基准上均获得 **SOTA** 检索精度。 |
| **SLADE** | 距离度量学习 | **自训练** 框架：教师模型生成伪标签 → 学生模型通过 **特征基学习 (feature‑basis learning)** 对未标记数据进行聚类，筛选高置信样本。 | 在 **CUB‑200**, **Cars‑196**, **In‑shop** 上提升 **mAP** 超 **3%**，对噪声伪标签具有鲁棒性。 |
| **Born Identity Network (BIN)** | 可解释性/对抗性解释 | **多路对抗性映射**：生成 **多目标 counterfactual map**，将输入转化为目标类别的假想图像；使用 **条件 GAN** 与 **目标归因网络** 协同。 | 在 **MNIST**, **3D‑Shapes**, **ADNI** 上展示了对 **脑部 MRI** 病灶的定位可视化，定量指标（如 IoU）优于传统 Grad‑CAM。 |
| **Intrinsic Image Decomposition using Paradigms** | 內在图像分解（无监督） | 使用 **伪 albedo / 伪 shading** **paradigms** 进行 **局部平滑** 与 **全局平均**，不依赖任何标注或渲染数据。 | 在 **WHDR** 基准上取得 **0.121**（可比肩有监督方法），并提供 **方差估计** 说明评测误差较大。 |

#### 综合趋势  
- **极简自监督框架**（如 SimSiam）表明 **结构复杂度** 与 **负样本** 并非必要，关键在于 **梯度阻断** 与 **对称网络** 设计。  
- **信息论约束**（Shuffle and Learn）和 **特征基学习** 正在成为 **无监督二值/度量学习** 的新方向，以提升 **离散表示** 的可分性。  
- **可解释对抗生成**（BIN）与 **无标注内在分解**（Par Paradigms）表明，**生成式模型** 与 **自监督约束** 的结合能够在缺少标注的情况下实现 **语义分离** 与 **可视化解释**。

### 4. 医学影像与生物信息  

| 论文 | 任务 | 方法 | 数据集 & 成果 |
|------|------|------|----------------|
| **DoDNet** | 多
