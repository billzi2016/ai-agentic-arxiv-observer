# 2018-11-28 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑11‑28 **cs.CV** 研究动态报告  

**撰写者：** arXiv 学术舆情分析师  
**数据来源：** 当日 cs.CV 类别下 49 篇论文的标题与摘要  

---

## 一、整体热点概览

| 方向 | 代表性论文 (数量) | 主要技术关键词 | 典型应用/数据集 |
|------|------------------|----------------|-----------------|
| **目标检测 / 实例分割** | 1、19、27 | Regionlet、Mask RCNN、锚点、Hard‑Image Mining、Small‑Face | PASCAL‑VOC、COCO、WIDER‑Face |
| **视频与时序建模** | 3、6、9、21、31、34、45 | Lucas‑Kanade、循环网络、时序卷积、动作提案、早期手术识别、对抗攻击 | THUMOS、300VW、ActivityNet、UCF‑101、Mini‑Imagenet |
| **3D 与点云/形状重建** | 13、25、33、34、49 | MeshNet、PlatonicGAN、CAPNet、Temporal Conv、Graph‑CNN | ModelNet、ShapeNet、COCO‑Stuff、Visual‑Genome |
| **医学影像 & 生物学** | 5、23、24、31、32、36、37、41、43、48 | 连接体、对抗网络、超声/CT、两相协同、PET、GDGAN | FVC、SIU‑Liver、CT/Liver,  EM 骨骼、CT‑CT |
| **生成模型 & 图像合成** | 10、14、20、36、48 | Layout2Im、ESPNetv2、IPGAN、CycleGAN、GDGAN | COCO‑Stuff、Visual‑Genome、Market‑1501 |
| **无监督 / 自监督学习** | 2、8、9、11、12、29、30、39、40 | MRF/CRF、Triplet‑Siamese、3DRotNet、DeepMapping、Spectral Clustering、Partial‑Conv‑Padding、Criss‑Cross Attention、UMTRA、Matching | PASCAL‑VOC、COCO、Cityscapes、ImageNet、Omniglot |
| **强化学习 / 跨域适应** | 4、7、15、18、20、35、42 | DDPG、无监督多模态 NMT、关键点‑翻译、指纹‑位串、IPGAN、Few‑shot Meta‑CC、NVPF | TORCS、Multi30K、KETI、FVC、GECV |
| **元学习 / 少样本** | 35、39 | Few‑shot Meta‑Learning、UMTRA | 多相机颜色恒常、Omniglot、Mini‑Imagenet |
| **其他创新** | 22、28、30、44、45、46、47、49 | 3D‑姿态‑攻击、跨模态注意力、非局部注意、SAR‑去噪、对抗光流、弱标注聚类、点云显著图 | ImageNet、ADE20K、GECV、SAR‑Optical、Camelyon、ModelNet |

> **总体趋势**  
> 1. **深度‑+‑传统融合**（如 Deep Regionlets、DeepMapping）正在成为提升鲁棒性的主流方式。  
> 2. **自监督/无监督预训练**（3DRotNet、CAPNet、UMTRA）在数据标注稀缺的场景（视频、点云、医学）取得显著收益。  
> 3. **跨模态/多源信息利用**（图像‑文本‑深度‑姿态、两相 CT、光学‑SAR）是提升泛化能力的关键。  
> 4. **轻量化与高效注意机制**（ESPNetv2、Partial‑Conv‑Padding、CCNet）在移动端/资源受限设备上表现突出。  
> 5. **对抗安全与鲁棒性评估**（Strike‑with‑a‑Pose、Adversarial Attacks for Optical Flow）成为深度视觉系统必须面对的新挑战。  

下面对每一热点方向展开细致描述，并逐篇列出核心贡献、方法要点、实验任务及所用数据。

---

## 二、目标检测与实例分割

### 1) 代表性工作概览
- **[1] Deep Regionlets**：把传统的 *regionlet*（用于建模形变和多尺度）嵌入端到端可训练的深度框架。包括 **Region Selection Network** 与 **Deep Regionlet Learning Module**，其中 **gating network** 实现实例‑依赖的软特征选择。实验在 **PASCAL VOC** 与 **MS‑COCO** 上可与 **RetinaNet**、**Mask RCNN** 竞争，且不依赖额外分割标签。  
- **[19] One‑Shot Instance Segmentation**（Siamese Mask RCNN）：在 **Mask RCNN** 基础上添加 **Siamese backbone**，实现“给定参考图像，即可在新场景中检测并分割该类别”。在 **MS‑COCO** 上展示了跨类别迁移的难度，提供了“一张图做模板”的强基线。  
- **[27] Robust Face Detection via Learning Small Faces on Hard Images**：提出 **hard‑image mining** 与只预测 **小锚点** 的单特征图检测器，专注于 **小/模糊/遮挡** 脸部。显著提升 **WIDER‑Face** 难度子集的 AP（95.7/94.9/89.7）。  

