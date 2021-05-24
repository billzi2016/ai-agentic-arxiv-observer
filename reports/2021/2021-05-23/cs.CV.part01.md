# 2021-05-23 · cs.CV · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2021‑05‑23 cs.CV 研究动态报告  
**共计 20 篇论文（第一批）**  

> 本报告严格依据各篇摘要撰写，所有模型、数据集、方法名称均保留英文原文，不作随意推断。旨在为科研人员、产业研发以及对计算机视觉感兴趣的非专业读者提供“全景式”了解。

---

## 一、热点方向概览

| 方向 | 涉及文献（序号） | 关键技术关键词 |
|------|----------------|----------------|
| **3D 人体/手部姿态估计 & 弱监督/跨域适应** | 2、7、9、10、17 | Adapted Human Pose (AHuP)、Cross‑view U‑shaped GCN、两阶段 GCN、Skeleton‑aware 多尺度热图、Heuristic Weakly Supervised 3D Human Pose (HW‑HuP) |
| **视频时序建模 & 端到端 Transformer** | 4、11、14 | Coarse‑to‑Fine Multi‑Resolution TCN、TransVOD、HOME（Heatmap Output for Motion Estimation） |
| **视觉定位 & 场景坐标回归** | 8 | VS‑Net（Voting with Segmentation Net） |
| **医疗/安全相关检测** | 3、6、12、13 | ASSUDA（Adversarial Self‑Supervision UDA）、CMUA‑Watermark、COTR（Convolution in Transformer for Polyp Detection）、全局上下文 Transformer（Rethinking Global Context） |
| **遥感/变更检测** | 5 | FCCDN（Feature Constraint Change Detection Network） |
| **细粒度多源识别** | 15 | Weakly Supervised Instance Attention / 多源融合（RGB + MS + LiDAR） |
| **数据标注伦理与透明模型** | 16、20 | Annotation Instructions 研究、TMUD（Transparent Model of Unabridged Data） |
| **图结构与 CNN 融合** | 18 | GPGL / H‑GPGL（Graph‑Preserving Grid Layout） |
| **文档表格结构化** | 19 | Multi‑Type‑TD‑TSR（多阶段表格检测&结构识别） |
| **立体匹配** | 1 | 动态窗口代价聚合、左右视差一致性检测 |

从整体分布可以看到 **“弱监督 / 跨域适应”**、**“端到端 Transformer”**、**“多模态/多源融合”** 正在成为视觉社区的三大主流趋势；同时 **安全与伦理** 议题（深伪防御、标注劳动权）受到了显著关注。

---

## 二、代表性工作细读

### 1. 3D 人体/手部姿态估计（跨域、弱监督、多视角）

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[2] Adapted Human Pose (AHuP)** | **零真实 3D 数据**即可训练出与 SOTA 相当的单目 3D 人体姿态估计模型。 | ① **Semantically Aware Adaptation (SAA)**：对特征空间进行跨域对齐； ② **Skeletal Pose Adaptation (SPA)**：仅利用目标域极少信息进行姿势空间适配； SPA 还能作为轻量化头部模块直接提升已有模型。 | 新合成数据 **ScanAva+** 将随稿公开；实验表明在无真实 3D 数据的情况下，模型性能与使用大规模真实 3D 数据的 SOTA 相当。 |
| **[7] Weakly‑supervised 3D Human Pose (CV‑UGCN)** | 只用 **2 视角的 2D 标注**（无任何 3D GT）实现跨视角 3D 人体姿态估计，误差 **27.4 mm**，领先现有弱监督方案（30.2 mm）。 | 两阶段：① 三角化得到粗糙 3D；② **Cross‑view U‑shaped Graph Convolutional Network (CV‑UGCN)**，利用图卷积捕获空间配置与跨视图关联；弱监督通过几何一致性与结构约束实现。 | 在 **Human3.6M** 基准上验证。 |
| **[9] Hybrid Classification‑Regression GCN for 3D Hand Pose** | 引入 **分类‑回归两阶段** 结构，针对每个姿态学习 **姿态相关的邻接关系**，克服传统 GCN 使用固定图结构的局限。 | ① 将 2D/3D 空间量化为局部块进行分类，引导后续 **GCN‑based 细化**；② **自适应最近邻** 机制在第二阶段动态决定关节之间的连边。 | 在两公开手部姿态数据集上实现 SOTA，兼顾 **效率** 与 **精度**。 |
| **[10] Skeleton‑aware Multi‑scale Heatmap Regression** | 将 **手部骨架分割** 作为约束，引导 **多尺度热图回归**，显著提升对不同手部尺寸的鲁棒性。 | ① 分割模块检测手部骨架并定位手框；② 基于骨架约束的 **多尺度热图** 回归网络；③ 同时发布 **新数据集**（检测+姿态标注）。 | 在两标准数据集上取得领先的精度，尤其在复杂姿态和遮挡场景下表现更稳。 |
| **[17] Heuristic Weakly Supervised 3D Human Pose (HW‑HuP)** | 在 **完全没有 3D GT** 的情况下，借助 **部分姿态先验** 与 **深度弱监督**（仅在训练阶段使用），实现对 **床上姿态** 与 **婴儿姿态** 的精准估计。 | ① 从已有 3D 数据集中学习 **局部姿态先验**；② 在目标域使用易得的 **深度图** 进行优化‑回归循环；③ 推理时不依赖深度信息。 | 在两实际场景（床上、婴儿）超越 SOTA；在公开基准上与使用完整 3D 数据的模型持平。 |

