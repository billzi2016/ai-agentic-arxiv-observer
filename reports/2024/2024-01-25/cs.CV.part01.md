# 2024-01-25 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑25 cs.CV 当日研究动态报告  
（共 57 篇论文，全文基于摘要撰写，未作任何捏造或推断）

---

## 一、整体热点概览  

| 方向 | 代表性论文（题目） | 关键技术趋势 |
|------|-------------------|--------------|
| **外观偏差与跨域鲁棒性** | Appearance Debiased Gaze Estimation via Stochastic Subject‑Wise Adversarial Learning、Improving Pseudo‑labelling and Enhancing Robustness for Semi‑Supervised Domain Generalization、LanDA: Language‑Guided Multi‑Source Domain Adaptation、Energy‑Based Concept Bottleneck Models | 对 **人脸/主体外观因素** 进行对抗去偏；使用 **不确定性驱动的伪标签** 与 **语言引导** 进行跨域/跨模态适配；引入 **能量模型** 统一概念干预与预测。 |
| **SLAM 与极端环境测绘** | AscDAMs: Advanced SLAM‑based channel detection and mapping system | 在**深谷、余震区**等极端场景中加入 **数字正射影像校正**、**点云平滑** 与 **截面提取** 三级后处理，以提升传统 SLAM 的精度与可用性。 |
| **多模态视频理解** | Knowledge Guided Entity‑aware Video Captioning and A Basketball Benchmark、Self‑supervised Video Object Segmentation with Distillation Learning of Deformable Attention、AM‑SORT: Adaptable Motion Predictor with Historical Trajectory Embedding for Multi‑Object Tracking、MIFI: MultI‑camera Feature Integration for 3D Distracted Driver Activity Recognition | 用 **知识图谱/多模态图** 引入实体信息；**可变形注意力** 与 **知识蒸馏** 进行自监督分割；**Transformer** 替代 Kalman Filter 处理非线性运动；**多相机特征融合** 与 **难例重加权** 解决视角差异。 |
| **扩散模型高效微调 & 零‑Shot生成** | StyleInject: Parameter Efficient Tuning of Text‑to‑Image Diffusion Models、BootPIG: Bootstrapping Zero‑shot Personalized Image Generation Capabilities in Pretrained Diffusion Models、CreativeSynth: Cross‑Art‑Attention for Artistic Image Synthesis with Multimodal Diffusion、Diffusion‑based Data Augmentation for Object Counting Problems、Image Synthesis with Graph Conditioning: CLIP‑Guided Diffusion Models for Scene Graphs | 通过 **多低秩并行矩阵**、**单张参考图像**、**跨模态 CLIP‑guided 条件**、**位置点地图控制** 等方式，实现 **少样本/零样本** 跨风格、跨任务的扩散模型微调与数据增广。 |
| **医学图像配准与分割** | MambaMorph: a Mamba‑based Framework for Medical MR‑CT Deformable Registration、ProCNS: Progressive Prototype Calibration and Noise Suppression for Weakly‑Supervised Medical Image Segmentation、Vivim: a Video Vision Mamba for Medical Video Segmentation、JUMP: A joint multimodal registration pipeline for neuroimaging with minimal preprocessing、POUR‑Net: A Population‑Prior‑Aided Over‑Under‑Representation Network for Low‑Count PET Attenuation Map Generation | 新型 **Mamba（状态空间模型）** 与 **轻量特征提取** 用于高效跨模态配准；**原型校准+噪声抑制** 解决弱监督标注不确定性；**多模态联合注册** 与 **人群先验** 进一步提升临床可用性。 |
| **零‑Shot/自监督 3D 与体素分割** | TriSAM: Tri‑Plane SAM for zero‑shot cortical blood vessel segmentation in VEM images、Grounded SAM: Assembling Open‑World Models for Diverse Visual Tasks、pix2gestalt: Amodal Segmentation by Synthesizing Wholes、Range‑Agnostic Multi‑View Depth Estimation With Keyframe Selection、Learning Robust Generalizable Radiance Field with Visibility and Feature Augmented Point Representation | 将 **SAM**、**NeRF**、**扩散** 与 **多视图深度/点云** 结合，能在 **无标注/跨域** 环境下完成血管、全景、遮挡等 **3D 结构** 的分割与渲染。 |
| **协同感知与跨摄像头协作** | An Extensible Framework for Open Heterogeneous Collaborative Perception、Unlocking Past Information: Temporal Embeddings in Cooperative Bird's Eye View Prediction、Enabling Cross‑Camera Collaboration for Video Analytics on Distributed Smart Cameras | **统一特征空间 + 逆向对齐** 处理 **异构传感器**；**重要性‑导向注意力** 融合历史 BEV；**分布式无云协同** 通过 **时空关联** 降低重复检测与端‑到‑端延迟。 |
| **数据集/质量/基准建设** | A New Image Quality Database for Multiple Industrial Processes、Tri‑Plane SAM benchmark (BvEM)、CloudTracks dataset、DermaMNIST & Fitzpatrick17k 质量调查、IPID (Industrial Process Image Database)、OPV2V‑H 新增多模态协同感知数据、BvEM、STABLE‑NeRF、Glacier‑VisionTransformer‑U‑Net (GlaViTU) benchmark | 建立**多失真、工业、医学、卫星、海拔/多模态**等细分领域专用基准，揭示现有 **IQ/AQA**、**医学影像**、**遥感** 方法在 **多失真、跨域、重复样本** 场景中的局限，为后续算法提供公平评估平台。 |
| **解释性、可解释机器学习** | Transforming gradient‑based techniques into interpretable methods、Respect the model: Fine‑grained and Robust Explanation with Sharing Ratio Decomposition、Inconsistency Masks: Harnessing Model Disagreement for Stable Semi‑Supervised Segmentation、Rethinking Patch Dependence for Masked Autoencoders、Energy‑Based Concept Bottleneck Models | 通过 **梯度人工距离 (GAD)**、**共享比分解 (SRD)**、**模型不一致掩码** 以及 **能量模型** 等手段，提升 **解释的真实性、稳健性** 与 **可视化噪声抑制**。 |
| **其他创新** | Sketch2NeRF: Multi‑view Sketch‑guided Text‑to‑3D Generation、TIFu: Tri‑directional Implicit Function for High‑Fidelity 3D Character Reconstruction、UrbanGenAI: Reconstructing Urban Landscapes using Panoptic Segmentation and Diffusion Models、Transfer Learning With Densenet201 for Potato Leaf Disease Classification、Progressive Multi‑task Anti‑Noise Learning and Distilling Frameworks for Fine‑grained Vehicle Recognition、Multimodal Pathway: Improve Transformers with Irrelevant Data from Other Modalities、Revisiting Active Learning in the Era of Vision Foundation Models | **草图‑控制的 3D 生成**、**向量‑级别隐式函数**、**城市景观‑AI**、**低成本植保检测**、**噪声鲁棒的细粒度车辆识别**、**跨模态无关数据提升 Transformer**、**基于基础模型的主动学习** 等跨领域突破，展示了 CV 与生成、生态、农业、交通等领域的深度交叉。  

