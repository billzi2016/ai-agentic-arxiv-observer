# 2021-12-23 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑23 计算机视觉（cs.CV）每日研究动态报告**  
*共 38 篇论文（第 1/1 部分）*  

---

## 一、热点概览  

| 研究方向 | 关注焦点 | 典型代表 |
|--------|----------|----------|
| **鲁棒人脸 & 情感分析** | 大姿态、遮挡下的人脸关键点定位；面部表情驱动的心理特征预测；隐私友好的联邦人脸识别 | SCPAN （[1]）· FedFR （[14]）· “Face→Personality” （[11]） |
| **医学影像弱监督 & 评价规范** | 少量标注的异常定位、数据不平衡对模型评价的影响、注意力提升诊断可信度 | HAM （[4]）· 皮肤病变注意力实验 （[26]）· 类别不平衡评估研究 （[36]） |
| **域泛化 & 稳定预测** | 多视角元学习、预测阶段的不确定性建模、对抗式GAN检测 | MVDG （[2]）· NeRD++ （[18]）· GAN检测 （[19]）· 视觉里程计不确定性 （[33],[34]） |
| **Few‑Shot / 元学习** | 结构化对比学习、姿态自适应混合、时空对齐、图/骨骼数据的对齐 | Dual‑Path 结构对比 （[6]）· PADMix （[12]）· JEANIE （[23]） |
| **三维重建 / 神经辐射场** | 双扩散特征、无模板自监督动画、从散乱视频中恢复可动画模型 | DD‑NeRF （[8]）· BANMo （[28]） |
| **多模态与跨模态检索** | 文本‑视觉融合、布局感知、查询正则化、语言‑视觉联合预训练 | InstaIndoor （[10]）· LaTr （[13]）· QB‑Norm （[29]）· SLIP （[27]） |
| **注意力/Transformer 改进** | 局部自注意力增强、语义注意、跨模态注意、显式视图加权 | ELSA （[32]）· SeMask （[30]）· AMVDSN （[15]）· 基于布局的Transformer （[13]） |
| **隐私、安全 & 生成模型** | 对抗式视觉描述子、GAN 图像检测、流形约束GAN、合成负样本 OOD 检测 | NinjaDesc （[31]）· Manifold‑GAN （[21]）· GAN‑Detect （[19]）· Synthetic‑Negative OOD （[35]） |
| **大规模数据集 & 标注工具** | 自动/半自动标注、合成人体数据、自动驾驶传感套件 | PandaSet （[20]）· HSPACE （[37]）· TagLab （[24]）· Digital‑Edition Layout （[25]） |
| **其他创新** | 基于随机点的水平集分割、Fourier‑Mask 实例分割、属性增强的零样本学习等 | Random‑Point Level‑Set （[5]）· FourierMask （[16]）· Attribute‑Aug ZSL （[17]）· Cloud‑Removal GAN （[38]）|

---

## 二、细分领域代表性工作

### 1. 人脸关键点与情感/身份识别  
| 论文 | 核心贡献 | 方法要点 | 任务/实验 | 关键结果 |
|------|----------|----------|-----------|----------|
| **[1] Robust and Precise Facial Landmark Detection by Self‑Calibrated Pose Attention Network (SCPAN)** | 首次将 **半监督** 与 **姿态注意** 融合，实现在大姿态、强遮挡下的人脸关键点定位。 | - **Boundary‑Aware Landmark Intensity (BALI) field**：把边界信息与关键点强度场融合，提供更强的形状约束。<br>- **Self‑Calibrated Pose Attention (SCPA)**：在无标签数据上通过自校准机制与姿态掩码生成自监督信号。 | 在 **300‑W、AFLW‑2000‑3D、WFLW** 等公开基准上评估。 | 在所有基准上 **超越** 现有最先进（SOTA）方法，尤其在 **姿态 > 60°** 或遮挡率 > 40% 的子集上误差下降 **约 15%**。 |
| **[11] Your Face Mirrors Your Deepest Beliefs** | 用 **面部情绪识别 (FER)** 结合 **梯度提升树** 预测人格与道德价值。 | - 受试者观看 15 段多类型短视频，实时记录面部表情情绪向量。<br>- 同时收集四套标准化问卷（NEO‑FFI, Moral Foundations, Schwartz, DOSPERT）。<br>- 使用 **Gradient‑Boosted Trees** 学习情绪序列 → 人格/价值映射。 | 85 位受试者 → 5‑fold 交叉验证。 | 预测 **准确率最高 86%**（部分人格维度），证明 **多视频情绪组合** 优于单视频。 |
| **[14] FedFR: Joint Optimization Federated Framework for Generic and Personalized Face Recognition** | 在 **联邦学习** 框架下，兼顾 **全局通用特征** 与 **本地个性化** 人脸识别。 | - 主干网络在服务器端通过 **FedAvg** 进行通用特征学习。<br>- **Decoupled Feature Customization**：每个客户端在本地额外训练一个小型 **特征定制层**，实现个性化。 | 在 **LFW、MegaFace、私有 FL 场景** 上对比 **FedAvg、FedProx** 等。 | 全局识别 **提升 2‑3%**，本地个性化 **提升 4‑6%**，首次在联邦设置中报告 **personalized FR**。 |

**趋势**：把 **姿态/边界先验** 融入关键点检测；**情绪序列 + 多模态问卷** 能捕获深层心理特征；**联邦学习** 正在向 **个性化** 方向演进，解决隐私和性能的双重需求。

---

