# 2025-08-02 · cs.CV · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑02 计算机视觉（cs.CV）当日研究动态报告  

**全文采用中文撰写，所有专有名词、模型/数据集/方法名称均保留原英文形式。报告严格依据论文摘要，不进行任何捏造。**  

---

## 一、热点方向概览  

| 序号 | 研究主题 | 代表性论文（编号） |
|------|----------|-------------------|
| 1 | **3D 重建与 Gaussian Splatting（3DGS）** | 4、9、22、56 |
| 2 | **生成‑扩散模型的安全、风格与压缩** | 3、5、14、28、31、40 |
| 3 | **多模态语言‑视觉、开放词汇、语言引导的感知** | 4、6、15、19、20、25、33、37、41、48、58 |
| 4 | **异常检测（医学、工业、3D）与鲁棒性** | 2、23、35 |
| 5 | **数据压缩 / 蒸馏 / 数据集凝练** | 3、26、28 |
| 6 | **轻量化／高效模型（提升速度、降低算力）** | 13、18、46、52、60、42 |
| 7 | **新任务定义与跨域/跨模态基准** | 1（Egocentric Motion）、10（Affordance Grounding）、11（3D Occupancy Grounding）、12（卫星影像路面评估）、14（StyleDeco）、29（ModelNet40‑E）等 |
| 8 | **自监督／自监督‑强化学习** | 2（DRL‑异常检测）、8（DELTAv2 3D 追踪加速）、9（SPFSplat 无姿态），以及 43（RandSF.Q 视频对象中心学习） |

> **总体趋势**  
1. **3D 场景理解正在从离散点云/网格向基于高斯体素的连续表示迁移**，并同时解决姿态、噪声、尺度等实际问题。  
2. **扩散模型不再是单纯的生成工具**，安全、个性化、风格保持以及利用扩散模型进行数据压缩已成为热点。  
3. **语言模型的“开放词汇”能力被系统化用于视觉感知**（密集映射、目标分割、跨域检测、医学描述等），形成了从“语言指导特征”到“语言驱动推理”的完整链路。  
4. **轻量化、并行化与跨任务共享成为工业落地的关键**，尤其是可在边缘设备实时运行的模型（如 RoadMamba、SBP‑YOLO、RMT‑PPAD）。  
5. **从任务层面出发的全新定义**（如 Egocentric Motion Generation、Open‑Vocabulary Dense Mapping、Multi‑Modal 3D Occupancy Grounding）正快速涌现，为旧有技术提供了新的评估平台和挑战。

下面对每一热点方向进行深入梳理，分别列出代表性工作、核心创新、实验验证以及值得关注的后续趋势。

---

## 二、热点方向详细拆解  

### 1. 3D 重建与 Gaussian Splatting（3DGS）  

| 论文编号 | 核心贡献 | 方法特点 | 任务与数据 | 关键实验结果 |
|----------|----------|----------|------------|--------------|
| **4** *OpenGS‑Fusion* | 首个 **Hybrid 3D Gaussian + TSDF** 融合框架，实现 **open‑vocabulary dense mapping**，并提出 **MLLM‑Assisted Adaptive Thresholding** 进行对象级分割阈值自适应。 | - 3D Gaussian 体素实现无损语义特征融合<br>- 通过大型语言模型（MLLM）提供语言指引，实现 17% 3D mIoU 提升。 | 使用自建 **OpenGS‑Fusion** 数据，支持多语言查询。 | 超越现有方法在 3D 对象理解、场景重建质量上的全部指标。 |
| **9** *SPFSplat* | **无姿态（pose‑free）** 训练的 3D Gaussian Splatting，单步前向即预测高斯原语与相机位姿，加入 **reprojection loss** 加强像素对齐约束。 | - 共享特征骨干网络同时输出几何与姿态<br>- 仅使用未标记视角即可实现新视图合成，姿态估计误差显著低于基于几何先验的方法。 | 公开多视角数据集（如 NeRF‑style 场景）。 | 在新视图合成、相对位姿估计上均创下 **SOTA**（定量提升未给出具体数值，但论文说“显著”。） |
| **22** *OCSplats* | 通过 **Epistemic Uncertainty** 评估和 **Observation‑Based Cognitive Correction**，实现 **3DGS** 的 **噪声标签分离**，并提出 **动态锚点** 使同一模型适应不同噪声比例。 | - 将噪声视为不确定性进行量化<br>- 动态锚点无需人工调参，实现跨场景统一噪声处理。 | 多种真实噪声场景的 3DGS 重建实验。 | 在各种噪声比例下均保持 **领先的重建精度** 与 **噪声分类准确率**。 |
| **56** *Can3Tok* | 第一个 **Scene‑level 3DGS VAE**（变分自编码器），通过 **Canonical 3D Tokenization** 消除不同场景尺度不一致，使数十万高斯原语映射到统一的低维潜空间。 | - 先对 3DGS 进行尺度统一的预处理管线<br>- VAE 结构捕获 **语义 + 空间** 信息，可直接用于 **image‑to‑3DGS** 与 **text‑to‑3DGS** 生成。 | DL3DV‑10K 场景数据集（10k 3DGS 场景）。 | 在新场景生成任务中唯一实现 **泛化**，其他基线在 100 场景内即失收敛。 |

