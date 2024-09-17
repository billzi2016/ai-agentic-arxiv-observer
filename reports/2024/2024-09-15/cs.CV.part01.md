# 2024-09-15 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑15 cs.CV 每日研究动态报告  

**总览**：本日共收录 43 篇 cs.CV 方向论文，涵盖 **跨模态大模型、扩散编辑、模型高效化、遥感/时序数据、3D 重建与纹理、医学影像、行为识别** 等多个热点。下面分别从主题聚类、代表性工作、技术创新点以及未来趋势四个层面展开阐述，力求让非专业读者也能把握每篇工作的核心价值。

---  

## 1. 热点主题概览  

| 主题 | 论文数量 | 关键技术 | 主要应用场景 |
|------|----------|----------|--------------|
| 跨模态大模型（Vision‑Language、LLM） | 6 | 文本引导视觉编码、噪声鲁棒预训练、低层感知自评 | VQA、图文检索、视频编辑、事件识别 |
| 扩散模型驱动的图像/视频编辑 | 5 | 语义一致插值、纹理解耦编辑、统一评测基准 | 图像插值、纹理迁移、文本驱动视频编辑 |
| 模型高效化·稀疏化/轻量化 | 7 | 稀疏跨层连接、层级 N:M 稀疏、动态子网络适配、全稀疏感知 | 移动端视觉、实时自动驾驶、嵌入式推理 |
| 遥感与时序数据处理 | 3 | Tucker 分解+空间光谱流形、Mamba 时序编码、双分支解码 | 高光谱/多光谱融合、作物分类、卫星时间序列 |
| 3D 重建、纹理与点云压缩 | 3 | Geometry‑guided 纹理生成、3D Gaussians 后训练压缩、属性变换 | 单目 3D 脸部重建、Novel View Synthesis |
| 医学影像（PET/CT、水下） | 4 | 多模态分割、掩码‑控制、去雾＋颜色恢复 | 病灶自动分割、医学影像质量提升 |
| 行为/姿态/微表情识别 | 5 | 多模态特征融合、同步运动/音频、时序状态转移 | 第一人称动作、微表情检测、通用 HAR 调研 |
| 评测·基准·治理 | 3 | 统一评测基准、低层感知自觉评估、公众治理框架 | 视频编辑评测、LLM 低层感知、AI 政治视频治理 |
| 其他创新（伪装目标检测、文本检测、旋转平均等） | 7 | 全局‑局部协同、逆向解码、深度矩阵因式等 | 伪装对象、自然场景文字、旋转对齐 |

下面对每个主题进行更细致的梳理，并在每篇论文后给出 **核心贡献、技术亮点、实验对象**（若摘要中提及）。

---  

## 2. 跨模态大模型（Vision‑Language & LLM）  

