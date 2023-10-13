# 2023-10-12 · cs.CV · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑12   cs.CV 研究动态报告**  
（共 74 篇论文，约 5,600 字）  

---

## 一、整体概览 & 热点方向

| 热点方向 | 涉及篇数 | 关键技术关键词 |
|----------|----------|----------------|
| **生成式模型 & 医学/人脸合成** | 7 | StyleGAN‑ADA、Wasserstein‑ALI、Diffusion、Latent Structural Diffusion、文本‑图像编辑、3D‑Gaussian Splatting |
| **自监督 / 视觉自监督学习** | 9 | SSL、Mean‑Teacher、Contrastive、MoCo‑v2、Adaptive Augmentation、自监督深度、视频‑to‑图像追踪 |
| **多模态 & 视觉‑语言大模型** | 9 | CLIP、VLM、Prompt‑Rewriting、跨模态对齐、Zero‑Shot、RL‑with‑Feedback、视觉‑语言解释 |
| **3D 重建、点云、动态场景渲染** | 12 | NeuS、NeRF、Gaussian Splatting、Neural Voxel、图‑匹配、4D‑Gaussian、稀疏点云、体素、深度渲染 |
| **视频/序列建模 & 过程预测** | 7 | 多模态生成、动作定制、步骤预测、视频检索、哈希、主动学习 |
| **数据高效利用：主动学习、少标注、域适应** | 8 | BaSAL、DUSA、UCM‑VeID、GLVL、PG‑NeuS、Dual‑Aug、Size‑Balanced Sampling、Cold‑Start |
| **细粒度视觉解释、鲁棒性与评估基准** | 8 | X‑IMAGENET‑12、Saliency‑Bench、Fine‑Grained Annotation、Visual‑Attention‑Prompt、Robustness‑Consistency、DETR 可靠性 |
| **其它应用** | 6 | UAV‑RGB‑IR 车辆 Re‑ID、UAV 全局‑局部定位、超声波显微镜、道路 SAR 彩色化、医学 OOD 检测、端到端键点检测 |

> **趋势**：① 生成模型正向 **医学图像合成** 与 **极端攻击**（如 worst‑case morph）迁移；② **自监督** 从单图像向 **视频/时序** 扩展，并引入 **Mean‑Teacher**、**双阶段** 结构提升鲁棒性；③ **跨模态对齐** 以 **Vision‑Language** 为桥梁，推动 **少标注/域通用**；④ **高效 3D 表示**（4D‑Gaussian、NeRF‑Hybrid）兼顾 **实时渲染** 与 **细粒度细节**；⑤ **主动学习** 与 **数据平衡** 成为 **稀缺标注** 场景的主流解决方案。

下面对每个方向进行逐篇、逐项解读，兼顾非专业读者的可理解性。

---

## 二、生成式模型在医学与人脸合成中的突破