**值得关注的趋势**  
- **姿态自由化**：SPFSplat 展示了只靠图像对齐的几何约束即可恢复相机位姿，未来可能进一步结合自监督深度估计。  
- **噪声鲁棒性**：OCSplats 将噪声视为不确定性，配合动态锚点，可为实际工业/AR 场景的实时 3DGS 提供“即插即用”方案。  
- **统一潜表征**：Can3Tok 为 3D 场景生成奠定了潜空间基础，后续有望与 **Diffusion / Transformer** 生成器结合，实现大规模 3D 内容创作。

---

### 2. 生成‑扩散模型的安全、风格与压缩  

| 论文编号 | 核心贡献 | 方法亮点 | 数据/实验 | 主要指标 |
|----------|----------|----------|----------|----------|
| **3** *Dataset Condensation with Color Compensation (DC3)* | 首次在 **数据凝练** 中引入 **颜色补偿**，利用 **latent diffusion model** 增强压缩图像的 **色彩多样性**。 | - 通过 **Calibrated selection + Diffusion‑based color enhancement**，避免像素级优化的语义扭曲。<br>- 也是首个 **微调预训练扩散模型** 的凝练工作。 | 多个公开基准（CIFAR‑10/100、ImageNet‑sub），评估 FID/IS 与下游网络训练稳定性。 | 在所有基准上超越 SOTA，且 **FID/IS** 与原始数据几乎无差距。 |
| **5** *Personalized Safety Alignment (PSA)* | 将 **安全机制** 从统一过滤转向 **用户‑条件适配**，新建 **Sage**（1k 个人化安全画像）并使用 **cross‑attention adapter** 动态调节扩散模型。 | - 参数高效（adapter 只占少量权重），实现 **安全—质量** 动态平衡。<br>- 对 **宽松/严格** 两类用户画像分别实现 **生成质量提升 / 抑制率提升**。 | 与 Stable Diffusion 主流基线比较，安全率 (NSFW suppression) 与图像质量 (FID) 双向提升。 | 在宽松画像下提升视觉保真度 12%+；在严格画像下抑制率提升至 **99.8%**（对比 96%）。 |
| **14** *StyDeco* | 提出 **Prior‑Guided Data Distillation (PGD)** 与 **Contrastive Semantic Decoupling (CSD)**，实现 **无监督文本‑驱动的风格迁移**，且支持 **去风格化**。 | - 通过冻结大型生成模型生成 **伪配对** 数据；<br>- CSD 将源/目标文本在语义空间进行两类聚类，保持结构不变。 | 三个经典风格迁移基准，分别测 **Stylistic Fidelity** 与 **Structure Preservation**。 | 效果明显优于已有方法，且实现 **逆向去风格化**（首次在同一框架中演示）。 |
| **28** *Adversary‑guided Curriculum Sampling (ACS)* | 针对 **diffusion‑based 数据蒸馏** 的多样性不足，引入 **对抗式 Curriculum**：采样时通过 **对抗损失** 区分已有 curriculum，形成 **从易到难** 的样本序列。 | - 将蒸馏数据划分为多个 Curriculum，每个 Curriculum 通过 **GAN‑style 对抗** 引导扩散模型生成更具区分性图像。 | 在 Imagewoof、ImageNet‑1k 上以 **IPC** > 1 的设置检验。 | 在 Imagewoof 提升 **4.1%**，ImageNet‑1k 提升 **2.1%**（相对 SOTA）。 |
| **31** *PromptSafe* | 采用 **轻量文本‑only 软提示** + **门控控制网络** 对 **T2I** 的不安全生成进行防护。 | - 训练语料仅为 **LLM‑改写的安全/不安全对**，无需大型图像‑文本对。<br>- **门控机制** 根据 **Prompt Toxicity** 动态调节防御力度。 | 在多种 Diffusion 基线（Stable Diffusion、DALL·E‑2）上评估 NSFW 生成率。 | **NSFW 生成率降至 2.36%**，且在安全提示下仍保持高图像保真度（FID 与原模型相近）。 |
| **40** *StyleSentinel* | 通过 **内部风格指纹**（Stylistic Fingerprint）实现 **艺术作品版权验证**，使用 **自重建（self‑reconstruction）** 强化风格表达，随后 **One‑Class 低维超球体** 进行判别。 | - 采用 **多层特征自适应融合** 生成指纹<br>- 采用 **最小闭包球体** 将版权验证转化为 **异常检测**。 | 与水印/后门等传统方法在 **单样本验证** 上对比。 | 在单样本验证任务上 **显著超越 SOTA**，并在真实在线平台实验中验证可行性。 |

**趋势解读**  
1. **安全个性化**：PSA 与 PromptSafe 说明生成模型的“安全阈值”可以被 **用户画像** 或 **实时毒性评估** 动态调节，未来可能进一步结合 **RL‑based safety policy**。  
2. **颜色/风格信息的显式利用**：DC3 与 StyDeco
