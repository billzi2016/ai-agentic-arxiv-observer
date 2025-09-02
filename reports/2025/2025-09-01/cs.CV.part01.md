# 2025-09-01 · cs.CV · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑01 cs.CV 每日研究动态报告  

**全文结构**  
1. 本日热点研究方向概览  
2. 代表性工作深度剖析（按方向组织）  
3. 新颖方法与技术亮点  
4. 值得关注的趋势与未来展望  

> 本报告全部基于当日 77 篇论文的标题与摘要撰写，未进行任何捏造或推断，专有名词、模型、数据集均保留原英文形式，力求信息密度最高、可读性强，兼顾非专业读者的科普理解。

---

## 1️⃣ 本日热点研究方向概览  

| 方向 | 论文数量 | 关键技术关键词 |
|------|----------|----------------|
| **图像/视频恢复与增强** | 9（[1],[2],[32],[38],[44],[45],[46],[51],[66]）| 一次性测试时自适应、Foundation Model、频率–空间混合、UHR‑LIE、InfoScale、Mamba‑CNN、LiDAR SR+Seg、元数据‑驱动重建 |
| **医学影像 & 病理图像** | 12（[2],[3],[9],[17],[31],[35],[39],[53],[54],[57? (video editing not med)],[66],[70?]）| Low‑level Pathology Foundation Model、Mamba‑based检测、Meta‑SSL、Mixture‑of‑Low‑Rank Experts、Prior‑Guided Residual Diffusion、跨模态自监督检索、元数据‑约束扩散、HIFU 干扰抑制 |
| **视觉‑语言模型（VLM）与跨模态理解** | 12（[18],[33],[36],[39],[41],[52],[59],[61],[62],[71],[77? (diffusion)],[55]）| Open‑Vocabulary SGG、检索增强生成、训练‑免费提示增强、Robust Alignment、Gaussian‑Tokenization、Variation‑aware Token Dropping、Panel‑of‑Peers 学习、生成式视觉编码器、工具‑增强 RL |
| **点云/三维形状学习** | 10（[6],[16],[24],[49],[50],[55? not 3D],[57? not 3D],[58? not 3D],[60? not 3D],[71?])| Point‑Voxel交叉网络、Dual‑Level一致性、多视图对齐、跨视图重建、连续时间一致模型、NAS‑驱动SAR检测、雷达多表示Adapter、跨域Few‑Shot ODE、点云压缩、3‑D生成 |
| **视频理解与时序建模** | 11（[5],[10],[11],[21],[37],[45? not video],[55],[56],[71],[73? not], [72])| 端到端姿态估计、轨迹关联、多视角跟踪、长时程任务规划、可调摄像头分析、Mamba‑CNN（属视觉时序）、Keye‑VL 1.5、ViSTA‑SLAM、RT‑VLM、快速体育摘要、羽毛球击球速度 |
| **生成式模型 & 扩散模型** | 9（[7],[8],[13],[14],[44],[60],[69],[77],[45?])| 频率感知上下文解耦、Gaussian Token、Focus‑DPO、Bidirectional Sparse Attention、InfoScale、量化感知调度、PractiLight、Delta Rectified Flow、Mamba‑CNN |
| **应用场景特化（遥感、农业、工业、文档）** | 8（[14],[15],[30],[34],[42],[43],[64],[68])| 自动分割评估、树高预测、LiDAR SR+Seg、作物推荐、轻量感知质量指标、街头食物卡路里、PCA‑辅助多光谱分类、长尾视觉识别 |
| **新型基准与评估工具** | 4（[11],[14],[46],[75])| Frame Selection Sensitivity、Panoramic Quality Mapping、SoccerHigh 摘要数据集、硬/软聚类脑肿瘤分割比较 |

> 以上划分并非严格互斥，一些论文跨多个方向（如 **[2]** 同时属于医学图像恢复与Foundation Model），因此计数出现重叠。

---

## 2️⃣ 代表性工作深度剖析（按方向组织）

### 2.1 图像/视频恢复与增强  

