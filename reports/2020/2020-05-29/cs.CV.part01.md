# 2020-05-29 · cs.CV · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑05‑29 cs.CV 当日研究动态报告  
（共 21 篇论文，依据标题与摘要逐条归纳，未进行任何未出现信息的推断）

---

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 研究动机 | 关键技术/创新点 |
|------|-------------------|----------|----------------|
| **1. 视频质量评估与多模态安全** | 1、5、3、21 | UGC 视频质量难以预测、深度伪造视频的音画不一致、无人机监控的隐私泄露、缺乏大规模 IMU 标注数据 | 统计特征融合与特征选择（VIDEVAL），音‑视不协调评分（MDS），基于 GAN 的人脸匿名化，视频转虚拟 IMU（IMUTube） |
| **2. 图神经网络 / 结构学习** | 4、6、15、13 | 半监督分类、Few‑shot 学习、车辆再识别、视觉关系检测中对图结构的建模需求 | 深度图学习（DGL）动态全局‑局部结构融合，高阶结构保持 GNN（HOSP‑GNN），空间图网络（SGN）与金字塔图网络（PGN），固定大小对象编码（FOE‑VRD） |
| **3. 自动化医学影像分析** | 10、12、17、18、19、20、14 | 病灶定位、细胞/组织标注、解释性可视化、胚胎质量评估、脑部形态预测、神经形态分析、面部活体检测隐私 | 概率 CAM 池化（PCAM），交互式单击分割（NuClick），Saliency map 可信度评估，五阶段 CNN 管线自动提取胚胎特征，基于 CNN 的可微形变场预测，形状自编码器+聚类，联邦学习的 fPAD |
| **4. 高效模型设计与搜索** | 7、8、9、11、2、16 | 动态路由降低计算、快速 NAS、细节保持分割、2D‑3D 描述子直接匹配、可控长度图文生成、感知‑预测一体化 | 路径分布一致性‑多样性（CoDiNet），Hourglass‑式 NAS（HourNAS），离散小波层（WaveSNet），2D/3D 描述子匹配分类器，长度控制的图像描述模型，感知‑预测闭环（PnPNet） |
| **5. 隐私保护与安全** | 3、5、14、21 | 监控视频泄露、深度伪造、跨机构数据共享、缺乏真实传感器数据 | 基于 GAN 的人脸匿名化，音视不协调深度伪造检测，联邦学习 fPAD，视频到虚拟 IMU 的自动转换 |

---

## 二、代表性工作详解  

### 1. 视频质量评估与多模态安全  

| 编号 | 论文标题 | 任务场景 | 方法核心 | 实验与结果 |
|------|----------|----------|----------|------------|
| **1** | **UGC‑VQA: Benchmarking Blind Video Quality Assessment for User Generated Content** | 对互联网用户生成视频（UGC）进行无参考（blind）质量预测，帮助流媒体平台监控、转码与优化。 | ① 对现有 7 种盲 VQA 特征/模型进行统一评估；② 在 763 维特征中采用 **特征选择**，保留 60 维；③ 融合选取特征构建 **VIDEVAL**（Video quality Evaluator），兼顾性能与计算效率。 | 在统一基准上，VIDEVAL 获得 **当前最优（state‑of‑the‑art）** PSNR/LCC/SRCC 等指标，且计算成本显著低于其他主流模型。代码已开源。 |
| **5** | **Not made for each other‑Audio‑Visual Dissonance‑based Deepfake Detection and Localization** | 检测并定位视频深度伪造（DeepFake），尤其是音画不同步导致的伪造痕迹。 | 1) 将音频、视觉流分块（chunk‑wise）并分别学习判别特征；2) **Modality Dissonance Score (MDS)**：聚合跨模态不相似度；3) 交叉熵 + 对比损失提升跨模态相似度学习。 | 在 DFDC 与 DeepFake‑TIMIT 数据集上，准确率提升 **最高 7%**；还能实现 **时序伪造定位**，指出被篡改的片段。 |
| **3** | **Privacy‑Protection Drone Patrol System based on Face Anonymization** | UAV（无人机）在公共场所执行监控任务时，避免拍摄到可辨识的面孔导致隐私侵权。 | 采用 **最新生成对抗网络（GAN）** 框架，针对 **人脸匿名化** 进行损失函数改进，使生成的“假脸”保留面部结构特征但改变身份特征。系统在自研高分辨率摄像头无人机上跑通，兼顾 **SLAM**（同步定位与建图）性能。 | 在公开人脸图像/视频数据集上验证匿名化效果，在真实无人机平台上实现 **实时** 隐私保护且不影响机器人感知。 |
| **21** | **IMUTube: Automatic Extraction of Virtual on‑body Accelerometry from Video for Human Activity Recognition** | 解决人体活动识别（HAR）中缺乏大规模标注的 **体感传感器（IMU）** 数据的问题。 | 将 **经典计算机视觉+信号处理** 方法管线化：从视频中检测人体关键点 → 重建三维运动 → 合成**虚拟加速度**曲线，模拟贴在身体不同部位的 IMU。 | 在若干公开 HAR 数据集上，用虚拟 IMU 训练的模型显著提升识别精度，展示了通过 “视频 → 虚拟传感器” 的 **跨域数据增强** 思路。 |

