# 2020-07-01 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑07‑01 cs.CV 研究动态报告**  
（共 38 篇论文，覆盖从地图构建到医学可解释到轻量化部署等多个子方向）

---

## Ⅰ. 本日热点研究方向概览  

| 方向 | 关键关键词 | 代表性论文 (编号) | 主要关注点 |
|------|------------|-------------------|----------|
| **1️⃣ 域适应与迁移学习** | optimal‑transport、open‑set、跨域、simulation‑to‑real | 1、11 | 通过数学理论或多分类对抗结构，使模型能快速适应新环境或识别未知类别 |
| **2️⃣ 轻量级/低功耗模型（tinyML、边缘推理）** | tinyCNN、量化、剪枝、FPGA、RISC‑V | 6、16、17、35 | 在资源受限的硬件上实现实时推理，兼顾精度与能耗 |
| **3️⃣ 多模态融合与大规模数据集** | 红外/可见融合、文档 OCR + embedding、深度嵌入、全景/深度/热成像数据集 | 2、5、9、12、13、25、30 | 将不同传感器或标注层级相结合，以提升鲁棒性或提供全新任务范式 |
| **4️⃣ 医学图像与可解释图神经网络** | 图表示、层级细胞‑组织图、解释器、注意力 | 7、22、14、19 | 用图结构捕捉细胞/组织关系，并提供可视化解释，帮助临床决策 |
| **5️⃣ 视频/序列建模与时序预测** | 多视角未来场景、时序自注意力、运动预测、卡尔曼滤波 | 5、8、23、38、31 | 引入时间信息（单帧‑到‑视频、预测‑到‑运动）以提升恶劣天气或长序列任务的表现 |
| **6️⃣ 对抗攻击检测与防御** | 进化‑算法、特征‑logits、风格‑内容分离、防御‑trojan | 10、29、37、30 | 通过进化搜索、特征分离或训练策略降低对抗样本的成功率 |
| **7️⃣ 多目标跟踪与关联强化** | 邻居图‑GCN、目标‑目标关系、数据关联 | 4、38 | 通过利用目标的局部邻居关系或运动模型改善关联错误 |
| **8️⃣ 生成模型与可控图像编辑** | Swapping Autoencoder、条件判别池、Triplet 损失 | 28、34 | 设计专注于结构‑纹理分离或年龄条件化的生成器，实现高保真编辑 |
| **9️⃣ 弱监督/自监督与新任务设定** | 零样本分割、弱标签、伪标签、混合文档拼接 | 18、32、33、20 | 在标注稀缺情况下引入自监督或概率模型，扩大可用任务范围 |

> **总体趋势**：2020 年 7 月的 CV 研究正向 **实时性 + 可解释性 + 跨域/多模态** 这三大需求聚拢。大量工作围绕 **降低计算/能耗**（tinyML、量化、剪枝）展开，同时 **跨域适应**（optimal transport、open‑set）和 **图结构/注意力解释** 成为推动医学与场景理解突破的关键技术。

---

## Ⅱ. 代表性工作详解  

### 1️⃣ 域适应与跨域映射  
- **[1] Online Domain Adaptation for Occupancy Mapping**  
  - **任务**：在城市环境中实时生成 2D/3D 占据图（occupancy map），并在不同城市或仿真‑到‑真实场景之间迁移。  
  - **方法**：基于 **Optimal Transport** 理论构建参数映射函数，仅学习几何相关参数的变化，避免从零重新训练。  
  - **实验**：使用高保真驾驶仿真器与真实 LIDAR 数据，验证了“几乎零计算/内存开销”即可完成跨域特征迁移，显著提升大规模城市地图构建的可行性。  

- **[11] Adversarial Network with Multiple Classifiers for Open Set Domain Adaptation**  
  - **任务**：开放集域适应——目标域同时包含已知类和未知类，源域只含已知类。  
  - **方法**：在基本对抗网络上加入 **多个辅助分类器** 与 **权重模块**，为每个目标样本分配更合适的已知/未知权重，以减少负迁移并强化已知类对齐。  
  - **实验**：在多个公开域适应基准（如 Office‑31、VisDA‑2017）上实现领先成绩，证明多分类器结构在开放集情形下的有效性。  

