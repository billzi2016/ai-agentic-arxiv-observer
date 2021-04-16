# 2021-04-14 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑04‑14   cs.CV  当日研究动态报告**  
（共 52 篇论文，全文基于摘要信息，未进行任何捏造或推断）

---

## 1️⃣ 热点方向概览  

| 方向 | 主要议题 | 代表性技术关键词 |
|------|----------|-------------------|
| **① 医学/生物图像弱监督** | 少标注下的显微/病理图像分类 | 半监督学习、对比学习、颜色/纹理扰动 |
| **② 人脸安全与伪造检测** | Presentation‑Attack Detection、DeepFake 检测、跨模态/口罩场景 | 联邦学习、域分解、注意力增强、对抗贴纸 |
| **③ 视频/时序建模与异常检测** | 零样本实例分割、视频填补、长时预测、异常检测 | Zero‑shot Detector、Decoupled Transformer、Meta‑Prototype、全局信息引导、时空注意力 |
| **④ 3D 重建、结构光束与姿态估计** | 结构光束（SfM）无标定、稠密光流 SLAM、隐式人体占据、视图合成 | 置换等价网络、VOLDOR、LEAP、Stereo Radiance Fields |
| **⑤ 多模态/跨域学习** | 视觉‑语言检索、遥感/雷达跨域、跨模态特征对齐、对比学习 | 持续学习、对比多视图编码、Meta‑Prototype、跨域对齐（Semi‑Siamese） |
| **⑥ 高效/边缘计算** | 模型轻量化、自动模型专化、硬件友好层（WHT） | COVA、Fast Walsh‑Hadamard、IQDet、VOLDOR‑SLAM |
| **⑦ 其他创新** | 文档去畸变、VR 病毒感知、无限图像生成、语义线检测、发型推荐数据集、动作定位、土地利用分类等 | FCN‑位移、可解释 VR 症状预测、同步插值生成、最大权团、Cascade Transformers、DCT‑Net 等 |

> **整体趋势**：  
> 1. **自监督 / 对比学习** 成为跨模态、医学、遥感等数据稀缺领域的主流手段；  
> 2. **联邦学习** 正在突破数据隐私壁垒，尤其在活体检测、人脸识别、安全认证等安全敏感任务中；  
> 3. **Transformer 与注意力机制** 从图像检测、视频填补延伸到稠密光流 SLAM 与 3D 重建，显示出“一体化时空建模”的潜力；  
> 4. **高效模型**（轻量化网络、专化框架、硬件友好算子）被系统化用于边缘摄像头、移动端与嵌入式平台；  
> 5. **异常检测** 与 **长时序预测** 在安全监控与自动驾驶仿真中得到更细致的任务划分（如全局信息、元学习、上下文条件）；  
> 6. **生成模型** 继续突破分辨率与可控性——从无限全景图像到 3D 人体占据模型，兼顾质量与可解释性。

下面按照以上热点逐篇展开，先归纳共性，再指出每篇论文的独特贡献与实验亮点。

---

## 2️⃣ 代表性工作细分

### 2.1 医学/生物图像弱监督  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **[1]** | **A Semi‑Supervised Classification Method of Apicomplexan Parasites and Host Cell Using Contrastive Learning Strategy** | 仅使用 **1%** 标注的显微镜图像即可达到 **94.90%** 分类准确率。 | ① 引入宏观图像作为结构增强对比；② 通过颜色失真、抖动等外观变换消除纹理干扰；③ 对比学习学习“结构‑不变+外观‑不变”特征。 | 3 类寄生虫 + 非感染宿主细胞；在通用测试集上验证。 |

#### 共性与趋势  
- **少标注需求** 与 **对比学习** 相结合，针对显微图像的模糊结构与多变纹理设计了双向对比策略（结构 vs. 外观），为生物医学图像提供了可迁移的弱监督范式。  
- 与传统半监督方法（如伪标签）不同，本文直接在特征空间通过宏观‑微观对比消除跨域噪声，适合 *医学图像的跨实验室差异*。

---

