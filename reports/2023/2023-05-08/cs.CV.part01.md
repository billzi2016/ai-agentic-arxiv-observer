# 2023-05-08 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑08 **Computer Vision（cs.CV）** 研究动态报告  
**共收录 55 篇论文（第 1/1 部分）**  

> 本报告在严格依据摘要内容的前提下，对每篇工作进行**核心贡献、技术要点、实验场景**的提炼，并在相同研究方向下先给出**共性概括**，再逐篇点出**差异与亮点**。报告面向 **非专业读者**，加入必要的科普解释，帮助快速把握当日的研究热点与技术趋势。

---

## 1. 本日热点概览  

| 方向 | 代表论文数 | 关键技术关键词 |
|------|-----------|----------------|
| **扩散模型 & 大模型的跨模态扩展** | 9 | Diffusion, SegGPT, DiffBFR, ReGeneration, Prompt‑Tuning Inversion, Variational Diffusion, Real‑World Denoising, Zero‑Shot Image Translation |
| **视觉‑语言预训练 & 多模态检索** | 7 | Vision‑Transformer, TRIPS, Multi‑Modal GPT, Text‑Relevant Patch Selection, Text‑Image ReID, Prompt‑Tuning, CLIP 训练效率 |
| **轻量化 & 高效网络设计** | 8 | TaLU, Fast Fourier Convolution, ConvNeXt, Riesz Network, CrAFT, PillarNeXt, FSA‑YOLOv5, ElasticHash |
| **无监督/少样本域适应** | 5 | GUDA/GFlowDA, One‑Shot UDA, Target‑driven OSUDA, Domain Adaptation with GFlowNets, Multi‑Modal Self‑Supervised Point Cloud Survey |
| **3D 感知、重建与映射** | 7 | Building Footprint GCN, Multi‑Master TomoSAR, LiDAR PillarNeXt, RelPose++, NeRF AvatarReX, Texture Mapping via Loopy Belief Propagation, Locally Attentional SDF Diffusion |
| **安全、隐私 & 鲁棒性** | 8 | Adversarial Example Detection, Privacy‑Preserving Localization, Pedestrian Behaviour Maps, Salience‑Sensitive Traffic Light Detection, AdvFace, CLIP‑Text‑Region Removal, Fairness Test Generation, BiRT Continual Learning |
| **人像/人体/时尚相关** | 7 | RGB‑D Face Recognition, FashionTex, Human Motion Prediction, Visual Speech Recognition, Portrait Light Diffusion, Virtual Try‑On, Multi‑Temporal Lip‑Audio Memory |
| **其它创新** | 4 | Scene Text Recognition with SITM, Riesz Networks (scale invariance), Chinese Landscape Painting Generation, ArtScore (artness evaluation) |

> **整体趋势**：  
> 1. **大规模生成模型（Diffusion、SegGPT、Vision‑Transformer）向“可控”“多任务”“轻量化”方向快速渗透。**  
> 2. **跨模态学习**（视觉‑语言）不再局限于大模型的原始训练，还出现了 **文本引导的视觉加速**（TRIPS）、**多模态对话**（MultiModal‑GPT）等实用化尝试。  
> 3. **资源受限的部署**（模型压缩、激活函数优化、稀疏注意力）仍是热点，尤其在 **边缘智能**（FSA‑YOLOv5）和 **实时渲染**（AvatarReX、NeRF‑Acc）中得到验证。  
> 4. **安全/隐私** 与 **公平性** 研究从对抗样本检测扩展到 **姿态/定位服务的泄露**，以及 **文本区域对 CLIP 的影响**，表明 AI安全正逐步从“防攻击”转向“防信息泄露”。  
> 5. **3D 视觉** 从传统点云/建筑提取走向 **基于扩散的高分辨率 SDF 生成** 与 **稀疏多视图姿态恢复**，预示着“三维感知+生成”正在融合。

下面对每个方向进行细分说明。

---

## 2. 扩散模型与大模型的跨模态扩展  

