# 2022-06-09 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2022‑06‑09 计算机视觉（cs.CV）每日研究动态报告  
**篇目总数：48 篇**  

> 本报告严格依据各篇摘要撰写，所有模型、数据集、方法名均保留英文原文。为帮助非专业读者理解，每个技术要点均做了简要科普说明。报告结构分为若干热点方向，先概括方向共性，再逐篇说明核心贡献、技术特点、实验设置及取得的关键指标。

---

## Ⅰ. 视频时序建模与预测  

### 1) 方向概述  
- **视频帧插值 / 预测** 是在已有前后帧的基础上合成或推断中间帧，常被用于慢动作、帧率提升等场景。  
- 近期研究呈现两条主线：① **运动回归**（显式建模光流或位移轨迹），② **端到端生成**（利用自回归或卷积网络直接生成像素）。  
- 同时出现 **“简化模型 vs. 复杂模型”** 的对比实验，说明在某些任务上极简结构（如 SimVP）已可匹配或超越此前的众多改进。

### 2) 代表性工作  

| 论文 | 关键技术 | 任务 & 数据 | 主要实验结论 |
|------|----------|-------------|--------------|
| **[1] JNMR** | 将视频帧插值重新表述为 **Joint Non‑linear Motion Regression**，使用多阶段二次模型 + ConvLSTM，外加 **Coarse‑to‑fine synthesis**，实现全时序的非线性运动回归 | VFI（Video Frame Interpolation）| 相比 SOTA 方法实现显著精度提升（定量提升未在摘要中列出） |
| **[11] STIP** | **Multi‑Grained Spatiotemporal Auto‑Encoder (MGST‑AE)** + **Spatiotemporal Gated Recurrent Unit (STGRU)** + **Learned Perceptual Loss**（基于 GAN）  | 高分辨率视频预测 | 在多个基准上视觉质量优于现有 SOTA；保持高分辨率信息，计算量低于 LSTM 系列 |
| **[46] SimVP** | 完全基于 **CNN** 的端到端模型，仅使用 **MSE** 训练，没有任何额外 tricks | 多种视频预测基准（5 数据集） | 在全部基准上取得 SOTA，训练成本显著降低，证明“简单模型”也能强大 |
| **[19] Draft‑and‑Revise** | **RQ‑VAE** + **Contextual RQ‑Transformer**，两阶段 **Draft‑and‑Revise** 解码：先产生多样粗图，再在全局上下文约束下细化 | 条件图像生成 | 在条件生成任务上取得 SOTA，且可灵活控制多样性‑质量平衡 |
| **[46] SimVP** 与 **[11] STIP** 对比：前者强调模型极简，后者通过多粒度特征与感知损失提升视觉细节，两者都验证了 “少即是多” 这一趋势。 |

### 3) 趋势与值得关注的点  
- **显式运动建模**（如 JNMR 使用二次模型）仍然受关注，表明对物理可解释性的需求未消失。  
- **感知损失** 与 **GAN‑style** 训练仍是提升视觉质量的主要手段。  
- **极简 CNN 方案**（SimVP）展示了大规模视频预测可以在不依赖复杂循环或注意力结构的情况下实现，可能促使后续工作更关注 **训练效率 vs. 质量** 的平衡。  

---

## Ⅱ. 开放集合识别（Open‑Set Recognition）与 OOD 增强  

### 1) 方向概述  
在实际部署中，模型必须识别 **“不属于任何已知类别”** 的样本（OOD）。传统方法在训练时加入各种复杂损失或生成式对抗样本，近期出现 **“回归到最简基线”** 的思路。

### 2) 代表性工作  

| 论文 | 关键发现 | 实验设置 |
|------|----------|----------|
| **[2] OOD Augmentation May Be at Odds with Open‑Set Recognition** | 在 Vision Transformer (ViT) 上，仅使用 **Maximum Softmax Probability (MSP)** 作为基线，配合 **非 OOD 增强**（即不显著改变数据分布）即可在 CIFAR‑10、SVHN、MNIST 上超越多数复杂方法 | 采用 ViT 作为分类器，训练时不使用强扰动的增强策略；在 OSR 任务上实现 SOTA 结果 |

