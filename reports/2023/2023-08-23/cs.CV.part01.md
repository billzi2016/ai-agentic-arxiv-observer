# 2023-08-23 · cs.CV · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑23 计算机视觉（cs.CV）每日研究动态报告**  
*共 84 篇论文（第 1/1 部分）*  

---

## Ⅰ. 本日热点概览  

| 热点方向 | 代表性论文（篇号） | 关键技术/概念 | 主要应用/任务 |
|----------|-------------------|--------------|--------------|
| **模型压缩与公平性** | 1、10、14 | 量化/二进制哈希、动态退出、标签平滑  | 人脸识别公平性、行人 Re‑ID、网络校准 |
| **生成模型的创新** | 2、16、22、23、24、25、41、81、83 | Context‑Clustering GAN、Lifelong Few‑Shot GAN、动量采样、条件扩散、对抗噪声、Diffusion‑based注册、Stable Diffusion 零‑Shot 分割 | 图像生成、长时舞蹈、图像去雾、医学图像合成、3D 人脸动画 |
| **多模态 / 跨域适配** | 6、7、27、28、30、31、36、44、45、46、60、64、70、71、79、80 | Source‑Free 多模态适配、统一 3D Grounding、Modality‑aware MoE、文本驱动编辑、Ranking‑Mixup、外部知识、视觉‑语言预训练、跨域检测、梯度归一化、可解释概念瓶颈、参数稀疏 | 语义分割、视觉定位、视觉‑语言、跨域检测、场景图、医疗影像、持续学习 |
| **点云 / 3D 感知** | 4、7、9、29、34、50、55、75、84 | Motion‑to‑Matching、Superpoint Mask、One‑Class目标、旋转不变完成、ToF 超分辨率、深度融合 Markov Netlets、LiDAR 无监督分割、运动检测硬件加速 | 3D 单目标跟踪、点云可视化、异常检测、点云补全、深度传感、激光雷达、实时运动检测 |
| **半监督 / 自监督学习** | 3、12、13、17、18、53、57、77、78、73 | Weight‑Aware Distillation、DPMS、Edge‑aware Graph Pool、Amplitude‑Modulated Vortex、视觉概念过滤、强度‑混合聚类、Self‑guided Transformer、MOtion‑FOcused SSL、ARF‑Plus、Masked Siamese Networks | 分类、医学分割、脑影像、海底目标检测、医学解释、非写实视频、视觉 Transformer、视频理解、三维场景风格化 |
| **模型高效化 & 稀疏化** | 10、46、56、57、68、69、74、85 | 动态网络+二进制哈希、结构化稀疏、CLIP‑N OOD、Self‑guided Transformer、视觉‑音频去混响、神经集成、可解释签名、FPGA 加速 | 人脸 Re‑ID、跨任务稀疏、零‑Shot OOD、全局‑局部注意、音频去混响、开放集识别、硬件加速 |
| **医学 / 生命科学影像** | 5、8、11、13、15、52、54、61、71、73、79、81 | 多模态伤口分类、对比学习年龄估计、相机驱动 Re‑ID、边缘感知图池、语义驱动模板学习、情绪多模态、迭代原型翻译、3D 人‑物交互、生成式医学图像、Diffusion‑Zero‑Shot 分割 | 伤口诊断、年龄预测、跨域 Re‑ID、脑网络分析、形状对应、情绪识别、手语翻译、空间关系学习、面部动作单元、内镜视频、合成医学图像 |
| **任务‑特定创新** | 20、21、32、33、35、38、39、40、43、45、48、49、58、59、62、66、67、72、76、82、84 | 多尺度细节增强、事件‑体素融合、局部失真注入、RGB‑Depth 融合、噪声框校准、头‑尾协作 SGG、隐私保护跌倒检测、分布正则化微调、阴影标签调优、点云增强、背景掩码、轻量化关键点、因果解析、化学结构识别、Spresense 注视估计、视频摘要、持续零‑Shot 学习、记忆网络图像描述、循环网络表征 | 细节增强、事件相机、图像质量、跨模态检测、目标检测、场景图、跌倒检测、微调、阴影检测、点云、背景偏置、面部标记、图像分割、化学结构、嵌入式注视、视频分析、持续学习、图像描述、RNN 表征、文字检测 |

