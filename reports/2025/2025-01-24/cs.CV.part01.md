# 2025-01-24 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑24 计算机视觉（cs.CV）每日研究动态报告**  
（共 62 篇论文，基于标题与摘要的客观信息编写，未加入任何推测或未出现的内容）

---

## 一、当日热点研究方向概览

| 方向 | 论文数量（大致） | 研究重点 |
|------|----------------|----------|
| **视觉‑语言模型（VLM）及其高效适配** | 7‑8篇 | 半监督/主动学习的 Prompt 调优、动态 token 剪枝、跨任务低秩交互、全局语义加权、跨模态检索 |
| **工业检测与非破坏检测（NDI、纺织、道路、航空）** | 5‑6篇 | 实例分割、可变形卷积、轻量检测骨架、主动采样、数据预处理简化 |
| **医学影像重建与诊断** | 5‑6篇 | 深度学习 + 压缩感知的 MRI 重建、CT 细粒度 V‑L 预训练、肺/血液疾病分类、全身 sinuses 自动分割、全景眼底分析框架 |
| **3D 重建、稠密匹配与点云处理** | 7‑8篇 | Gaussian Splatting（MW‑GS、Trick‑GS、MW‑GS、Light3R‑SfM、Dense‑SfM、Nautilus、Point‑LN） |
| **少样本 / 半监督学习** | 4‑5篇 | SelfPrompt、Semantic‑Anchored Clustering、Geometric‑Mean Loss、Few‑Shot DCI、Semi‑Supervised FSL |
| **模型轻量化、硬件协同、能效** | 4‑5篇 | BILLNET（二值化 Conv3D‑LSTM）、DyRate 动态 token 压缩、Binarized Conv3D‑LSTM、Surface Vision Mamba、Low‑rank Prompt Interaction |
| **生成模型、内容控制与防篡改** | 4‑5篇 | VideoShield（视频水印）、SkipInject（U‑Net Skip 纹理转移）、Relightable Gaussian Codec Avatars、CheapNVS（窄基线新视图合成）、SyncAnimation（NeRF + 音频驱动） |
| **跨模态推理与语义关联** | 5‑6篇 | ENTER（事件图 VideoQA）、PuzzleGPT（时间/地点推理）、JD‑CCL（多模实体链接）、MUSE（多模假新闻检测）、ReferDINO（视频指引用分割） |
| **隐私保护、协同感知、元学习** | 3‑4篇 | BrainGuard（多主体 fMRI 图像重建）、STAMP（任务/模型无关多车协同感知）、HERMES（统一驾驶世界模型） |

上述热点呈现出 **“从模型交叉融合到高效部署”** 的宏观走向：在提升模型认知能力的同时，显著关注算力、数据隐私以及真实场景下的鲁棒性。

---

## 二、视觉‑语言模型（VLM）及其高效适配

| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **[1] SelfPrompt** | 以 **confidence‑aware** 的半监督 Prompt‑tuning 解决 VLM 伪标签误标问题，加入 **cluster‑guided pseudo‑labelling** 与 **weakly‑supervised sampling**，在 2‑shot、1‑shot 等极少标注设置上实现 **6%‑12%** 的显著提升。 |
| **[10] DyRate** | 通过 **动态 token 剪枝率**（依据注意力分布）在生成阶段逐步压缩视觉 token，显著降低 VLM 解码的二次方时间复杂度，保持响应质量。 |
| **[17] GSWA（SleighVL）** | **全局语义引导的子图像权重分配**：根据子图像信息密度动态加权，模拟人类视觉注意，嵌入 InternVL2‑2B，得到轻量且高分辨率的 LVLM。 |
| **[28] Low‑rank Prompt Interaction (LPI)** | 将 **跨模态 / 跨任务低秩交互** 融入 Prompt 学习，利用分解共享‑专用低秩因子，兼顾记忆体与参数规模；配合 **层次低秩对比学习** 与 **任务对比约束**，在跨模态检索中实现少量参数的显著提升。 |
| **[2] Effective Defect Detection**（实例分割在工业 NDI 中的应用） | 虽属工业检测，但展示了 **Mask‑RCNN（Detectron2）** 与 **YOLO‑11** 在实例分割上直接迁移到超声扫描的可行性，证明 VLM 之外的视觉模型同样可通过轻量前处理实现快速部署。 |
| **[30] KANI**（气象字段神经插值） | 将 **Kolmogorov‑Arnold 定理** 用于连续神经函数表示，结合稀疏现场观测实现 **零样本下采样** 与 **场景校正**，在温度/风速上提升 40%‑70%。 |
| **[41] ChatGPT‑Poverty Ranking** | 将 **多模态大语言模型**（含视觉）用于 **卫星图像贫困程度排序**，采用两两比较方式实现 **接近专家水平** 的解释型预测。 |