**共性**：  
- **减少对真实 3D 标注的依赖**（合成数据、跨视图、弱监督）。  
- **显式利用几何约束**（三角化、左右视差、一致性检查、骨架约束），体现“几何先验+深度学习”的融合趋势。  
- **图结构/GCN 成为关键建模工具**，但不同论文在图的构建方式上各有创新（固定邻接、姿态自适应、U‑shaped）。

**差异**：  
- AHuP 强调 **跨域特征适配** 与 **无真实 3D 数据** 的训练；  
- CV‑UGCN 与 HW‑HuP 则聚焦 **弱监督** 与 **跨视图**，前者使用两视角 2D 注释，后者引入 **深度图** 作为辅助。  
- 手部方向（[9]、[10]）进一步细化为 **分类‑回归** 与 **骨架约束** 两种不同的多阶段策略。

---

### 2. 视频与时序建模的端到端 Transformer 方案

| 论文 | 关键创新 | 实验/性能 |
|------|----------|-----------|
| **[4] Coarse‑to‑Fine Multi‑Resolution Temporal Convolutional Network** | 将 **解码器** 设计为 **粗‑细层级**，隐式集成 **多时间分辨率**；提出 **多分辨率特征增强** 与 **action loss**（视频级误分类惩罚），消除传统 TCN 的过度分段问题。 | 在三个主流 **Temporal Video Segmentation** 基准上均超越 SOTA，且无需额外后处理模块。 |
| **[11] TransVOD** | 完全 **端到端** 的 **Video Object Detection**，基于 **Spatial‑Temporal Transformer**；包括 **Temporal Deformable Transformer Encoder (TDTE)**、**Temporal Query Encoder (TQE)**、**Temporal Deformable Decoder**，取代光流、RNN、关系网络等手工设计模块。 | 在 **ImageNet VID** 上提升 **3‑4 % mAP**，且不再需要 Seq‑NMS、Tubelet‑Rescoring 等繁琐后处理。 |
| **[14] HOME** | 将 **运动预测** 表述为 **二维热图**（概率分布），结合 **Attention** 捕捉多体交互；提供两种 **采样策略** 在预测多模态时可灵活平衡 **漏检率** 与 **最终位移误差**。 | 在 **Argoverse Motion Forecasting** 在线排行榜夺冠（1st），展示了热图式输出的高效性与可解释性。 |

**共性**：  
- **端到端** 成为主流，**手工特征聚合**（光流、RNN）被 **Transformer** 或 **多尺度卷积** 替代。  
- **多分辨率/多尺度** 设计（TCN 的 coarse‑to‑fine、TransVOD 的 deformable attention、HOME 的热图）被用来提升对 **时序细节** 的捕获能力。  

**趋势**：  
- 未来 VOD 与运动预测可能继续向 **统一的时空 Transformer 框架** 演进，兼顾 **高效特征编码** 与 **易于解释的输出形式**（如热图）。

---

### 3. 视觉定位与场景坐标回归

