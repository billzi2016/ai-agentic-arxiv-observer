# 2022-05-17 · cs.CV · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑05‑17 cs.CV 每日研究动态报告**  
（共 32 篇论文，全文基于摘要，未增添未出现信息）

---

## 一、热点方向概览  

| 方向 | 代表性论文（篇号） | 关键技术/数据集 | 主要应用场景 |
|------|-------------------|----------------|--------------|
| **视频与时序视觉** | 1、13、20、30 | Collaborative Attention Memory Network、Learnable OSG、CLIP‑Hitchhiker、Semantic‑aware SR‑GAN | 视频目标分割、视频章节检测、长视频检索、航空影像的超分辨率与分割 |
| **深度估计 / 视觉里程计** | 3、8、11、17 | Multi‑Input ResNet、UnPWC‑SVDLO、DynPL‑SVO、GraphMapper | 自动驾驶伪 LiDAR、无监督激光里程计、动态场景下立体视觉里程计、基于场景图的导航 |
| **多模态 Transformer 与大模型** | 5、15、23、24、27 | Modality‑Aware Transformer、MulT、ViT‑Adapter、AvatarCLIP、Masked Image Modeling (Transformer) | 文档信息抽取、全任务共享视觉、密集预测适配、零样本 3D Avatar、医学影像联邦学习 |
| **语义/实例分割的损失与度量** | 2、12、19、30、31 | RAML、Blob loss、ColonFormer、Semantic‑aware SR‑GAN、隐私保密配准 | 开放世界异常分割、实例不平衡、结肠息肉、超分辨率+分割、隐私受限医学配准 |
| **少样本 / 度量学习** | 2、9、25 | RAML+MCA、Uncertainty‑Based Network、属性‑对象视觉特征解耦 | 开放世界增量分割、Few‑shot 图像分类、可组合属性‑对象零样本学习 |
| **遥感与几何图学习** | 6、10、18 | Pairwise Comparison Net、CellTypeGraph、Feature+Output Consistency | 场景分类、细胞空间图、建筑轮廓半监督生成 |
| **偏倚、伦理与可解释性** | 7、25、28 | VQA 数据集偏倚分析、视觉嵌入解耦、RARITYNet | VQA 性别/种族偏见、属性‑对象零样本可解释性、情感表情识别 |
| **文本/字符视觉** | 14、26、29 | 检测遮罩、端到端场景文字、低光增强 | 噪声文档 OCR、机器人定位文字、低光图像恢复 |
| **其他创新** | 4、21、22、32 | 线性 Flicker 去除、EISEN、Self‑supervised 关节模型、质量估计 surrogate | 事件相机去闪、无监督分割、可动形状学习、医学分割质量预测 |

> **总体趋势**：2022 年 5 月的 CV 论文呈现“**多模态、大模型+任务统一**”与“**自监督/弱监督**”的双驱动；在**自动驾驶**与**医学影像**两大应用场景中，**隐私保护**、**数据异构**（如联邦学习）以及**少样本学习**的技术需求尤为突出。与此同时，**算法公平性**的审视（VQA 偏见）开始进入主流。

---

## 二、代表性工作详解  

### 1️⃣ 视频与时序视觉  