> **总体趋势**：  
> 1. **跨模态/多源信息融合**（语言、图、点云、光谱、传感器）成为提升鲁棒性和通用性的主流手段。  
> 2. **轻量/高效微调**（LoRA、StyleInject、BootPIG）在资源受限的场景（移动端、医疗）得到广泛关注。  
> 3. **自监督/零‑Shot** 方法（Deformable Attention 带蒸馏、SAM‑Zero‑Shot、Diffusion‑Conditioned）在标注稀缺或跨域任务中实现显著突破。  
> 4. **解释性与可信度**（Inconsistency Masks、SRD、GAD、Patch‑Dependent MAE）正从“模型表现”转向“模型可解释、可校准”。  
> 5. **大型专业基准的构建**（BvEM、IPID、CloudTracks、GlaViTU、OPV2V‑H）为后续方法提供了更真实的评估环境。  

---

## 二、代表性工作深度解读  

### 1. Appearance‑Debiased Gaze Estimation (SAZE)  
- **核心贡献**：提出 **Subject‑wise Adversarial Learning**，通过 **Face‑generalization Network (Fgen‑Net)** 把人脸外观因素映射为 **均匀分布**，并在每一步训练时 **重新抽样子集** 以防止对特定主体的过拟合。  
- **技术要点**：  
  - **对抗损失** 让身份分类器输出均匀概率，强制特征去除身份信息。  
  - **随机子集抽样** 每轮更新不同主体，提升跨人泛化。  
- **实验**：在 **MPIIGaze** (3.89°) 与 **EyeDiap** (4.42°) 上刷新 SOTA；进一步验证了对 **GAN 生成的多风格人脸** 的适应性。  