### 2.1 共性概括  
- **核心思想**：利用 **扩散概率模型**（Diffusion Probabilistic Model, DPM）或 **通用分割模型**（SegGPT）提供的 **强生成能力**，在 **图像去噪、去雾、图像编辑、图像翻译** 等任务上实现 **高保真** 与 **细粒度控制**。  
- **技术难点**：① 如何 **控制噪声尺度**（尤其在真实噪声情境下） ② 让生成过程 **兼顾原始内容保留** 与 **文本/属性驱动的编辑** ③ **加速采样** 以满足实时需求。  
- **实验资源**：常用数据集包括 **ImageNet、COCO、Real‑World Denoising benchmarks、LFW、Lock3DFace、IIIT‑D** 等；评估指标涵盖 **PSNR/SSIM、FID、编辑一致性** 等。

### 2.2 代表性工作  

| 编号 | 论文标题 | 关键技术 | 主要贡献 |
|------|----------|----------|----------|
| **[1] SegGPT Meets Co‑Saliency Scene** | 将 **SegGPT**（通用分割大模型）迁移至 **共显目标检测**（co‑salient object detection）。提出框架并在三大数据集上评估，发现 **场景上下文不一致** 对 SegGPT 仍是挑战。 |
| **[10] Real‑World Denoising via Diffusion Model** | 引入 **线性插值的扩散过程**，在噪声加入阶段直接混合 **干净图像** 与 **真实噪声图像**，配合 **两种采样算法**（基础+改进版），使用 **UNet** 与 **Transformer** 均可得到 **与最先进方法相近的去噪质量**。 |
| **[19] DiffBFR** | 将 **Diffusion Probabilistic Model** 用于 **盲面部恢复**（Blind Face Restoration）。创新 **截断采样**（从低质量图像添加少量噪声）并分两阶段 **身份恢复** + **纹理增强**，理论上证明 **ELBO 缩小**，实验证明在细节保留上优于 GAN。 |
| **[7] Prompt Tuning Inversion** | 为 **文本驱动的图像编辑** 设计 **快速逆向** 方法：先通过 **Prompt Tuning** 学习可学习的条件嵌入，使原图在潜空间中精确重建；再用 **分类器‑自由引导** 与线性插值实现编辑，优势是 **无需额外掩码**、**高保真度**。 |
| **[29] ReGeneration Learning of Diffusion Models** | 在 **图像‑图像 Diffusion** 中加入 **再生成学习**（Regeneration），通过 **交叉注意力引导** 与 **协同更新策略**，实现 **无需用户提示的自动编辑方向发现**，并显著提升 **形状保持**。 |
| **[52] Atmospheric Turbulence Correction via Variational Deep Diffusion** | 将 **条件扩散模型** 与 **变分推断** 结合，用 **噪声/退化过程的潜先验** 来恢复大气湍流引起的几何畸变和空间变模糊，实验表明在合成 AT 数据集上取得 **定量 / 定性双优**。 |
| **[30] Riesz Networks** | 使用 **Riesz 变换** 替代普通卷积，实现 **单次前向即具备尺度不变性**，在 **混凝土裂纹检测** 与 **MNIST Large Scale** 上验证了跨尺度泛化能力。 |
| **[31] Self‑supervised Learning for Pre‑Training 3D Point Clouds: A Survey** | 虽为综述，但对 **Masked Signal Modeling** 与 **扩散式预训练** 在 3D 场景理解中的趋势作了系统梳理，为后续扩散在点云上落地奠定了理论基础。 |
| **[33] Learning to Generate Poetic Chinese Landscape Painting with Calligraphy** | 将 **文本→图像** 与 **图像→图像** 两阶段扩散（或类似生成网络）结合，实现 **古诗驱动的山水画+书法** 生成，展示了 **跨模态艺术合成** 的新方向。 |

#### 亮点对比  
- **噪声控制**：#10 通过 **线性插值** 直接调节噪声强度；#19 通过 **截断采样** 在逆向过程保留更多原始信息。  
- **编辑目标**：#7 侧重 **文本** 与 **潜空间条件** 的交互；#29 进一步 **自动发现编辑方向**，并保持形状。  
- **应用场景差异**：#1 关注 **共显目标检测**（多图组）；#52 处理 **大气湍流**（特殊光学退化）；#33 针对 **艺术创作**。  

---

