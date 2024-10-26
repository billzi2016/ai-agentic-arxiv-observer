# 2024-10-25 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑25 cs.CV 每日研究动态报告  

> **报告结构**  
> 1️⃣ 热点方向概览  
> 2️⃣ 代表性工作（每个方向挑选 1–2 篇最具代表性的论文）  
> 3️⃣ 新颖方法深度剖析（按技术创新点归类）  
> 4️⃣ 值得关注的趋势与未来展望  
> 5️⃣ 全部 43 篇论文的逐条要点（简要但完整）

---

## 1️⃣ 热点方向概览  

| 方向 | 关注的核心技术/问题 | 关键论文 (编号) |
|------|-------------------|----------------|
| **持续学习 & Prompt 方案** | ① 跨域/增量学习的 Person Search；② 无标签 Prompt 学习与偏置校正 | 1、2 |
| **扩散模型 & 采样加速** | ① 一次性采样的 Flow‑Generator Matching；② 像素空间高分辨率 Diffusion（SiD2）；③ 视频 Diffusion 的训练‑Free 加速（FasterCache） | 4、5、7 |
| **多模态跨域合成 & 跨模态蒸馏** | ① 医学图像多模态合成（MMHVAE）；② 跨模态正向蒸馏用于 3D 语义分割（FtD++）；③ 跨模态 VLM 在遥感时序变化检测（GeoLLaVA） | 9、13、18 |
| **3D 感知 & 场景表示** | ① 点云帧插值（FastPCI）；② 单目 3D 检测（MonoDGP）；③ 内容感知量化的 Radiance Field（Content‑Aware NeRF）；④ Gaussian Splatting 生成（DiffGS） | 21、22、15、26 |
| **轻量/移动端视觉** | ① 移动 ADAS 距离估计（DECADE）；② 多相机行人定位（Anchor‑Based）；③ 实时组织追踪（A‑MFST） | 6、40、38 |
| **医学/生物影像 AI** | ① 胃肠道胶囊内镜分类（多模型融合、BiomedCLIP、Wavelet、Self‑Supervised）；② IBD 活动评分（WSI Transformer）；③ 微塑料分割 + GAN 生成；④ 微观 SEM 彩色化（ArCSEM） | 8、33、35、28、23、41 |
| **公平性、鲁棒性、OOD** | ① 表情识别公平性（潜在对齐）；② 人类标签歧义消解；③ 标签偏置校正（Frolic）；④ Occlusion‑Robust 视频动作检测；⑤ OOD 泛化（特征正交化 + NAS） | 12、14、2、19、43 |
| **新数据集与基准** | ① 事件相机手势（x‑RAGE）；② 澳洲手语多视角（MM‑WLAuslan）；③ 火萤闪光 3D 重建；④ 多模态烟草内容；⑤ 文档视觉‑语言大基准（MMDocBench） | 16、17、34、32、42 |
| **基础模型与模型融合** | ① Frozen‑DETR 使用冻结的 Foundation Model；② 模型合并的 SVD 对齐（KnOTS） | 25、30 |
| **自监督 & 对比学习** | ① JEPA 与 VICReg 融合（C‑JEPA） | 20 |

> **总体印象**：本日的论文集中体现了 **“效率‑与‑规模并进”** 的趋势——在保持或提升性能的前提下，努力削减算力、标注成本以及对大模型的依赖；同时，**跨模态**、**跨域** 与 **公平/鲁棒** 仍是持续关注的热点。

---

## 2️⃣ 代表性工作  

### 2.1 Prompt‑Based Continual Person Search (PoPS)【1】  
- **任务**：在多域连续到来的数据上学习 Person Search（检测 + Re‑ID），要求 **不忘记** 已见域并能在所有域上检索。  
- **核心创新**：  
  - **Composable Person Search Transformer**：在大规模 Person Search 数据上预训练的 Transformer，省去从零开始的耗时预训练。  
  - **Domain‑Incremental Prompt Pool**：为每个新域学习一组独立的 Prompt，用以注入域特定知识。  
  - **属性匹配模块 + 多样属性投影/原型**：通过在属性空间匹配输入图像，实现跨域 Prompt 的自动选择。  
- **实验**：在多个真实域的 Person Search 基准上显著超过固定模型的 **catastrophic forgetting**，代码已开源。  

### 2.2 Frolic – Label‑Free Prompt Distribution Learning & Bias Correction【2】  
- **任务**：提升 CLIP‑style Vision‑Language Model 的 **零样本** 分类性能，且 **无需任何标注**。  
- **技术亮点**：  
  - 学习 **Prompt Prototype 分布**（而非单一 Prompt），捕获视觉表征的多样性。  
  - **Confidence Matching**：将分布式 Prompt 与原始 CLIP 输出自适应融合。  
  - **Label‑Free Logit Adjustment**：依据 CLIP 的训练数据分布估计标签偏置，进行后处理校正。  
- **效果**：在 16 个数据集上平均提升 **2.6%**（CLIP ViT‑B/16），在 ImageNet 及其 5 个分布转移上提升 **1.5%**，且 **完全无训练/超参数**。  

### 2.3 Simpler Diffusion (SiD2) – Pixel‐Space Diffusion at ImageNet512【5】  
- **定位**：挑战 “Latent Diffusion 更高效” 的普遍认知，展示 **像素空间** 扩散在 **高分辨率**（512×512）下同样可达 **1.5 FID**，并在 128/256 分辨率及 Kinetics600 上创 SOTA。  
- **关键做法**：  
  1. **Sigmoid loss‑weighting**（Kingma & Gao, 2023）配合细致调参。  
  2. **简化内存友好结构**：显著减少 skip‑connection 数量。  
  3. **“高分辨率‑少参数”** 策略：把模型容量倾向于处理大图，而不是在低分辨率堆砌参数。  
  4. **Guidance Intervals**：在采样阶段引入分段引导，提升质量。  