### 方向共性与趋势

1. **半监督/主动学习**：SelfPrompt 通过聚类引导的伪标签与主动采样，展示了在极少标注资源下仍能提升 VLM 的新思路。  
2. **动态计算资源分配**：DyRate、GSWA、LPI 均在 *生成* 或 *检索* 过程中根据输入内容动态调节计算量，体现 **“按需计算”** 的趋势。  
3. **跨任务低秩共享**：LPI 的低秩交互为 **多任务、多模态** 的统一 Prompt 学习提供了解耦方式，兼顾参数紧凑与性能提升。  
4. **可解释性与安全**：ChatGPT‑Poverty Ranking 与 KANI 通过可解释的可视化或基于物理连续性的方法提升模型可信度，预示视觉语言模型正向“可解释 AI”迈进。

---

## 三、工业检测与非破坏检测（NDI、纺织、道路、航空）

| 编号 | 论文 | 任务 | 方法亮点 |
|------|------|------|----------|
| **[2] Effective Defect Detection** | 超声扫描缺陷检测（航空复合板） | 使用 **Mask‑RCNN (Detectron2)** 与 **YOLO‑11** 的 **实例分割**，配合 **简易统计预处理**，显著降低数据准备及检测成本。 |
| **[7] Fab‑ASLKS** | 织物缺陷检测 | 基于 **YOLOv8s**，引入 **Adaptive Shape Convolution (ASCM)** 与 **Large Kernel Shift Convolution (LKSCM)**，在 Tianchi 数据集上提升 **mAP@50 +5%**。 |
| **[19] TD‑YOLOV10** | 俯视道路破损检测（TDRD） | 新建 **Top‑Down Road Damage Detection** 数据集（7k 张图），并提出 **实时检测框架 TDYOLOV10**，在高分辨率俯视图上实现 **实时**（>30 FPS）检测。 |
| **[20] AI‑Driven AM Process Prediction** | 基于 X‑射线 CT 的增材制造工艺参数预测 | 先用 **ANN** 对 NDT（无损检测）CT 图像进行 **AI‑Segmentation**，随后实现 **99.3%** 的工艺参数预测准确率。 |
| **[31] Context‑CrackNet** | 小裂纹精细分割 | 结合 **Region‑Focused Enhancement Module (RFEM)** 与 **Context‑Aware Global Module (CAGM)**，在 10 套公开裂纹数据集上实现 **mIoU、Dice** 双提升，兼顾 **轻量推理**。 |
| **[43] Visual Localization for PV Inspection** | 采用 UAV 热成像进行光伏电站定位 | 将 **PV 模块检测** 与 **UAV 位姿推算** 融合，使用 **锚点‑追踪** 与 **模块化分割** 方案，实现 **实时** 导航定位。 |

### 共同点与趋势

- **实例分割+轻量 backbone**（Mask‑RCNN、YOLO‑v8/11）已成为 **工业 NDI**、**纺织缺陷**、**道路破损**等场景的首选方案，且 **预处理简化** 成为提升部署效率的关键（如统计预处理、轻量化 RFEM）。  
- **新数据集驱动**：TD‑YOLOV10 与 Context‑CrackNet 都伴随 **专属标注数据集**（Top‑Down Road Damage、十套裂纹）发布，表明 **数据层面** 的突破仍是推动工业检测前沿的动力。  
- **跨域迁移**：从航空超声到纺织、道路的实例分割技术展现了 **跨行业迁移** 的可能性，未来可能出现统一的工业缺陷检测平台。