| 论文号 | 标题 | 关键贡献 | 方法核心 | 任务与数据 | 实验亮点 |
|-------|------|----------|----------|------------|----------|
| **[1]** | **CleftGAN** | 通过 **StyleGAN‑ADA** 迁移学习生成大量 **先天唇裂** 人脸图像，缓解医学图像稀缺问题 | 采用 **自适应数据增强（ADA）**，在仅 514 张真实唇裂图上微调基于 70k 正常人脸的模型；使用 **FID**、**PPL**、新提出的 **DISH** 评估生成质量 | 514 张正面唇裂照片 → 生成无穷图；评估聚焦在 **畸形严重度分布** 与 **语义平滑** | StyleGAN3‑t（具平移不变性）表现最佳，FID 极低，表明生成图像在外观与畸形分布上高度一致 |
| **[37]** | **Worst‑Case Morphs using Wasserstein ALI and Improved MIPGAN** | 提出 **Wasserstein‑ALI（WALI）** 生成 **最具挑战的面部 morph**，可在 **未知（black‑box）** 人脸识别系统上逼近 **理论上最难检测** 的上限 | 将 **AL** 与 **WGAN‑GP** 结合，设计专用**身份操作损失**，再用改进版 **MIPGAN** 进行微调 | 采用公开的人脸数据集进行训练；对比 **landmark‑based** 与 **普通 GAN** morph | 生成的 morph 在 **攻击成功率** 上显著优于基线，对抗性更强，验证了 **在训练中直接加入攻击目标** 的有效性 |
| **[56]** | **HyperHuman** | 首个 **结构感知的文本‑图像扩散模型**，实现 **超真实人类图像** 生成，克服以往姿态、身体结构失真 | 建立 **HumanVerse**（340M 人体图像 + Pose/Depth/Normal 标注）；**Latent Structural Diffusion** 同时去噪 **RGB、Depth、Surface Normal**；**Structure‑Guided Refiner** 进一步提升分辨率 | 大规模人像数据 + 多模态结构标注；生成包含多姿态、多场景的高清人像 | 在 **FID、IS、LPIPS** 等指标上领先现有 Stable Diffusion、DALL‑E2；视觉评审显示姿态、局部细节更自然 |
| **[13]** | **Consistent123** | 为 **图像‑to‑3D 合成** 引入 **跨视图注意力层** 与 **共享自注意力**，显著提升 **多视图一致性** | 在 **Diffusion** 生成器中加入 **Cross‑View Attention** 与 **Progressive Classifier‑Free Guidance**，一次性生成任意数量视图 | 通过 **Stable Diffusion / Imagen** 的预训练模型进行微调 | 在 **View Consistency** 和 **Downstream 3D 重建** 指标上分别提升 30%+，示例显示纹理与几何保持同步 |
| **[49]** | **GaussianDreamer** | 结合 **2D 与 3D Diffusion** 与 **3D Gaussian Splatting**，实现 **秒级 3D 资产生成**（≈15 min/单卡） | 3D Diffusion 提供 **初始 Gaussian**，2D Diffusion 负责 **细化几何与材质**；使用 **噪声点增长 & 颜色扰动** 促进高质量 | 采用 **text‑to‑3D** 任务，输入自然语言描述 → 3D Gaussian 模型 | 与传统 3D‑Diffusion 比，质感更好、生成速度提升 **10×**，生成实例直接可实时渲染 |
| **[48]** | **4D Gaussian Splatting for Real‑Time Dynamic Scene Rendering** | **4D‑GS** 将 **时序 voxel** 与 **3D Gaussian** 统一，实时渲染 **动态场景**（82 FPS, 800×800） | 采用 **HexPlane‑style 4D neural voxel** 编码，轻量 MLP 预测 **时间变形**；通过 **显式 Gaussian + Neural Voxel** 组合实现高效时空存储 | 动态摄像头捕获的室内外场景（公开数据集） | 与 NeRF‑based 动态渲染日均 **实时**，质量不逊色且存储更紧凑 |
| **[45]** | **Unmasking Bias in Diffusion Model Training** | 发现 **Diffusion 训练常用的常数 loss 权重** 产生 **系统性偏置**，提出 **偏置补偿的加权策略** | 通过理论推导找出 **ε‑prediction** 的偏置项，使用 **bias‑aware weighting** 进行校正 | 多种 Diffusion 基线（DDPM、ADM）在 **ImageNet**、**LSUN** 上进行对比 | 采样质量提升 **4‑6%**（FID），训练/采样速度略有提升，突显 **训练目标设计** 在生成模型中的重要性 |

> **非专业解读**  
> 这些工作围绕“**如何用少量真实数据生成大量可信图像**”展开。医学上通过 GAN 复制罕见病症（如唇裂），在安全领域则制造更难检测的面部攻击图（morph），在娱乐创作上则让文字指令直接产生**逼真的人体**或**三维模型**，并在实时渲染上达到游戏级帧率。核心思想大多是把 **先验结构信息（如人体骨架、深度）** 融入 **生成网络的噪声去噪过程**，或在 **跨视图注意力** 中强制不同视角共享同一几何信息，从而解决“生成图像各视角不一致”的老问题。

---

## 三、自监督与自监督视觉学习的最新进展

