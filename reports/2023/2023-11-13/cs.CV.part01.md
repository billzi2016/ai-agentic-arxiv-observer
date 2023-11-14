# 2023-11-13 · cs.CV · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑13 计算机视觉（cs.CV）研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共收录 51 篇论文（标题 + 摘要）。报告完全基于摘要原文，未增添未出现的信息。所有模型、数据集、方法名均保持英文原形。

---

## 1. 总体概览

- **多模态大模型继续渗透**：从视觉‑语言对齐的 QFormer、SPHINX、GPT‑4V 系列，到视觉‑语言在视频、文本丰富 VQA、文本‑驱动时尚合成等任务的应用，体现了“视觉语言模型即服务”正在从科研走向实用化。  
- **物理/几何信息的显式融合**：PICS、NDDepth、L0‑Sampler、SpectralGPT、Amodal Optical Flow 等工作把 PDE、L₀ 距离、光谱时序、可见‑不可见运动等物理约束直接写进网络或采样过程，展示了“Physics‑informed AI”在 CV 领域的强劲上升势头。  
- **轻量化与嵌入式推理**：针对 IoT、微控制器的“小目标检测”“自适应 tiling”“PadChannel”等技术表明，算力受限场景仍是热点，尤其是小目标检测、实时交互分割的实用化需求。  
- **自监督/半监督与生成式学习**：MonoDiffusion、Robust Semi‑supervised Segmentation、Mask‑tuned ZS‑CIR 等采用 **diffusion**、**masked‑tuning** 或 **pseudo‑ground‑truth** 的自监督策略，以降低对标注的大量依赖。  
- **跨域/开放集合学习**：Open‑Vocabulary Video Anomaly Detection、Open‑Set VAD、Open‑Vocabulary VAD、Open‑Vocabulary Video Anomaly Detection (OVVAD) 等工作把“未知类别”纳入训练目标，推动 CV 从闭集向开放集迁移。  
- **图神经网络与医学/脑疾病**：多篇论文（如 GNN‑ensemble for pneumonia, Graph‑convolutional aggregation for ASD/AD, Vision‑Guided Semantic‑Group for TBPS）把 **图结构** 用于医学图像分类、人体再识别等，体现了结构化特征在高层语义任务中的价值提升。  
- **生成式动画与可交互创作**：Story‑to‑Motion、Regenerating Arbitrary Video Sequences、Sketch‑based Video Object Segmentation 等，展现了 **长文本‑驱动** 的动画生成、视频编辑新范式。  
- **评估与分析工具**：Automated ImageNet Error Classification、Billboard‑Significance evaluation、Temporal Performance Prediction for Conv‑LSTM、Test‑time Variability for Interactive Segmentation 等聚焦 **模型可解释性、错误分析、用户交互评估**，为后续系统可靠性提供支撑。

---

## 2. 热点方向细分与代表性工作

### 2.1 医学影像分割与深度估计
| 方向 | 代表性论文 | 关键创新 | 任务/数据集 |
|------|------------|----------|-------------|
| **物理感知分割** | **PICS in Pics** (1) | 以 **Physics‑Informed Contour Selection**（基于 cubic spline 控制结点）直接最小化 **region‑based** 损失；加入 **3D PDE** 与 **凸性保持** 损失，用于左心室 3D 分割。 | 公共心脏 MRI 数据集 |
| **全局几何约束** | **NDDepth** (11) | 通过 **法向量+距离** 作为中间输出，加入 **plane‑aware consistency**；辅以独立深度 head，提高单目深度 & 完成鲁棒性。 | NYU‑Depth‑v2, KITTI, SUN RGB‑D |
| **自监督 Diffusion** | **MonoDiffusion** (15) | 将 **pseudo‑ground‑truth diffusion** 与教师模型蒸馏结合，构造 **迭代去噪** 深度估计框架；加入 **masked visual condition** 强化去噪。 | KITTI, Make3D |
| **半监督 DDPM** | **Robust semi‑supervised segmentation with timestep ensembling diffusion models** (30) | 发现 **小 step diffusion** 产生更稳健的特征；提出 **timestep‑ensemble** 融合小步与大步信息，提升跨域分割鲁棒性。 | 多医学分割数据集（未细化） |
| **轻量化交互式分割** | **Assessing Test‑time Variability for Interactive 3D Medical Image Segmentation with Diverse Point Prompts** (50) | 系统评估 **点提示位置**（边界/边缘/中心）对交互式分割的影响，给出 **最优点提示策略**。 | Medical Segmentation Decathlon（结肠肿瘤） |
| **牙齿弱监督分割** | **Processing and Segmentation of Human Teeth from 2D Images using Weakly Supervised Learning** (27) | 用 **关键点检测网络** 的中间特征热图指导分割；提供 **TriDental** 3000 张牙齿关键点数据集。 | TriDental 数据集 |
| **血管树图模型** | **Fitting tree model with CNN and geodesics to track vessels and application to Ultrasound Localization Microscopy data** (14) | CNN 同时定位/分类血管关键点，结合 **geodesic** 与 **最小距离树** 表示血管结构；针对 ULM 数据设计成本函数。 | 合成、眼底及 ULM 数据 |

