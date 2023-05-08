# 2023-05-06 · cs.CV · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑06 cs.CV 当日研究动态报告**  
（共 18 篇论文，全文基于摘要原文撰写，未添加任何未出现的信息）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键技术/模型 | 代表性论文（编号） |
|------|--------------|-------------------|
| **Diffusion 模型的跨域扩展** | 将扩散模型用于文档图像增强、隐私防护、联邦学习生成、视频运动建模等 | 1、10、12、13、16 |
| **多模态感知与融合** | 音频‑视觉联合、图像‑音频‑文本三模态、视觉‑文本‑音频四模态 | 4、5、13、14 |
| **高效/低标注学习** | 自监督、半监督、少标注、One‑Shot Federated Learning、可解释的 Transformer/Transformer‑CNN 结构 | 2、6、7、15、16、17 |
| **知识蒸馏与低层特征利用** | 结构/统计纹理蒸馏、特征手性、跨分辨率注意力 | 8、9、6 |
| **视频生成与合成** | 基于布局的多目标视频生成、流图‑驱动的人体视频合成、音频对齐的文本‑视频合成 | 11、12、13 |
| **特定任务数据集与标注** | Hate MM （仇恨视频）数据集、雨天分割基准、海陆杂波分类 | 3、5、15 |

> **总体趋势**：  
> 1. **扩散模型**从纯生成任务向“增强‑防护‑合成‑联邦”多场景渗透；  
> 2. **多模态融合**成为提升感知与生成质量的关键手段，尤其是音频在视觉任务中的辅助作用；  
> 3. **标注成本**仍是瓶颈，科研团队通过自监督、半监督、对比学习、蒸馏等手段极大降低对大规模人工标注的依赖；  
> 4. **可解释性**逐步受到关注，诸如特征手性、动态注意力可视化等工作提供了对“黑箱”模型内部机制的洞察。

---

##Ⅱ. 代表性工作详解  

### 1. Diffusion 模型的创新应用  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **1** | **DocDiff: Document Enhancement via Residual Diffusion Models** | 首个针对文档图像（去模糊、去噪、去水印/印章）设计的 **diffusion 框架**。 | 两阶段：**Coarse Predictor (CP)** 恢复低频信息；**High‑Frequency Residual Refinement (HRR)** 用扩散模型预测 CP 与真值之间的高频残差，仅 4.17 M 参数，可即插即用。采用确定性采样、优化的损失函数，兼顾计算效率。 | 在多个公开文档降质基准上取得 **SOTA**，并显著提升 OCR 可读性。HRR 模块单独使用即可锐化已有去模糊方法的文字边缘。 |
| **10** | **Towards Prompt‑robust Face Privacy Protection via Adversarial Decoupling Augmentation Framework** | 针对 **Stable Diffusion** 等大规模文本‑图像扩散模型的 **人脸隐私保护**，解决了“忽视图文融合模块”和“对不同攻击 Prompt 不稳”的两大缺陷。 | 引入 **Vision‑Adversarial Loss**、**Prompt‑Robust Augmentation**、**Attention‑Decoupling Loss**，在视觉、文本、公共特征空间上分别施加对抗干扰与增强。 | 在 **CelebA‑HQ** 与 **VGGFace2** 上实验，防御成功率明显高于已有方法。 |
| **12** | **LEO: Generative Latent Image Animator for Human Video Synthesis** | 将 **motion** 明确定义为 **flow maps**，实现 **appearance‑motion** 完全分离，从而显著提升人体视频的时空一致性。 | 两大模块：**Flow‑based Image Animator**（将运动码映射为光流并进行 warp‑inpaint）与 **Latent Motion Diffusion Model (LMDM)**（在潜空间中扩散生成运动码序列）。 | 在 **TaichiHD、FaceForensics、CelebV‑HQ** 上对比基线，实现显著的定量提升；支持 **无限长视频** 生成与 **内容保持编辑**。 |
| **13** | **AADiff: Audio‑Aligned Video Synthesis with Text‑to‑Image Diffusion** | 将 **音频** 信息与 **文本‑图像扩散模型** 结合，实现 **音频对齐** 的文本‑视频合成，解决了单纯文本指导下的时间动态不足问题。 | 提出 **audio‑based regional editing** 与 **signal smoothing**，在保持时间灵活性的同时确保前后帧的一致性。 | 实验验证了在多种内容生成场景下的有效性，并展示了对创作者的实用价值。 |
| **16** | **Exploring One‑shot Semi‑supervised Federated Learning with A Pre‑trained Diffusion Model** (FedDISC) | 将 **预训练扩散模型** 迁入 **半监督联邦学习**，实现 **单轮通信**、**无本地训练** 的高效协同学习。 | 服务器端抽取 **prototype** 生成伪标签；客户端计算 **类别中心 & 域特征** 并加噪上报；服务器用扩散模型合成符合客户端分布的**合成数据集**进行全局模型训练。 | 在三大规模数据集上对比 SOTA，尤其在 **non‑IID** 场景下表现突出；可视化表明合成数据与真实数据在多样性、质量上高度一致且几乎不泄露隐私。 |