---

## 四、医学影像与诊断

| 编号 | 论文 | 任务 | 关键创新 |
|------|------|------|----------|
| **[3] MRI Reconstruction Review** | 对 **Deep‑Learning + Compressed Sensing** 在 MRI 重建中的系统综述 | 分类 **端到端、展开优化、联邦学习** 三大类方法，提供 **加速因子、数据集、指标** 趋势图，公开 **GitHub** 索引。 |
| **[12] ALL Detection via Transfer Learning** | 四阶段急性淋巴细胞白血病（ALL）分类 | 对比 **MobileNetV2（迁移）** 与 **自研 CNN**（98.6%）的准确率，使用 **SMOTE** 处理不平衡。 |
| **[36] PARASIDE** | 16‑结构鼻窦 MRI 自动分割 | 采用 **全自动 3D 分割**，可直接计算 **Lund‑Mackay** 评分，软组织体积、强度与健康对照显著差异。 |
| **[42] fVLM (Fine‑grained V‑L for CT)** | CT 图像-报告细粒度对齐 | 引入 **解剖部位对齐** 与 **疾病感知负样本校正**，在 **69 k 病人** 数据上实现 **AUC 81.3%**（比 CLIP 高 12.9%）。 |
| **[51] 医疗视觉系统设计** | Fundus（眼底）图像全流程分析 | **不预测具体诊断**，而是提供 **结构化特征 + 解释**，实现 AI 辅助医生“诊断前的全面特征审阅”。 |
| **[54] Hybrid RBF‑CNN for Skin Cancer** | 皮肤癌诊断 | 将 **RBF 网络** 作为解释层嵌入 **ResNet‑50/VGG‑16**，使用 **K‑Medoids、主动学习** 产生可追溯的原型，分类准确率 83%／72%。 |
| **[55] Gaze‑Tracking Uncertainty Calibration** | Appearance‑based 注视点估计 | 提出 **概率覆盖率评估** 与 **校准策略**，显著降低不确定性估计偏差，提升实际部署鲁棒性。 |
| **[56] Glissando‑Net** | 单图像姿态+3D 重建（类别级） | 双自编码器结构，**2D‑3D 特征交互** 与 **姿态‑不变形状输出**，在 **ShapeNet** 等基准上优于 SOTA。 |
| **[60] Temporal Attention for Cardiac Segmentation** | 心脏解剖分割（2D/3D 超声 & MRI） | 轻量 **多头跨时注意模块 (TAM)**，可插拔到任意网络，显著提升 **运动感知** 与分割精度。 |

### 主题归纳

1. **细粒度跨模态对齐**：fVLM 与 PARASIDE 均从 **整体对齐** 转向 **局部、解剖层面的对齐**，提升诊断的解释性与精度。  
2. **轻量化迁移学习**：MobileNetV2、SMOTE、RBF‑CNN 等方案说明 **在医学数据有限、标注成本高** 的情境下，**迁移+轻量模型**仍是主流路径。  
3. **可解释/不确定性**：Hybrid RBF‑CNN、Gaze‑Uncertainty、Fundus 解释系统均强调 **“模型结果需要被医生信任”**，将解释性或不确定度评估嵌入核心流水线。  
4. **多任务统一平台**：PARASIDE 的 16 条结构分割、Glissando‑Net 的姿态+形状、Temporal Attention 的插拔式模块，呈现 **“一站式医学视觉平台”** 的技术雏形。

---

## 五、3D 重建、稠密匹配与点云处理

| 编号 | 论文 | 关键技术 | 优势 |
|------|------|----------|------|
| **[14] MW‑GS** | **Micro‑macro Wavelet‑based Gaussian Splatting** | **多尺度微宏投影 + Wavelet 采样**，引入 **层次残差融合网络** | 视觉质量 **SOTA**，尤其在细节保留上显著。 |
| **[18] Dense‑