## 3. 视觉‑语言预训练与跨模态检索  

### 3.1 共性与趋势  
- **Vision Transformer (ViT)** 已成为大规模 VLP（Vision‑Language Pre‑training）的主流骨干。  
- 为提升 **计算效率** 与 **对话能力**，出现 **文本驱动的视觉 token 选择**、**多轮对话微调**、**多模态指令模板** 等技术。  
- **数据质量** 与 **指令多样性** 被证明是提升 VLP 对话、检索性能的关键。

### 3.2 代表性工作  

| 编号 | 论文 | 技术亮点 |
|------|------|----------|
| **[6] Vision Transformer Off‑the‑Shelf** | 将 **ViT** 直接用于 **少样本类无关计数（Class‑Agnostic Counting）**，通过 **自注意力的 extract‑and‑match** 机制，提出 **scale & magnitude embedding** 补偿信息丢失。 |
| **[14] TRIPS** | 在 **Vision‑Language Pre‑training** 中加入 **Text‑Relevant Image Patch Selection**，在 ViT 视觉 Backbone 上层层 **动态过滤** 与 **融合** 低关注度 token，节省 40% 计算且保持或提升下游性能。 |
| **[41] MultiModal‑GPT** | 基于 **OpenFlamingo**，使用 **LoRA** 对 **跨模态指令微调**，构建 **多轮对话** 能力；强调 **指令模板一致性** 对对话质量的重要性。 |
| **[20] Scene Text Recognition with Image‑Text Matching‑guided Dictionary** | 结合 **Image‑Text Contrastive Learning (ITC)** 的 **SITM** 网络，将 **视觉特征** 与 **候选文本特征** 融合进行 **字典匹配**，在 6 大基准上创下 **93.8%** 准确率。 |
| **[23] LMPT** | 在 **长尾多标签视觉识别** 中加入 **Prompt Tuning + 类别特定嵌入损失**，利用 **文本描述 (captions)** 建立 **head‑tail 类别语义关联**，显著提升 VOC‑LT / COCO‑LT 上的表现。 |
| **[24] High‑Quality Large‑Scale 3‑D Urban Mapping with Multi‑Master TomoSAR** | 虽是 **SAR Tomography**，但采用 **非局部滤波结合小堆叠 InSAR**，实现 **大规模 3‑D 城市建模**，展示了 **稀疏多视** 的高精度潜力。 |
| **[28] Target‑driven One‑Shot Unsupervised Domain Adaptation** | 仅采用 **单张未标记目标图像**，通过 **样式引导的强增强** 与 **style alignment** 实现 **OSUDA**，在 **Digits** 与 **DomainNet** 上表现媲美或优于现有方法。 |
| **[32] ElasticHash** | 将 **深度哈希** 与 **Elasticsearch** 相结合，采用 **两阶段**（短 hash 快速检索 → 长 hash 重新排序）实现 **百万级图像相似搜索**，兼顾 **检索质量** 与 **低延迟**。 |

#### 相互区别  
- **效率导向**：#14 (TRIPS) 与 #32 (ElasticHash) 通过 **动态 token/hash 过滤** 明显降低算力。  
- **对话/指令学习**：#41 引入 **LoRA** 微调，强调 **语言指令**；#23 通过 **类特定嵌入** 兼顾 **标签长尾**。  
- **任务差异**：#6 聚焦 **计数**，#20 聚焦 **文字识别**，#28 关注 **域适应**，显示 ViT 在不同上游任务中可直接复用的强大通用性。  

---

## 4. 高效/轻量化网络设计  

### 4.1 主要趋势  
- **激活函数改进**（TaLU）和 **卷积替代**（Fast Fourier Conv, Riesz Transform）用于提升 **计算效率** 与 **模型泛化**。  
- **模型结构简化** 与 **硬件友好**（PillarNeXt、FSA‑YOLOv5）成为 **边缘部署** 的重点。  
- **压缩感知微调**（CrAFT）提供了一种 **在微调阶段即完成压缩准备** 的新思路，显著降低 **后训练剪枝/量化** 的性能损失。

### 4.2 代表性工作  

| 编号 | 论文 | 技术要点 |
|------|------|----------|
| **[2] TaLU**
