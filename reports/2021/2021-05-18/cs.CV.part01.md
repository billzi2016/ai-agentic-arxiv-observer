# 2021-05-18 · cs.CV · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑05‑18 计算机视觉（cs.CV）每日研究动态报告**  
**全文中文撰写、依据摘要、保留英文专有名词。**

---

## Ⅰ. 当日热点概览

| 主题 | 涉及篇数 | 主要技术趋势 |
|------|----------|--------------|
| **视频感知与压缩** | 4（1,8,15,25） | 强化学习自适应压缩、全新 Video‑QA 基准、基于自注意力的实时 Polyp 分割、视觉‑语言世界模型用于室内导航 |
| **跨域/无监督学习** | 7（4,14,17,23,28,30,31） | JDOT 与原型记忆、记忆增广的复合域适配、极少数据的手术动作聚类、内容‑风格解耦的 Sim2Real、联合分布对抗适配、非接触式痛感生理信号、多人交互运动预测 |
| **三维点云与3D 重建** | 4（3,5,20,24） | 仿射不变姿态回归、Optimal‑Transport + Random‑Walk 场景流、合成视频‑3D Mesh 数据集、流形‑aware Wasserstein GAN 进行人体运动预测 |
| **小目标检测与跟踪** | 2（7,12） | 检测‑跟踪联合的 Recurrent Correlational Network、超分辨率辅助的道路小车检测 |
| **生成对抗网络与局部编辑** | 2（2,21） | LoGAN 局部特征调制、随机权重 CPPN 生成的抽象美学图像 |
| **文本识别与视觉‑语言** | 3（11,18,29） | 双阶段字符‑单词映射、Vision‑Transformer 高效 STR、视觉‑社交多模态流行度预测 |
| **医学影像与图像增强** | 3（13,15,16） | 自动初始化 Deep Active Contour、Progressively Normalized Self‑Attention Polyp 分割、HyperNetwork‑驱动的 FLOP‑受限图像增强 |
| **其他重要方向** | 6（6,9,10,19,22,27） | 弱监督密集视频描述、驾驶场景感知显著目标、开放集整体分割、压缩特征回放的在线连续学习、Transformer‑驱动的行人意图预测、数据增强在小样本人脸识别中的效用 |

> **整体趋势**：  
> 1. **自监督/无标签学习** 成为主流，尤其在跨域适配、稀疏点云、手术动作等数据匮乏场景。  
> 2. **强化学习与元学习** 被用于感知系统的自适应配置（如视频压缩比、采样率）。  
> 3. **Transformer 与自注意力** 继续渗透到实时医学视频、文字识别、意图预测等高效轻量模型。  
> 4. **合成数据与跨模态世界模型**（SAIL‑VOS 3D、Pathdreamer）为缺乏标注的 3D/导航任务提供了数据和方法论支撑。

---

##Ⅱ. 代表性工作细分解读

### 1. 视频感知与压缩  
- **Reinforcement Learning for Adaptive Video Compressive Sensing**  
  - **任务**：在视频快照压缩成像（Video SCI）中自适配压缩比 **B**。  
  - **方法**：将 RL 代理与多种 CNN 重建网络联合训练，使系统在不同场景下实时决定采样帧数；亦使用目标检测网络的直接检测分数作为奖励信号。  
  - **意义**：首次在 SCI 系统中引入决策层，实现低成本、实时的压缩比例调节，为视频 SCI 向实际部署迈进。  

- **NExT‑QA: Next Phase of Question‑Answering to Explaining Temporal Actions**  
  - **任务**：提供面向因果与时间推理的视频 QA 基准，涵盖多选与开放式两种形式。  
  - **发现**：现有 VideoQA 方法在浅层场景描述上表现优秀，但在因果、时间解释上仍显不足，尤其在从多选迁移到开放式时泛化能力低。  
  - **贡献**：通过细粒度的任务划分（causal, temporal, common sense），为后续模型设计指明了“解释能力”缺口。  

