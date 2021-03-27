# 2021-03-26 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑26 cs.CV 研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2021‑03‑26）cs.CV 类别的 59 篇论文的标题和摘要，所有阐述严格遵循原文信息，未进行任何捏造或推断。  

---  

## 一、当日热点方向概览  

| 热点方向 | 涉及篇数 | 核心关键词 |
|----------|----------|--------------|
| **3D 人体姿态 / 动作建模** | 2 | 3D 人体姿态估计、时序自注意力、运动预测 |
| **可变形线性物体预测（柔性对象）** | 1 | 局部线性潜空间、动作条件动力学 |
| **域适应（Unsupervised / Source‑free / 动态）** | 9 | 伪标签、播放回放、跨模态、几何约束、虚拟域、对抗鲁棒、对比学习、动态推断 |
| **多模态 / 跨模态学习** | 4 | 可见‑红外 Re‑ID、跨维度投影、RGB‑D 场景识别、知识扩展 |
| **生成模型 & 生成式分类器** | 3 | 采用分类器梯度上升、GRMALA、生成式对抗网络 |
| **图像/视频恢复（去雨、去雾、超分、压缩恢复、海雪去除）** | 6 | 物理雨模型、DSCAN、D2C‑SR、压缩视频超分、海雪基准、轻量化隐式表面 |
| **姿态估计（单目/视频）与时序建模** | 2 | Strided Transformer、Self‑Attentive 3D Pose |
| **目标检测 / 跟踪 / 预测** | 6 | OTA（最优传输标签分配）、Mask‑guided Deepfake 防御、Hands‑on Guidance Distillation、Object Permanence Tracking、Few‑Shot Motion Transfer、Few‑Shot Video Object Detection |
| **实例/语义分割** | 6 | 像素级噪声标签、稀疏对象监督、非显著区域对象挖掘、跨模态分割、弱监督+图聚类、半监督分割 |
| **解释性/可解释 AI** | 4 | 局部平滑解释、Spike Activation Map、Focused LRP、Error Maps for VQA |
| **Transformer / ViT 稳健性** | 2 | ViT 与 ResNet 稳健性对比、Strided Transformer |
| **神经辐射场（NeRF）实时渲染** | 1 | Sparse Neural Radiance Grid (SNeRG) |
| **少样本 / 元学习** | 4 | Meta‑NODE、Few‑Shot Motion Transfer、Meta‑learning+RL 选择标签、Online Knowledge Distillation |
| **其他新颖方法** | 9 | PAConv、Planar Reconstruction、Baking NeRF、GeoSP、DivAug、Dynamic Depth Range (DDR‑Net)、Equivariant Imaging、Synthesize‑It‑Classifier、Multimodal Knowledge Expansion |

> **总体趋势**：  
> 1. **时序信息与自注意力**在 3D 人体姿态、目标检测与跟踪中被广泛使用，以提升跨帧一致性。  
> 2. **域适应**呈现出多样化路径：从利用车辆停放回放生成伪标签、到不依赖源数据的虚拟域建模、再到在对抗扰动下保持鲁棒的“自然监督”。  
> 3. **跨模态对齐**（可见‑红外、RGB‑D、2D‑3D）通过知识蒸馏、投影网络或自监督翻译来缩小模态差距。  
> 4. **生成式学习**不再局限于显式生成器，出现 **“让分类器自己生成”**（STIC）以及 **生成式目标检测防御**（MagDR）等新思路。  
> 5. **轻量化与实时**成为重要考量：PAConv、LightSAL、SNeRG、DivAug 等方法均兼顾性能与效率。  

---  

## 二、主要方向细分与代表性工作  

### 1. 3D 人体姿态 & 动作建模  
| 论文 | 关键创新 | 实验验证 | 亮点/差异 |
|------|----------|----------|-----------|
| **[1] Self‑Attentive 3D Human Pose and Shape Estimation from Videos** | ① **自注意力模块**在视频帧上捕获短、长程时序依赖，实现时间一致的姿态/形状估计；② **运动预测（forecasting）模块**平滑相邻帧的转换。 | 在 **3DPW、MPI‑INF‑3DHP、Human3.6M** 上超越 SOTA。 | 首次将自注意力与运动预测结合，用于 **视频级** 3D 人体建模。 |
| **[21] Exploiting Temporal Contexts with Strided Transformer for 3D Human Pose Estimation** | **Strided Transformer Encoder（STE）**：在 Vanilla Transformer 中用 **stride‑conv** 替代全连接层，层层压缩序列长度，降低计算并保留局部上下文；**全‑单监督** 同时在完整序列与单帧上施加约束，提升平滑度。 | 在 **Human3.6M、HumanEva‑I** 上取得 SOTA，且参数更少。 | 通过结构改造显著降低 Transformer 计算量，兼顾 **长程依赖** 与 **局部细节**。 |

