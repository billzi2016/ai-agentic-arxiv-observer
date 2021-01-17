# 2021-01-15 · cs.CV · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑01‑15 计算机视觉（cs.CV）日度研究动态报告**  
（共 21 篇论文，来源于 arXiv 同一天的 cs.CV 分类）

---

## Ⅰ. 本日热点方向概览

| 方向 | 涉及论文 | 关注点 |
|------|----------|--------|
| **图像增强与去模糊** | 1、6、20 | 如何在保持图像结构的同时抑制噪声、提升细节；提出基于模糊程度的自适应直方图均衡、双分支注意力去模糊以及核混合模型。 |
| **视频理解与摘要** | 2、11、15 | 对 Video Question Answering（VQA）及视频摘要、基于视觉的车速估计进行系统性综述，梳理数据集、技术路线与评价指标。 |
| **视觉‑语言跨模态推理** | 5、21 | 将通用知识库（KB）或自监督的图文对齐用于提升 VQA、视觉推理以及识别“上下文错配”图片文本对的能力。 |
| **单目视觉里程计与自动驾驶感知** | 3、13、14、15 | 通过地面平面几何恢复尺度、轻量化双分辨率网络、黑箱对抗攻击以及基于视觉的车速估计，聚焦自动驾驶中的实时性与安全性。 |
| **手写识别的运动感知** | 7、8 | 通过装有惯性传感器的手写笔捕获运动轨迹，实现无纸书写识别并进一步构建单词重构流水线。 |
| **网络结构压缩与正则化** | 4、12 | 对 CNN 进行剪枝、对 Batch Normalization 进行扩展（DN‑C、DN‑B），探索模型轻量化与鲁棒性提升的平衡。 |
| **医学/工业图像分割** | 9、13、16 | 端到端的全卷积网络（FCN）在结肠镜息肉分割、实时路面语义分割以及通用分割工具箱 PaddleSeg 中的实践。 |
| **模型记忆与数据生成** | 10 | 从已训练模型的参数中“挖掘”出“Data Impressions”，在无训练数据的场景下完成迁移、蒸馏以及对抗扰动生成。 |
| **少样本动作识别** | 17 | 通过跨视频的 Temporal‑Relational CrossTransformer（TRX）捕捉时序对应关系，实现显著的 few‑shot 动作分类。 |
| **图表数据提取** | 18 | 用深度网络（APEX‑Net）自动从二维折线图像恢复原始数值，配套大规模 APEX‑1M 数据集。 |
| **可视化降维** | 19 | 提出 Multi‑point 降维概念及 Layered Vertex Splitting Data Embedding（LVSDE）算法，使同一数据实例可在低维空间投射为多点，提高布局可解释性。 |

> **整体趋势**：2021 年 1 月的 CV 研究正向 **“轻量化、跨模态、可解释性」** 三个方向倾斜：① 在保证实时性（如 20 Hz、> 100 FPS）下提升模型精度；② 将外部知识或自监督对齐引入视觉‑语言模型；③ 通过多视图、多点或多分支结构增强对复杂输入（非均匀模糊、时序偏移）的建模能力。

---

## Ⅱ. 代表性工作与核心贡献

### 1. 图像增强与去模糊系列

| 编号 | 题目 | 关键技术 | 实验/数据集 | 主要提升 |
|------|------|----------|--------------|----------|
| **1** | *Image Enhancement using Fuzzy Intensity Measure and Adaptive Clipping Histogram Equalization* | - 先用 **fuzzy intensity measure** 对直方图进行分段<br>- 再进行 **adaptive clipping** 防止过度增强 | Berkeley 数据库、CVF‑UGR‑Image 数据库 | 在视觉质量与噪声抑制上超越现有直方图均衡化方法 |
| **6** | *Non-uniform Motion Deblurring with Blurry Component Divided Guidance* | - 两分支网络 + **Component Attentive Blocks** 将图像划分为“大模糊”与“小模糊”区域<br>- **Orientation‑based feature fusion** 融合两支特征 | 未指明具体数据集（文中称“定量与定性实验”） | 对非均匀运动模糊更具鲁棒性，定量优于 SOTA |
| **20** | *Blind Image Deblurring based on Kernel Mixture* | - 采用 **Gaussian kernel mixture**（多尺度、多中心）建模模糊核<br>- 数据驱动决定基核数量 | 遥感卫星图像（案例） | 在遥感模糊恢复上胜过只约束 latent image 的方法 |

**共同点**：三篇都围绕 **“模糊/噪声的自适应建模”**展开，分别从直方图、特征注意力、以及模糊核结构三个层面入手，体现了 **从全局统计 → 局部注意 → 核函数** 递进的思路。