> **趋势解读**：扩散模型不再局限于“从噪声生成图像”，而是成为 **高质量残差恢复、对抗防护、跨域数据合成** 的通用工具。尤其是 **HRR**、**ADAF**、**FedDISC** 的设计思路表明，**模块化、可插拔** 的扩散子系统正在形成生态，未来可能在更多文档处理、隐私保护、联邦学习等实际场景中落地。

---

### 2. 多模态感知与融合  

| 编号 | 论文题目 | 任务 & 场景 | 关键技术 | 实验发现 |
|------|----------|------------|----------|----------|
| **4** | **Listen to Look into the Future: Audio‑Visual Egocentric Gaze Anticipation** | 预测第一人称视角下的 **视线落点**，对 AR/VR 有直接应用价值。 | **Contrastive Spatial‑Temporal Separable (CSTS)** 融合：分别捕获 **空间** 与 **时间** 维度的音视相关性，随后对融合特征做 **对比损失**。 | 在 **Ego4D** 与 **Aria** 两大数据集上提升 **+2.5% / +2.4%**（仅音频信息贡献），整体超过前 SOTA **+1.9% / +1.6%**。 |
| **5** | **HateMM: A Multi‑Modal Dataset for Hate Video Classification** | 建立针对 **视频** 的仇恨言论检测数据集，填补文本‑图像‑视频三模态缺口。 | 收集约 **43 h** BitChute 视频，利用关键词检索并手工标注 **hate / non‑hate**，提供 **帧级解释片段**。采用 **多模态深度模型** 融合图像、音频特征。 | 多模态模型的 **macro F1 = 0.790** 超过最佳单模态约 **5.7 %**，首次系统性量化视频级仇恨内容的多模态表现。 |
| **14** | **Weighted Point Cloud Normal Estimation** | 为 **3D 点云** 估计法线——在噪声与复杂几何下仍保持鲁棒性。 | 1) **Weighted Normal Regression**：从局部点块预测点级权重，用于加权回归；2) **Contrastive Learning**：预训练阶段在点块与中心点法线之间做对比学习。 | 在合成与真实点云上均实现 **SOTA**，特别在高噪声场景下误差显著降低。 |
| **15** | **A Sea‑Land Clutter Classification Framework for Over‑the‑Horizon‑Radar Based on Weighted Loss Semi‑supervised GAN** | OTHR（海陆杂波）分类，标签获取困难，需要 **半监督** 方法。 | **WL‑SSGAN**：在半监督 GAN 中加入 **Joint Feature Matching Loss**（对判别器中间层特征加权）和 **Weighted Loss**（线性组合标准对抗损失与特征匹配损失）。 | 使用少量标注样本搭配大量未标注数据，可显著提升分类准确率，且 **Weighted Loss** 优于单纯对抗或特征匹配。 |

