# 2020-06-13 · cs.CV · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑06‑13 cs.CV 每日研究动态报告  
**共 28 篇论文**（第 1 / 1 部分），覆盖 **视频时序理解、生成模型、模型公平性、医学影像、目标检测与分割、合成数据** 等多个热点方向。以下报告按技术主题组织，先概括同类工作共性，再逐篇罗列核心贡献、方法细节、实验场景与数据集，并给出面向非专业读者的简要科普解释。

---

## Ⅰ. 视频时序理解与动作相关任务  

### 1）共性趋势  
| 关键技术 | 频繁出现的模块 | 代表数据集 | 主要评价指标 |
|---|---|---|---|
| **Temporal Action Localization (TAL)** | BM **B**oundary **M**atching **N**etwork (BMN) 生成候选段 → **Cascade/Cascade‑Refine** 结构（如 Refine Network、CBR‑Net）进行细化；**Bi‑LSTM**、**Non‑local**、**Transformer** 用于捕获长程时序关系；**多模型 ensemble** 提升 mAP。 | ActivityNet‑v1.3、HACS、Kinetics（预训练特征） | mean Average Precision (mAP) |
| **Self‑supervised 视频表征** | “教师‑学生” 框架，**对比学习**（正负对）+ 多**预训练教师**（ImageNet 分类、动作识别网络）提供先验；**加权教师指导**；**差异化教师** 机制| Kinetics‑400、UCF‑101、HMDB‑51 | Top‑1/Top‑5 分类准确率、线性评估结果 |
| **动作质量评估 (AQA)** | 将分数视为 **概率分布** 而非单一标量；引入 **不确定性建模** 与 **多路径学习**；利用 **难度标签 / 多裁判分** 进行细粒度监督。 | Olympic 动作数据集（Gymnastics、Diving 等）& 手术动作数据集 | Spearman’s Rank Correlation |
| **小目标/高分辨率检测** | **多分辨率特征金字塔**（MD‑IPN + MS‑FPN）保持高分辨率信息；**浅层‑深层并行**；**无锚框** 回归中心/偏移/尺寸；**Split‑Merge pooling** 维持大感受野无下采样。| MS‑COCO、Pascal VOC、VisDrone‑2019、Cityscapes、GTA‑5 | AP@IoU=0.5、mIoU、EAO、FPS |

### 2）代表论文与具体贡献  

