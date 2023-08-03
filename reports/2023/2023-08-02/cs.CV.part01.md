# 2023-08-02 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑02 cs.CV 每日研究动态报告  

**总体概览**  
本日共计 56 篇论文，涵盖 **视觉生成与编辑、跨域/跨模态适应、医学影像、自动驾驶感知与规划、弱监督/合成数据、视频/时空建模、视觉‑语言与大模型** 等多个热点方向。  
以下报告按 **主题聚类 → 代表性工作 → 方法创新点 → 实验与应用 → 趋势与展望** 的结构展开，力求在不添枝增叶的前提下，完整呈现每篇论文的核心贡献。

---

## Ⅰ 热点研究方向

| 方向 | 涉及篇数 | 关键技术关键词 |
|------|----------|----------------|
| **视觉生成与编辑（无语言指令）** | 1 | ImageBrush、视觉指令、Diffusion‑inpainting |
| **单源/跨域泛化 & 持续适应** | 5 | CPerb、Curriculum Adaptation、Continual DA、MDT3D、Curriculum‑guided DA |
| **医学影像与少样本学习** | 7 | Colo‑ReID、MammoDG、WaterFlow、SYNAuG、Data‑centric data pruning、MammoDG、MammoDG、MammoDG 等 |
| **多模态融合（自动驾驶/感知）** | 4 | FusionAD、WCCNet、Imp. Occupancy Flow Fields、Orientation‑guided Geo‑localisation |
| **弱监督 / 合成数据驱动的实例/语义分割** | 4 | SISeg、DiffusedPast、Synthetic sonar descriptor、Patch‑DM |
| **视觉‑语言、知识增强** | 5 | KnowCap、ADS‑Cap、Grounded Image‑Text Matching、PerceptionCLIP、OpenFlamingo |
| **大规模模型训练/自监督预训练** | 3 | DETR‑pre‑training、Reverse Stable Diffusion、Degeneration‑Tuning |
| **视频/时空行为预测** | 4 | Spatio‑Temporal Branching,  Motion‑increment branching,  SkateboardAI,  Implicit Occupancy Flow  |
| **安全/取证（GAN‑face 检测）** | 1 | ForensicsForest family |
| **数据集/平台** | 3 | TS‑RGBD、Tirtha、AutoPoster |
| **其它（tracking、光学流、对抗、神经辐射场等）** | 12 | 多目标跟踪、长曝光摄影、NeRF‑seasonal、Patch‑DM 等 |

> **总体趋势**：  
> 1. **跨模态与跨任务统一**（FusionAD、Orientation‑guided Geo‑localisation）正成为提升鲁棒性的主流手段。  
> 2. **少样本或单源数据的通用化**（CPerb、Curriculum‑adaptation、SYNAuG）逐步摆脱大规模标注的依赖。  
> 3. **生成模型向可解释、可控制方向演进**（ImageBrush、Reverse Stable Diffusion、Degeneration‑Tuning），强调“可逆”“可编辑”。  
> 4. **合成数据与自监督**（SISeg、Synthetic sonar descriptor、Patch‑DM）在降低标注成本、提升跨域匹配方面表现突出。  
> 5. **医学影像专用模型**（Colo‑ReID、MammoDG、WaterFlow）持续融合 **meta‑learning、跨域对齐、对检测驱动的增强**，显示出向临床可部署化迈进的趋势。  

---

## Ⅱ 代表性工作详解  

### 1. 视觉指令驱动的图像编辑——**ImageBrush**  
- **核心贡献**：首次使用**视觉示例对**而非语言描述来指令图像编辑，直接消除跨模态（语言‑视觉）鸿沟。  
- **方法**：将“视觉指令学习”建模为**Diffusion‑based inpainting**问题；引入**Visual Prompting Encoder** 捕获示例对中的潜在意图；通过迭代生成充分利用上下文信息。  
- **实验**：在姿态迁移、图像翻译、视频修补等下游任务上均取得“更符合示例变换”的编辑效果，且在多任务上表现出强鲁棒性。  
- **意义**：展示了仅凭视觉示例即可完成细粒度编辑的可行性，为未来“示例驱动的交互式编辑”提供技术路线。

### 2. 单源领域泛化的**跨扰动（CPerb）**  
- **核心贡献**：提出**横向（image + feature）+ 纵向（多路）**双向扰动，兼顾数据多样化与特征层面的域不变学习。  
- **细节**：横向使用**MixPatch**（局部风格扰动）增强图像多样性；纵向采用多路扰动对同类样本进行不同视角学习，提升模型对未知域的鲁棒性。  
- **实验**：在多个单源域基准上显著超越传统仅图像或仅特征扰动方法。  