- **意义**：为资源受限的实验室提供 **端到端**、**易部署** 的高质量生成方案。  

### 2.4 Flow Generator Matching (FGM) – One‑step Flow‑Matching Sampling【4】  
- **背景**：Flow‑Matching（如 FFJORD、MM‑DiT）在理论上高效，但实际采样需 **多步 ODE 求解**，耗时。  
- **创新**：提出 **FGM**，在保持原有模型（如 Stable Diffusion 3）表征能力的前提下，将采样压缩至 **一步**，并提供 **理论收敛保证**。  
- **实验**：在 CIFAR‑10 上 FGM‑1‑step 获得 **FID 3.08**（few‑step 基准最佳），在 Stable Diffusion 3 上蒸馏得到 **MM‑DiT‑FGM**，在 GenEval 基准上与多步模型相当，且 **速率提升 10×‑600×**。  

### 2.5 FasterCache – Training‑Free Video Diffusion Acceleration【7】  
- **任务**：加速视频 Diffusion（如 Video‑LLaVA、Vchitect‑2.0）的推理，同时保持 **视觉质量**。  
- **发现**：  
  - **相邻帧特征直接复用** 会导致细节丢失。  
  - **Classifier‑Free Guidance (CFG)** 在同一时刻产生 **条件 vs. 无条件** 两套特征，存在 **高度冗余**。  
- **方案**：  
  - **动态特征复用**：依据局部相似度选取复用帧，保证时间连续性。  
  - **CFG‑Cache**：在 CFG 计算链路上分别缓存条件/无条件特征并进行交叉复用。  
- **收益**：在 Vchitect‑2.0 上实现 **1.67×** 推理加速，且画质几乎不变，系统性优于现有缓存方案。  

### 2.6 DECADE – 轻量化移动端距离估计模块【6】  
- **问题**：传统像素级深度估计在移动设备上计算量庞大，难以满足实时 ADAS。  
- **思路**：**只使用检测框**（如 YOLO）输出的几何特征；加入 **姿态估计 DNN** 为每个检测框提供 allocentric 朝向；结合 **距离估计 DNN** 直接回归距离。  
- **结果**：在 KITTI 3D 检测子集上实现 **MAE 1.38 m**、**MRE 7.3%**（0‑150 m），在 0‑70 m 区间尤为精准。  

### 2.7 MMHVAE – Hierarchical Mixture of Product‑of‑Experts for Cross‑Modal Medical Image Synthesis【9】  
- **任务**：在手术前 MRI 与手术中超声之间进行 **跨模态缺失图像合成**。  
- **技术要点**：  
  - **层次化多模态 VAE** + **Product‑of‑Experts** 形成复杂潜在空间。  
  - **Missing‑Data‑Aware 变分分布**：鼓励模型自行推断缺失模态的后验。  
  - **数据级信息共享**：通过全局统计帮助模型在训练时对不完整数据进行自适应。  
- **实验**：在脑多参数 MRI ↔ 超声任务上显著提升合成分辨率与结构相似度（SSIM、PSNR）。  

### 2.8 其他突出工作（简述）  

| 编号 | 题目 | 亮点简要 |
|------|------|----------|
| 3 | **半监督中文诗‑绘画生成** | Cycle‑consistent GAN 利用少量配对 + 大规模无配对，提出新评估指标。 |
| 8 | **胶囊内镜多分类** | 引入 **Omni Dimensional Gated Attention** + **Wavelet** 特征，针对不均衡数据实现 94.81% 平衡准确率。 |
| 10 | **Paint‑Bucket 色彩化** | **Inclusion Matching** 捕获 segment 包含关系，配套 **PaintBucket‑Character** 数据集。 |
| 11 | **近重复图像检测 Transductive 学习** | 先在大数据上预训练，再在目标集合上自监督微调，优势明显。 |
| 12 | **FER 公平性** | 通过 **潜在对齐** 降低人口统计偏差，提高整体准确度。 |
| 13 | **FtD++ 跨模态正向蒸馏** | **Fusion‑then‑Distillation** 先融合再蒸馏，实现 3D 语义分割跨域适配。 |
| 14 | **多标签歧义消解框架** | 结合分割 + 输入归因，提供“反事实证明”。 |
| 15 | **Content‑Aware NeRF 量化** | 采用 **对抗式可学习比特宽度**，在保持渲染质量的同时显著降低 FLOPs。 |
| 16 | **x‑RAGE 事件相机手势数据集** | 首个基于 **event‑camera** 的 egocentric 手势库，面向 XR。 |
| 17 | **MM‑WLAuslan 手语数据集** | 282 K+ 视频，3 215 词汇，多视角、跨相机，提供基准。 |
| 18 | **GeoLLaVA** | LoRA / QLoRA + 剪枝微调 LLM/VLM，提升遥感时序变化描述。 |
| 19 | **Occlusion‑Robust 视频动作检测** | 五大新基准 + 训练配方，展示 Transformer‑vs‑CNN 与 capsule 的差异。 |
| 20 | **C‑JEPA** | 将 **JEPA** 与 **VICReg** 结合，解决 EMA 崩溃与均值预测问题，提升 ImageNet 线性探测。 |
| 21 | **FastPCI** | 金字塔卷积‑Transformer + 双向运动‑结构块，10×‑600× 加速点云插值。 |
| 22 | **MonoDGP** | **几何误差先验** 替代多深度分支，解耦 2D/