**趋势解读**  
- **几何/物理先验** 逐渐从后处理迁移到模型核心（PICS、NDDepth）。  
- **自监督+生成式**（MonoDiffusion、DDPM）已经可以在无需标注的情况下逼近有监督上限。  
- **交互式与可解释性**（点提示、可视化热图）在医疗场景中受到更多关注，帮助减小专业标注成本。

---

### 2.2 多模态大模型与视觉‑语言（VLM / MLLM）

| 方向 | 代表性论文 | 创新点 | 任务/数据 |
|------|-----------|--------|-----------|
| **大模型对齐模块** | **Semantically Grounded QFormer for Efficient Vision Language Understanding** (33) | 观察 QFormer latent 与 LLM 中间层更匹配，直接 **condition LLM latent** 而非输入 QFormer 结果，提高对齐效率。 | 多模态预训练基准 |
| **全局混合权重** | **SPHINX: The Joint Mixing of Weights, Tasks, and Visual Embeddings for Multi‑modal Large Language Models** (41) | **权重混合**（真实数据 + 合成数据）+ **多任务指令混合**+ **多源视觉嵌入**，实现跨任务高效微调。 | VQA、region understanding、文档布局、姿态估计等 |
| **文本‑驱动视觉指令** | **To See is to Believe: Prompting GPT‑4V for Better Visual Instruction Tuning** (40) | 利用 GPT‑4V 生成 **220K** 对齐指令（LVIS‑Instruct4V），显著提升 LLaVA‑1.5 在多 VLM 基准的表现。 | LVIS‑Instruct4V 数据集 |
| **大模型社交媒体分析** | **GPT‑4V(ision) as A Social Media Analysis Engine** (37) | 评估 GPT‑4V 在 **情感、仇恨、假新闻、人口统计、政治倾向** 五大任务上的零样本能力，发现其在多模态理解上优于单模态模型。 | 四个社交媒体基准 |
| **手机 GUI 导航** | **GPT‑4V in Wonderland: Large Multimodal Models for Zero‑Shot Smartphone GUI Navigation** (39) | 构建 **MM‑Navigator**，GPT‑4V 在 **单步 iOS** 指令准确率 91%，动作执行 75%；在 Android 上也超越已有零样本基准。 | 自建 iOS/Android 屏幕数据集 |
| **视觉‑语言脑对齐** | **Vision‑Language Integration in Multimodal Video Transformers (Partially) Aligns with the Brain** (49) | 用脑电/功能磁共振数据检验 **多模态视频 Transformer** 与人脑多感官区的对应性，发现 **视觉对语言掩码有积极影响**，但整体跨模态表示仍未显著超越单模态。 | 观看 TV 剧集的脑部记录 |
| **跨模态检索** | **Pretrain like Your Inference: Masked Tuning Improves Zero‑Shot Composed Image Retrieval** (42) | 通过 **masked‑tuning**（随机遮挡图像块）把 CLIP 的对比学习转化为 **图像修改检索** 任务，提升在 FashionIQ、CIRR 等四个数据集上的表现。 | 4× ZS‑CIR 数据集 |
| **文本‑驱动时尚合成** | **FIRST: A Million‑Entry Dataset for Text‑Driven Fashion Synthesis and Design** (29) | 发布 **1M** 高分辨率时尚图像 + 层级结构化描述（FIRST），为 **文本‑驱动生成模型** 提供大规模基准。 | 未来将公开的 FIRST 数据集 |
| **视频‑语言融合** | **Vision‑Language Integration in Multimodal Video Transformers (Partially) Aligns with the Brain** (49)（同上） | 同上，提供跨模态视频 Transformer 与神经科学的交叉验证。 | 同上 |

