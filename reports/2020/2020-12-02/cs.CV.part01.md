# 2020-12-02 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑12‑02 cs.CV 研究动态报告  
**数据来源**：本日 arXiv cs.CV 类别共 57 篇论文（标题+摘要）。  
**撰写原则**：全部基于摘要原文，未经推断；专有名词、模型、数据集等保持英文原貌；面向非专业读者，尽量科普化解释核心贡献。  

---

## 一、热点方向概览  

| 方向 | 包含的论文数量 | 关键技术/关键词 |
|------|----------------|----------------|
| **生成模型 & 创意艺术** | 2 | CalligraphyGAN、π‑GAN、条件 GAN、Contextual Language Model |
| **少样本/小样本学习** | 3 | ReMP、Feature Map Reconstruction Network、Few‑Shot Classification via Reconstruction |
| **对抗攻击与防御** | 3 | 可视不可感知 Patch、Fourier‑Domain 对抗防御、视觉解释驱动的 Patch 攻击 |
| **多视角 / 多摄像头融合** | 5 | MEVA 大规模多模态视频、宽域人群计数、多视角姿态/场景流、3D 线配准、PatchmatchNet |
| **三维感知与重建** | 8 | π‑GAN、LiDAR Odometry (PWCLONet)、PV‑RAFT、Neural Deformation Graphs、Delaunay Surface Elements、3D‑aware Image Synthesis、点云稀疏卷积、全景人‑场景网格 |
| **手‑物交互 & 接触建模** | 1 | Contact Potential Field (CPF) |
| **深度估计 / 深度补全** | 2 | Learned Bases Depth Completion、基于颜色的 PCA 深度补全 |
| **高效模型压缩与可变分辨率** | 2 | OFARPruning、DA³（Dynamic Additive Attention Adaption） |
| **数据集与基准** | 6 | Calligraphy Dataset、MEVA、MAAD‑Face、ChairSegments、Multi‑modal ActEV、文档二值化 Domain Adaptation |
| **人脸/生物特征分析** | 6 | Artist‑Style‑Year 分类、MAAD‑Face 属性、未成年年龄估计、Face‑Super‑Resolution、Face‑Alignment (ACE‑Net)、Morph Attack Detection（双网络/MI） |
| **医疗/生物图像分割** | 2 | Contour Transformer Network、One‑shot解剖结构分割 |
| **视频/动作/行为识别** | 4 | MEVA 活动检测、宽域人群计数、装配动作细粒度识别、视频异常检测 |
| **跨模态检索 & 生成** | 2 | 食物跨模态检索与生成 (X‑MRS)、多模态填充质量估计 (CORSMAL) |
| **自监督/对比学习** | 3 | Curiosity‑driven 3D 检测、时序特征学习‑CSS、跨视角姿态表示 (CV‑MIM) |
| **公平性与去偏** | 1 | Latent‑Space De‑biasing for Attribute Classification |
| **其它** | 5 | Tensor Completion + CSC、q‑SNE 可视化、Braille‑to‑Text (Bengali)、燃烧火焰图像分类、DDM 频域加速 |

> **整体趋势**：  
> 1. **从 2D 到 3D**的跨模态感知正快速发展——多篇工作在点云、体渲染、神经变形图等方向提供了“端到端”3D 表示。  
> 2. **少样本学习**仍是提升模型通用性的核心手段，倾向于在损失函数或推理层面加入几何/度量约束（如 ReMP、特征图重建）。  
> 3. **对抗安全**从“全局噪声”向“解释驱动的局部扰动”转变，同时也出现基于频域特征的轻量防御方案。  
> 4. **多视角融合**在大场景计数、活动识别、三维匹配等任务中形成统一框架，强调空间对齐与尺度一致性。  
> 5. **模型压缩 / 边缘部署**的研究聚焦于一次性搜索 (once‑for‑all) 或注意力适配器，以极低的显存/算力实现多任务/多分辨率适配。  