| 论文 | 创新点 | 方法细节 | 实验与数据 |
|------|--------|-----------|------------|
| **[1] Collaborative Attention Memory Network for Video Object Segmentation** | 在 CFBI 系列的基于匹配的分割框架上加入 **对象上下文** 与 **Feature Pyramid Attention (FPA)**，并通过 **ensemble** 融合 STM 与改进的 CFBI，显著抑制因首帧外观稀少导致的错误分割与遮挡漂移。 | - 对象上下文：仅聚合与当前像素同类的像素；<br>- FPA：对高层特征做空间金字塔注意力；<br>- Ensemble：STM 与 refined CFBI 共同推理。 | 在 **YouTube‑VOS 2021** 挑战中取得第 6 名（总分 83.5%），证明在真实视频中的鲁棒性。 |
| **[13] Learnable Optimal Sequential Grouping for Video Scene Detection** | 将 **Optimal Sequential Grouping (OSG)** 的全局优化公式引入 **可学习的深度网络**，提出三种学习方式：<br>① 端到端嵌入学习；② OSG‑guided loss；③ 直接在 OSG 流程中学习。 | - OSG 通过动态规划在全局最优分段；<br>- 引入可微分的 **嵌入层** 与 **损失函数**，使网络在监督下学到更符合章节划分的特征。 | 在 **TVSum**、**SumMe** 等视频章节基准上均优于传统无监督 OSG 与最新的深度学习基线。 |
| **[20] A CLIP‑Hitchhiker's Guide to Long Video Retrieval** | 通过 **加权均值**（基于查询得分的帧权重）聚合 CLIP 对每帧的图像‑文本嵌入，显著提升长期视频检索性能，且实现 “**简洁即是最强**”。 | - 采用 CLIP 预训练的 **image‑text** 编码器；<br>- 对每帧计算与查询的相似度得分，作为权重；<br>- 加权求和 → 视频级向量。 | 在 **MSRVTT‑Long**、**ActivityNet‑Captions** 等长视频检索基准上，以 **单一线性加权** 超越所有复杂时间建模方法。 |
| **[30] Semantically Accurate Super‑Resolution GAN** | 将 **语义分割** 任务的评估指标嵌入 **GAN** 超分辨率的训练目标，形成 **任务感知的 SR**。提出 **domain‑specific feature loss**，让 4×、32× 超分辨率图像在后续分割任务上提升 **11.8% / 108%**（平均）准确率。 | - 生成器负责放大航拍影像；<br>- 判别器兼顾视觉真实性与分割特征；<br>- 额外加入基于 **Nearmap** 航拍数据的 **语义感知 loss**（利用预训练分割网络特征）。 | 在 **Nearmap** 航空影像（5‑7 cm/pixel）上验证，兼顾视觉质量与分割精度。 |

> **非专业读者科普**：这些工作都在解决“**如何让机器理解视频中随时间变化的内容**”。第 1 篇通过让模型更好地记忆和关注目标的细节，避免因目标外观变化而失误；第 13 篇让机器像人类一样“先划章节后看”，把视频按语义段落切分；第 20 篇则把强大的图像‑文本模型 CLIP “套”进视频里，用一种简单的加权方式让机器更快找到想要的长视频；第 30 篇则把“把低分辨率图像变高清”与“帮后面的分割任务更准确”两件事合并训练，实现双赢。

### 2️⃣ 深度估计 / 视觉里程计  

| 论文 | 创新点 | 方法细节 | 实验与数据 |
|------|--------|-----------|------------|
| **[3] Efficient Stereo Depth Estimation for Pseudo LiDAR** | 采用 **多输入 ResNet 编码器** 的自监督立体深度网络，生成 **伪点云**（pseudo‑LiDAR），在不使用激光雷达的情况下逼近激光测距精度。 | - 多路输入：左图、右图、以及其他视差线索；<br>- 自监督损失包括 **左‑右一致性**、**结构相似性**；<br>- 输出深度图后直接投影为点云。 | 在 **KITTI** 深度基准上取得领先的 **RMSE**，且生成的伪点云计算速度 **显著快于** 传统方案。 |
| **[8] UnPWC‑SVDLO: Multi‑SVD on PointPWC for Unsupervised Lidar Odometry** | 将用于 **场景流** 的 **PointPWC** 迁移到 **激光里程计**，并用 **ICP‑SVD** 替代全连接姿态回归，使姿态估计更符合连续几何约束。 | - PointPWC 提取多尺度 **点级特征**；<br>- 通过场景流 → **目标点云**；<br>- 用 **SVD** 解的 ICP 直接得到 6‑DoF 位姿。 | 在 **KITTI**, **Ford Campus**, **Apollo‑SouthBay** 上的误差与最新 **SelfVoxeLO** 持平，展示了 **点级特征+几何求解** 的有效性。 |
| **[11] DynPL‑SVO: A Robust Stereo Visual Odometry for Dynamic Scenes** | 在传统点特征匹配的 SVO 框架中，加入 **线特征** 与 **动态网格** 机制，针对行人、车辆等动态场景提升鲁棒性。 | - 统一代价函数：点特征匹配误差 + 线特征重投影误差（平行/垂直分量）；<br>- **动态网格**：检测并剔除运动区域的特征；<br>- 使用 **Levenberg‑Marquardt** 优化整体重投影误差。 | 在 **KITTI** 与 **EuRoC MAV** 动态序列上，位姿误差 **提升 20%+**，优于所有公开 SVO 系统。 |
| **[17] GraphMapper: Efficient Visual Navigation by Scene Graph Generation** | 训练机器人在探险时 **同步构建 3D 场景图**（Scene Graph）并学习导航策略，实现 **更少交互** 即可获得有效路径。 | - 同时优化 **图生成**（节点‑边）与 **导航奖励**；<br>- 采用 **图卷积网络** 对场景图进行编码，指导动作选择。 | 在 **Habitat**、**AI2‑THOR** 环境中，收敛速度比仅基于视觉的 Reinforcement Learning 快 **≈30%**，且生成的场景图可用于后续任务（如物体检索）。 |

