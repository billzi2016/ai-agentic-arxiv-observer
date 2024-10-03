# 2024-10-01 · cs.CV · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑01 cs.CV 每日研究动态报告  

**数据来源**：本报告依据 arXiv 2024‑10‑01 当日 cs.CV 类别共 71 篇论文的标题与摘要撰写，严禁自行添加、推断或改写未出现的内容。所有专有名词、模型/数据集名称均保留原英文形式。

---

## 1. 本日热点方向概览  

| 热点方向 | 代表性论文（篇号） | 研究动机 | 关键技术 | 主流任务 / 应用 |
|----------|-------------------|----------|----------|------------------|
| **多模态融合 & 3 D Gaussian Splatting** | 1、22、12 | GPS‑失效环境、实时 SLAM、手术内窥镜三维重建对多源感知的统一表示需求 | **Multimodal Gaussian Splatting**、3 D graph convolution + Transformer、Computational Alignment、3 D GS‑SLAM | 场景定位、场景重建、AR 手术导航 |
| **扩散模型在医学/图形生成中的控制与定制** | 2、13、20、37、45、33、48、51、57 | 传统文本‑to‑image 控制不足、医学图像真实度、持续个性化、低参数适配 | **Radiomics + Gaze‑guided diffusion**、概念分解‑Vocabulary‑guided、Mask‑conditional diffusion、Feature‑aligned diffusion、Flex3D 两阶段生成、Diffusion‑Classifier (DC) 记分正则化、SOTA 预训练‑后处理 (VQ‑AE) | 医学图像生成、合成训练数据、3 D 内容创作、持续概念学习 |
| **3 D 异常检测与点云压缩/配准** | 4、26、27、35、47、61、66 | 机器人、工业检测、隐私约束下缺少标注、点云数据体量大 | CLIP‑Zero‑Shot PointAD、Obstacle‑aware PGR、MLP + 离线几何编码 GERA、Real‑Life Anomaly Dataset RAD、EMD‑Robust Matching、注意力‑特征增强 | 零样本 3 D 异常检测、点云传输压缩、点云配准、跨域少样本分割 |
| **视觉‑语言模型（VLM）在安全、公平、跨模态生成中的挑战** | 14、41、50、59、53、54、68、69 | 内容安全（儿童）、医疗报告生成、极端安全事件、模型公平性、音频‑视觉定位失真、词义歧义、分类失效分析、数据‑任务不匹配 | Transformer‑based TikGuard、SSL + Distillation + ViT、ScVLM + 对比学习、FMBench + Fairness‑Aware Performance、负音频 VSSL 测评、UNPIE 语义双关、DC Score 提升对齐、因果‑Guided Semantic Decoupling | 视频/图像不适宜内容检测、医学报告、交通安全事件描述、模型公平性评估、音视频同步、文本歧义解析、模型失效可视化 |
| **自监督学习、通用表示与过拟合分析** | 40、41、51、52、70、71、57、62 | 大规模未标注数据学习、特征稳健性、跨域迁移、解释性需求、动作模型估计 | **Undoing Memorization Mechanism (UMM)**、Lipschitz 驱动 VQ‑AE、Hybrid MED、交互式异常解释 NearCAIPI、AVID 适配视频 Diffusion、Acoustic‑Facial‑Expression FacER+、合成模糊对象检测 | 自监督特征、跨域少样本、解释型模型、机器人世界模型 |
| **轻量化/高效网络与硬件友好加速** | 11、42、43、44、46、65、63、58、24、25 | 计算/存储受限（移动端、边缘、嵌入式） | **GLMHA**、WiGNet 窗口图，SR‑block 记忆模块、Masked Autoregressive Pretraining (MAP)、One‑Shot Style Adaptation (OSSA)、Lotus 动态频率调度、Interleaved Ensemble Unlearning、Subsampling Activation Aggregating、STanH 参数化量化、Spiking NN 权重初始化 | 图像恢复/光谱重建、视觉 GNN、CNN 记忆、Hybrid Mamba‑Transformer、跨域检测、边缘推理、SNN 训练 |
| **数据稀缺与合成数据生成** | 3、6、23、38、60、62、29、30、31、45、71 | 真实标注代价高、场景多样性不足 | LVLM‑驱动伪标注 APU、3 D Semantic MPI 条件 Diffusion SyntheOcc、YOLO+深度估计的无人机枝条检测、DeepAerialMapper 航拍 HD‑Map、SegFormer UAV‑Seg、Synthetic Fire Dataset、Few‑Shot NeRF Prior (Cafca)、图聚类 GNN SGC‑CCA、Geometry‑Driven Multi‑Reference Texture Transfer (GMT)、Flex3D 多视图生成、AVID 视频世界模型 | 近距离交互数据、占用预测、农业机器人、航空映射、无人机遥感、模糊对象、稀疏视图 3D 建模、跨摄像头聚类、通用NeRF、3D生成、机器人决策模型 |
| **人机交互姿态与动作生成** | 7、8、9、17、56、64、55、67 | 复杂接触姿态、稀缺交互数据、AR 可视化、表情解释 | UV‑Texture 重映射 3 D Re‑ID、Three‑Stream Fusion + Color‑Aware Transformer (TFCT‑I2P)、稀疏视觉阈值数据集 Descriptor、Sy­nTalker 多模态共生全身控制、ARPOV 全景拼接、Spatial AU 解释 FER、Feature‑Context Excitation YOLOv8、FacER+ 超声回声表情 | 人体姿态估计、图像‑点云配准、人脸重识别、AR 手术导航、AR 可视化、面部表情可解释、骨折检测、无声表情识别 |
| **其他新颖方向** | 10、16、18、19、21、22、24、28、30、32、34、36、39、49、52、58、63、68、70、71 | 医疗报告生成、层次化VLP、遥感语义分割、危险评估、伪造检测、实时Gaussian Splatting SLAM、变量比特率压缩、光照鲁棒特征、跨摄像头聚类、阿拉伯手语、面部生物标记、简化 Slot Attention、连续视频 QA、端镜深度估计、卷积‑注意力混合分割、测试时激活回收、后门防御、失败条件可视化、交互式异常解释、视频世界模型 | X‑ray报告生成、医学VLP、遥感分割、视频危险评分、细粒度伪造检测、SLAM 加速、可变码率、特征鲁棒性、跨相机聚类、手语识别、医学面部特征、对象中心学习、视频QA、内窥深度估计、体积医学分割、激活聚合、后门清除、分类失效分析、交互式解释、World‑Model 适配 |