- **Progressively Normalized Self‑Attention Network (PNS‑Net) for Video Polyp Segmentation**  
  - **任务**：实时内镜视频中息肉的像素级分割。  
  - **技术**：全卷积网络之外，仅使用 **Normalized Self‑Attention** 块，配合递归连接与通道分裂、软注意力。实现 **≈140 fps**（RTX 2080）且无需后处理。  
  - **实验**：在多个 VPS 数据集上取得 SOTA，验证了自注意力在时空信息聚合中的高效性。  

- **Pathdreamer: A World Model for Indoor Navigation**  
  - **任务**：在未见建筑中进行视觉‑语言导航（VLN）。  
  - **模型**：基于 **Transformer‑VAE** 的世界模型，输入历史观测，生成高分辨率 360° RGB、语义与深度预测；在不确定区域提供多样化的“想象”。  
  - **效果**：在 VLN 任务中，利用预测的虚拟视角相当于实际观测的 **≈50%** 规划收益，展示了模型‑基预测对行为规划的潜在价值。  

### 2. 跨域/无监督学习  
- **Towards Unsupervised Sketch‑based Image Retrieval**  
  - **难点**：跨域（草图 ↔ 照片）且缺少标签。  
  - **核心**：引入 **Joint Distribution Optimal Transport (JDOT)** 对两域分布进行对齐，同时加入 **可训练原型** 与 **特征记忆库** 提升可扩展性。  
  - **结果**：在无监督设置下实现与 **Zero‑Shot** SOTA 相当的检索性能，首次突破了传统监督依赖。  

- **Unsupervised Compound Domain Adaptation for Face Anti‑Spoofing**  
  - **问题**：目标域为 **复合域**（多种新型伪造、光照、背景），传统单域适配失效。  
  - **方案**：**Memory Augmentation** 记忆库实现域感知适配；辅以 **Curriculum Learning** 与 **Domain‑Agnostic** 源网络训练，显著提升在多种未知伪造上的检测率。  

- **Unsupervised identification of surgical robotic actions from small non‑homogeneous datasets**  
  - **场景**：机器人手术动作标注成本高、样本稀少。  
  - **方法**：对 **极少** 的手术执行序列提取 **运动学+语义视觉** 特征，利用**聚类+序列模型**实现无监督动作划分，F1 从 24% 提升至 58%。  

- **Content Disentanglement for Semantically Consistent Synthetic‑to‑Real Domain Adaptation**  
  - **目标**：保证 **Sim2Real** 转换后语义一致性（避免“漂移”）。  
  - **实现**：共享 **Content Encoder** + 固定 **Style Code**，通过 **content‑style 解耦** 学习跨域映射，使得转化图像在保持结构的同时获得真实感。  

- **Correlated Adversarial Joint Discrepancy Adaptation Network (CAJNet)**  
  - **创新**：引入 **Joint Discrepancy**（边缘 + 条件分布）并结合 **Probability‑based Top‑K Correlated Label** 作为目标域指标，克服仅匹配边缘特征的局限。  

- **Non‑contact Pain Recognition … (rSTAN)**  
  - **双任务**：主任务为疼痛识别，辅任务为从视频中估计 **rPPG**（远程光学脉搏）。  
  - **机制**：**Spatio‑Temporal Attention** 捕获面部动态变化，**rPPG** 作为时序辅助信号提升对细微生理变化的敏感度，达成公开疼痛数据库上的 SOTA。  

- **Multi‑Person Extreme Motion Prediction**  
  - **挑战**：交互式多人动作的长时预测缺乏公开数据。  
  - **贡献**：新建 **ExPI** 数据集（专业舞者 30K 帧），提出 **Cross‑Interaction Attention** 跨人历史信息融合；在短/长时预测上均超越单人 SOTA。  

### 3. 三维点云、姿态与重建  
- **Single View Geocentric Pose in the Wild**  
  - **任务**：从单张倾斜航空图像估计 **geocentric pose**（高度 + 与重力的相对姿态）。  
  - **技巧**：利用 **仿射不变性** 设计特征，使得模型在真实灾害场景中的 oblique 图像上显著超越已有方法。  

- **Self‑Point‑Flow**  
  - **场景**：点云 **Scene Flow**（三维运动）缺少标注。  
  - **方法**：把点对匹配建模为 **Optimal Transport**，运输成本综合 **坐标、颜色、法线**，并加入 **质量等式约束** 保证一对一匹配；随后用 **Random Walk** 强化局部一致性。  
  - **成效**：在 **FlyingThings3D** 与 **KITTI** 上自监督方法已匹配甚至超越部分监督基线。  