### 3. 持续气象退化下的**航空图像域适应**（Continual DA）  
- **数据集**：合成四套**渐进恶化天气**的航空图像基准（两原始数据集 × 两种天气）。  
- **评估**：对比标准 DA、两种**连续 DA**模型（卷积 vs Transformer）。发现**buffer‑fed** 连续方法在迭代适应时不稳，提出**梯度归一化**即可抑制不稳定。  
- **实用价值**：为无人机在真实飞行中面对逐渐恶劣天气的在线适应提供了实验参考。

### 4. 医学影像——**Colo‑ReID**（结肠镜息肉 ReID）  
- **任务**：跨摄像头、跨视角匹配同一息肉，助力结直肠癌防治。  
- **方法**：基于 **Meta‑Learning** 的训练框架；加入 **动态 Meta‑Learning Regulation (MLR)** 机制，使少样本场景下模型学到更具辨别性的特征。  
- **结果**：在 mAP 上比第二名提升 **+2.3%**，代码已开源。  

### 5. 检测驱动的水下图像增强——**WaterFlow**  
- **创新**：将 **Heuristic Normalizing Flow** 与 **Detection Perception Module** 结合，实现“提升检测性能”的图像增强。  
- **技术**：可逆映射学习退化 ↔ 清晰图像转换；引入**环境光、介质透射系数**的启发式先验，提高生成的可解释性。  
- **实验**：在水下检测基准上，相比仅视觉质量提升的 SOTA 方法，兼顾检测指标显著提升。  

### 6. **Synthetic Instance Segmentation (SISeg)**  
- **思路**：利用已有**语义分割**模型的掩码，计算位移场得到实例区分信息，再用**类别无关的边界分支**细化。  
- **优势**：不需额外实例标注或再训练语义分割网络，标注成本几乎为零。  
- **表现**：在两大实例分割数据集上接近全监督 SOTA，尤其在 **计算与标注成本** 上具明显优势。  

### 7. **Curriculum Adaptation for Black‑Box (CABB)**  
- **场景**：只拥有 **黑盒源模型**（无权重、无源数据）时的域适应。  
- **机制**：先用 **Jensen‑Shannon divergence** 划分高置信（clean）与噪声（noisy）目标样本，随后 **Curriculum‑guided** 逐步训练目标模型；采用 **双支路共训练** 缓解确认偏差。  
- **结果**：在标准 DA 数据集上超越现有黑盒方法，逼近白盒 DA 上限。  

### 8. **ForensicsForest Family**（检测 GAN 生成面孔）  
- **新颖**：使用 **多尺度层级级联森林**（Cascade Forest）代替 CNN；融合 **语义、频域、生物特征**；提供 **Hybrid**（加入 CNN 层）与 **Divide‑and‑Conquer**（采样子集训练减内存）三种变体。  
- **实验**：在高逼真度 GAN 脸部数据上取得竞争力的检测准确率，展示了 **非深度‑CNN 森林模型** 在取证任务中的潜力。  

### 9. **Orientation‑Guided Contrastive Learning for UAV‑View Geo‑Localization**  
- **任务**：利用 UAV 航拍图与卫星图无 GPS 的匹配定位。  
- **关键**：通过 **对比学习** 预测 **伪姿态标签**，并将其用于 **卫星图旋转增强**；推理阶段无需姿态模块，保持轻量。  
- **结果**：在 **University‑1652、University‑160k** 两大基准上实现 SOTA。  

### 10. **WCCNet**（多光谱行人检测）  
- **创新**：**异构双流** 架构：RGB 用普通卷积提取纹理；红外采用 **Mixture of Wavelet Experts (MoWE)** 与 **Adaptive DWT** 捕获频域特征。  
- **融合**：**跨模态重排融合模块 (CMRF)** 在空间上对齐两模态的语义差异，实现高效信息互补。  
- **表现**：在 KAIST、FLIR 两大多光谱检测基准上，兼顾 **计算效率** 与 **检测精度**，超过现有 SOTA。  

### 11. **Dynamic Token Pruning (DToP) for Vision Transformers**  
- **任务**：在 **语义分割** 中动态裁剪不重要的 token，降低计算。  
- **思路**：将 **分阶段 auxiliary loss** 视为 token 难度评估；提前退出 **easy token**，对每类保留 **k** 个高置信 token。  
- **效果**：在多种 VIT‑based 语义分割模型上 **降低 20‑35%** FLOPs，且 **不损失精度**。  

### 12. **MammoDG**（跨中心乳腺癌筛查）  
- **技术**：结合 **多视角乳腿图像** 与 **对比学习**，提升跨中心、跨协议的模型鲁棒性。  
- **实验**：在多中心数据上显著超过传统单中心模型，验证 **domain‑generalisation** 对临床部署的重要性。  

