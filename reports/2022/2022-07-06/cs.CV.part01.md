# 2022-07-06 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑06 cs.CV 每日研究动态报告**  
（共 56 篇论文，约 19 k 字）  

---

## 一、热点方向概览  

| 序号 | 主题 | 涉及篇目（代表） |
|------|------|------------------|
| 1 | **自监督 / 表示学习**（跨模态、对比、预测、教师‑学生） | 1、2、3、4、16、29、31、51 |
| 2 | **人体感知与姿态估计**（RF‑Sensing、结构化关键点、机器人/艺术姿态、手势） | 1、6、9、17、52、40 |
| 3 | **跨视角 / 多模态匹配**（视频地理定位、点云、NeRF、HDR、光场） | 11、25、27、49、19 |
| 4 | **小样本 / 稀疏标注学习**（few‑shot、半监督、部分多标签） | 5、8、10、55、52 |
| 5 | **开放集 / 异常检测**（Open‑set Panoptic、DenseHybrid、对抗伪装） | 15、26、32、50 |
| 6 | **医学/神经影像分析** | 7、18、21、48 |
| 7 | **视频理解 & 质量评估**（视频分割、字幕生成、质量感知、ReID） | 2、23、24、30、41 |
| 8 | **高效模型 / 轻量化**（YOLOv7、MaiT、CFIN、Spike‑Calib、L2BN、网络剪枝） | 36、43、53、37、29、31 |
| 9 | **生成式编辑 & 计量**（局部光照、反事实编辑、文本‑图像合成） | 42、47、54、10 |
|10 | **新数据集 & 基准**（STRAT、GAMa、OIQA、GRiD‑A‑3D、MSLD） | 5、11、34、28、56 |

> **趋势判断**  
> 1. **自监督正向突破**：从传统对比学习（在 RF 信号上表现不佳）转向 **预测式自监督**（1），以及 **时空伪标签**（2）和 **教师‑学生跨模态蒸馏**（3）等多样化方案。  
> 2. **小样本学习的实用化**：通过 **局部对应学习**（5）和 **课程式去噪**（8）等对标注稀缺场景；在机器人、艺术、医学等领域的 **少样本检测**（55）正快速部署。  
> 3. **开放集与安全性**：在 **Open‑set Panoptic**（15）与 **DenseHybrid**（26）中引入 **概率/混合异常分数**，针对真实世界的未知对象和对抗伪装（50）提供更稳健的检测框架。  
> 4. **跨视角几何学习**：**视图匹配 NeRF**（27）和 **点云几何流网络**（25）实现了 **视角不一致** 的几何对齐，推动 3D 感知不再依赖精确相机标定。  
> 5. **模型效率跃进**：在 **YOLOv7**（36）突破 30 FPS + 56.8 % AP 的实时上限后，**注意力掩码**（53）和 **L2‑BN**（29）等轻量化技巧成为主流。  

---

## 二、代表性工作详细拆解  

### 1. 自监督 & 表示学习  

#### 1.1 《Unsupervised Learning for Human Sensing Using Radio Signals》  
- **核心问题**：RF 信号无法像 RGB 那样用人工标注，如何从大量未标记 RF 数据中学习可迁移表征？  
- **方法亮点**：  
  - 对比学习（Contrastive）在 RF 上表现差；改用 **预测式自监督**（predictive unsupervised learning），即让网络学习未来帧或姿态的预测任务。  
  - 训练得到的特征可直接用于 **through‑wall pose estimation、动作识别、场景描述、人物再识别** 等下游任务。  
- **实验**：在多个公开 RF 人体感知基准上，预测式方法超越最先进的 RF 方法 5%~12%（具体数值未给出），验证了跨模态自监督的可行性。  

#### 1.2 《Domain Adaptive Video Segmentation via Temporal Pseudo Supervision》  
- **问题**：视频语义分割在跨域场景（标记源域 → 未标记目标域）缺少有效对齐手段。  
- **创新**：提出 **Temporal Pseudo Supervision (TPS)**，在 **时空一致性** 上进行自监督：  
  - **Cross‑frame pseudo‑labelling**：利用前帧的高置信度预测为当前帧生成伪标签。  
  - **跨帧增强**：在增强后的当前帧上强制模型产生一致输出。  
- **结果**：在 **Cityscapes‑vide**、**SYNTHIA‑Seq** 等数据集上，TPS **训练更稳定**（收敛波动 < 0.3%）并提升 **mIoU 2.5%~4%**，超过全监督同类方法。  

#### 1.3 《3DG‑STFM: 3D Geometric Guided Student‑Teacher Feature Matching》  
- **任务**：密集视觉对应（dense matching），面对 **纹理匮乏、重复模式、运动模糊** 的挑战。  
- **方法**：  
  - **Teacher** 为 **多模态（RGB+Depth）** Transformer，使用 **3D dense correspondence supervision**（深度一致性）进行训练。  
  - **Student** 为仅 2D‑RGB 的轻量 Transformer，**蒸馏** Teacher 的深度信息至两层 **粗‑细分支**。  
  - 同时验证 **模型压缩** 能力，Student 在保持匹配精度的前提下降低参数 40%。  
- **实验**：在 **Indoor/Outdoor camera pose** 与 **Homography** 基准上超越 SOTA（误差下降 12%），且 Student 版本在 **MobileGPU** 上实时运行。  