> **科普**：这些工作都在让“**机器人/自动驾驶**”不依赖昂贵的激光雷达或在拥挤环境中迷路。第 3 篇把两个摄像头的图像直接变成“伪激光点云”；第 8 篇把点云的细粒度特征送进几何求解器，像传统 ICP 一样计算位姿，却不需要手工特征；第 11 篇在有行人跑来的街道里，还能靠点‑线组合算出自己的运动；第 17 篇则让机器人边走边绘制“一张地图”，用这张图来决定怎么走，省下大量试错。

### 3️⃣ 多模态 Transformer 与大模型  

| 论文 | 创新点 | 方法细节 | 实验与数据 |
|------|--------|-----------|------------|
| **[5] MATrIX – Modality‑Aware Transformer for Information eXtraction** | **模态感知相对偏置**（learned modality‑aware relative bias）使 Transformer 在视觉文档（表单、发票等）中灵活调节跨模态注意力。 | - 单一 token 序列同时包含 **空间、视觉、文本** 信息；<br>- 在自注意力中加入 **模态权重偏置**，区分文本‑文本、文本‑视觉等交互。 | 在 **FUNSD**, **CORD**, **RVL‑CDIP** 三大 VDU 基准上均超过强基线（如 LayoutLM、BROS），验证了跨模态偏置的有效性。 |
| **[15] MulT – An End‑to‑End Multitask Learning Transformer** | 基于 **Swin‑Transformer** 共享特征，搭配 **任务特定解码头** 与 **跨任务共享注意力**，一次训练即可完成6项视觉任务（深度、分割、重光照、法向、关键点、边缘）。 | - **共享 Encoder**：提取统一视觉表示；<br>- **Task Decoder**：每任务一组 Transformer‑based Decoder；<br>- **跨任务注意力**：在 Decoder 中引入其他任务信息的查询。 | 在 **Multi‑Task Benchmark (MTB)**、**NYU‑Depth V2** 等数据集上，所有任务的指标均超越最先进的 **MT‑CNN** 与单任务 Transformer，且在跨域 **Cityscapes → BDD** 迁移时保持稳健。 |
| **[23] Vision Transformer Adapter for Dense Predictions** | **ViT‑Adapter** 通过 **无预训练的轻量适配层** 为纯 ViT 注入卷积式空间先验，使其在 **目标检测、实例/语义分割** 上逼近专为视觉设计的 Transformer。 | - Adapter：在每个 ViT Block 的 **FFN 前后** 加入 **卷积‑BN‑ReLU** 小模块；<br>- 只在下游任务训练，不需要额外大规模视觉预训练。 | 在 **COCO test‑dev** 上，ViT‑Adapter‑L 获得 **60.9 box AP** / **53.0 mask AP**，刷新了纯 ViT 在密集预测上的记录。 |
| **[24] AvatarCLIP – Zero‑Shot Text‑Driven Generation & Animation of 3D Avatars** | 利用 **CLIP** 进行 **几何、纹理、动作** 的零样本监督，实现仅用自然语言描述即可生成并驱动 3D 人形 avatar。 | - **形状 VAE**：在文本条件下生成粗形状；<br>- **体渲染模型**：细化几何并合成纹理；<br>- **运动 VAE + CLIP‑guided参考合成**：把文字转成对应动作序列。 | 在自建的 **AvatarBench**（多种体型、动作）上，定性展示了从 “a tall female with a red dress dancing” 到对应三维