### 2️⃣ 轻量级/低功耗模型（tinyML）  
- **[6] Robustifying the Deployment of tinyML Models for Autonomous mini‑vehicles**  
  - **任务**：在极低功耗硬件（GAP8 RISC‑V SoC）上实现完整的自动驾驶控制。  
  - **方法**：基于 **tinyCNN** 系列（小型高吞吐网络）进行 **闭环学习**：在目标环境中模仿专家视觉算法，仅使用高速线性相机；通过在线模拟光照变化提升鲁棒性。  
  - **结果**：相较于 STM32L4 与 NXP Cortex‑M4，实现 **13× 延迟降低**、**92% 能耗下降**，证明 tinyML 在真实车辆中的可行性。  

- **[16] Optimisation of a Siamese Neural Network for Real-Time Energy Efficient Object Tracking**  
  - **任务**：在嵌入式视觉系统中进行高分辨率实时目标跟踪。  
  - **方法**：采用 **Brevitas** 对网络进行 **量化**（16‑bit、ternary、binary）和 **剪枝**，并考察不同方案对跟踪精度的影响。  
  - **发现**：即使将卷积核尺寸缩小 10 倍，仍保持可接受的跟踪性能；量化还能降低过拟合。  

- **[17] Optimisation of the PointPillars network for 3D object detection in point clouds**  
  - **任务**：在 LiDAR 点云上实现实时 3D 目标检测并部署到 FPGA。  
  - **方法**：同样使用 **Brevitas / PyTorch** 进行 **2‑bit 整数量化** 与剪枝，对 **PointPillars** 网络进行轻量化。  
  - **结果**：模型体积缩小 ~16 倍，检测精度仅下降 5‑9%，为低功耗端侧点云处理提供了可行路径。  

### 3️⃣ 多模态融合与数据集建设  
- **[2] Fused Text Recogniser and Deep Embeddings Improve Word Recognition and Retrieval**  
  - **任务**：提升历史/数字图书文档的词级 OCR 与检索。  
  - **方法**：将 **噪声 OCR 输出** 与 **整体词向量（deep embedding）** 进行 **平均 / 最大融合**，改进检索排序。  
  - **数据**：针对 **印地文档** 进行实验，词识别率提升 **1.4%**，检索 mAP 提升 **11.13%**。  

- **[5] Robust Semantic Segmentation in Adverse Weather Conditions by means of Fast Video‑Sequence Segmentation**  
  - **任务**：在雨雪等恶劣天气下进行像素级语义分割。  
  - **方法**：改进 **LSTM‑ICNet** 的循环单元，使其 **实时**（推理时间降低约 **23%**）且保持与原模型相当的分割质量。  
  - **结论**：视频‑序列分割在少数帧受干扰时能够显著提升鲁棒性，且经过结构简化后实现 **实时**（FPS 维持）运行。  

- **[9] NestFuse: An Infrared and Visible Image Fusion Architecture based on Nest Connection and Spatial/Channel Attention Models**  
  - **任务**：融合红外与可见光图像，以兼顾热信息与细节。  
  - **关键技术**：**Nest‑connection** 编码‑解码结构 + **空间/通道注意力** 机制，对多尺度特征进行加权融合。  
  - **实验**：在公开红外‑可见融合数据集上，主观&客观评价均超过现有最先进方法。  

- **[12] The IKEA ASM Dataset**  
  - **贡献**：发布 **3M 帧、多视角、深度、原子动作、对象分割、人体姿态** 的家具装配视频数据集，填补了单摄像头、仅动作标签的空缺。  
  - **基准**：对动作识别、对象分割、姿态估计等多任务进行基准评测，促进“跨模态、跨视角”整体理解。  

- **[13] DocVQA**  
  - **任务**：文档图像上的 **视觉问答（VQA）**。  
  - **规模**：**12k+ 文档**、**5 万问答**。  
  - **发现**：现有 VQA 与阅读理解模型在“文档结构”类问题上仍有显著差距（人类 94.36% vs. 模型显著低），为结构化文档理解提供基准。  

- **[25] A Multi‑spectral Dataset for Evaluating Motion Estimation Systems**  
  - **数据**：同步采集 **可见、长波红外、RGB‑D、IMU** 四模态，配有 **运动捕捉** 提供精准位姿真值。  
  - **意义**：为跨光谱运动估计、跨模态立体匹配等任务提供统一评测平台。  