**差异亮点**  
- **[1]** 侧重 **直方图级别的自适应裁剪**，适用于一般光照不均的全局增强。  
- **[6]** 引入 **两分支+注意力** 机制，针对 **非均匀运动模糊**（大、小模糊共存）进行差异化处理。  
- **[20]** 用 **核混合** 直接建模 blur kernel，强调 **kernel 结构的灵活性**，并在 **遥感** 场景验证有效。

### 2. 视频理解与速度估计

| 编号 | 题目 | 内容概述 | 数据集/评测 |
|------|------|----------|-------------|
| **2** | *Recent Advances in Video Question Answering: A Review of Datasets and Methods* | 首次系统性综述 VQA，梳理数据集（如 TGIF‑Q，MSVD‑Q 等）与方法；指出 VQA 与视频字幕、机器翻译的关系。 | 未提供实验，仅为文献综述 |
| **11** | *Video Summarization Using Deep Neural Networks: A Survey* | 归纳深度学习驱动的 **视频摘要** 方法，提出 **任务分类、评价协议** 并对比多种网络（LSTM、Transformer 等）。 | 同上，侧重综述 |
| **15** | *Vision‑based Vehicle Speed Estimation: A Survey* | 详细划分 **视觉测速** 的感知、标定、追踪、时间‑空间建模四阶段；给出公开数据集（如 BrnoCompSpeed）与指标。 | 同上，综述型 |

**共性**：三篇都是 **Survey**，分别覆盖 **视频问答、视频摘要、车速估计** 三大应用场景，均提供 **数据集大全 + 方法演进图**，对新人入门具有强指向性。

**创新点**  
- **[2]** 填补 VQA 综述空白，首次将 **视频检索、字幕生成** 与 VQA 置于同一框架。  
- **[11]** 对 **深度学习** 在 **摘要** 中的特征抽取、时序建模、强化学习等进行细致分类。  
- **[15]** 将 **智能交通** 与 **计算机视觉** 的关联深化，提供完整的 **技术路线图**，并提出未来的 **跨模态、低成本** 方向。

### 3. 跨模态视觉‑语言推理

| 编号 | 题目 | 方法亮点 | 实验任务 | 结果 |
|------|------|----------|----------|------|
| **5** | *Reasoning over Vision and Language: Exploring the Benefits of Supplemental Knowledge* | - 为 **V&L Transformer** 加入 **knowledge‑graph 对齐目标**（graph embedding 对齐）<br>- 采用 **auxiliary training objective** 让视觉特征与 KB 中实体相匹配 | OK‑VQA、FVQA、NLVR2、SNLI‑VE 等 | 在知识密集型 QA 任务上显著提升，视觉推理任务亦有提升 |
| **21** | *COSMOS: Catching Out-of-Context Misinformation with Self‑Supervised Learning* | - 自监督 **对象‑文本对齐** 训练，仅需配有标题的图像<br>- 推断阶段检测 **图文语义不匹配**（同对象不同描述） | 200K 图像 + 450K 文本的自建数据集 | 85% 准确率，首次在 **图文上下文错误** 任务上给出基准 |

**共性**：两篇均 **“为视觉‑语言模型注入外部知识”**，但切入点不同——[5] 通过 **结构化 KB**（如 ConceptNet、Wikidata）强化 **常识/事实**，而 [21] 通过 **自监督对齐** 捕获 **上下文冲突**。

**差异**  
- **[5]** 侧重 **任务层面的提升**（OK‑VQA 等），方法对 **任何 Transformer** 都可迁移，计算开销极小。  
- **[21]** 关注 **信息安全**，提出 **新数据集** 与 **自监督训练策略**，实现对 **未篡改图像的误用** 检测。

### 4. 单目视觉里程计与自动驾驶感知

| 编号 | 题目 | 关键技术 | 数据集 | 性能 |
|------|------|----------|--------|------|
| **3** | *Accurate and Robust Scale Recovery for Monocular Visual Odometry Based on Plane Geometry* | - 假设 **相机固定高度**，从 **地面平面** 提取点并聚合<br>- RANSAC‑LS 求解尺度 | KITTI | **20 Hz**实时；在平移误差上达到 SOTA，旋转误差保持竞争力 |
| **13** | *Deep Dual‑resolution Networks for Real‑time and Accurate Semantic Segmentation of Road Scenes* | - **双分支** 深度网络 + **DAPPM**（深度聚合金字塔池化）<br>- 多次 **双向特征融合** | Cityscapes、CamVid | DDRNet‑23‑slim：77.4% mIoU @ 102 FPS (Cityscapes) |
| **14** | *Black‑box Adversarial Attacks in Autonomous Vehicle Technology* | - **Modified SimBA (M‑SimBA)**：基于最混淆类最小化 loss 的查询式攻击<br>- 对 GTSRB 评估 | GTSRB | 收敛更快、对混淆类概率分布压平、对真实类置信度更低 |
| **15**（综述）| *Vision‑based Vehicle Speed Estimation: A Survey* | - 给出完整 **技术栈**（检测‑跟踪‑投影‑时间差） | 多公开数据集 | 综述，不涉及新实验 |