> **总体趋势**：  
> 1. **多模态融合** 继续向**显式3 D 场景表示**（Gaussian Splatting）渗透，兼顾可解释性与渲染质量。  
> 2. **扩散模型** 已从“生成高质量图像”转向“可控、可解释、可持续个性化”，并与**医学特征（radiomics、gaze）**深度结合。  
> 3. **点云/3 D 异常检测** 正在从**高成本全局配准**转向**轻量化、Zero‑Shot** 与 **感知导向压缩**（Obstacle‑aware PGR、GEA）。  
> 4. **视觉‑语言模型** 的安全、公平、鲁棒性评估体系（TikGuard、FMBench、ScVLM、VSSL‑Negative Audio）逐步成形。  
> 5. **自监督与通用表示** 的**过拟合诊断**（UMM、Coding‑Rate）与**跨域适配**（RobustEMD、Robust Matching）并行发展。  
> 6. **高效网络结构**（GLMHA、WiGNet、SR‑block、MAP）与 **硬件‑感知压缩**（STanH、Lotus）为 Edge/嵌入式部署提供新思路。  
> 7. **合成数据与稀疏视图** 仍是缓解标注稀缺的核心手段，尤其在**3 D Novel View Synthesis**、**HD‑Map**、**医学报告**等任务中显著提升数据可用性。  

---

## 2. 代表性工作细分与核心贡献  