**共性**：均聚焦于 **利用时序信息** 提升姿态估计的 **跨帧一致性**；采用 **自注意力/Transformer** 结构。  
**差异**：[1] 强调 **预测模块**（运动平滑），偏向 **姿态+形状**；[21] 侧重 **轻量化 Transformer**，通过 **stride‑conv** 降低计算，专注 **单帧高精度**。

---

### 2. 可变形线性物体（柔性对象）预测  
| 论文 | 方法要点 | 实验结果 |
|------|----------|----------|
| **[2] Deformable Linear Object Prediction Using Locally Linear Latent Dynamics** | 将高维非线性柔性物体（如绳子） dynamics 投射到 **局部线性、动作条件** 潜空间；使用 **采样‑优化** 选取最优控制。 | 在 10 步预测范围内 **准确预测** 绳子状态，并能给出从起始到目标状态的 **最佳动作**。 |

**亮点**：首次将 **局部线性模型** 与 **动作条件** 结合，实现 **高效、可解释的柔性对象预测**；对机器人操作提供了 **闭环控制** 的可能性。

---  

### 3. 域适应（Unsupervised / Source‑free / 动态）  

#### 3.1 通过回放生成伪标签的车辆场景适配  
| 论文 | 创新点 |
|------|--------|
| **[3] Exploiting Playbacks in Unsupervised Domain Adaptation for 3D Object Detection** | 利用 **车辆停放期间的回放（playbacks）** 生成 **时间插值/外推** 的伪标签；在目标域上微调 3D 检测器，显著降低 **域差距**。 |

#### 3.2 统一视角的跨任务伪标签（去雨/去雾）  
| 论文 | 创新点 |
|------|--------|
| **[4] Towards a Unified Approach to Single Image Deraining and Dehazing** | 基于新物理雨模型的 **深度尺度连接注意力网络（DSCAN）**，同一网络兼顾 **去雨** 与 **去雾**，并通过 **深度感知融合** 捕获雨滴层次结构。 |

#### 3.3 跨模态视觉-红外 Re‑ID  
| 论文 | 创新点 |
|------|--------|
| **[5] Leaning Compact and Representative Features for Cross‑Modality Person Re‑Identification** | 提出 **Enumerate Angular Triplet (EAT) loss** 与 **Cross‑Modality Knowledge Distillation (CMKD) loss**，在 **角度空间** 强化特征区分，并通过 **知识蒸馏** 缩小可见与红外模态差距。 |

#### 3.4 虚拟域建模（Source‑free）  
| 论文 | 创新点 |
|------|--------|
| **[30] VDM‑DA: Virtual Domain Modeling for Source Data‑free Domain Adaptation** | 采用 **高斯混合模型（GMM）** 在特征空间生成 **虚拟域样本**，保持与源域相似分布；再通过 **分布对齐** 将目标域压缩至虚拟域，实现 **不使用源数据** 的无监督适配。 |

#### 3.5 对抗鲁棒的目标域适配  
| 论文 | 创新点 |
|------|--------|
| **[44] Unsupervised Robust Domain Adaptation without Source Data** | **非鲁棒伪标签** + **对比学习** 在无源数据前提下提升 **干净与对抗样本** 的准确率；在四个基准上实现 **10%+** 的提升。 |

#### 3.6 对比学习驱动的域适配  
| 论文 | 创新点 |
|------|--------|
| **[58] Contrastive Domain Adaptation** | 将 **对比学习** 引入跨域情形，设计 **负样本剔除**（避免错误负例）以提升目标域特征对齐；实验表明在下游任务上取得明显提升。 |

#### 3.7 动态多退出的高效适配  
| 论文 | 创新点 |
|------|--------|
| **[59] Dynamic Domain Adaptation for Efficient Inference** | 在网络内部加入 **多个预测出口**，根据样本难易度动态选择退出层；配合 **置信度学习** 与 **类平衡自训练**，实现 **低延迟 + 高适配性能**。 |

#### 3.8 目标检测标签分配的全局最优传输  
| 论文 | 创新点 |
|------|--------|
| **[15] OTA: Optimal Transport Assignment for Object Detection** | 将 **标签分配** 建模为 **Optimal Transport（OT）** 问题，通过 **Sinkhorn‑Knnp** 计算全局最优方案；在 COCO、CrowdHuman 上显著提升 mAP，尤其在 **密集场景** 中优势明显。 |

#### 3.9 关键信息提取的双模态图推理  
| 论文 | 创新点 |
|------|--------|
| **[35] Spatial Dual‑Modality Graph Reasoning for Key Information Extraction** | 将文档图建模为 **视觉‑文本双模态图**，使用 **空间图卷积** 进行信息传播；在 **WildReceipt** 大规模数据集上刷新 SROIE 等基准。 |