### 2. AscDAMs：极端环境 SLAM 增强系统  
- **任务场景**：地震后碎屑流通道内部的高精度三维测绘，传统卫星/无人机难以获取。  
- **创新点**：  
  1. **正射影像辅助的偏差校正** 消除系统性误差。  
  2. **点云平滑** 大幅度降低噪声。  
  3. **横截面提取** 支持沉积体积与侵蚀模式量化。  
- **结果**：在四川汶川的 **Chutou Gully** 前后两次现场实验中，显著提升了 SLAM 的几何精度与可用性，推动了 **全尺度碎屑流机制** 与 **后震演化** 研究。  

### 3. Knowledge‑guided Entity‑aware Video Captioning (KEANet)  
- **背景**：视频字幕需要 **实体名称** 与 **细粒度动作**（如篮球比赛）但现有模型难以捕获。  
- **方案**：  
  - 构建 **KG_NBA_2022**（多模态篮球知识图）。  
  - 通过 **Bi‑GRU** 编码时间上下文，**Entity‑aware 模块** 建模球员之间的关系并突出关键球员。  
- **实验**：在 **VC_NBA_2022**（涵盖 9 类投篮事件、286 名球员）以及其它体育基准上，显著超过最先进的字幕模型。  

### 4. MambaMorph：基于 Mamba 的 MR‑CT 可变形配准  
- **技术核心**：使用 **Mamba（状态空间模型）** 进行 **长程对应建模**，配合 **轻量特征提取器**，实现 **高维特征学习** 与 **效率兼顾**。  
- **数据**：发布 **SR‑Reg**（脑部 MR‑CT 注释数据），并在公开 **T1‑T2** 数据集上验证。  
- **结果**：在配准误差上显著超越所有学习型 SOTA 方法，且保持 **合理的计算成本与推理速度**。  

### 5. Self‑supervised Video Object Segmentation with Deformable Attention Distillation  
- **问题**：传统注意力在跨帧对齐上不够灵活，导致长期分割误差累积；同时网络结构过于庞大。  
- **方法**：  
  - **可变形注意力** 让 **Key/Value** 的采样位置随帧动态更新。  
  - **蒸馏学习**：将可变形注意力图作为教师，引导学生网络学习更精准的对象表示。  
- **评测**：在 **DAVIS 2016/2017** 与 **YouTube‑VOS 2018/2019** 上取得 **SOTA** 且显存占用显著降低。  

### 6. StyleInject：文本‑图像扩散模型的参数高效调优  
- **痛点**：LoRA 在文本‑图像任务上受限于 **风格多样性** 与 **语义对齐**。  
- **创新**：  
  - **多并行低秩矩阵** 保留视觉特征的多样性。  
  - **方差自适应** 根据输入信号调节视觉特征的分布。  
- **实验**：在小样本与大规模微调、模型蒸馏三个场景下均超越传统 LoRA，提升 **语义一致性** 与 **人类偏好评分**，且参数增量极小。  

### 7. AM‑SORT：基于 Transformer 的自适应运动预测器  
- **局限**：SORT 系列使用 Kalman Filter 假设 **线性运动+高斯噪声**，在非线性运动与遮挡下失效。  
- **方案**：  
  - 用 **Transformer** 替代 Kalman Filter，输入 **历史轨迹嵌入**。  
  - 通过 **时空特征提取** 捕获非线性不确定性。  
- **结果**：在 **DanceTrack** 上获得 **IDF1=56.3**、**HOTA=55.6**，在遮挡场景下预测更稳健。  

### 8. IPID：工业过程图像质量数据库  
- **构建**：3000 张失真图像（50 张原图 × 60 种失真组合），覆盖 **噪声、压缩、传输、显示等**。  
- **实验**：主流 **IQ/AQA** 方法在 **多失真混合** 场景中表现显著下降，说明现有评价指标仍需针对工业噪声进行优化。  

### 9. TriSAM：Zero‑Shot 血管分割  
- **基准**：首次公开 **BvEM**（来自鼠、猕猴、人三种大脑 vEM 数据），统一分辨率，精细标注血管。  
- **方法**：将 **SAM** 从 2D 扩展至 3D，采用 **多种子跟踪框架**：在可靠平面上追踪，在潜在转折平面上检测转向点，实现 **无训练/微调** 的长程血管分割。  
- **成绩**：在三物种上均取得最高指标，证明 **zero‑shot** 3D 分割的可行性。  

### 10. HEAL：异构协同感知的可扩展框架  
- **问题**：现有协同感知系统只支持同构传感器，难以接入 **新出现的异构代理**。  
- **