**共性**：均聚焦 **自动驾驶** 场景中的 **感知准确性、实时性与安全性**。  
- **[3]** 解决 **单目尺度歧义**，为定位与路径规划提供可靠尺度。  
- **[13]** 在 **语义分割** 上兼顾 **速度**（> 100 FPS）与 **精度**（77%+ mIoU），满足车载硬件需求。  
- **[14]** 揭示 **黑箱对抗** 的潜在危害，为防御提供基准。

### 5. 手写识别的运动感知

| 编号 | 题目 | 系统组成 | 关键实验 | 结果 |
|------|------|----------|----------|------|
| **7** | *Motion‑Based Handwriting Recognition* | 手写笔 + **陀螺仪/加速度** 传感器 → CNN / RNN 分类 | 多种数据增强 | 最高 86% 单字识别准确率 |
| **8** | *Motion‑Based Handwriting Recognition and Word Reconstruction* | 基于 **单字分类器** 的 **动态规划** + **自动纠错**（可能是语言模型） | 域适应实验 | 能在未见分布上保持性能，展示完整 **单字 → 单词** 流水线 |

**共同点**：两篇均**突破传统基于纸面图像的手写识别**，利用 **笔的运动轨迹** 进行字符识别，展示了 **硬件+深度学习** 的新交叉。  

**区别**：  
- **[7]** 只关注 **单字分类**，重点在传感器数据的特征提取与增强。  
- **[8]** 在此基础上构建 **词级重建**，引入 **动态规划** 与 **自适应纠错**，并探索 **跨域适配**。

### 6. 网络结构压缩与正则化

| 编号 | 题目 | 方法要点 | 实验结论 |
|------|------|----------|----------|
| **4** | *Convolutional Neural Network with Pruning Method for Handwritten Digit Recognition* | - 用 **剪枝阈值（angle threshold）** 对 CNN 的 **全连接层** 进行剪枝<br>- 探讨 **全连层大小阈值** 与精度关系 | MNIST | 最佳全连层 400；剪枝后精度下降快于普通 NN |
| **12** | *Dynamic Normalization* | - **DN‑C**：mini‑batch 级别 **scale/shift**（未收敛）<br>- **DN‑B**：对每个样本的每个通道生成 **scale/shift**，提升鲁棒性<br>- 在 MobileNetV2、SSDLite 上验证 | ImageNet‑100、MS‑COCO | DN‑B 在 MobileNetV2 上提升 2% 准确率，SSDLite mAP 提升 ~4%；对大 LR、小 batch 更稳 |

**共性**：两篇都关注 **模型轻量化 / 训练稳定性**，但 **方向不同**：  
- **[4]** 通过 **结构剪枝** 降低参数量，侧重 **模型压缩**。  
- **[12]** 通过 **动态归一化** 改进 **训练过程** 的收敛性与鲁棒性，适用于 **移动端网络**。

### 7. 医学/工业图像分割与工具箱

| 编号 | 题目 | 方法 | 数据集 | 亮点 |
|------|------|------|--------|------|
| **9** | *Towards a Computed‑Aided Diagnosis System in Colonoscopy: Automatic Polyp Segmentation Using Convolution Neural Networks* | 将 **VGG / ResNet** 改为 **FCN**，加入 **Shape‑from‑Shading (SfS)** 深度通道 | ETIS‑Larib、CVC‑Colon | 平均IU 47.78%（ETIS）/56.95%（CVC）; 检测召回 > 90% |
| **13** | *Deep Dual‑resolution Networks for Real‑time and Accurate Semantic Segmentation of Road Scenes* | DDRNet + DAPPM（已在自动驾驶章节提及） | Cityscapes、CamVid | 实时 102 FPS，mIoU 77.4% |
| **16** | *PaddleSeg: A High‑Efficient Development Toolkit for Image Segmentation* | 开源 **PaddleSeg**，提供 20+ 主流模型、50+ 预训练权重、模块化组件 | 多公开分割数据集（未列明） | 支持“一键训练‑部署”，对工业、医学等多场景友好 |

**共性**：三篇都致力于 **提升分割模型的易用性与实用性**，分别从 **特定任务（息肉、道路）**、**网络架构轻量化**、**工具平台** 三层次展开