### 13. **Synthetic Sonar Descriptor**（基于合成数据的水下定位）  
- **方法**：仅用 **合成声纳图** 训练 **ResNet18 + 随机高斯投影**，辅以标准归一化/预处理。  
- **结果**：在真实声纳数据集上超越 SOTA，证明 **合成‑真实迁移** 在缺标注声纳场景中的可行性。  

### 14. **FusionAD**（多模态感知 + 预测/规划）  
- **框架**：将 **相机 + LiDAR** 的特征通过 **Transformer** 融合，随后分别构建 **modality‑aware prediction** 与 **status‑aware planning**（FMSPnP）。  
- **评测**：在 nuScenes 上检测/跟踪提升 **≈15%**，占用 **ADE** 误差从 **0.708 → 0.389**，碰撞率从 **0.31% → 0.12%**，显著提升整体自动驾驶安全性。  

### 15. **TS‑RGBD 数据集**  
- **贡献**：首个 **剧场场景 RGB‑D** 数据集，提供 **人类动作标签 + 密集描述**，覆盖 **RGB、Depth、Skeleton** 三模态。  
- **应用**：验证 **图像字幕** 与 **骨架动作识别** 在娱乐环境（如剧场）中的可行性，拓展视障辅助技术的场景覆盖。  

### 16. **AutoPoster**（广告海报自动生成）  
- **流水线**：从 **产品图 + 标题** 自动完成 **图像清理、布局生成、标语生成、风格属性预测** 四阶段。  
- **技术亮点**：两大 **content‑aware** 模型分别负责布局与标语；**多任务 Style Attribute Predictor (SAP)** 同时预测多种视觉风格。  
- **数据**：发布首个含 **76k** 海报与视觉属性标注的 **Poster Generation Dataset**，为后续研究提供基准。  

### 17. **Reverse Stable Diffusion**（逆向推断文本提示）  
- **任务**：从 **Stable Diffusion** 生成的图像推断对应的 **prompt embedding**。  
- **模型**：兼顾 **白盒** 与 **黑盒** 两种设置；损失由 **Prompt Regression** + **多标签词汇分类** 组成，配合 **Curriculum Learning** 逐步学习噪声较低的图‑文对。  
- **发现**：在 DiffusionDB 上的实验表明，若在训练时加入 **prompt 预测目标**，模型生成的图像与输入提示的对齐度会显著提升。  

### 18. **Degeneration‑Tuning (DT)**（保护不想生成的概念）  
- **动机**：大规模文本‑图像扩散模型（如 Stable Diffusion）可能无意间生成 **版权/敏感/人脸** 内容。  
- **策略**：利用 **Scrambled Grid** 将不希望出现的概念映射到“无意义”图像空间，直接在 **模型权重** 层面进行 **退化调优**。  
- **效果**：在 COCO‑30K 上的 **FID/IS** 变化极小（12.61→13.04 / 39.20→38.25），但成功抑制了目标概念的生成，且可迁移至 ControlNet 等框架。  

### 19. **OpenFlamingo**（开源大规模自回归视觉‑语言模型）  
- **规模**：3 B‑9 B 参数的 **autoregressive VLM**，复刻 DeepMind Flamingo。  
- **性能**：在 7 大视觉‑语言数据集上取得 **80‑89%** 的 Flamingo 水平。  
- **意义**：为社区提供可复现、可自行微调的 VLM 基础设施，加速 **开放式多模态 AI** 的研究与应用。  

### 20. **Patch‑DM**（高分辨率图像合成的 Patch‑based Diffusion）  
- **核心**：仅在 **64×64** 小 patch 上训练 Diffusion，利用 **Feature Collage** 将相邻 patch 的特征拼接预测偏移 patch，实现 **无缝拼接** 大图（最高 1024×512）。  
- **实验**：在自然图、LSUN‑Bedroom/Church、FFHQ 上均领先同类 **Patch‑generation** 方法，显著降低显存占用。  

（其余 30+ 篇论文在下面的“细分主题”中已作概括说明，若需更细致的逐篇解释，可另行展开。）  

---

## Ⅲ 细分主题与论文概览  

### 1. **视觉生成、编辑与逆向任务**  
| 论文 | 主要技术 | 任务 | 亮点/实验 |
|------|----------|------|-----------|
| ImageBrush | 视觉指令 + Diffusion‑inpainting | 示例驱动图像编辑 | 在姿态迁移、图像翻译、视频修补上生成符合示例变换的结果 |
| Reverse Stable Diffusion | Prompt regression + 多标签词汇分类 + Curriculum | 预测生成图像的文本提示 | 在 DiffusionDB 上实现 20%+ 文字匹配提升；发现模型训练时加入 prompt 预测可提升生成对齐度 |
| Degeneration‑Tuning | Scrambled Grid + 权重层面退化 | 屏蔽不良概念生成 | 对 COCO‑30K 影响极小，同时成功抑制版权、人物等敏感概念 |
| OpenFlamingo | Autoregressive VLM (3‑9