| 论文号 | 标题 | 贡献要点 | 主体方法 | 任务 & 数据 | 关键实验 |
|-------|------|----------|----------|-------------|----------|
| **[2]** | **Self‑supervised visual learning for analyzing firearms trafficking activities on the Web** | 首次系统性评估 **ViT** 与 **Self‑Supervised Learning（SSL）** 在 **网络枪支图像分类** 上的效果 | 将 **MAE / DINO** 预训练后迁移至 **枪支** 数据集，比较 **ImageNet‑1k** 监督预训练 | 大规模爬取的公开与暗网图片 → 二分类（枪支 / 非枪支） | ViT+MAE 在小样本下表现优于传统 CNN，证明 **SSL+ViT** 可降低对标注的依赖 |
| **[9]** | **EC‑Depth** | 两阶段 **自监督单目深度估计**，提升在 **雨天、夜间** 等挑战场景下的 **一致性** | 第一阶段 **Depth Consistency Regularization** 在标准场景向困难场景传播监督；第二阶段 **Mean‑Teacher** + **pseudo‑label filter** | KITTI / KITTI‑C / DrivingStereo / NuScenes‑Night | 在全部四个基准上 **超过 SOTA**（尤其在雨天训集上误差下降 12%），证明 **跨域一致性正则化** 有效 |
| **[43]** | **Revisiting Data Augmentation for Rotational Invariance in CNNs** | 系统比较 **数据增强** 与 **旋转不变网络**（STN、G‑CNN）对 **旋转鲁棒性** 的影响 | 大规模实验：仅使用 **随机旋转** 数据增强 vs. 结构化旋转等价网络 | CIFAR‑10/100、SVHN 等常规分类 | 数据增强即可实现 **≈95%** 的旋转鲁棒，专门网络带来的收益有限；分析了 **哪些层负责学习旋转特征** |
| **[18]** | **DualAug** | 针对 **Heavy Augmentation 带来的 OOD 噪声**，提出 **双路混合增强** 与 **OOD 数据剔除** | 基于 **基本增强 + 重度增强** 两支，使用 **分布检测** 将 OOD 样本过滤后混合 | ImageNet、CIFAR‑100、Tiny‑ImageNet 等 | 在 **AutoAugment、RandAugment** 基础上提升 **1‑2%** 准确率，且对 **半监督 / 对比学习** 同样有效 |
| **[42]** | **Visual Self‑supervised Learning Scheme for Dense Prediction Tasks on X‑ray Images** | 将 **对比学习** 与 **密集预测**（目标检测、分割）相结合，专注 **X‑ray 安检** 场景 | 基于 **InsLoc** 框架的 **SegLoc**，加入 **class‑wise queue** 防止 **负样本误判**；使用 **合成** 前景‑背景拼接训练 | PIDray (标注) + SIXray (未标注) | 在 ROI 检测/分割上 **3‑6%** 超过随机初始化，虽不及全监督但已达实用水平 |
| **[46]** | **Visual Attention Prompted Prediction and Learning** | 提出 **视觉注意力提示**（不需再训练）来增强模型推理，适用于 **医学癌症分类** 等需要人机交互的场景 | 双模型共训：**Prompt‑Enabled** 与 **Prompt‑Free**，并通过 **注意力补全** 处理不完整提示 | 四个通用视觉数据集 + 医学癌症图像 | 对有提示的样本准确率提升 **~5%**，对无提示样本仍保持基线性能 |
| **[33]** | **NSM4D** | **在线 4D 点云序列感知** 框架，能够在 **不丢失历史信息** 的情况下处理 **长期序列** | 将 **几何 token** 与 **运动 token** 分离，利用 **神经场景模型** 实时查询历史；结构化 **几何采样** 保持内存紧凑 | HOI4D（动作分割） & SemanticKITTI（语义分割） | 在 **HOI4D** 上提升 **9.6%** 准确率， **SemanticKITTI** 提升 **3.4%** mIoU，验证对 **长序列** 的有效性 |
| **[21]** | **XIMAGENET‑12** | 发布 **解释性鲁棒性基准**，覆盖 **曝光、模