### 2. 图神经网络与结构学习  

| 编号 | 论文标题 | 任务场景 | 方法核心 | 实验与结果 |
|------|----------|----------|----------|------------|
| **4** | **Deep graph learning for semi‑supervised classification** | 半监督节点分类（Citation 网络、图像数据集）。 | 提出 **Deep Graph Learning (DGL)**：① 前层通过度量学习更新全局结构；② 后层通过局部权重重新分配捕获局部结构；③ 通过 **层级递进学习** 融合全局‑局部结构的相互依赖。 | 在 Citeseer、Cora、Pubmed、MNIST、CIFAR‑10 上均超过已有最优方法。 |
| **6** | **High‑order structure preserving graph neural network for few‑shot learning** | Few‑shot 分类（新类别仅有极少标注）。 | 构建 **高阶结构（high‑order）** 图：不只考虑两两相似度，而是 **多样本相对度量**，并通过流形约束驱动结构演化；无需为每个新类别重新训练网络。 | 在 miniImageNet、tieredImageNet、FC100 上均取得 **state‑of‑the‑art** 成绩，验证高阶结构对跨任务相似度的提升。 |
| **15** | **Exploring Spatial Significance via Hybrid Pyramidal Graph Network for Vehicle Re‑identification** | 车辆跨摄像头再识别。 | **空间图网络 (SGN)**：把特征图的每个像素视为节点，依据空间邻域建立边；多层 SG 传播后在 **金字塔图网络 (PGN)** 中对不同尺度特征进行聚合；最终嵌入 **Hybrid Pyramidal Graph Network (HPGN)** 于 ResNet‑50。 | 在 VeRi‑776、VehicleID、VeRi‑Wild 三大数据集上 **显著超越** 现有最优方法，证明空间结构建模对细粒度辨识的重要性。 |
| **13** | **Fixed‑size Objects Encoding for Visual Relationship Detection** | 视觉关系检测（检测 `<subject‑predicate‑object>` 三元组）。 | ① 使用标准 CNN 提取全局特征；② 对主体和客体使用 ROI‑Pooling；③ 对 **背景对象**（数量不定）不逐一编码，而是 **统一压缩为固定维向量 (FBE)**；④ 将三者拼接送入全连接层预测谓词。 | 在 VRD 数据库（完整集与 zero‑shot）上实现 **较强的谓词分类与关系检测**，展示固定尺寸编码对多对象场景的高效处理。 |

### 3. 自动化医学影像与生物医学分析  