> **总体趋势**：  
> 1. **生成模型**继续向 **低资源 / 终身学习** 迁移，出现 **Lifelong Few‑Shot GAN** 与 **Adaptive Momentum Sampler** 等对 **训练效率与多样性** 的双重提升。  
> 2. **多模态跨域适配** 正在突破 “必须拥有源数据” 的限制，**SUMMIT** 与 **EVE** 展示了 **源‑Free** 与 **模态感知 MoE** 的可行性。  
> 3. **点云与 3D 感知** 趋向 **统一框架**（如 **3DRefTR**）与 **混合范式**（**MTM‑Tracker**），兼顾 **运动建模** 与 **特征匹配**。  
> 4. **半监督/自监督** 方法聚焦 **噪声抑制** 与 **信息过滤**（如 **DPMS**、**WAD**、**Weight‑Aware Distillation**），并在 **医学图像分割** 与 **事件相机** 上取得显著提升。  
> 5. **模型高效化** 不再仅靠剪枝，而是引入 **动态退出**、**稀疏门控**、**模态‑条件自适应**，实现 **低算力** 与 **高精度** 的共存。  

---

## Ⅱ. 代表性工作详细解读  

### 1. 模型压缩、效率与公平性  
| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **1. “Compressed Models Decompress Race Biases”** | 首次系统评估量化对人脸识别种族偏差的影响。| 使用 **State‑of‑the‑Art 量化** 方法在 **5 种网络 + 3 数据集** 上实验，比较合成与真实数据的量化效果。| 在第 4 数据集上发现 **合成数据量化** 可在多数测试场景中 **降低偏差**。 |
| **10. “HashReID”** | 提出 **输入自适应多退出** 结构以及 **二进制哈希** 进行 Person Re‑ID。| **时间感知分类器** 判定是否提前退出；**ranking regularizer** 保证二进制特征与连续特征一致。| 在 **Market1501** 上 **>70%** 样本提前退出，计算量削减 **80%**，精度仍接近最先进方法。 |
| **14. “ACLS”** | 对 **网络校准** 进行理论拆解，提出统一的 **Adaptive and Conditional Label Smoothing**。| 将现有正则化视为 **标签平滑** 的变体，加入 **条件权重** 调整平滑程度。| 在 **CIFAR10/100、Tiny‑ImageNet、ImageNet、PASCAL VOC** 上显著提升 Expected Calibration Error（ECE）。 |
| **30. “RankMixup”** | 通过 **排序约束** 替代传统 mixup 的标签混合，用于网络校准。| **Mixup‑based Ranking Loss (MRL)** 与 **M‑NDCG** 确保混合系数与置信度保持同序。| 在 **CIFAR‑10/100、ImageNet** 等基准上实现更低的 **误差率** 与 **更好校准**。 |
| **56. “CLIPN”** | 让 **CLIP** 通过 **否定（no）提示** 学会 **零‑Shot OOD 检测**。| 设计 **可学习的 no‑prompt** 与 **no‑text encoder**，并引入 **二元相反损失** 与 **语义相反损失**。| 在 **9** 个 OOD 基准上 **AUROC** 提升 **2.34%~11.64%**，实现 **阈值‑自由** 推理。 |

> **趋势解读**：压缩不再是单纯的精度‑速度权衡，而是 **公平性** 与 **校准** 的新切入点。通过 **自适应标签平滑**、**排名约束** 等方式，模型在轻量化的同时提升了 **可信度**。

---

### 2. 生成模型：从 GAN 到 Diffusion 的跨越  