**趋势解读**  
1. **大模型即服务**：从 QFormer、SPHINX 到 GPT‑4V，研究重点转向 **如何高效对齐、如何利用少量指令实现多任务**；  
2. **数据自生成**：利用强大 LLM/GPT‑4V 生成 **高质量指令/合成图像/合成异常**，显著降低标注成本（如 OVVAD 的 “anomaly synthesis” 与 Instruct4V）。  
3. **跨领域评估**：脑对齐、社交媒体、多模态检索等新评价维度出现，提示 CV 评估不再局限于传统精度/召回，而要关注 **认知一致性、社会影响**。

---

### 2.3 3D 重建、NeRF 与体渲染

| 论文 | 创新点 | 关键技术 | 实验/数据 |
|------|--------|----------|-----------|
| **$L_0$‑Sampler: An $L_{0}$ Model Guided Volume Sampling for NeRF** (3) | 用 **piecewise exponential** 替代 **piecewise constant** 采样；引入 **L₀ 距离模型** 直接指导 $w(t)$；代码实现极简且不增算力。 | NeRF 及其 3D 重建任务 | 代码公开，实验表明稳健提升 |
| **Regenerating Arbitrary Video Sequences with Distillation Path‑Finding** (12) | 通过 **RSFNet** 学习帧间特征相关性 + **SDPF** 路径搜索算法，实现 **任意起始帧** 的连续动画生成。 | 视频合成、路径规划 | 漫画 / 自然场景实验，提升可控性 |
| **Supersampling of Data from Structured‑light Scanner with Deep Learning** (31) | 对 **FDSR** 与 **DKN** 两个深度上采样模型做高分辨率适配；提出 **预处理 pipeline** 兼顾速度与精度。 | 结构光深度图上采样 | 1200 3D 扫描自建数据集 |

**趋势解读**  
- **采样策略的细粒度建模**（L₀‑Sampler）正在取代传统粗糙的体采样，提升渲染质量的同时保持计算轻量。  
- **交互式 3D 合成**（任意起始帧生成）为动画、影视制作提供了 **人机协同** 的新可能。

---

### 2.4 视频异常检测、视频理解与对象分割

| 方向 | 代表性论文 | 创新点 | 数据集/任务 |
|------|------------|--------|--------------|
| **开放词汇视频异常检测** | **Open‑Vocabulary Video Anomaly Detection** (2) | 两阶段 **class‑agnostic detection + class‑specific classification**；引入 **semantic knowledge injection**（LLM）和 **anomaly synthesis**（大模型生成伪异常）实现 **seen / unseen** 异常检测与分类。 | 三大 VAD 基准 |
| **Sketch‑Based VOS** | **Sketch‑based Video Object Segmentation: Benchmark and Analysis** (18) | 首创 **sketch** 作为低成本参考；通过 **STCN** 融合 sketch 特征，展示 **比 mask / language 更高效** 的分割效果。 | Sketch‑DAVIS16/17, Sketch‑YouTube‑VOS |
| **视频描述多句生成** | **Multi Sentence Description of Complex Manipulation Action Videos** (20) | 提出 **混合统计 + 端到端 LSTM** 双模型，支持 **层次化、可变细节** 视频描述；对机器人学习中的动作层级解释尤为重要。 | 自建操作视频数据集 |
| **Video‑to‑Video NAS** | **CycleGANAS: Differentiable Neural Architecture Search for CycleGAN** (9) | 为 **CycleGAN** 进行 **NAS**，采用 **ResNet‑cell 堆栈** 与 **方向特定搜索** 解决 **数据不平衡**；首次提供 CycleGAN 的结构搜索基准。 | 多对无配对图像翻译数据 |
| **视觉‑语言视频 Transformer 脑对齐** | 同 2.2 中的 **Vision‑Language Integration in Multimodal Video Transformers** (49) | 评估 **多模态视频 Transformer** 与脑部多感官区域的对齐度；发现视觉信息提升语言掩码能力。 | TV 观看脑数据 |

**趋势解读**  
- **开放集合 & 语义驱动** 正成为视频异常检测的核心（Open‑Vocabulary、LLM 注入）。  
- **轻量化、低标注参考**（sketch、统计 LSTM）在实际部署中更具吸引力。  
- **NAS 在生成式任务**（CycleGAN）已逐步突破，预示未来更自动化的生成模型设计。

---

### 2.5 轻量化与嵌入式视觉

| 论文 | 亮点 | 目标平台 / 数据 |
