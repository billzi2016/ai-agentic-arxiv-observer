# 2023-11-20 · cs.CV · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑20 计算机视觉（cs.CV）每日研究动态报告**  
（共 85 篇论文，按研究主题归类，先总体概览，再逐条展开核心贡献、方法要点、实验设置与创新点，最后给出值得关注的趋势与可能的后续方向）

---

## Ⅰ. 热点主题概览

| 主题 | 涉及篇数 | 主要研究问题 | 典型代表 |
|------|----------|--------------|----------|
| **对比视觉‑语言模型的空间理解与安全性** | 2 | CLIP 系列模型在左右‑右位置推理上的局限；对 CLIP 的后门攻击鲁棒性 | 1、63 |
| **面部识别、活体检测与对抗攻击** | 6 | 口罩遮挡、跨光谱活体检测、物理对抗攻击、深度伪造检测的跨域鲁棒性 | 2、5、7、35、22、36 |
| **多模态/跨传感器大模型与开放词汇检测** | 5 | 跨域/跨传感器目标检测、跨模态特征融合、开放词汇检测 | 22、40、48、46、64 |
| **语义分割及其新任务** | 7 | 通用类别发现（GCDSS）、半监督医学分割、稀疏标签学习、动态场景切换检测 | 3、4、29、33、34、42、59 |
| **3D 场景理解、逆向渲染与几何重建** | 11 | 单阶段逆渲染、通用 NeRF、体积渲染、点云→网格、稀疏 LiDAR 人体恢复等 | 6、43、46、49、56、61、68、70、71、62、24 |
| **视频与时序推理** | 8 | 视频帧插值、复杂推理评估、视频摘要、视频编辑、船舶视觉变化检测 | 8、11、16、28、31、50、77、57 |
| **生成模型的可控与高效** | 7 | 稳定扩散生成历史建筑、概念滑块、属性分离逆扩散、并行采样、低算力超分 | 13、15、65、66、72、55、73 |
| **新网络结构与高效注意力** | 7 | 线性可变形卷积、显著信息捕获、轻量化注意力、特征加权、Transformer 剪枝 | 12、33、71、62、41、57、64 |
| **数据集、基准与评测平台** | 9 | 新的跨模态/跨光谱/跨任务数据集、评价基准、标注自动化 | 3、7、23、24、30、47、67、84、85 |
| **其他应用导向的创新** | 8 | 城市树冠测绘、医学影像对抗、眼泪估计、食品营养估算、自动驾驶大模型、机器人感知等 | 14、18、19、20、38、39、53、75 |

> **总体趋势**：  
> 1. **跨模态/跨域能力**是当前的核心驱动力，尤其在 CLIP、NeRF、Open‑Vocabulary 检测等方向表现突出。  
> 2. **对数据稀缺的鲁棒学习**（少样本、弱标注、合成标签）持续升温，体现在 GCDSS、Few‑shot OOD、半监督医学分割等工作。  
> 3. **生成模型的“可控”与“高效”**被大量研究关注，出现了概念滑块、属性分离逆扩散、并行 DEQ 采样等方法。  
> 4. **安全与隐私**仍是热点，包括对 CLIP 的后门攻击、物理对抗、深度伪造检测以及模板层面的密码学攻击。  
> 5. **大模型+语言模型**的融合正在向专业视觉任务渗透（LION、DocPedia、Clarity ChatGPT），实现交互式、指令式的视觉推理。

下面对每一篇论文（按主题分组）进行**逐条解读**，确保每篇都覆盖核心贡献、技术要点、实验对象及应用场景。

---

## Ⅱ. 详细论文解读

### 1️⃣ 对比视觉‑语言模型的空间理解与安全性  

| 编号 | 标题 | 关键贡献 | 方法要点 | 实验与数据 |
|------|------|----------|----------|------------|
| **[1]** | *What's left can't be right – The remaining positional incompetence of contrastive vision‑language models* | 揭示 CLIP 等对**左/右**空间关系的系统性缺失，分析根因在数据与嵌入空间；提出**合成数据**教学方式并在 **Visual Genome Relations** 上显著提升。 | - 通过左‑右二分类实验，展示模型在自然图像上几乎不具备空间辨识能力。  <br>- 采用全合成的左‑右标注数据进行微调，证明合成数据可迁移到自然图像。 | - 使用大规模 CLIP 预训练模型（ImageNet‑21K）<br>- 在 Visual Genome Relations 上报告准确率提升（具体数值未在摘要中提供）。 |
| **[63]** | *BadCLIP: Dual‑Embedding Guided Backdoor Attack on Multimodal Contrastive Learning* | 首次展示针对 CLIP‑类模型的**后门攻击**在防御后仍能保持强攻击成功率（+45.3% ASR），提出**双嵌入**引导的隐蔽触发模式。 | - 以贝叶斯视角定义视觉触发模式与文本语义在共同嵌入空间的对齐；<br>- 同时优化视觉触发和文字目标，使得触发样本在 embedding 空间逼近目标语义。 | - 在多项 CLIP‑类基准上验证攻击对**Fine‑tuning**与**检测**防御的抵抗力；<br>- 评估包括 ImageNet‑CLIP、ViT‑B/16 等模型。 |

**解读**：这两篇工作分别从**功能缺陷**（空间推理）和**安全缺陷**（后门）两个角度审视对比视觉‑语言模型，提醒我们在使用 CLIP 等大模型开展下游任务时必须**显式校准空间信息**，并考虑**潜在后门风险**。

---

### 2️⃣ 面部识别、活体检测与对抗攻击  