| 编号 | 标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|---|
| **[1]** | **Temporal Fusion Network for Temporal Action Localization** | 通过 **多模型融合**（video‑level分类 + BMN 产生海量 proposals + Refine Network 细化）实现 **Rank 1**；引入 **双向 LSTM、Non‑local、Transformer** 捕获局部‑全局时序关系。 | 1) 多阶段 pipeline；2) 使用 **Bidirectional LSTM** 与 **Transformer** 进行特征交互；3) 级联式 **位置偏移 + IOU 预测** 监督。 | ActivityNet‑HACS 赛道，验证集 mAP 40.55%，测试集 40.53%。 |
| **[3]** | **CBR‑Net: Cascade Boundary Refinement Network for Action Detection** | 在 BMN 基础上构建 **Cascade Boundary Refinement (CBR‑Net)**，通过 **Bi‑LSTM** 编码长时序并多层细化边界；使用 **TSN、SlowFast、I3D** 三种 backbone 提取 snippet 特征；多模型 ensemble 使 **mAP 42.788%**（ActivityNet‑v1.3）。 | 1) **两段式**：特征编码 + CBR‑module；2) **多 backbone** 提升特征表达；3) 细粒度 **边界回归** 与 **级联**。 | ActivityNet‑v1.3 (testing set)；同样使用 Kinetics 预训练特征。 |
| **[16]** | **DTG‑Net: Differentiated Teachers Guided Self‑Supervised Video Action Recognition** | 首次将 **多任务教师网络**（图像分类、图像‑动作识别）引入 **自监督对比学习**，并对不同教师赋予 **可调权重**；提出 **两阶段评估**：① 纯自监督预训练，② 与有标签网络端到端协同训练。 | 1) **教师‑学生** 双塔结构；2) **差异化教师加权**；3) **对比损失** 处理正负片段。 | 在 **Kinetics‑400、UCF‑101、HMDB‑51** 上，预训练后 fine‑tune 超过多数传统自监督方法，接近有标签基准。 |
| **[20]** | **Uncertainty‑aware Score Distribution Learning for Action Quality Assessment** | 将每段动作的评分视为 **概率分布**，兼顾 **多裁判主观差异**；提出 **USDL**（单路径）和 **MUSDL**（多路径）两种实现；显式建模 **评分不确定性**。 | 1) **分布式回归** 而非标量回归；2) **多路径解耦** 使用难度、裁判等细粒度信息；3) **KL‑散度** 作为分布匹配损失。 | 在 **三大 AQA 数据集**（奥运体操、跳水、手术）上，Spearman 相关系数均刷新 SOTA。 |
| **[24]** | **3DFCNN: Real‑Time Action Recognition using 3D Deep Neural Networks with Raw Depth Information** | 基于 **3D 全卷积网络**（3DFCNN）直接对 **原始深度序列**（无需预处理）进行时空特征抽取；实现 **实时**（≈30 fps）且 **隐私保护**（仅深度不含彩色信息）。 | 1) **端到端 3D‑CNN**；2) **深度特征** 替代 RGB，降低隐私风险；3) 与 **NTU RGB‑D** 多模态基准对比。 | 在 **NTU RGB‑D** 三个子集上，准确率优于多数传统 CV 方法，并接近最新深度学习基准，计算成本更低。 |
| **[25]** | **Exploiting the ConvLSTM: Human Action Recognition using Raw Depth Video‑Based Recurrent Neural Networks** | 两个 **ConvLSTM** 变体：① **Stateless**（视频‑长度自适应生成器）② **Stateful**（传统 RNN 状态保留）——后者在 **记忆长期模式** 上表现更佳；展示 **stateful** 在大规模动作数据集中的优势。 | 1) **ConvLSTM** 替代普通 LSTM，保留空间结构；2) **Stateful** 训练策略显著提升精度；3) 对比 **计算时延** 与 **模型体积**。 | 在 **NTU RGB‑D** 上，stateful 版本取得 **≈80%** 的准确率，且每段视频推理时间 ≤ 1 s。 |

> **科普说明**：  
> - **Temporal Action Localization**：想象在一段长视频里自动找出“人跳高的那几秒”。模型首先产生大量“候选时间段”，再逐步修正其起止位置，最后用多模型投票决定最终答案。  
> - **Self‑supervised 学习**：不依赖人工标签，而是让模型自己找出视频内部的规律（比如从同一段视频抽出两段并让它们的特征保持相似），通过“老师网络”提供的先验知识进一步引导学习。  
> - **动作质量评估**：像体操裁判给分一样，多个裁判评分会有差异。该工作把每个动作的评分看成“一组可能的分数”，模型预测整个分布，而不是单个数字，从而更好地反映评委的主观性。

---

## Ⅱ. 生成模型、对抗网络与 DeepFake 相关

### 1）共性趋势  
- **对抗生成的真实性提升** 与 **检测规避** 同时受到关注。  
- **信息保存/忘记问题** 通过 **GAN‑Memory**（样式调制）或 **Mutual Information Neural Estimator (MINE)**（消除偏置）来解决。  
- **文本‑到‑图像/人脸** 通过 **属性解耦** 与 **高分辨率生成**（1024×1024）实现细粒度控制。  
- **3D 生成** 采用 **2D 卷积 GAN** + **可微渲染**，仅需单视角 2D 图像监督。  

### 2）代表论文  