- **[30] Learning Geocentric Object Pose in Oblique Monocular Images**  
  - **任务**：从倾斜航拍单目图像预测 **高程 + 重力对齐姿态**，帮助去除视差、提升卫星图像配准。  
  - **方法**：用公开 **航空激光雷达** 监督的深度网络学习 **地心坐标系** 表示，随后在两大公开斜视卫星数据集上显著提升语义分割的配准精度。  

### 4️⃣ 医学图像的图结构与可解释性  
- **[7] Towards Explainable Graph Representations in Digital Pathology**  
  - **任务**：为乳腺癌亚型分类提供 **后置解释器**，突出图中关键细胞/交互。  
  - **方法**：在已构建的细胞图上进行 **紧凑的实例级解释**，兼容各种拓扑表示。  
  - **结果**：在定性与定量评估中均展示了更具可读性的解释，帮助病理学家快速定位诊断关键点。  

- **[22] HACT‑Net: A Hierarchical Cell‑to‑Tissue Graph Neural Network**  
  - **层级结构**：低层 **细胞图**（形态+相互作用），高层 **组织图**（组织块布局），并通过 **细胞‑到‑组织层级边** 将两者关联。  
  - **网络**：层级图神经网络 **HACT‑Net** 对乳腺癌多类亚型进行分类。  
  - **表现**：在大规模 H&E 切片 ROI 上超越最新 CNN 与 GNN 基线，证明“实体‑层级”比单纯像素特征更贴近病理诊断流程。  

- **[14] M3d‑CAM**  
  - **功能**：提供 **Guided Backpropagation、Grad‑CAM、Grad‑CAM++** 等多种注意力可视化方式，兼容 **2D/3D** 数据和 **分类/分割** 任务。  
  - **易用性**：一行代码即可生成注意力图，帮助医学科研人员快速解释深度模型的决策区域。  

- **[19] A Characteristic Function‑based Algorithm for Geodesic Active Contours**  
  - **创新**：用 **特征函数** 替代传统 level set，推出 **Iterative Convolution‑Thresholding Method (ICTM)**，显著降低计算负担。  
  - **实验**：在 2D 超声、3D CT/MR 等多模态医学影像上取得与 LSM 相当甚至更好分割效果，且加速数倍。  

### 5️⃣ 视频、时序建模与预测  
- **[8] Future Urban Scenes Generation Through Vehicles Synthesis**  
  - **目标**：从当前帧生成 **多模态未来城市场景**（多样化、可控）。  
  - **管线**：先对每个车辆进行 **新视角合成**（几何旋转‑平移），再通过 **轨迹约束**（tracking 输出或用户输入）进行 **多模态多样本** 生成。  
  - **验证**：在 **CityFlow** 数据集上定量、定性均优于全端到端生成模型，展示了**分解‑再合成** 的优势。  

- **[23] Lightweight Temporal Self‑Attention for Classifying Satellite Image Time Series**  
  - **任务**：对全球卫星影像时间序列进行分类。  
  - **方法**：在 **Temporal Attention Encoder** 基础上，将时间通道划分至 **多头轻量注意力**，每头专注不同时间尺度特征，显著降低参数量并提升精度。  

- **[31] Virtual Testbed for Monocular Visual Navigation of Small Unmanned Aircraft Systems**  
  **任务**：在虚拟仿真平台对 **单目视觉里程计**（DSO、SVO、ORB‑SLAM2）进行 31 Hz 的实时评估，为固定翼、GPS‑denied 飞行提供基准。  

- **[38] Motion Prediction in Visual Object Tracking**  
  - **思路**：把 **相机运动解耦** 与 **Kalman Filter** 结合，用标准检测框做输入，形成极简的 **运动预测 + 状态估计** 流程。  
  - **结果**：在 VOT‑2016/2018 上分别实现 **EAO 0.505 / 0.431**，刷新当时排行榜；同样在 VOS（DAVIS‑2016/2017）上带来一致提升，说明运动预测对多任务追踪/分割均有价值。  

### 6️⃣ 对抗攻击、鲁棒检测与防