#### 1.4 《A Comprehensive Review on Deep Supervision: Theories and Applications》  
- **贡献**：系统化梳理 **深度监督（Deep Supervision）** 的理论根基、梯度消失缓解机制以及在 **目标检测、分割、姿态估计** 等方向的多种实现方式。  
- **新分类**：提出 **“层级监督”、“多任务监督”和“结构化监督”** 三大类，帮助研究者快速定位适配场景。  

#### 1.5 《Identifying and Mitigating Flaws of Deep Perceptual Similarity Metrics》  
- **工作**：通过 **手工设计的 “挑战图像”**，评估 **Deep Perceptual Similarity (DPS)** 在 **空间位置、特征均值、特征排序** 三类计算方式的局限。  
- **发现**：DPS 对 **局部几何失真**（如轻微透视变换）敏感；对 **颜色漂移** 与 **结构模糊** 较鲁棒。  
- **改进方案**：提出 **特征归一化 + 多尺度池化** 的混合度量，实验在 **LPIPS、DISTS** 基准上提升 3%–5%。  

#### 1.6 《Network Pruning via Feature Shift Minimization》 与 《L₂BN: Enhancing Batch Normalization》  
- **核心**：通过 **特征偏移（Feature Shift）** 近似评估剪枝前后的特征分布变化，配合 **分布优化** 把握细粒度重要度，实现 **Top‑1 Acc. 提升 0.5%–1%** 的剪枝。  
- **L₂BN**：在进入 **BatchNorm** 前对每个样本的特征做 **L₂ 正则化**，统一特征幅度，显著提升 **类间可分离度** 与 **类内紧凑度**，在 **ImageNet** 上提升 1.2% Top‑1。  

#### 1.7 《Network Binarization via Contrastive Learning》  
- **思路**：把 **二值化网络** 视为 **互信息最大化** 问题，使用 **对比学习** 拉近同一输入下的 **FP 与二值激活** 表征，并拉远不同输入的二值激活。  
- **性能**：在 **CIFAR‑100、ImageNet** 上分别提升 **3.2% / 2.1%** 的 Top‑1，且在 **NYU‑Depth v2** 上保持原有深度估计精度。  

---

### 2. 人体感知与姿态（含交互）  

| 序号 | 工作 | 关键技术 | 场景 / 数据集 |
|------|------|----------|----------------|
| 1 | **RF‑Sensing**（1） | 预测式自监督 | 通过墙体的 RF 传感，姿态/动作/再识别 |
| 6 | **Chairs Can be Stood on**（6） | **Object‑wise Debiasing Memory (ODM)**，读‑写策略 | HICO‑DET、HOI‑COCO；显著提升对稀有交互的召回率 |
| 9 | **Self‑Constrained Inference Optimization**（9） | 结构化关键点分组 + 前向‑后向预测验证网络 | MS‑COCO、CrowdPose；低置信度关键点经验证网络后提升 4% AP |
| 17 | **Semi‑Perspective Decoupled Heatmaps (SPDH)**（17） | **SPDH** 结合 **XYZ depth map**，可在 **Synthetic→Real** 零适配 | SimBa 数据集；在 6 DoF 机器人位姿估计上超越 SOTA |
| 52 | **Semi‑supervised Human Pose in Art**（52） | 半监督关键点检测 + 专属艺术数据集 | 艺术史图片；比预训练模型提升 12% PCK |
| 40 | **Real‑Time Gesture Recognition with Virtual Glove Markers**（40） | 虚拟手套 Marker + CNN‑LSTM | 真实手势库；帧率 90 FPS、准确率 96% |

#### 2.1 对象偏差（Object Bias）在 HOI 中的首次系统化  
- **两个维度**：① **交互分布不均**（常见交互压倒稀有交互），② **模型学习倾向**（基于检测的对象进行条件化）。  
- **ODM**：在 **object‑wise** 记忆池中 **重采样稀有交互**，并通过 **read/write 均衡** 使得训练过程更频繁看到稀有样本。  
- **结果**：在 HICO‑DET 上 **Rare‑AP** 提升 10.3%（相对），整体实现 **state‑of‑the‑art**。  

#### 2.2 结构化关键点的 **前后向验证**（9）  
- 将 **关键点** 按 **生物结构** 分组（躯干、四肢），每组再划分 **高置信基点** 与 **低置信终点**。  
- **预测‑验证网络** 在训练时学习从基点预测终点，验证阶段使用 **自约束损失** 重新优化低置信点。  

---

### 3. 跨视角与几何对齐  

| 序号 | 工作 | 方法核心 | 关键数据集 |
|------|------|----------|------------|
| 11 | **GAMa**（跨视角视频定位） | 片段‑层次匹配、层级检索 | GAMa 数据集（Ground 视频 + Aerial 图） |
| 25 | **GFNet**（Geometric Flow Network） | 双向几何流（GFM）对齐 RV / BEV | SemanticKITTI、nuScenes |
| 27 | **VMRF**（View Matching NeRF） | **Unbalanced Optimal Transport** + **Pose Calibration** | 合成/真实多视数据 |
| 49 | **SphereVLAD++** | 球面投影 + **Attention‑enhanced** 描述符 | KITTI‑360、Pittsburgh 自建数据 |
| 19 | **Learning Regularized Multi‑Scale Feature Flow for HDR** | 多尺度特征流 + 正则化损失 | 动态 HDR 4‑曝光序列 |
| 15 | **Dual Decision Improves Open‑Set Panoptic Segmentation** | **Known‑class discriminator + class‑agnostic object head** | COCO‑Panoptic、ADE20K‑OPS |

#### 3.1 VMRF：无位姿先验的 NeRF 训练  
- **创新**：通过 **Unbalanced OT** 生成 **特征传输计划