> **趋势解读**：**音频** 与 **视觉** 融合在 **时空预测**（如视线预估）中展现了强大的互补性；**多模态数据**（视频+音频+图像）已成为 **内容安全** 与 **雷达杂波** 等非传统视觉任务的关键。对 **点云法线** 的加权回归与对比预训练显示，**几何任务也在向深度学习的端到端、跨模态方向迁移**。

---

### 3. 高效/低标注学习  

| 编号 | 论文题目 | 任务 | 节省标注的核心思路 | 结果亮点 |
|------|----------|------|-------------------|----------|
| **2** | **NL‑CS Net: Deep Learning with Non‑Local Prior for Image Compressive Sensing** | 图像与 MRI 的 **压缩感知** 重建 | **基于非局部先验** 的网络结构：将 **augmented Lagrangian** 迭代拆解为可学习模块；**learnable up‑sampling matrix**；**patch‑wise non‑local网络** 捕获长程对应；端到端学习 **采样矩阵、阈值、步长**，并对采样矩阵加入 **正交 + 二值约束**。 | 在自然图像与 MRI 上均超越 SOTA，同时保持解释性与高速推理。 |
| **6** | **DBAT: Dynamic Backward Attention Transformer for Material Segmentation with Cross‑Resolution Patches** | 像素级 **材料分割** | **动态跨分辨率 Patch**：在 Transformer 各阶段逐步合并相邻 patch，提高分辨率；使用 **Backward Attention** 融合不同分辨率特征；通过 **特征–标签映射 (network dissection)** 解释模型学习过程。 | **86.85 %** 的实时分割精度为同类 **实时模型** 最高；对初始化更稳健，预测波动更小。 |
| **7** | **Annotation‑efficient learning for OCT segmentation** | 视网膜光学相干层析 (OCT) 的组织分割 | **自监督生成式学习**：先用大规模未标注 OCT 训练 **Transformer‑encoder**；再接 **CNN‑decoder** 进行像素预测；采用 **k‑center greedy** 选样算法进行 **选择性标注**。 | 只需约 **10 %** 标注数据即可匹配使用全部数据的 **U‑Net** 表现，训练速度提升约 **3.5×**。 |
| **16** | **Exploring One‑shot Semi‑supervised Federated Learning with A Pre‑trained Diffusion Model** (FedDISC) | **半监督联邦学习**（服务器有标注，客户端无标注） | 通过 **prototype**‑驱动的伪标签与 **domain‑specific 表征**，在服务器端使用 **预训练扩散模型** 生成符合客户端分布的合成数据，一轮通信完成全局模型训练。 | 在三大数据集上超越中心化监督上限，且几乎不泄露客户端隐私。 |
| **17** | **PointCMP: Contrastive Mask Prediction for Self‑supervised Learning on Point Cloud Videos** | 点云视频的 **自监督特征学习** | 两分支结构同步学习 **局部‑全局时空信息**；**互相相似度增强的 Augmentation** 通过 **mask 主导 token** 与 **channel 抹除** 生成难样本；对比学习提升判别性。 | 在基准点云视频上取得 **SOTA**，且在迁移学习中超越全监督基线。 |

> **趋势解读**：  
> - **可解释的 Transformer**（如 DBAT、NL‑CS Net）通过 **动态分辨率** 或 **非局部先验** 来提升对 **稀疏/不均匀特征** 的捕获能力。  
> - **自监督生成** 与 **对比学习** 正在成为 **标注成本** 的主要突破口，尤其在 **医学影像**（OCT）和 **点云视频** 这类高标注门槛领域。  
> - **半监督联邦** 与 **伪标签‑生成数据** 的结合（FedDISC）展示了 **跨组织、隐私保護** 的新范式。

---

### 4. 知识蒸馏、低层特征与可解释性  

| 编号 | 论文题目 | 关注点 | 方法要点 | 实验结论 |
|------|----------|--------|----------|----------|
| **8** | **Structural and Statistical Texture Knowledge Distillation for