| 编号 | 标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|---|
| **[4]** | **FakePolisher: Making DeepFakes More Detection‑Evasive by Shallow Reconstruction** | 用 **线性字典学习** 对生成的假图像进行 **浅层重建**，显著削弱现有检测器所依赖的上采样伪影；在 **16 种 GAN** 产生的假图像上，使 3 大检测器的准确率下降 **最多 93%**（平均 47%）。 | 1) **浅层线性重建**（无需深度网络）；2) 通过 **字典** 抑制特定频率的伪影；3) 兼容多种 GAN 生成器。 | 3 种 SOTA DeepFake 检测器 + 16 种 GAN（StyleGAN、BigGAN 等）。 |
| **[5]** | **GAN Memory with No Forgetting** | 提出 **样式调制**（style modulation）在同一基础 GAN 上顺序生成历经任务的数据，实现 **终生学习** 而 **无遗忘**；每个新任务只需调节 **Style Code**，保留旧任务的生成能力。 | 1) **基于 StyleGAN** 的 **Style Modulation**；2) **前向迁移** 与 **风格空间分离**；3) 通过 **对抗生成** 直接保存历史数据。 | 在 **CIFAR‑100、ImageNet‑subsets** 上的终身分类实验显示显著降低遗忘率。 |
| **[7]** | **Unbiased Auxiliary Classifier GANs with MINE** | 通过 **MINE** 直接估计 **生成数据 ↔ 标签的互信息**，纠正 **AC‑GAN** 的分布偏差；此外提出 **投影统计网络** 提升 MINE 的估计精度。 | 1) **Mutual Information** 约束代替双分类器；2) **投影式 MINE** 结构；3) 与 **TAC‑GAN** 比较，训练更稳定。 | 在 **MoG、MNIST、CIFAR‑10** 上实现更高的 **Inception Score / FID**。 |
| **[14]** | **Faces à la Carte: Text‑to‑Face Generation via Attribute Disentanglement** | 生成 **1024×1024** 超高分辨率人脸，并实现 **多样性**（同一描述可生成多张不同细节的脸）；通过 **多标签分类器 + 图像编码器** 获得 **属性向量**，驱动 **高分辨率 GAN**（如 StyleGAN）进行条件生成。 | 1) **属性解耦**（文本 → 属性向量 → 噪声变换）；2) **高分辨率生成**（预训练 BigGAN/StyleGAN）；3) **多样本输出** 通过噪声扰动实现。 | 在 **CelebA‑HQ** 语义描述集上，实验显示 **LPIPS** 与 **FID** 均优于同类 TTI/TTF 方法。 |
| **[19]** | **Convolutional Generation of Textured 3D Meshes** | 只用 **单视角 2D 图像** 监督，生成 **三角网格 + 高分辨率纹理**；关键在把 **网格顶点坐标** 与 **纹理图** 编码为 **2D 表示**，再用 **卷积 GAN** 学习。 | 1) **2D‑to‑3D** 编码（UV‑map + 位置图）；2) **可微渲染** 监督；3) 支持 **类标签 / 属性 / 文本** 条件。 | 在 **Pascal3D+ Cars** 与 **CUB‑200** 上，生成的网格在 **Chamfer Distance** 与 **Texture PSNR** 上均超越基线。 |
| **[18]** | **DeepRhythm: Exposing DeepFakes with Attentional Visual Heartbeat Rhythms** | 利用 **远程视觉血氧波**（PPG）信号：真实视频中皮肤微色变化呈现心跳节律，DeepFake 则会破坏此节律；网络使用 **双时空注意力** 捕捉微弱 PPG 变化，实现跨数据集强鲁棒的检测。 | 1) **视觉 PPG** 作为新颖伪造特征；2) **Dual‑spatial‑temporal attention** 适配不同脸部运动；3) 兼容 **FaceForensics++、DFDC‑preview**。 | 在两大公开数据集上，平均 **AUC 提升 5‑10%**，并在不同压缩、光照条件下保持高召回率。 |
| **[17]** | **Equivariant Neural Rendering** | 通过 **等变性损失**（equivariance loss）强制场景表征在 **3D 变换** 下保持相同的几何变换方式，从而在 **无 3D 标注** 情况下学习可渲染的场景表示；实时渲染且与基于 3D supervision 的模型相当。 | 1) **等变约束** 把 3D 结构编码进 2D 网络；2) **实时渲染**（几毫秒）；3) 引入 **复杂光照、背景** 新数据集。 | 在 **ShapeNet** 与两个新建数据集上，渲染误差（LPIPS）接近 3D‑