| 编号 | 论文标题 | 任务场景 | 方法核心 | 实验与结果 |
|------|----------|----------|----------|------------|
| **10** | **Weakly Supervised Lesion Localization With Probabilistic‑CAM Pooling** | 胸片（ChestX‑ray14）上仅凭图像标签定位肺部疾病病灶。 | **Probabilistic Class Activation Map (PCAM) pooling**：在全局池化阶段，以概率方式利用 CAM 的定位能力；只需图像级标签。 | 基于 ResNet‑34，PCAM 在分类与定位两项指标上 **均优于** 现有弱监督基线，且生成的概率图呈现 **清晰锐利** 的病灶边界。 |
| **12** | **NuClick: A Deep Learning Framework for Interactive Segmentation of Microscopy Images** | 大规模显微镜图像（细胞、细胞核、腺体）快速标注。 | **单点/划线交互**：在目标内部点击一次（或画一条引导线）即提供 **极少监督**，网络将其作为额外通道输入；CNN 自动完成精细分割。 | 在多场景实验中表现出 **对尺度、输入变化的鲁棒性**；使用生成的掩码训练的实例分割模型在 **LYON19** 比赛中获 **第一名**。 |
| **17** | **Assessing the validity of saliency maps for abnormality localization in medical imaging** | 验证常用 **显著图（saliency map）** 在医学影像异常定位上的可靠性。 | 在 RSNA 肺炎数据集上比较多种 saliency 方法（包括 GradCAM），通过与真实边框的 **交并比** 进行量化评估。 | 结果显示 **GradCAM 对模型参数与标签随机化极为敏感**，且对不同网络结构的表现差异小，提示该方法在医学解释性上仍需谨慎使用。 |
| **18** | **Automated Measurements of Key Morphological Features of Human Embryos for IVF** | IVF（体外受精）中胚胎质量客观评估。 | **五阶段 CNN 流程**：① 语义分割胚胎区域；② 片段严重度回归；③ 发育阶段分类；④ 细胞实例分割；⑤ 原核分割。 | 全链路自动化大幅 **提升特征提取速度**，为后续胚胎选择提供可量化、生物学意义的指标。 |
| **19** | **Anatomical Predictions using Subject‑Specific Medical Data** | 预测个体脑 MRI 随时间的结构变化（长程随访）。 | 基于 **可微分形变场**（diffeomorphic deformation）预测网络，输入基线 MRI 与额外临床信息，输出 3D 位移场；随后将基线图像 **warp** 为未来时点的预测。 | 在 ADNI 数据上实验，加入外部临床信息可显著提升预测精度，证明 **个体化信息** 对长时序解剖预测的重要性。 |
| **20** | **Automated Neuron Shape Analysis from Electron Microscopy** | 解析超高分辨率 EM 数据中的神经元形态，用于细胞类型分类。 | 完整流水线：① 形状提取 → ② 形状 **自动编码器（autoencoder）** 表征 → ③ 基于形状分布的 **全细胞建模与聚类**。 | 在 1 mm × 1 mm × 40 µm 的小鼠视觉皮层 1031 条神经元数据上，展示 **聚类与分类能力**，为细胞类型研究提供高效工具。 |
| **14** | **Federated Face Presentation Attack Detection** | 跨组织 **人脸活体攻击检测（fPAD）** 训练，数据受隐私法规限制。 | **联邦学习（Federated Learning）** 框架 FedPAD：各数据中心本地训练 fPAD 模型；服务器聚合模型参数（不访问原始图像）得到全局模型。 | 实验展示在多种攻击类型与数据分布下，FedPAD 能获得 **接近中心化训练** 的性能，同时保证数据隐私。 |

### 4. 高效模型设计、动态路由与快速 NAS  

| 编号 | 论文标题 | 任务场景 | 方法核心 | 实验与结果 |
|------|----------|----------|----------|------------|
| **7** | **CoDiNet: Path Distribution Modeling with Consistency and Diversity for Dynamic Routing** | 动态路由网络（根据输入决定计算路径）提升准确率和效率。 | 把 **路由映射视作** “样本空间 → 路由空间”，通过 **一致性（相似语义映射到同一区域）** 与 **多样性（不同语义映射到不同区域）** 正则化路由路径分布；提供可调节的路由模块。 | 在 ResNet 上部署后，在四个常用数据集上 **提升精度** 并 **显著降低平均计算量**。 |
| **8** | **HourNAS: Extremely Fast Neural Architecture Search Through an Hourglass Lens** | 自动化搜索高效网络结构（NAS），追求 **极快搜索时间** 与 **高准确率**。 | 把网络结构分为 **“关键块”（瓶颈）** 与 **“非关键块”（灯泡）**，优先搜索关键块；非关键块搜索空间被压缩，仅保留资源友好候选。 | 在 ImageNet 上 **3 小时**（单 GPU）搜索出 Top‑1 **77.0%** 的网络，超过当时所有公开 NAS 方法。 |
| **9** | **WaveSNet: Wavelet Integrated Deep Networks for Image Segmentation** | 语义分割中细节信息丢失问题。 | 将 **离散小波变换 (DWT)** 与 **逆小波变换 (IDWT)** 封装为通用层，分别在下采样时提取细节、上采样时恢复细节；可在 U‑Net、SegNet、DeepLabv3+ 等骨架上插入。 | 在 CamVid、Pascal VOC、Cityscapes 上均优于对应“vanilla”模型，验证 **小波层在保持空间细节** 的有效性。 |
| **11** | **Unconstrained Matching of 2D and 3D Descriptors for 6‑DOF Pose Estimation** | 通过 **2D 图像 ↔ 3D 点云** 描述子直接匹配，实现任意环境下的 **6‑DOF** 相机位姿恢复。 | 1) 构建 2D‑3D 配对数据集并训练 **Descriptor‑Matcher** 分类器；2) 推理时把图像关键点描述子与点云描述子输入匹配器；3) 使用匹配对进行鲁棒位姿估计。 | 在室内外多种点云类型上实验，证明 **直接匹