下面分别对每个方向的代表性工作进行细致解读，并在每篇后标注 **实验/数据集** 信息（若摘要中提及）。

---

## 二、代表性工作与核心贡献  

### 1. 生成模型与艺术创作  

| 编号 | 标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | **A Framework and Dataset for Abstract Art Generation via CalligraphyGAN** | 首个将 **中文书法** 与 **抽象表现主义** 结合的生成系统；提出 **Conditional GAN** + **Contextual Neural Language Model** 的联合框架，使生成的抽象画既含语义（文字）又具审美价值。 | - 将文字作为“潜在意义”输入，而非传统的图像描述。<br>- 公布首个 **Chinese Calligraphy Image Dataset**（未给出规模）。<br>- 搭建原型系统并通过用户研究验证艺术感。 | 公开数据集、原型系统、用户研究。 |
| **[6]** | **π‑GAN: Periodic Implicit Generative Adversarial Networks for 3D‑Aware Image Synthesis** | 首个在 **GAN** 中引入 **周期激活函数**（Sinusoid）与 **体积渲染** 相结合的 **Implicit 3D 表示**，实现多视角一致的高质量图像合成。 | - 使用 **Periodic Neural Representations** 捕捉细纹细节。<br>- 端到端训练，兼顾图像质量与 3D 一致性。 | 在多个真实与合成数据集上取得 **SOTA**（未列出具体数值）。 |

**趋势解读**：生成模型正从纯 2D 图像迁移到 **3D‑aware** 表示；同时，**跨模态语言-图像**（如书法文字）成为突破传统艺术创作的关键驱动力。

---

### 2. 少样本 / 小样本学习  

| 编号 | 标题 | 核心贡献 | 方法亮点 |
|------|------|----------|----------|
| **[2]** | **ReMP: Rectified Metric Propagation for Few‑Shot Learning** | 通过 **Rectified Metric Space**（在训练与测试阶段保持度量一致）提升度量‑基少样本学习；在目标函数中加入 **repulsive force** 促进置信预测。 | - 只需小幅修改目标函数即可显著提升。<br>- 兼容 **Attentive Prototype Propagation Network**。 |
| **[50]** | **Few‑Shot Classification with Feature Map Reconstruction Networks** | 将少样本分类视为 **特征图重建** 任务：用支持集特征的闭式解直接预测查询特征，无需额外大规模模块。 | - 计算效率高，参数量小。<br>- 在四个细粒度基准以及 **mini‑ImageNet / tiered‑ImageNet** 上取得 **显著精度提升**。 |
| **[31]** | **Curiosity‑driven 3D Object Detection Without Labels** | 完全自监督的 **6‑DoF 3D 目标检测**；利用 **analysis‑by‑synthesis** 并加入 **好奇心（curiosity）网络** 来避免局部最小。 | - 仅需要 **几何模型**（非标注）进行训练。<br>- 通过 **differentiable renderer** 与 **探索网络** 引导参数空间探索。 |

**趋势解读**：少样本学习正在从“度量学习 + 原型”向 **结构化重建** 与 **自监督探索** 迁移，核心思路是让 **模型自行产生监督信号**（如重建误差或好奇心奖励）。

---

### 3. 对抗攻击与防御  