### 3) 趋势  
- **训练数据的增强策略** 对 OSR 成功至关重要；过强的 OOD 增强会削弱模型对真实 OOD 样本的辨识能力。  
- **极简评估指标（MSP）** 重新受到青睐，提示未来可能更多关注 **评估指标的稳健性** 而非模型结构的复杂度。

---

## Ⅲ. 医学影像诊断与自监督学习  

### 1) 方向概述  
- **多标签胸片诊断**、**深度放射组学**、**长期随访影像的自监督表征学习** 以及 **数字病理的多实例学习** 成为热点。  
- 越来越多工作将 **Transformer 体系**（Swin Transformer、ViT）与 **卷积网络** 结合，用于提高跨任务鲁棒性。  
- **自监督预训练** 不再局限于单张图像的全局相似性，而是加入 **局部、跨时间、跨尺度** 的约束。

### 2) 代表性工作  

| 论文 | 任务 | 方法亮点 | 数据集 & 关键指标 |
|------|------|----------|-------------------|
| **[3] SwinCheX** | 胸部 X‑ray 多标签分类（14 类） | 采用 **Swin Transformer** 作为 backbone，头部使用 **MLP**；对 head 层数进行系统评估 | 在 **Chest‑Xray14** 上 3‑层 head 达 **Avg‑AUC 0.810**（SOTA） |
| **[5] Local Spatiotemporal Representation Learning for Longitudinally‑consistent Neuroimage Analysis** | 长期随访 MRI（成人/婴儿）自监督预训练 | **多尺度局部时空自相似** + **特征级正则化** 防止退化；微调时使用 **分割一致性正则化** | 在 **一-shot 分割** 场景下超越随机初始化与现有自监督方法 |
| **[8] Deep radiomic signature with immune cell markers predicts the survival of glioma patients** | MRI 放射组学 + 免疫细胞标记，预测生存 | 提取 **180 Deep Radiomic Features (DRFs)**（3D‑CNN 激活聚合），与临床/免疫标记联合 Random Forest | **AUC 0.72**（p=2.36×10⁻⁵），显示 DRFs 与免疫标记高度相关 |
| **[13] Depression Recognition using Remote Photoplethysmography from Facial Videos** | 通过面部视频的 **rPPG** 捕获血流信号，预测抑郁程度 | 完全 **无监督** rPPG 提取 → 60+ 特征 → 多种回归模型 | 在两个基准数据集上表现与基于语音/表情的方案相当，且优于手工特征 |
| **[17] Multiple Instance Learning for Digital Pathology: A Review** | 综述 – 通过 **Multiple Instance Learning (MIL)** 在缺乏像素级标注的全切片图像上进行学习 | 归纳了近期 MIL 方法、挑战与未来方向 | 无实验，提供研究社区的系统化梳理 |
| **[18] Segmentation Enhanced Lameness Detection in Dairy Cows** | 牛只跛行检测（RGB + Depth） | 采用预训练网络提取特征 → **二值化分割掩码** 替代原始 RGB，以聚焦动物结构 | 在自建数据集上实现二分类（健康/跛行），展示可行性 |
| **[20] The Missing Link: Finding label relations across datasets** | 跨数据集标签语义关联发现 | 基于 **语言、视觉或二者融合** 的方法自动推断 **身份 / 父子 / 重叠** 等关系 | 应用于 4 项任务，证明仅靠标签名称不足以捕捉关系 |
| **[21] BSM loss** | 医学细粒分类（良/恶性）中不确定性建模 | 将 **Bootstrapping loss** 与 **Mixup** 结合形成 **BSM**，提升 **Expected Calibration Error (ECE)** 减半 | 在多个医学影像基准上验证，展示对 OOD 数据的感知能力 |
| **[25] SparseFormer** | 深度学习用于 **稀疏 3D 关键点 → 密集深度**（AR/VR） | **Transformer block** 融合稀疏 SfM/SLAM 关键点与图像特征，外加 **attention‑based outlier filter** | 在低密度、非均匀关键点情况下显著提升深度完成质量 |