### 2. 医学影像：弱监督定位、评估与注意力  
| 论文 | 核心贡献 | 方法要点 | 任务/数据 | 关键结果 |
|------|----------|----------|-----------|----------|
| **[4] Learning Hierarchical Attention for Weakly‑supervised Chest X‑Ray Abnormality Localization and Diagnosis (HAM)** | 提出 **层次注意力** 结构，将 **激活层** 与 **梯度层** 融合，实现 **弱监督** 的异常定位。 | - **显式序数注意约束**：保证注意力图在层次上递增。<br>- **统一激活+梯度注意**：联合优化分类与定位。 | **NIH ChestX‑ray14** 和 **CheXpert**（仅使用图像标签，无框标注）。 | 相比 **Grad‑CAM、Bag‑Net** 等基线，定位 **mIoU 提升 6–8%**；分类 **AUROC 与SOTA 持平**。 |
| **[26] Assessing the Impact of Attention and Self‑Attention Mechanisms on the Classification of Skin Lesions** | 系统评估 **传统注意力模块** 与 **自注意力 (Transformer)** 在皮肤病变分类上的贡献。 | - 在 **ResNet‑50** 上插入多种 **注意力模块**（SE、CBAM、ECA）。<br>- 引入 **ViT‑style 自注意力** 作为对比。 | **Skin Cancer MNIST**（7 类） | **自注意力** 在 **所有设置** 下均显著提升 **≈ 2.1%** 的宏平均 F1，且对 **参数数** 的依赖较小。传统注意力提升不稳定，仅在特定超参下有效。 |
| **[36] Impact of class imbalance on chest x‑ray classifiers** | 通过文献调研 + 实验，揭示 **类别不平衡** 会导致常用指标（Accuracy、AUC）掩盖少数类性能。 | - 在 **NIH** 与 **CheXpert** 上构造不同 **正负比例**（1:1、1:5、1:10）。<br>- 同时测量 **AUROC、AUPRC、ECE (calibration)**。 | 同上 | 发现 **AUPRC 与 ECE** 更能反映少数类表现，建议在临床模型报告中加入 **校准误差** 与 **召回率**。 |

**趋势**：在 **弱监督** 环境下，**层次注意力** 成为提升定位可信度的关键；**自注意力** 在医学影像分类中表现出更稳健的提升；而 **评价指标** 正在向 **校准、少数类专注** 转变。

---

### 3. 域泛化、鲁棒预测与不确定性建模  
| 论文 | 核心贡献 | 方法要点 | 任务/数据 | 关键结果 |
|------|----------|----------|-----------|----------|
| **[2] MVDG: A Unified Multi‑view Framework for Domain Generalization** | **多视角元学习** + **多视图预测** 双管齐下，降低源域过拟合。 | - **训练阶段**：在每个 meta‑task 中同时走 **多条优化轨迹**，理论证明 **任务数 ↑** 能缩小 **广义界**。<br>- **测试阶段**：对同一图像生成 **多种增强视图**，做 **平均/投票**。 | **PACS、VLCS、Office‑Home** 三大 DG 基准 | 在 **所有基准** 上 **超越** 当前 SOTA（如 **Meta‑Learning DG**）约 **1.5–3%**，且训练 loss 更平滑。 |
| **[18] NeRD++: Improved 3D‑mirror symmetry learning from a single image** | 替换昂贵 **4D feature volume** 为 **紧凑 3D 相关体**，并引入 **多阶段球面卷积**。 | - 直接计算 **深度像素对应的特征相关**，生成 **3D 相关体**。<br>- **球面卷积** 在半球上搜索对称平面，利用 **球面归一化** 提升数据效率。 | **Synthetic SYMM‑3D** 和 **Real‑World SHAPES** | **推理时间下降 45%**，在 **对称平面误差** 上相较原 NeRD **提升 12%**。 |
| **[33] MDN‑VO: Estimating Visual Odometry with Confidence** | 将 **Mixture Density Network (MDN)** 融入 **CNN‑RNN** 的 VO 管线，实现 **姿态 + 不确定性** 同时预测。 | - 主干 **ResNet‑18 + LSTM** 提取时空特征。<br>- **MDN** 输出 **多高斯混合** ，不确定性通过 **混合权重** 估计（无额外标签）。 | **KITTI**、**nuScenes** | 在 **平均平移误差** 上 **比 DeepVO 低 12%**，并可 **自动检测** 失效帧（不确定性 > 阈值）。 |
| **[34] Multi‑Camera Sensor Fusion for Visual Odometry using Deep Uncertainty Estimation** | 将 **多摄像头** 的 **MDN‑VO** 输出进行 **概率融合**, 进一步提升鲁棒性。 | - 对每个相机独立预测 **6‑DoF pose + MDN**。<br>- 融合层采用 **加权贝叶斯** 方式，权重由 **预测方差** 决定。 | **nuScenes**（6 摄像头） | 同步 **单摄像头** 基准提升 **约 8%**，在光照极端和雨雾条件下仍保持 **低漂移**。 |
| **[19] Towards Universal GAN Image Detection** | 采用 **子采样网络 + 对比学习**，提升对未知 GAN 生成图像的检测鲁棒性。 | - **Sparse sub‑sampling** 降低对高频噪声的依赖。<br>- **对比学习** 让网络在 **真实vs伪造** 两类间学到 **全局统计差异**。 | 多种 **StyleGAN2、ProGAN、BigGAN** 以及 **JPEG、噪声** 失真 | 在 **