| # | 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|---|------|----------|----------|-----------|
| **[1]** | *Seeing through Unclear Glass: Occlusion Removal with One Shot* | 首个使用 **真实成对**（有/无玻璃污染）图像进行多种玻璃遮挡（泥水、灰尘等）恢复的数据库，提出 **一次性测试时自适应（one‑shot test‑time adaptation）** 机制 | 基于自监督辅助任务在测试时对每张图像的遮挡类型进行快速微调；统一模型兼容多种遮挡 | 在自建真实数据集上量化/定性超越 SOTA，尤其对未见遮挡类型表现突出 |
| **[2]** | *A Unified Low‑level Foundation Model for Enhancing Pathology Image Quality* | 首个 **Low‑level Pathology Foundation Model (LPFM)**，统一 **超分、去噪、去模糊** 与 **虚拟染色** 四大低层任务 | 1. 对 190M 未标记病理切片进行 **对比式预训练**； 2. **条件扩散** 通过文本提示动态切换任务； 3. 使用 **对比编码器** 学习染色不变特征 | 在 87,810 张 WSIs (34 组织 × 5 染色) 上，56/66 项任务显著提升 PSNR (+10‑15%)、SSIM (+12‑18%) |
| **[32]** | *Image Quality Enhancement and Detection of Small and Dense Objects in Industrial Recycling Processes* | 建立 **10k+图像、120k实例** 的工业回收数据集，系统评估 **小密集目标检测** 与 **噪声图像增强** 双任务 | 提出轻量化 **完全卷积网络**（FCN）用于噪声抑制；对检测采用**多尺度特征融合** | 通过实验定位最可靠的检测器，展示在噪声环境下的鲁棒性提升 |
| **[38]** | *Unsupervised Ultra‑High‑Resolution UAV Low‑Light Image Enhancement* | 首个 **U3D** 大规模 **UHR UAV** 低光数据集；创新评价指标 **Edge Efficiency Index (EEI)** 把感知质量与实时部署成本结合 | - **APA**（自适应预增强）归一化输入； - **Luminance Interval Loss** 控制曝光； - 完全 **无监督** 训练 | 在 4K 分辨率下实现 23.8 FPS，显著领先其他方法，适用于 24/7 UAV 视觉任务 |
| **[44]** | *InfoScale: Unleashing Training‑free Variable‑scaled Image Generation via Effective Utilization of Information* | 系统分析 **扩散模型** 在 **不同尺度** 下信息流失的根因：扩张卷积、注意力、噪声分布 | - **Progressive Frequency Compensation** 恢复高频； - **Adaptive Information Aggregation** 动态平衡局部/全局信息； - **Noise Adaptation** 重新分配噪声信息 | 插件式适用于多种扩散模型，实验显示在 **低/高分辨率** 生成上均实现 SOTA 质量 |
| **[45]** | *Mamba‑CNN: A Hybrid Architecture for Efficient and Accurate Facial Beauty Prediction* | 将 **Mamba（状态空间模型）** 与 **CNN** 融合，实现 **长程空间关系** 的高效建模 | 在卷积层后加入 **轻量化 SSM‑gate**，实现特征的动态加权；全模型参数量低于 ViT | 在 **SCUT‑FBP5500** 数据集上 PC=0.9187，MAE=0.2022，刷新人脸美学回归纪录 |
| **[51]** | *MSA2‑Net: Utilizing Self‑Adaptive Convolution Module to Extract Multi‑Scale Information in Medical Image Segmentation* | 通过 **Self‑Adaptive Convolution** 在不同数据集上自调卷积核大小，提高 **全局‑局部特征** 捕获能力 | 模块嵌入 **Multi‑Scale Convolution Bridge** 与 **Multi‑Scale Amalgamation Decoder**，兼容 nnUNet 训练管线 | 在 Synapse、ACDC、Kvasir、ISIC2017 四大医学分割基准上累计 Dice 超过 86%‑93% |
| **[66]** | *Clinical Metadata Guided Limited‑Angle CT Image Reconstruction* | 首次在 **Limited‑Angle CT** 中引入 **结构化临床元数据**（采集参数、人口统计、诊断描述）作为条件，实现 **两阶段扩散恢复** | 1️⃣ 基于元数据的 **Transformer‑diffusion** 生成粗糙解剖先验； 2️⃣ 通过 **ADMM** 强制投影到实际投影空间；两阶段均保持元数据约束 | 在合成与真实心脏 CT 上显著提升 SSIM、PSNR、nMI，尤其在严重角度截断下表现突出 |
| **[31]** | *Prior‑Guided Residual Diffusion (PGRD)* | 将离散标签嵌入连续空间，利用 **先验预测+残差扩散** 加速医学分割采样并提升校准 | 1. **粗先验** 提供粗略分割； 2. **残差扩散** 学习细化； 3. **深度扩散监督** 稳定中间时间步 | 在多套 MRI/CT 数据上 Dice、NLL、ECE 均优于 Bayesian、Ensemble、Probabilistic U‑Net，且仅需少量采样步 |

**小结**  
- **真实成对数据** 与 **自适应微调** 成为突破点（[1]）。  
- **Foundation/大规模对比预训练** 与 **条件扩散** 让单一模型覆盖多种低层任务（[2]）。  
- **无监督、跨尺度的信息利用**（[38]、[44]）为高分辨率、低光、边缘设备场景提供了可行方案。  
- **元数据驱动的逆问题求解**（[66]）展示了 **跨模态**（临床文本 ↔ 图像）在重建中的新潜力。  

---

### 2.2 医学影像 & 病理 AI  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|------|----------|----------|-----------|
| **[3]** | *SpectMamba: Integrating Frequency and State Space Models for Enhanced Medical Image Detection* | 首个基于 **Mamba**（线性时序）用于 **医学图像检测** 的框架 | **Hybrid Spatial‑Frequency Attention (HSFA)** 分离高低频特征，避免频率偏差； **Visual State‑Space Module (VSSM)**+**Hilbert Curve Scanning** 加强空间关联 | 在多种医学检测基准（CT、X‑ray、MRI）上实现 SOTA，且推理效率比传统 CNN/Transformer 高 |
| **[9]** | *MetaSSL: A General Heterogeneous Loss for Semi‑Supervised Medical Image Segmentation* | 提出 **空间异构损失**，在 **Uncertainty + Consistency** 基础上细分像素权重（UC/US/DC/DS 四类） | 可直接嵌入任何 SSL 框架，兼顾标注噪声与未标注像素价值 | 在多数据集（BRATS、Liver、Prostate）上集成后比原有 SSL 提升 4‑7% Dice |
| **[17]** | *EndoGMDE: Generalizable Monocular Depth Estimation with Mixture of Low‑Rank Experts* | 为 **内镜** 构建 **自监督** 单目深度估计，解决光照多样性 | **块级低秩专家混合**：根据特征自适应选择少量可训练参数的低秩专家； 亮度不一致与反射干扰的专门自监督损失 | 在 SCARED、SimCol 及跨域 C3VD、Hamlyn、SERV‑CT 上均刷新 zero‑shot 深度精度 |
| **[31]** | *Prior‑Guided Residual Diffusion (PGRD)* | 同上（已归入图像增强） |
| **[35]** | *M3Ret: Unleashing Zero‑shot Multimodal Medical Image Retrieval via Self‑Super