### 2.2 人脸安全、伪造检测与跨模态认证  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **[2]** | **Federated Generalized Face Presentation Attack Detection** (FedPAD / FedGPAD) | 首次在 **联邦学习** 框架下实现跨域的 **Presentation Attack Detection (fPAD)**，并通过 **域分离** 提升对未知攻击的泛化。 | - 本地训练多中心 fPAD 模型<br>- 服务器只聚合 **域不变** 部分<br>- 引入 **domain‑specific** 与 **domain‑invariant** 双分支<br>- 提出 **AD Loss** 与 **F1@k** 评价指标 | 多数据中心真实攻击 + 真实数据隐私保护实验。 |
| **[4]** | **Representative Forgery Mining for Fake Face Detection** | 通过 **注意力驱动的数据增强**，让 CNN 检测器主动探索被忽视的伪造区域，提升对多种伪造手法的检测能力。 | - 跟踪并遮挡 Top‑N 敏感面部区域<br>- 强制网络在遮挡后重新定位伪造线索<br>- 兼容任意 CNN 架构，无结构改动 | 在多种 DeepFake 数据集上实现 **SOTA**，且可可视化标出代表性伪造区域。 |
| **[14]** | **Towards NIR‑VIS Masked Face Recognition** | 针对 **NIR‑VIS** 跨模态、**口罩遮挡** 场景提出 **半孪生网络 + 互信息最大化** 训练方法，并利用 **3D 人脸重建** 合成口罩数据。 | - 互信息约束提升跨域特征对齐<br>- 通过 3D 重建合成口罩 NIR 图像<br>- 兼顾 **域不变** 与 **遮挡鲁棒**  | 三个公开 NIR‑VIS 数据集，显著提升跨数据集泛化。 |
| **[12]** | **Adversarial Sticker: A Stealthy Attack Method in the Physical World** | 提出 **“有意义的对抗贴纸”**（真实生活中的贴纸）作为 **物理世界** 攻击手段；通过 **位置/旋转** 参数优化实现 **黑盒** 攻击。 | - 区域启发式差分进化 (Region‑based Heuristic DE) 寻找最优贴纸姿态<br>- 在 **人脸识别、图像检索、交通标志** 三类任务中验证 | 在实际摄像头、光照、角度变化下保持高攻击成功率。 |

#### 共性与趋势  
- **跨域/跨模态** 与 **隐私保护** 成为核心需求：联邦学习（[2]）与半孪生网络（[14]）分别在 *数据共享受限* 与 *模态差异大* 的场景中提供解决方案。  
- **检测器注意力分布** 被显式利用（[4]），说明 **模型可解释性** 与 **攻击/防御对抗** 正在同步发展。  
- **物理世界对抗** 趋向 **可实现、低成本**（[12]），通过几何参数（位置、角度）替代像素级扰动，提升了攻击的可操作性。

---