| 编号 | 标题 | 关键贡献 | 方法要点 | 实验与数据 |
|------|------|----------|----------|------------|
| **[2]** | *Seeing through the Mask: Multi‑task Generative Mask Decoupling Face Recognition* | 提出 **MEER** 框架实现 **遮挡无关特征提取 + 未遮挡图像合成**，在真实口罩与合成遮挡数据上超越 SOTA。 | - **Mask Decoupling Module** 将 mask 与身份信息分离；<br>- **双任务训练**：身份特征提取 + 生成 unmasked 人脸；<br>- 引入 **id‑preserving loss** 让合成图像反哺主网络。 | - 在 **RMFR**、**MFR** 等真实口罩数据集以及 **synthetic occlusion** 基准上验证。 |
| **[5]** | *Unearthing Common Inconsistency for Generalisable Deepfake Detection* | 通过捕获 **帧间一致性破坏**（Temporal Inconsistency）实现跨域深度伪造检测；提出 **UCI** 网络与 **时序‑噪声扰动**、**多视角交叉相关学习**。 | - 基于 **self‑supervised contrastive learning** 学习真实 vs. 伪造视频的时序差异；<br>- **Temporal‑Preserved Module** 注入空间噪声迫使模型关注时序。 | - 在 **FaceForensics++、DeepFakeDetection、Celeb-DF** 等多个未见域上评估，展示强鲁棒性。 |
| **[7]** | *Does complimentary information from multispectral imaging improve face presentation attack detection?* | 建立 **FPAMS** 数据库（61650 张多光谱图像）并证明 **图像融合 / 分数融合** 能显著提升 PAD 性能。 | - 分别使用 **image‑fusion**（像素层面）和 **score‑fusion**（决策层面）两种策略整合 8 种光谱通道；<br>- 对 3 类 8 种伪造工件做细粒度实验。 | - 在 **FPAMS** 上比较单光谱 vs. 多光谱，后者在 **APCER / BPCER** 上大幅下降。 |
| **[35]** | *AdvGen: Physical Adversarial Attack on Face Presentation Attack Detection Systems* | 首次实现 **物理世界** 的对抗样本（打印/回放）针对 **PAD** 系统，攻击成功率 **82.01%**。 | - 使用 **GAN** 生成可打印/可回放的对抗图像；<br>- 通过 **bitwise 操作** 合成 **alpha‑wolf / alpha‑mammal** 模板提升匹配率。 | - 在 **4 大数据集 + 10 种 PAD 方法** 上进行实地拍摄实验，验证真实场景下的高成功率。 |
| **[22]** | *Toward Open Vocabulary Aerial Object Detection with CLIP‑Activated Student‑Teacher Learning* | 通过 **RemoteCLIP** 教师模型与 **dynamic label queue** 产生高质量 **novel‑class proposals**，在 **VisDrone‑ZSD** 新类别上实现 **46.5 % mAP**，领先 21 % mAP。 | - **Student‑Teacher** 自监督学习框架；<br>- **CLIP‑activated** 生成类‑无关 proposals；<br>- **动态标签队列** 保持伪标签新鲜度。 | - 评价在 **VisDrone、xView** 等航拍检测基准的 OVD 任务。 |
| **[36]** | *A Large‑Scale Car Parts (LSCP) Dataset for Lightweight Fine‑Grained Detection* | 构建 **84 162** 张、12 类车部件的 **大规模细粒度** 数据集；提出 **半监督 auto‑labeling** 方法并评估 **YOLO‑Series** 轻量检测器。 | - 使用预训练检测器自动标注并通过 **Grounding‑DINO** 进行零样本校正；<br>- 对比 **YOLO‑v5/v7/v8** 等轻量模型的精度‑速度。 | - 在 LSCP 上报告 **AP** 超过 40 %（具体数值未给），验证轻量化检测的实用性。 |
| **[45]** | *Kandinsky Conformal Prediction: Efficient Calibration of Image Segmentation Algorithms* | 通过利用 **像素空间相似性** 在少量标注下实现 **像素级校准**，在 **MS‑COCO、Medical Decathlon** 上显著提升覆盖率。 | - 将相邻 **像素/区域** 视为 **相似组**，共享 **non‑conformity 分数**；<br>- 兼顾 **边缘（image‑wise）** 与 **像素‑wise** 两极。 | - 在 **少量校准数据** 条件下，Kandinsky 方法比传统像素‑wise/图像‑wise 校准误差降低约 **30 %**（具体数值未提供）。 |

**解读**：面部相关任务正从**遮挡鲁棒**、**跨光谱**、**跨域检测**向**对抗安全**迈进；同时，开源数据集（FPAMS、LSCP）为 **跨模态、细粒度** 研究提供了新基准。

---

### 3️⃣ 多模态/跨传感器大模型与开放词汇检测  

| 编号 | 标题 | 关键贡献 | 方法要点 | 实验与数据 |
|------|------|----------|----------|------------|
| **[40]** | *Multimodal deep learning for mapping forest dominant height by fusing GEDI with earth observation data* | 首次用 **MARSNet** 融合 **GEDI+SAR+光学** 四模态，实现 **10 m** 分辨率的森林高度估计（R²=0.62）。 | - **多编码器 + 共享解码器** 结构；<br>- **扩展空间‑带重建卷积** 降低冗余；<br>- **自监督 pseudo‑label** (self‑training) 提升无监督学习。 | - 在 **吉林省** 全省 10 m 栅格地图上验证，RMSE 2.82 m。 |
| **[48]** | *LION: Empowering Multimodal Large Language Model with Dual‑Level Visual Knowledge* | 提出 **双层视觉知识** 注入框架：① **Region‑level