### 2.1 多模态融合 & 3 D Gaussian Splatting  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 实际意义 |
|------|----------|----------|--------------|----------|
| **[1] GSPR** | 首次在**Place Recognition**中使用 **Multimodal Gaussian Splatting** 将多视角 RGB 与 LiDAR 融为统一的 3 D 高斯体表示。 | 采用 3 D Graph Conv + Transformer 抽取时空特征；跨模态特征融合透明可解释。 | Oxford‑RobotCar、KITTI、Mulran 三大自动驾驶定位数据集。 | 在 GPS‑失效环境下实现 SOTA 定位并保持强泛化。 |
| **[22] CaRtGS** | 针对 **GS‑SLAM** 的实时计算瓶颈，引入 **Computational Alignment** 通过自适应迭代、长尾优化、稀疏化减少 Gaussian 原语数量。 | 在 **Replica、TUM‑RGBD、VECtor** 上实现更少原语的高保真渲染，提升渲染帧率。 | SLAM 场景重建。 | 为移动机器人/AR 提供实时光栅化级别的 3 D 重建。 |
| **[12] AR‑Surgery** | 将 **3 D Gaussian Splatting** 与 SLAM、深度估计结合，实现 **单目关节镜视频** 的密集 3 D 重建与 AR 标注。 | 与传统 SfM、NeRF 对比，7 min 完成渲染；在四个 phantom 数据集上 RMSE=2.21 mm、PSNR=32.86、SSIM=0.89。 | 关节镜手术导航。 | 为微创手术提供无需额外硬件的实时 3 D 可视化和测量工具。 |

**共性**：均通过把多模态信息映射到统一的 **Gaussian** 体素或高斯核分布，实现**显式、可解释**的空间统一，兼顾渲染质量与运算效率。  

**差异**：  
- GSPR 侧重**跨视角、跨模态的全局描述子**用于定位；  
- CaRtGS 注重 **SLAM 迭代优化** 中的计算对齐和稀疏化；  
- AR‑Surgery 聚焦 **单目医学视频** 与 **AR 交互**，加入了人机交互的标注与测量模块。  

### 2.2 扩散模型的医学/图形生成与可控性  

| 论文 | 主要任务 | 关键技术 | 关键数据集 | 亮点 |
|------|----------|----------|------------|------|
| **[2] RadGazeGen** | 医学图像生成（高忠实度） | **眼动（gaze）+Radiomics** 共同控制 Text‑to‑Image Diffusion；结合专家视线与亚视觉特征 | REFLACX、CheXpert（生成图像分类/长尾学习） | 首次将 **专家注视** 作为显式控制信号，引入细粒度疾病纹理。 |
| **[13] CusConcept** | **自定义概念分解**：从单张图片中抽取多视角概念向量并用于生成 | 两阶段：**Vocabulary‑guided 分解** + **Joint Concept Refinement**；提供概念词汇库与 anchor‑weight 学习 | 自建概念分解基准 | 可对单图概念进行 **多视角、可解释** 的概念向量提取，推动概念级定制。 |
| **[20] MCGM** | **Mask‑Conditional Text‑to‑Image**：在多个主体姿态上受 mask 控制 | 在 Break‑a‑scene 基础上加入 **Mask Embedding Injection**，实现姿态条件生成 | 多主体场景 | 支持 **单图多姿** 条件化生成，提升用户交互可控性。 |
| **[33] Continual Personalization** | **持续概念学习**（不保留旧概念数据） | 利用 **Diffusion Classifier (DC) Scores** 进行 **参数空间 + 功能空间** 正则化，实现 replay‑free 持续学习 | 多数据集、多概念评估 | 在 **C‑LoRA** 等基线之上，无需额外存储实现概念保留。 |
| **[37] Feature‑Aligned Diffusion** | 提升医学合成图像 **质量 & 多样性** | 将 **专家特征** 对齐至 diffusion 中间层；兼容现有 fine‑tune 流程 | 未显式说明（实验） | 9% 生成准确度提升、SSIM 多样性提升 0.12，轻量级可叠加。 |