| 论文 | 创新点 | 生成目标 | 关键实验 |
|------|-------|----------|----------|
| **2. “CoC‑GAN”** | **Context Clustering (CoC)** 把图像视作 **点云**，仅使用 **MLP + GAN** 替代卷积/注意力。| 任意图像生成 | 在 **CIFAR‑10** 等数据集上达到 **SOTA**，并提供 **聚类可视化**，证明解释性。 |
| **16. “LFS‑GAN”** | 首个 **Lifelong Few‑Shot Image Generation** 框架，使用 **Learnable Factorized Tensor (LeFT)** 作为任务‑特定调制器。| 多任务少样本图像生成 | 在 **多领域** 连续学习实验中 **无遗忘、无模式崩塌**，甚至优于传统 Few‑Shot GAN。 |
| **22. “Boosting Diffusion Models with an Adaptive Momentum Sampler”** | 受 **Adam** 启发的 **逆向采样器**，利用 **动量** 与 **自适应学习率** 平滑采样过程。| 高质量图像采样 | 在多个 **Diffusion** 基准上 **显著提升** FID 与感知质量。 |
| **23. “LongDanceDiff”** | **Conditional Diffusion** 用于 **长时 3D 舞蹈** 生成，加入 **Mutual Information 最小化** 防止冻结。| 长时舞蹈同步音乐 | 在 **Human3.6M** 类数据上比 SOTA **提升 12%+**，并通过 **GTM** 与 **姿态感知损失** 改善脚滑问题。 |
| **24. “Efficient Transfer Learning in Diffusion Models via Adversarial Noise (TAN)”** | 解决 **Few‑Shot Diffusion** 的 **噪声选择** 与 **相似度引导** 两大难题。| 小样本图像生成 | 在 **7** 种少样本设置上 **超越** GAN 与 DDPM 基准，生成质量与多样性均提升。 |
| **25. “DehazeDDPM”** | 将 **Atmospheric Scattering Model (ASM)** 融入 **DDPM**，实现 **物理‑感知** 去雾。| 密雾图像去雾 | 在 **Synthetic/Real** 雾图上 **SOTA**，对颜色与结构恢复尤为突出。 |
| **41. “Manipulating Embeddings of Stable Diffusion Prompts”** | 直接在 **Prompt Embedding** 空间做梯度优化，实现 **图像层面** 与 **嵌入层面** 的精细控制。| Prompt 编辑、风格迁移 | **用户调研** 显示使用更**轻松**，生成图像更受偏好。 |
| **81. “Diffuse, Attend, and Segment”** | 利用 **Stable Diffusion** 自注意力图谱进行 **零‑Shot分割**，无需任何标注或语言模型。| 通用图像分割 | 在 **COCO‑Stuff‑27** 上 **像素准确率** +26%、**mIoU** +17% 超越已有无监督方法。 |
| **83. “DF‑3DFace”** | **Diffusion** 驱动的 **语音‑同步 3D 人脸动画**，通过 **masked conditioning** 捕捉一对多的面部变化。| 语音驱动 3D 脸部动画 | 在 **3D‑HDTF** 数据集上 **实现高保真唇动** 与 **多身份/姿态** 生成。 |

> **趋势解读**：  
> - **结构简化**：CoC‑GAN 通过 **点云聚类** 完全摆脱卷积/注意力，提供解释性。  
> - **终身学习**：LFS‑GAN 与 **LeFT** 表明 **少样本 + 多任务** 的生成可以通过 **低秩调制** 实现。  
> - **采样改进**：动量采样、对抗噪声、物理约束等手段显著提升 **Diffusion** 的 **效率** 与 **质量**，推动其在 **低资源、跨域** 场景的落地。  

---

### 3. 多模态与跨域适配  

| 论文 | 任务 | 方法核心 | 关键实验 |
|------|------|----------|-----------|
| **6. “SUMMIT”** | **Source‑Free 多模态适配**（语义分割） | **两阶段伪标签融合**：Agreement Filtering ↔ Entropy Weighting，由 **域差距估计** 自动切换。| 在 **7** 种跨域情境下 **mIoU** 提升 **最高 12%**，达到或超越需要源数据的方式。 |
| **7. “3D RefTR”** | 统一 **3DREC** 与 **3DRES**（可视定位与分割） | 从 **3DREC** 查询/视觉 token** 构建 **Superpoint Mask Branch**，CPU‑GPU 并行 **上采样**。| 在 **ScanRefer** 上 **mIoU** 提升 **12.43%**，Acc@0.25IoU 提升 **0.6%**。 |
| **27. “EVE”** | 大规模 **Vision‑Language 预训练** | **Modality‑aware MoE** 在同一 **Transformer** 中分路；统一 **Masked Signal Modeling**（图像‑文本） | 训练加速 **3.5×**，在 **VQA、视觉推理、图文检索** 上均获 **SOTA**。 |
| **28. “Blending‑NeRF”** | **文本驱动 3D 编辑** | 双 **NeRF**（预训练 + 可编辑），使用 **CLIP** 指导局部 **Blending** 操作。| 在多种 **text‑to‑3D** 操作上生成自然、局部编辑效果。 |
| **31. “Progressive Feature Mining & External Knowledge‑Assisted Text‑Pedestrian Retrieval”** | 文本‑行人检索 | **渐进特征挖掘** + **外部知识**（同模态样本）进行特征净化。| 在 **三大数据集** 上 **显著超越** 大规模基线。 |
| **46. “Less is More—Parsimonious Multi‑Task Models using Structured Sparsity”** | 多任务稀疏化 | **通道级 l1/l2 组稀疏** 对共享卷积层；在 **NYU‑v2**、**CelebAMask‑HQ** 上 **约 70% 稀疏度** 且 **性能提升**。 |
| **55. “OFVL‑MS”** | 多场景 **视觉定位**（室内） | **层适应共享策略** + **梯度归一化**，自动决定每层共享或专用。| 在 **LIVL** 与多个公开基准上 **显著降低参数** 且 **提升定位精度**。 |
| **64. “Local Distortion‑aware Efficient Transformer Adaptation for IQA”** | 图像质量评估 | 用 **CNN** 抽取 **局部失真特征** 注入到 **ViT**