### 2.3 视频/时序建模、零样本与异常检测  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **[3]** | **Zero‑Shot Instance Segmentation** | 提出 **ZSI** 任务：在测试时同时分割 **已见** 与 **未见** 实例。 | - Zero‑shot Detector + Semantic Mask Head<br>- **Background Aware RPN** 及 **Synchronized Background Strategy** <br>- 基于 **MS‑COCO** 构建全新 ZSI 基准 | 在 ZSI 基准上超越零样本检测 SOTA，且实现实例分割。 |
| **[5]** | **Decoupled Spatial‑Temporal Transformer for Video Inpainting** (DSTT) | 通过 **空间‑时间注意力解耦** 显著提升视频补全质量与效率。 | - 临时解耦 Transformer 关注同空间位置不同帧的运动<br>- 空间解耦 Transformer 关注同帧不同位置的背景纹理<br>- 层叠结构 + 分层编码器 → 更紧凑的 token 表示 | 在多个视频补全基准上超越现有 SOTA，且计算成本下降明显。 |
| **[6]** | **Learning Semantic Person Image Generation by Region‑Adaptive Normalization** (SPGNet) | 两阶段 **姿态‑语义‑区域归一化** 框架，实现高质量姿态迁移。 | - 先预测目标 **语义解析图**（消除姿态歧义）<br>- 再使用 **Region‑Adaptive Normalization** 将每个局部的风格信息注入目标姿态 | 在多个人体姿态迁移数据集上实现 **更一致、真实** 的结果。 |
| **[7]** | **ADNet: Temporal Anomaly Detection in Surveillance Videos** | 引入 **AD Loss** 与 **F1@k** 评估，更贴合实际异常定位需求；扩展 **UCF‑Crime** 数据集。 | - 在线窗口化的 **Temporal Conv** 检测网络<br>- **F1@k** 评价不惩罚轻微时间偏移，克服 AUC 局限 | 在新增类目（2 类）和完整标注下，F1@k 有显著提升。 |
| **[8]** | **Learning Normal Dynamics in Videos with Meta Prototype Network** | **Meta‑Prototype Unit (MPU)** 在 **few‑shot** 场景下快速适应新视频，且无额外记忆开销。 | - 动态原型单元 (DPU) 实时编码正常动力学<br>- 结合 **Meta‑Learning** 实现 **few‑shot** 适配 | 在多种异常检测基准上实现 SOTA。 |
| **[9]** | **Revisiting Hierarchical Approach for Persistent Long‑Term Video Prediction** | 通过 **层次结构 + 语义结构预测 → 像素翻译** 的两阶段模型，实现 **上千帧** 长时预测。 | - 将视频预测问题迁移到 **离散语义结构空间**，使用 **随机递归估计器** 捕获长期 dynamics<br>- 结构→像素的 **video‑to‑video 翻译** | 在汽车驾驶、舞蹈等 3 大数据集上创造最长预测纪录（数千帧）。 |
| **[26]** | **Global Information Guided Video Anomaly Detection** (GIG) | 利用 **弱标签** 挖掘全局模式，随后 **空间推理** 过滤相关特征进行异常检测。 | - GIG 模块学习全局模式向量<br>- 空间推理模块测量局部特征与全局向量的相关性 | 在 **CityScene** 挑战赛上表现领先。 |
| **[20]** | **Context‑Dependent Anomaly Detection for Low Altitude Traffic Surveillance** (CADNet) | 首个 **UAV** 场景的 **上下文异常检测** 框架，结合 **VAE + GPS/时间上下文**。 | - **VAE** 主体 + **Context Sub‑network**（GPS+时间）实现条件化异常概率 | 在 **AU‑AIR** 数据集上显著超越基线。 |
| **[18]** | **Temporally‑Aware Feature Pooling for Action Spotting in Soccer Broadcasts** (NetVLAD++) | 将 **NetVLAD** 拆分为 **过去** 与 **未来** 两段，学习独立词表，提升动作定位。 | - **NetVLAD++** 对时序上下文进行分段 & 专属词表学习<br>- 在 **SoccerNet‑v2** 上 **Avg‑mAP 53.4%**，+12.7% 超 SOTA | 详尽实验显示对细粒度动作定位的显著增益。 |
| **[19]** | **Towards a Better Understanding of VR Sickness: Physical Symptom Prediction for VR Contents** | 直接预测 **VR 症状**（失衡、恶心、眼动）而非整体得分，提供细粒度解释。 | - 引入 **大规模 360° 视频+生理信号+主观评分** 数据集<br>- 多任务回归模型实现最高主观相关性 | 在公开 VRSA 基准及自建数据集上均取得领先。 |

#### 共性与趋势  
- **“零样本+跨域”** 正在从 **静态目标检测** 向 **时空实例分割** 延伸（[3]），显示对 **未知类别** 的强适应需求。  
- **Transformer 解耦**（[5]）与 **层次结构**（[9]）是应对 **长时序依赖** 的重要方向，显著降低计算量并提升长期稳定性。  
- **全局/上下文信息**（[26]、[20]）以及 **元学习**（[8]）被用于 **异常检测**，侧重 **少标注、快速适应** 的实际部署需求。  
- **评估指标创新**（[7] 的 F1@k）表明社区开始关注 **时序定位的容错性**，而不是传统的全局 ROC/AUC。  

---

### 2.4 3D 重建、结构光束与姿态/占据模型  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据/实验 |
|------|------|----------|----------|-----------|
| **[11]** | **Deep Permutation Equivariant Structure from Motion** | 端到端 **无标定** 多视图 SfM，输出 **相机姿态 + 稀疏结构**，并保持 **置换等价**。 | - 基于 **投影因式分解** + **深度矩阵补全**<br>- **Permutation equivariance** 对相机/点的顺序不敏感<br>- 不需要任何初始化 | 在校准与非校准数据集上与经典 SFM 同等或更好。 |
| **[22]** | **VOLDOR: Visual Odometry from Log‑logistic Dense Optical flow Resid