### 2) 细节对比
| 论文 | 关键创新 | 处理的难点 | 主要数据集 | 性能亮点 |
|------|----------|------------|------------|----------|
| Deep Regionlets | 非矩形子区域 + gating network | 形变、不同长宽比 | VOC, COCO | 与 RetinaNet、Mask RCNN 持平，且无需分割标签 |
| Siamese Mask RCNN | 双路 Siamese backbone，参考‑驱动检测 | 跨类别少样本 | COCO | 首个专门针对 one‑shot 实例分割的基线 |
| Small‑Hard‑Face | 只用 **小锚点**，hard‑image 采样 | 小脸、模糊、遮挡 | WIDER‑Face, FDDB, Pascal‑Faces, AFW | 在 hard 子集显著领先 |

### 3) 趋势解读
- **从单一检测到“参考驱动”检测**：Siamese Mask RCNN 说明社区开始关注 **few‑shot / one‑shot** 场景，未来可能出现更多 **query‑image‑conditioned** 检测器。  
- **硬样本聚焦**：Small‑Hard‑Face 证明 **针对困难样本的采样策略** 能显著提升极端难度子集，预示硬例挖掘将成为检测提升的常规手段。  

---

## 三、视频、时序与动作建模

### 1) 代表性工作概览
| 论文 | 任务 | 关键方法 | 数据集 | 主要贡献 |
|------|------|----------|--------|----------|
| **[3] CyLKs** | **无监督关键点跟踪** | 将 Lucas‑Kanade 嵌入可微分 CNN 特征空间，利用前向/后向 LK 误差进行自监督学习 | THUMOS, 300VW | 通过学习特征变换缓解 LK 的光度假设限制，实现无标注的关键点跟踪 |
| **[6] Future Segmentation Using 3D Structure** | **未来帧语义分割** | 预测 **像素级语义、深度、相机位姿**；使用递归网络预测位姿轨迹 | 未指明（基准） | 证明利用 3D 结构信息提升未来语义分割的精度 |
| **[21] Multi‑granularity Generator (MGG)** | **时序动作提案** | **双分支**：Segment Proposal Producer (粗粒度) + Frame Actionness Producer (细粒度)；双线性匹配模型 | THUMOS‑14, ActivityNet‑1.3 | 端到端训练，显著提升视频动作检测的召回/精度 |
| **[31] Future‑State Predicting LSTM** | **早期手术类型识别** | CNN+LSTM + 未来状态预测任务；对初始帧进行 fine‑tune | Laparo425（425 手术视频） | 前 10 分钟达到 75% 准确率，展示了 “提前预测” 的可行性 |
| **[34] 3D Human Pose Estimation with Temporal Convolutions** | **3D 姿态估计** | 基于 **空洞时间卷积** 的全卷积网络 + **Back‑projection** 半监督训练 | Human3.6M, HumanEva | 监督下误差降低 11%（6 mm），半监督时进一步领先 |

### 2) 方法共性与差异
- **自监督 vs 监督**：CyLKs 完全无标注，利用 **重投影误差**；Future‑State LSTM 与 3D Pose 通过**辅助预测任务**（未来帧或 2D‑3D 投影）提升早期判别。  
- **多粒度建模**：MGG 将 **全局段落提案** 与 **帧级置信度** 结合，体现了 **粗细融合** 的趋势。  
- **时空卷积**：34 采用 **膨胀时间卷积** 替代 RNN，展现了卷积在捕获长程时序依赖上的优势。  
- **3D 结构的显式建模**：6 中通过深度+相机位姿把 **几何信息** 注入预测网络，说明 **显式几何** 仍是提升未来视觉推断的重要手段。

### 3) 趋势解读
- **自监督时序学习**（如 CyLKs、3DRotNet）将成为处理海量未标记视频的主要路径。  
- **预测式学习**（Future‑State、Back‑projection）为 **早期决策**（手术、自动驾驶等）提供了新的训练范式。  
- **多粒度/层次结构**（MGG）揭示了在长视频中 **粗粒度检索+细粒度评估** 的有效组合，未来可能向 **层次式动作理解** 进一步发展。  

---

## 四、三维形状、点云与几何重建