**共性**：所有工作均 **不依赖目标域标注**，采用 **伪标签、对抗学习、对比学习或生成虚拟域** 等手段实现 **跨域特征对齐**。  
**差异**：  
- **[3]** 利用 **时间信息**（playback）生成更可靠伪标签。  
- **[30]** 完全不使用 **任何源数据**，引入 **虚拟域**。  
- **[44]** 强调 **对抗鲁棒**，使用 **非鲁棒伪标签** 反而提升鲁棒性。  
- **[59]** 将 **推理效率** 也纳入适配目标，实现 **动态多退出**。  

---

### 4. 多模态 / 跨模态学习  

| 论文 | 任务 | 方法核心 |
|------|------|----------|
| **[5]**（VI Re‑ID） | 可见‑红外行人再识别 | **EAT + CMKD** —— 角度三元组损失 + 跨模态蒸馏 |
| **[23]** Bidirectional Projection Network (BPNet) | 2D‑3D 场景理解 | **双向投影模块（BPM）** 在对称 2D/3D 子网间实现信息交互 |
| **[52]** Multi‑Modal RGB‑D Scene Recognition Across Domains | RGB‑D 跨相机域适配 | **自监督模态翻译**（RGB↔Depth）实现特征对齐 |
| **[33]** Multimodal Knowledge Expansion (MKE) | 单模态教师 → 多模态学生 | **知识扩展**：多模态学生在无标签数据上 **去噪伪标签**，表现优于教师 |  

**趋势**：跨模态对齐越来越倾向 **端到端学习**（BPNet）或 **自监督翻译**（RGB‑D），并辅以 **知识蒸馏**（VI Re‑ID、MKE）来压缩模态差距。

---

### 5. 生成模型与分类器的生成能力  

| 论文 | 生成策略 | 关键技术 |
|------|----------|----------|
| **[7]** Synthesize‑It‑Classifier (STIC) | **梯度上升** 在 **分类器 logits** 上进行 **高分辨率图像合成**；采用 **GRMALA** 采样；循环使用合成假样本强化分类边界。 | **不显式生成器**，直接利用分类器本身的判别信息 |
| **[6]** MagDR: Mask‑guided Detection and Reconstruction | **检测 → 自适应掩码** → **可学习重建**，防御 Deepfake 对抗扰动 | **掩码引导** 的双阶段检测/重建 |
| **[36]** Multiple GAN Inversion for Exemplar‑based Image‑to‑Image Translation | **多 GAN 逆向** 自动选择层数（依据 FID），无需额外训练 | **自决层数选择**，提升跨域图像翻译的鲁棒性 |

**共性**：**不再需要独立的生成网络**，而是 **利用已有判别/检测网络的内部信息** 进行生成或防御；体现出 **生成与判别相互渗透** 的新趋势。

---

### 6. 图像/视频恢复（去雨、去雾、超分、压缩恢复、海雪、隐式表面）  

| 论文 | 任务 | 方法亮点 |
|------|------|----------|
| **[4]** DSCAN | 单图去雨 & 去雾 | **物理雨模型** → **深度尺度连接注意力网络**，兼顾雨丝层次与深度感知 |
| **[12]** Super‑Resolving Compressed Video | 视频压缩‑超分 | **参考‑基准 DCNN + 可变形对齐 + 解耦损失**，处理分辨率损失与压缩噪声耦合 |
| **[13]** Marine Snow Removal Benchmark | 水下海雪去除 | **两类海雪物理模型** → 生成大规模 **配对数据集**，提供首个基准 |
| **[19]** LightSAL | 隐式表面表示 | **轻量化卷积 + Sign‑Agnostic Learning**，模型体积更小、训练迭代更少 |
| **[31]** D2C‑SR | 真实世界超分 | **两阶段：分散 (tree‑based divergence) → 融合 (convergence)**，显式建模高频分布 |
| **[51]** Baking NeRF (SNeRG) | 实时视图合成 | **稀疏体素网格 + 预计算特征**，实现 30 FPS 实时渲染 |  

**共性**：强调 **物理先验**（雨模型、海雪模型）或 **结构化表示**（稀疏体素、树形网络）来提升 **真实感** 与 **推理速度**。  

---

### 7. 目标检测 / 跟踪 / 预测  

| 论文 | 关键创新 |
|------|----------|
| **[15] OTA** | 最优传输标签分配，实现全局最优正负样本匹配 |
| **[14] Learning to Track with Object Permanence** | 在 **CenterTrack** 基础上加入 **递归记忆模块**，