### 2.1 代表性作品  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **[1] TG‑LLaVA** | **Text Guided LLaVA via Learnable Latent Embeddings** | - 首次用 **可学习潜在嵌入** 将文本指令直接注入视觉编码器，实现“文本引导视觉”。<br>- 两套潜在嵌入分别负责全局指令解析与高分辨率局部细节增强，模拟人类在提问时聚焦相关图像区域的行为。<br>- 在 **LLaVA‑1.5** 基线上，无需额外训练数据即可提升多项 VQA/图文生成指标，且在不同数据分布下表现稳健。 |
| **[3] NEVLP** | **Noise‑Robust Framework for Efficient Vision‑Language Pre‑training** | - 将 **冻结的图像编码器** 与大语言模型通过 **Transformer 桥接层**，避免全模型同步训练的高成本。<br>- 提出 **噪声自适应学习**（基于 Transformer 记忆效应估计噪声概率并在对比学习中加权）与 **概念增强学习**（将检测到的视觉概念注入文本），显著提升在噪声、缺失文本情况下的对齐质量。<br>- 在 **Image‑Text Retrieval、Captioning、VQA** 等任务上，使用远低于传统的预训练数据量即可达到 SOTA。 |
| **[10] Pure Zero‑Shot Event‑based Recognition** | **Can Large Language Models Grasp Event Signals?** | - 首次评估 **LLM（GPT‑4o/4‑turbo 等）** 在 **事件型视觉**（如运动、交互）上的零样本识别能力，**不进行任何额外微调**，仅配合 CLIP 进行跨模态检索。<br>- 通过精心设计的 prompts，GPT‑4o 在 **N‑ImageNet** 上的 zero‑shot 事件识别精度提升到 **5 个数量级** 超过已有基于 CLIP 的方法。 |
| **[24] QL‑Bench** | **Explore the Hallucination on Low‑level Perception for MLLMs** | - 提出 **LLM 低层视觉自觉基准**（LLSAVisionQA），覆盖 2,990 张单图和 1,999 对图像的光照、清晰度等属性问答。<br>- 对 15 种 **多模态大模型** 进行系统评估，发现“自觉能力”普遍弱，且 **问题复杂度** 与 **答案准确度** 存正相关。<br>- 为后续提升 MLLM 在**低层感知**的可靠性提供明确评测目标。 |
| **[33] SpatialPrompt** | **Reasoning Paths with Reference Objects Elicit Quantitative Spatial Reasoning in Large Vision‑Language Models** | - 构建 **Q‑Spatial Bench**（271 条定量空间推理问答），发现现有 VLM 在 **距离推理** 上表现最差。<br>- 通过 **Zero‑shot “SpatialPrompt”**（显式要求模型使用参考对象进行推理）让 **Gemini 1.5 Pro、GPT‑4V** 等模型的空间推理准确率提升 **30–40%**，无需数据或模型改动。 |
| **[23] VGG‑Tex** | **Vivid Geometry‑Guided Facial Texture Estimation for High‑Fidelity Monocular 3D Face Reconstruction** | - 将 **3D 参数化几何先验** 融入 **纹理生成**，实现 **Geometry‑Guided Texture Generator**、**Visibility‑Enhanced Completion** 等模块，显著提升纹理细节恢复，兼顾几何与纹理的相互约束。|

### 2.2 技术共性与趋势  

1. **文本 ↔ 视觉双向引导**：TG‑LLaVA 与 NEVLP 均通过 **可学习/显式的跨模态桥接**（潜在嵌入或 Transformer）让文本信息直接调节视觉特征，而不是仅在后期语言层面融合。  
2. **噪声与缺失的鲁棒处理**：NEVLP 的噪声自适应正则与概念增强学习，展示了 **从数据质量层面提升大模型鲁棒性** 的新思路。  
3. **LLM 零样本能力升维**：Pure‑Event‑Recognition 与 SpatialPrompt 证明 **大语言模型在视觉任务的 zero‑shot 能力** 已可通过 **Prompt 设计** 获得跨越式提升，暗示未来可能出现 **统一语言‑视觉零样本框架**。  
4. **低层感知与自觉评估**：QL‑Bench 的出现填补了 **LLM 低层视觉可靠性** 的评估空缺，提示研究者在追求语义丰富的同时，还需关注 **感知细节的准确性**。  

---  

## 3. 扩散模型驱动的图像/视频编辑  

| 编号 | 题目 | 关键创新 |
|------|------|----------|
| **[6] DreamMover** | **Image Interpolation with Large Motion via Diffusion Prior** | - 利用 **预训练扩散模型** 作为 **语义认知器**，在 **自然流估计（Natural Flow）** 中隐式推断两帧间的语义对应关系。<br>- 通过 **高/低层空间双路融合** 与 **自注意力拼接/替换**，避免大运动下的细节丢失。<br>- 同时发布 **InterpBench**，提供大运动语义一致性评测基准。 |
| **[7] TextureDiffusion** | **Target Prompt Disentangled Editing for Various Texture Transfer** | - 采用 **“<texture>”** 作为 **纯纹理提示**，实现 **目标纹理与输入内容的完全解耦**，突破传统需在同一 prompt 中混合内容与纹理的限制。<br>- 通过查询 self‑attention 特征与残差块特征保持结构，加入 **编辑定位（Edit Localization）** 以保留背景。 |
| **[13] EditBoard** | **Comprehensive Benchmark for Text‑Based Video Editing Models** | - 首个 **多维度评测套件**，包含 **9 项自动指标** 与 **4 大任务类别**（如对象替换、风格迁移等），并新增 **3 项忠实度度量**。<br>- 为视频编辑模型提供统一、细粒度的绩效对比平台。 |
| **[29] f‑Divergence Alignment** | **Generalizing Alignment of Text‑to‑Image Generation with Preferences** | - 将 **Direct Preference Optimization (DPO)** 从 **KL‑逆散度** 推广到 **f‑divergence**（包括 Jensen‑Shannon），实现 **对齐性能与生成多样性的更好平衡**。实验表明 **Jensen‑Shannon** 在人类价值对齐与多样性上表现最佳。 |
| **[17] E‑Commerce Inpainting with Mask Guidance** | **Reducing Over‑completion via ControlNet & Mask Guidance** | - 通过 **实例掩码微调的 inpainting** 与 **无训练的 Mask Guidance（ControlNet+UNet）** 有效抑制生成过程中的 **over‑completion**，保持商品细节。 |