- **SAIL‑VOS 3D**  
  - **数据**：首个提供 **帧级 Mesh** 注释的合成视频数据集，扩展自 SAIL‑VOS。  
  - **基线**：实现 **时序 3D Mesh 重建** 网络，实验表明加入时间信息能显著提升重建质量（相比单帧方法）。  

- **Human Motion Prediction Using Manifold‑Aware Wasserstein GAN**  
  - **表征**：把 3D 人体姿态轨迹映射到 **球面流形**，每段运动对应流形上的单点。  
  - **模型**：**Manifold‑aware Wasserstein GAN** 同时捕捉时空依赖与流形结构，显著提升 **CMU MoCap** 与 **Human3.6M** 上的预测平滑度与长时精度。  

### 4. 小目标检测与跟踪  
- **Finding a Needle in a Haystack: Tiny Flying Object Detection in 4K Videos**  
  - **难点**：分辨率极低、压缩噪声、搜索空间大。  
  - **框架**：**Recurrent Correlational Network** 通过 **Conv‑LSTM** 学习跨帧外观变化，实现检测与跟踪的端到端共享特征；在鸟类与 UAV 场景上均取得比单帧检测器更高的召回率。  

- **Improved detection of small objects in road network sequences**  
  - **思路**：先用 **CNN** 检测后，对检测框进行 **超分辨率** 重建，再送回检测网络，实现对远处小车的提升。实验表明在多尺度交通监控序列上检测率显著提升。  

### 5. 生成对抗网络与局部编辑  
- **Decorating Your Own Bedroom: Locally Controlling Image Generation with GANs (LoGAN)**  
  - **目标**：在已训练的 **GAN** 中实现 **局部** 图像编辑（插入/删除/移动/旋转家具）。  
  - **机制**：提出 **Content Modulation** 与 **Style Modulation** 两种调制算子，并通过 **Priority Mask** 精细控制中间特征。实验展示可在卧室图像中实现完整的“清空‑重新装饰”。  

- **Assessing aesthetics of generated abstract images using correlation structure**  
  - **方法**：使用 **Compositional Pattern‑Producing Networks (CPPNs)** 随机权重生成抽象图像，研究其 **相关函数** 与人类审美判断的关系。发现网络结构决定了相关函数模式，而审美图像的相关函数显著不同于普通生成图。  

### 6. 文本识别与视觉‑语言多模态  
- **I2C2W: Image‑to‑Character‑to‑Word Transformers for Accurate Scene Text Recognition**  
  - **两阶段**：① **I2C**：非顺序字符候选检测，摆脱噪声导致的对齐错误；② **C2W**：从字符集合生成单词。  
  - **优势**：在 9 大公开数据集上比 SOTA 提升显著，尤其在弯曲、透视失真的场景。  

- **Vision Transformer for Fast and Efficient Scene Text Recognition (ViTSTR)**  
  - **架构**：基于轻量 **ViT** 的单阶段 STR，兼顾 **精度‑速度‑参数** 三者平衡。小模型实现 **2.5×** 加速、参数/ FLOPs 仅为基线的 **10.9%/11.9%**，在数据增强条件下仍超越传统强基线。  

- **Multimodal Deep Learning Framework for Image Popularity Prediction on Social Media**  
  - **模型**：**VSCNN** 组合两条 **CNN** 分支分别抽取 **视觉特征** 与 **社交特征（用户、时间、元数据）**，随后在融合层回归流行度分数。  
  - **实验**：在 432 K Flickr 图像上，Spearman Rho、MAE、MSE 均分别提升 2.33%、7.59%、14.16%，证明多模态融合对流行度预测的价值。  

### 7. 医学影像与图像增强  
- **Deep Active Contours Using Locally Controlled Distance Vector Flow**  
  - **创新**：利用两路 **CNN** 自动预测 **Active‑Contour 权重** 与 **Distance Transform**，生成 **全自动、无需人工初始化** 的分割；在建筑实例与乳腺 X‑ray 数据上分别提升 mIo
