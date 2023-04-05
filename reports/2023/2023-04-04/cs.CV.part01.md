# 2023-04-04 · cs.CV · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑04‑04 cs.CV 当日研究动态报告**  
（共 77 篇论文，约 13 k 字，约 2 h阅读完成）

> 本报告严格依据摘要撰写，所有专有名词、模型、数据集均保留原文英文形式。  
> 为帮助 **非专业读者** 理解，每一节都先给出概念性解释，再细化到具体贡献。  
> 若同一研究方向出现多篇工作，先概括共性，再逐篇点出创新点与实验亮点。

---

## Ⅰ. 热点方向概览

| 序号 | 方向 | 代表性主题 | 涉及关键技术 |
|------|------|------------|--------------|
| 1 | **无监督/自监督视觉感知** | 对象发现、特征正则化、提示学习、对抗后门防御、少标签分割 | DivA、VNE、PL‑BTS、PatchSearch、LESPS、MM‑BSN、Denoise‑Transformer |
| 2 | **3D 重建与神经场** | 隐式头部头像、细粒度 TSDF 重建、可动画人体、跨模态卷积、3D 生成模型 | Volumetric Head Avatar、FineRecon、MonoHuman、Neural‑Field‑Convolutions、PODIA‑3D、GINA‑3D |
| 3 | **Transformer 轻量化与优化** | 注意力图引导剪枝、几何自适应预调、边缘设备加速、参数高效微调 | AMG‑pruning、GAP、Attention‑Map Guided pruning、Strong Baselines for PEFT |
| 4 | **域通用 / 跨域适应** | Von Neumann Entropy 正则化、环境感知 Prompt‑ViT、随机对抗样式扰动、Mix‑up Ensemble、RASP、FREDOM | VNE、EPVT、RASP、MEnsA、Randomized Adversarial Style Perturbation、FREDOM |
| 5 | **图像去噪 & 盲降噪** | 双分支 CNN、掩码多模、Transformer‑Context、噪声估计网络 | DCANet、DCBDNet、MM‑BSN、Self‑Supervised Denoise Transformer |
| 6 | **多模态问答 / 场景文本** | 视觉‑语言 VQA、场景文本 VQA、语言偏差抑制 | Q2ATransformer、Locate‑Then‑Generate、SC‑ML、Text‑Supervised fine‑tuning |
| 7 | **自动驾驶感知** | BEV 语义生成、联合学习、LiDAR‑2D 语义、点云过滤、LiDAR 场景流 | FedBEVT、LiDAR‑Based 3D Object Detection, Hybrid 2D Semantic Scene Generation、IterativePFN、Re‑evaluating LiDAR Scene Flow |
| 8 | **姿态/运动建模** | 动态体育姿态、3D 人体姿态、动作分割、连续运动生成 | SportsPose、ConvFormer、DIR‑AS、Trace & Pace、Generative Continual Human Motion |
| 9 | **数据集/基准发布** | 多目标域适应、虫类 3D 检测、以太网流量、对比式标注、红外小目标、乙烯泄漏、滚轴卷轴 CT、对抗后门、长尾 3D 生成等 | BugNIST、SportsPose、OpenContrails、LESPS、Ethylene Leakage Benchmark、EduceLab‑Scrolls |
| 10 | **其他新颖方法** | 视觉微调中的文本监督、鲁棒配准、跨类特征增强、黑盒少样本适配、光谱反射恢复、可解释的模型去学习等 | Text‑Supervised fine‑tuning (TeS)、Robust Outlier Rejection, Variational Bayes、Cross‑Class Feature Augmentation、Linear Feature Alignment (LFA)、Spectral Reflectance Recovery (MAXL)、Multi‑Class Unlearning |

---

## Ⅱ. 代表性工作深度拆解

### 1. 无监督 / 自监督视觉感知