### 3.1 趋势解读  

- **扩散模型已从生成转向推理**：DreamMover 把扩散模型的 **语义表示** 用于跨帧对应推理，标志着生成模型在 **视觉任务的感知层面** 正被重新利用。  
- **Prompt 设计的细粒度化**：TextureDiffusion 与 f‑Divergence Alignment 都展示了 **“提示工程”**（Prompt Engineering）在提升纹理表达或对齐效果中的决定性作用。  
- **评测基准化**：EditBoard 与 InterpBench 为 **视频/图像编辑** 提供了统一量化标准，有助于消除“只报一张图” 的不透明实验风格。  
- **实际商业场景落地**：E‑Commerce Inpainting 针对 **商品图像** 的 over‑completion 问题提供了 **轻量化、无需再训练** 的解决方案，体现了扩散模型在电商等产业的快速迭代潜力。  

---  

## 4. 模型高效化、稀疏化与动态适配  

| 编号 | 题目 | 关键技术 |
|------|------|----------|
| **[12] SparX** | **Sparse Cross‑Layer Connection for Vision Mamba / Transformer** | - 受 **视网膜神经节细胞** 启发，提出 **两类层（Ganglion / Normal）** 交替排列，实现 **稀疏跨层特征聚合**。<br>- 在 **VMamba‑T** 与 **Swin‑T** 上分别提升 1%+ 精度，且参数与 FLOPs 更低。 |
| **[19] ELSA** | **Exploiting Layer‑wise N:M Sparsity for Vision Transformers** | - 针对 **ViT** 的每层 **N:M 稀疏**（硬件支持）进行 **层级自适应配置**，在 **Swin‑B / DeiT‑B** 上实现 **≈ 2.9× FLOPs** 缩减，仅有轻微的准确率下降。 |
| **[25] DARDA** | **Domain‑Aware Real‑Time Dynamic Neural Network Adaptation** | - 通过 **离线学习的噪声子空间** 与 **子网络切换**，在 **Raspberry Pi / Jetson Nano** 上实现 **1.74× 能耗** 与 **2.64× 缓存** 节约，同时提升 **10%‑5%** 的分类精度。 |
| **[30] EgoFSD** | **Ego‑Centric Fully Sparse Paradigm for End‑to‑End Self‑Driving** | - 采用 **稀疏感知 + 层次交互 + 迭代运动规划**，显著降低感知/规划的计算量，实现 **6.9× 推理加速** 与 **59% L2 错误、92% 碰撞率下降**。 |
| **[36] Famba‑V** | **Fast Vision Mamba with Cross‑Layer Token Fusion** | - 在 **Vim** 中 **跨层 token 融合**（非全层统一），显著削减 **训练时长 & 峰值显存**，在 **CIFAR‑100** 上保持或略升精度。 |
| **[31] WaterFormer** | **ViT‑based Underwater Image Enhancement** | - 采用 **DehazeFormer Block + Color Restoration Block + Channel Fusion Block** 分离去雾与颜色校正，配合 **物理模型软重建层** 与 **Chromatic Consistency Loss**，在水下图像提升上超越现有 SOTA。 |
| **[27] MesonGS** |