### 3) 趋势  
- **Transformer** 正快速取代传统 CNN，尤其在 **大规模医学影像**（如 Chest‑Xray14）和 **多标签** 场景表现突出。  
- **自监督表征** 正向 **跨时间、跨尺度** 扩展，以适应 **随访数据** 的特性；特征正则化（避免 Collapse）是关键技术点。  
- **跨模态/跨数据集** 的标签关系挖掘（论文 20）揭示了 **数据融合** 的新方向，直接影响迁移学习和多任务学习的有效性。  

---

## Ⅳ. 生物多样性与环境监测  

| 论文 | 任务 | 方法 | 成果 |
|------|------|------|------|
| **[4] DeepVerge** | 自动识别英国道路绿化带的指示物种，以评估 **Conservation Potential** | 结合 **志愿者调查数据（3,900 km）** 与 **街景图像**，使用深度学习进行物种出现检测 | 在林肯郡数据上 **平均准确率 88%**，可用于地方政府快速标注新野生动物地点 |
| **[10] Uncovering bias in the PlantVillage dataset** | 揭示公共植物病害数据集的标签偏差 | 仅使用 **8 像素背景** 训练模型，验证背景信息可产生 **49%** 的准确率 | 指出数据集含有与标签强相关的噪声，提醒后续模型需进行偏差消除 |

> **趋势**：随着 **遥感/街景 + 众包** 数据的可得，深度学习正被用于 **大规模生态监测**；同时，对 **数据偏差** 的警觉性提升，推动更可靠的采样与标注流程。

---

## Ⅴ. 人脸隐私、重建与对抗攻击  

| 论文 | 任务 | 方法要点 | 关键结果 |
|------|------|----------|----------|
| **[6] Reconstruct Face from Features Using GAN Generator as a Distribution Constraint** | 从 **深度特征** 逆向生成人脸图像（未访问原 CNN 参数） | 将 **特征匹配** 目标转为 **GAN latent 向量搜索**，GAN 充当分布约束 | 在 LFW 上 **type‑I 攻击成功率 98%**（FAR = 0.1%） |
| **[43] ReFace** | **实时、可迁移** 的对抗人脸识别攻击（基于 ATN） | 改进 **U‑Net ATN** 结构，实现 **10000×** 加速；在相同扰动下转移率高于 PGD | 在 AWS SearchFaces、Azure verification 上分别把准确率从 82% → 16.4% 与 91% → 50.1% |
| **[22] cycle text2face** | 文本 → 人脸（GAN） + 逆向循环生成文本的 **CycleGAN‑style** 框架 | **Sentence Transformer** 编码文本 → GAN 生成图像 → 再由解码器重建文本 | 在 CelebA 上 **FID 3.458**，生成速度快 |
| **[12] CLIP‑Actor** | 文本驱动的 **3D 人体网格** 动作推荐与风格化 | 利用 **CLIP** 进行动作检索 → **zero‑shot neural style optimization** 让网格贴合文本 | 首次实现 **姿势不匹配时** 仍能生成自然的风格化网格 |

### 趋势  
- **逆向攻击** 与 **隐私泄露** 仍是热点：从特征到图像的逆向优化（[6]）与快速对抗网络（[43]）展示了攻击的 **实用性** 与 **规模化** 可能。  
- **文本‑驱动生成**（[22], [12]）表明跨模态生成正在突破传统“先给姿态再生成” 的限制，未来可能与可解释性结合（如 CLIP 的语义对齐）。

---

## Ⅵ. 异常检测与定位  

| 论文 | 方法 | 任务 | 结果 |
|------|------|------|------|
| **[7] CFA** | **Coupled‑hypersphere Feature Adaptation**：可学习的 patch 描述子 + **可扩展记忆库**，配合迁移学习提升正常特征密度 | 目标导向异常定位（MVTec AD） | **AUROC 99.5%**（检测） & **98.5%**（定位） |
| **[14] CM‑LSP‑GE** | **Cross‑modal Local Shortest Path**（局部特征对齐）+ **Global Enhancement**（批归一化）用于 **Visible‑Thermal Person Re‑ID** | 跨模态行人检索 | 在 SYSU‑MM01 上 **Rank‑1 +2.89%** 与 **