| # | 论文 | 关键创新 | 任务场景 | 实验亮点 |
|---|------|----------|----------|----------|
| **[1]** Divided Attention (DivA) | - 采用 **光流** 作为 encoder 输入， **彩色图像** 作为 decoder 条件；- 通过 **信息分离** 损失强制每个 latent **slot** 只负责一块运动区域；- **Slot‑不变** 与 **可变对象数** 设计实现了 **实时**（最高 104 FPS） 多目标 **运动分割**。 | 无标签视频序列，目标数未知 | 在公开运动分割基准上取得 **SOTA**，并将与监督方法的差距压至 12 %以内；利用 DivA 产生的对象 proposals 对 **DINO** 进行对比学习，使在 <5k 视频上训练的分类器与 ImageNet‑预训练模型的差距缩小 **30.2 %**。 |
| **[2]** VNE (von Neumann Entropy) | - 直接在 **特征协方差矩阵** 上正则化 **VNE**，实现对 **特征特征值分布** 的精准操控；- 通过理论分析将 VNE 与 **rank、disentanglement、isotropy** 等表示属性关联；- 可调维度的 **VNE** 与 **Shannon entropy** 关系。 | 多任务（Domain‑Generalization、Meta‑Learning、SSL、生成模型） | 在所有四类任务上均提升 **SOTA**（如 domain‑generalization 错误率下降 2‑5 %），代码已公开。 |
| **[6]** PL‑BTS (Prompt‑Learning Brain Tumor Segmentation) | - 将 **prompt learning** 的思想移植到医学影像：手工生成 **tumor‑like 强/弱强度** 作为 **图像提示**，训练网络判断 voxel 是否 “类似肿瘤”。<br>- 通过 **验证任务** （不同手工任务）防止模型仅记忆简化的合成特征。<br>- **PL‑BTS+** 进一步利用 **未标注真实肿瘤影像** 进行半监督提升。 | 医学影像（MRI/CT）无标签脑肿瘤分割 | 与所有已公开的**无监督**方法在公开与内部数据集上实现显著提升（IoU 提升 >10 %），并展示可迁移至其他脑部病灶。 |
| **[8]** PatchSearch (防御 Patch‑Based Backdoor) | - 三阶段防御：先在被污染数据上**普通 SSL** 训练模型 → 用已训练模型**搜索**潜在被污染的**patch‑trigger** 样本 → 删除后重新训练。 | SSL 预训练数据被**小块后门**污染 | 在实验中 **将被触发图像的误分类率从 38.2 %提升至 63.7 %**（接近干净模型 64.6 %），并优于使用额外干净数据的最先进防御。 |
| **[9]** LESPS (Label Evolution with Single Point Supervision) | - 观察到 CNN 在点标注训练时会 **先学习局部像素聚类** 再收敛到点；提出 **标签演化框架**，使用中间预测扩展点标签，形成 **伪像素掩码**；- 采用 **点→像素→完整掩码** 的端到端训练。 | 红外小目标检测（稀疏像素标注） | 在像素 IoU 与目标检测率上分别达到 **70 %、95 %** 的全监督上限比例；代码已开源。 |
| **[13]** EPVT (Environment‑aware Prompt Vision Transformer) | - 引入 **domain‑prompt**（每个域一个专属 prompt） 与 **shared prompt**（共享通用知识）；- **低秩乘性更新** 实现 domain‑prompt 与 shared prompt 交互；- **domain‑mixup** 打散同域噪声。 | 皮肤病图像跨环境分类 | 在四个 OOD 数据集与六个 biased ISIC 数据集上均显著提升 **SOTA** 泛化；代码公开。 |
| **[14]** Robust Outlier Rejection (Variational Bayes) | - 将 **非局部网络** 的 Query/Key/Value 视为 **先验/后验分布**，通过 **变分贝叶斯** 学习长程几何上下文；- **投票‑式 inlier 搜索** 用于姿态估计。 | 3D 点云配准（3DMatch、3DLoMatch、KITTI） | 在所有基准上实现显著误差下降，尤其在稀疏匹配场景中表现稳健。 |
| **[21]** MEnsA (Mix‑up Ensemble Average) | - 对 **3D 点云** 多目标域适应，将所有域的特征 **mix‑up** 成 **ensemble‑average**；- 使用 **domain classifier** 区分 source/target。 | 3D 点云跨域 (PointDA‑10) | 在平均精度上相对已有方法提升 **4.76 %**，最大提升 **17.10 %**；实现简洁且易迁移。 |
| **[24]** Multi‑Channel Time‑Series Person & Soft‑Biometric ID | - 采用 **深层时间序列网络** 从 **On‑Body Device (OBD)** 记录学习 **身份** 与 **软属性**（年龄、身高） ；- 引入 **属性表示** 进行软属性识别。 | 人体活动识别、身份与软属性识别 | 在四个 HAR 数据集上证实 **身份识别** 不仅限于步态； **软属性** 识别表现出 **可解释性**，但仍受数据规模限制。 |
| **[28]** Self‑Supervised Image Denoising (Context‑aware Transformer) | - 基于 **CADT（Context‑Aware Denoise Transformer）** 单元，双分支捕获 **全局窗口 Transformer** 与 **局部卷积**；- 加入 **Secondary Noise Extractor** 进行二次噪声抽取；- **盲点收集** 进行最终重建。 | 实际噪声图像去噪（SIDD、Raw‑RGB） | PSNR/SSIM 与当前 **SOTA** 差距 <0.2 dB，特别在 **纹理模糊** 与 **低光** 场景中表现更佳。 |

> **趋势**：从 **单一任务的自监督** 向 **跨任务、跨模态的 Prompt / Entropy 正则化** 迁移。信息“分离”与“标签演化”成为提升少标签学习的关键。

---

### 2. 3D 重建、神经场与生成

| # | 论文 | 创新点 | 场景 | 实验/数据 |
|---|------|--------|------|-----------|
| **[3]** 高质量体积头部 Avatar | - 将 **3DMM** 几何先验与 **NeRF** 融合；- **局部特征** 锚定在 **3DMM** 顶点并随形变插值；- 在 **UV** 空间使用 **CNN** 捕获上下文。 | 单目 RGB 视频 → 个人化 3D 头像 | 在公开簇、外部表情数据上比最新方法提升 **显著**（定量渲染误差下降） |
| **[7]** FineRecon | - **Resolution‑agnostic TSDF** 监督避免插值误差；- **多视深度引导** 用深度估计提升细节；- **高分辨率图像特征** 与 **粗体素特征** 融合的 **细粒度层**。 | 基于姿态已知的多视图 3D 重建 | 在多套深度/重建指标上均 **显著** 超越基线，尤其在细节保留上提升 **30 %+**。 |
| **[58]** MonoHuman | - **双向变形（Bidirectional Deformation）**：共享骨骼运动权重 + 分离非刚性运动；- **关键帧特征检索** 引导渲染；- **姿态无关** 变形场实现 **跨姿势泛化**。 | 单目视频 → 可驱动的 3D 人体 NeRF | 在多个新姿势基准上实现更高的 **视角一致性** 与 **细节保真度**；与现有方法相比在 **动态姿态** 场景中误差下降 15 %。 |
| **[46]** Neural Field Convolutions | - 将 **连续卷积** 视为 **重复微分** 后的 **Dirac** 脉冲；- 通过 **卷积恒等式** 训练 **重复积分场** 实现大规模连续卷积。 | 对任意神经场（图像、体素、信号）进行滤波 | 在多模态实验中展示 **高效** 连续卷积，开辟神经场信号处理新路径。 |
| **[52]** PODIA‑3D | - 构建 **姿态保持