| 编号 | 标题 | 攻击/防御 | 方法亮点 |
|------|------|-----------|----------|
| **[3]** | **Visually Imperceptible Adversarial Patch Attacks on Digital Images** | **攻击**：在模型解释（Feature Attribution）指示的 **Contributing Feature Region (CFR)** 上生成局部扰动；使用 **Soft‑Mask** 与 **逆温度 loss** 提升隐蔽性与转移性。 | – 只在对网络最关键的像素上加噪，视觉不可感知。<br>– 在 **CIFAR‑10、ILSVRC2012** 上实验验证成功率与隐蔽性。 |
| **[55]** | **From a Fourier‑Domain Perspective on Adversarial Examples to a Wiener Filter Defense for Semantic Segmentation** | **防御**：从 **离散傅里叶变换 (DFT)** 频谱分析入手，发现不同模型与攻击产生相似频谱特征；基于 **Wiener Filter** 实现频域抑制。 | – 防御对 **未见攻击** 具强鲁棒性。<br>– 在 **语义分割** 两模型上超越 5 种 SOTA 防御。 |
| **[31]**（同上） | **Curiosity‑driven 3D Object Detection Without Labels** | 虽非传统对抗，但通过 **分析‑合成** 过程展示对 **视角/外观歧义** 的自适应搜索，间接提升模型对 **自然噪声** 的鲁棒性。 | – 引入 **好奇心网络** 引导全局搜索，防止优化陷入局部极小。 |

**趋势解读**：攻击从全局噪声转向 **解释驱动的局部补丁**；防御则开始利用 **频谱共性**，实现 **模型不可知** 的通用防护。未来可能出现 **攻击‑防御的频域对决** 生态。

---

### 4. 多视角 / 多摄像头融合  

| 编号 | 标题 | 任务 | 关键技术 |
|------|------|------|----------|
| **[4]** | **MEVA: A Large‑Scale Multiview, Multimodal Video Dataset for Activity Detection** | 大规模 **安全场景活动检测** 数据集（9300 h 连续视频），提供 **RGB/热红外/UAV/GPS** 多模态。 | - 手工标注 144 h、37 类活动。<br>- 公开 22 h 完整标注用于 **ActEV** 挑战。 |
| **[9]** | **Wide‑Area Crowd Counting: Multi‑View Fusion Networks** | **大场景人群计数**（需多摄像头覆盖） | - 三种融合策略：**Late Fusion**（密度图融合）、**Naïve Early Fusion**（特征融合）、**Multi‑View Multi‑Scale Early Fusion**（尺度对齐）。<br>- **旋转选择模块** 确保特征方向统一。 |
| **[21]** | **PlueckerNet: Learn to Register 3D Line Reconstructions** | **3D 线段配准**（部分重叠） | - 使用 **Plücker** 参数化 + MLP 提取特征；<br>- **Optimal Transport** 层生成匹配概率矩阵；<br>- **Top‑K** 线对经两线最小解算器在 RANSAC 中求 6‑DoF 变换。 |
| **[13]** | **PV‑RAFT: Point‑Voxel Correlation Fields for Scene Flow Estimation of Point Clouds** | **点云场流估计**（全对全关联） | - **Point‑Voxel 关联场**：点‑层局部 K‑NN + 多尺度体素全局关联。<br>- 整合所有对所有关系，处理大位移。 |
| **[42]** | **PatchmatchNet: Learned Multi‑View Patchmatch Stereo** | **多视图立体视觉**（高分辨率） | - 可学习的 **Patchmatch** 迭代，加入 **自适应传播/评估**。<br>- 兼顾 **速度**（≥2.5× faster）与 **内存**（½）优势。 |
| **[38]** | **Cross‑Descriptor Visual Localization and Mapping** | **跨特征描述子** 的定位/建图 | - **数据驱动**、**特征无关** 的映射层，实现不同描述子之间的匹配，支持 **增量更新**。 |

**趋势解读**：多视角融合的核心已从 **单一特征拼接** 转向 **尺度/方向对齐**、**跨描述子映射** 与 **几何约束的端到端学习**，为 **大场景监控、无人机测绘、AR定位** 等提供了统一的技术基石。

---

### 5. 三维感知、重建与渲染  

| 编号 | 标题 | 任务 | 主要创新 |
|------|------|------|----------|
| **[6]** | **π‑GAN** | 3D‑aware 图像合成 | **Periodic Implicit Representation** + **Volume Rendering**，实现视角一致且细节丰富的合成。 |
| **[11]** | **PWCLO‑Net** | **LiDAR Odometry** | - **Pyramid‑Warp‑Cost (PWC)**