| 论文 | 主要思路 | 关键技术 |
|------|----------|----------|
| **[8] VS‑Net (Voting with Segmentation Net)** | 将 **2D‑to‑3D 对应** 通过 **大量场景特定标记点** 建立，标记点通过 **过分割**（mosaic patches）生成；网络同时完成 **像素分割** 与 **标记位置投票**，实现高效的 **场景坐标回归**。 | ① **原型‑基 triplet loss + hard negative mining**，解决上千类标签的训练效率问题；② **VS‑Net** 在多个基准上超过 SOTA。 |

**意义**：提供了一种 **“分割+投票”** 双通路的定位方式，特别适用于 **大型静态场景**（如 AR/VR、机器人导航）中的 **高精度相机姿态估计**。

---

### 4. 医疗安全与对抗防御

| 论文 | 任务 | 方法亮点 |
|------|------|----------|
| **[3] ASSUDA (Adversarial Self‑Supervision UDA)** | 提升 **语义分割** 在 **对抗攻击** 下的鲁棒性，同时兼顾 **无监督域适配**。 | 通过 **对抗自监督**：在输出空间使用 **对比损失** 强制干净图像与其对抗样本在分割结果上保持一致。 |
| **[6] CMUA‑Watermark** | 为 **Deepfake** 生成 **跨模型、通用的对抗水印**，一次性保护大量人脸图像。 | ① **跨模型迭代攻击** 管线；② **双层扰动融合** 缓解不同图像/模型间冲突；③ **启发式步长搜索** 自动调节攻击幅度。 |
| **[12] COTR (Convolution in Transformer)** | 基于 **DETR** 的端到端 **结直肠息肉检测**，解决收敛慢的问题。 | 在 **Transformer Encoder** 中插入 **卷积层** 进行特征重建，显著加速收敛；在 ETIS‑LARIB 与 CVC‑ColonDB 两数据集上分别取得 **F1 ≈ 86.9 %** 与 **92.6 %**。 |
| **[13] 全球上下文 Transformer（Crowd Counting）** | 通过 **纯 Transformer** 以及 **上下文 token** 捕获全局人数信息。 | 引入 **Token‑Attention Module (TAM)** 对通道进行自适应加权； **Regression‑Token Module (RTM)** 直接回归总人数。 在 **ShanghaiTech、UCF‑QNRF、JHU‑CROWD++、NWPU** 数据集上显著提升计数精度。 |

**共性**：  
- **对抗/鲁棒性** 成为安全相关任务的核心关注点；  
- **Transformer 与卷积的融合**（COTR）和 **对抗自监督**（ASSUDA）展示了 **架构层面的创新** 能够显著提升实际医疗/安全系统的可靠性。

---

### 5. 遥感与变化检测

| 论文 | 贡献 | 结果 |
|------|------|------|
| **[5] FCCDN** | 首次在 **无需语义分割标签** 的情况下，通过 **自监督特征约束** 同时学习 **双时相特征提取** 与 **融合**；核心为 **非局部特征金字塔网络 + 密集连接融合模块**。 | 在 **LEVIR‑CD** 上 IoU = 0.8569 / F1 = 0.9229；在 **WHU** 上 IoU = 0.8820 / F1 = 0.9373，均创 SOTA。 |

**趋势**：**自监督** 与 **密集特征融合** 正在降低高分辨遥感影像标注成本，推动更大规模的变化监测应用。

---

### 6. 多模态细粒度识别

| 论文 | 任务 | 方法 |
|------|------|------|
| **[15] Weakly Supervised Instance Attention** | 多源（RGB、Multispectral、LiDAR）细粒度树种分类，面对 **小目标注册误差**。 | ① 单源 **Instance Attention** 网络（并行定位‑分类分支）；② 四层次 **参考源‑驱动融合**（概率、logit、特征、像素层级），其中 **特征层级融合** 达到 **53 %**（比基线提升 5.7 %），在模型容量扩大后再提升 6.3 %。 |

**意义**：展示了 **弱监督 + 多源协同** 的强大潜力，尤其对 **生态监测、农业遥感** 等需要细粒度辨识的场景具有直接价值。

---

### 7. 标注劳动、伦理与透明模型

| 论文 | 关注点 | 主要发现 |
|------|--------|----------|
| **[16] Wisdom for the Crowd** | 通过访谈 Argentinian、Venezuelan 标注员，分析 **任务说明书** 中隐含的 **权力话语** 与 **利润导向**。 | 发现标注说明往往嵌入 **“世界观”**（比如对对象的定位方式），并在 **平台‑算法‑管理者** 三方结构中