| 论文 | 任务 | 核心技术 | 数据集/实验 | 亮点 |
|------|------|----------|-------------|------|
| **[13] MeshNet** | 3D 网格表示学习 | **Face‑unit & feature splitting**；专门的 **Mesh‑CNN** 架构 | ModelNet (分类/检索) | 第一次在网格上实现端到端深度学习，取得与 PointNet/多视图相媲美的效果 |
| **[25] PlatonicGAN** | 从无序 2D 图像学习 3D 形状 | **对抗渲染**（Differentiable rendering layers：visual hull、absorption、emission‑absorption） | 多个合成 & 实际数据集 | 通过 **2D 判别** 实现 **3D 生成**，首次在仅 2D 未配准数据上实现可观的重建 |
| **[33] CAPNet** | 2D 监督下的点云重建 | **连续近似投影**（CAP） + **Affinity loss** 处理稀疏投影 | 大规模合成点云 + 实际图像 | 在仅使用前景遮罩的情况下实现高质量点云恢复，且提出 **测试阶段优化** |
| **[34] VideoPose3D** (已在上表) | 3D 姿态估计 | **Temporal dilated convolutions** + **Back‑projection** | Human3.6M、HumanEva | 纯卷积模型超越 RNN 基准 |
| **[49] PointGCN** | 点云分类 | **Graph‑CNN** + **图池化** | ModelNet | 在 3D 分类基准上性能稳定，示范了 **图结构** 在点云任务中的可行性 |

### 共性分析
- **几何可微分渲染**：PlatonicGAN 引入 **可微分渲染层**，让 GAN 能在 **2D‑3D 对抗** 框架中学习；类似思路在 **CAPNet** 通过 **连续投影** 实现 2D‑3D 对齐。  
- **网格/点云的专用网络**：MeshNet、PointGCN 分别针对 **网格面** 与 **点云图** 设计结构，说明 **不再仅依赖体素/多视图**，而是直接从原始几何输入学习特征。  
- **时序信息的利用**：VideoPose3D 用 **时间卷积** 捕获姿态序列；相较于传统 RNN，卷积更高效且易于并行。  

### 趋势解读
- **从 2D 到 3D 的对抗学习**（PlatonicGAN）有望解决 **大规模 3D 数据匮乏** 的痛点，未来可能结合 **多模态（图像+深度）** 进一步提升。  
- **图结构网络** 在点云/网格任务中的稳健性提示，**图神经网络** 将在 **3D 场景理解**（如 SLAM、AR）中扮演更大角色。  

---

## 五、医学影像与生物学分析

### 1) 重点论文与贡献

| 论文 | 任务 | 方法亮点 | 数据/实验 |
|------|------|----------|-----------|
| **[5] Robust neural circuit reconstruction** | 神经元分割（connectomics） | **卷积‑递归网络**：短程水平连接 + 长程自上而下；提出 **STAR** 挑战（source‑agnostic） | 多源 EM 数据 |
| **[23] Automatic Liver Segmentation** | 肝脏 MR 分割 | **Conditional Adversarial + FCN**；无后处理获得 **SIU Liver Seg Challenge** 第二名 | Dokuz Eylul 大学 MR 数据 |
| **[24] Hypergraph Convolutional Network** | 3D 人脸防伪 | **HGCNN** 基于关键点的 **超图表示** + 深度超图卷积；引入 **深度辅助** | 新建 3D 面部攻击库 |
| **[31] Future‑State Predicting LSTM** (已列于视频) | 手术视频早期识别 | 结合 CNN 与 LSTM；未来状态预测提升早期判别 | Laparo425（425 手术） |
| **[32] SegET** | 电子断层图 (ET) 细胞结构分割 | 多尺度、层次上下文特征的 **全卷积网络** | CTL 免疫突触 ET 数据 |
| **[41] SPINECT** | CT 上腰骶神经/骨骼分割 | **3D‑U-Net** + 多指标（Pixel‑Acc、IoU、Dice） | 50 例高分辨率 CT |
| **[43] Joint Attenuation & Scatter Correction** | PET 图像校正 | **DCNN** 端到端在图像空间同时学习 **衰减+散射** 校正 | PET‑NC → PET‑DCNN 实验 |
| **[48] General‑to‑Detailed GAN (GDGAN)** | 罕见疾病医学图像增广 | 两阶段 GAN：先生成 **通用标签** 再细化 **详细标签**；提升 AUC | 多种医学影像（未标明） |

### 2) 共性与差异
- **从“单模态”向** **多模态/跨相
