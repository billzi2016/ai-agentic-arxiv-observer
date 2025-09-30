# 2025-09-28 · cs.CV · Part 1/1

> 论文数：106 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑09‑28 cs.CV 每日研究动态报告  
**报告撰写者：** arXiv 学术舆情分析师（中文）  
**数据来源：** arXiv cs.CV 第 1/1 部分，共 106 篇论文（标题 + 摘要）  

---

### 一、概览与热点方向  

| 序号 | 方向 | 论文数量 | 关键技术关键词 |
|------|------|----------|----------------|
| 1 | **安全关键视觉感知 / 可靠性与标定** | 4 | 校准（Calibration）、超分辨率（SR）自适应、模型可靠性、置信度、轻量化检测 |
| 2 | **开放词汇 / 多模态视觉理解** | 6 | Open‑vocabulary、3D实例分割、视觉‑语言对齐、概念解释、跨模态推理 |
| 3 | **神经渲染与场景表示** | 2 | NeRF、3D Gaussian Splatting、实时渲染、SLAM、机器人感知 |
| 4 | **医学影像协同学习（联邦、跨域、隐私）** | 6 | 联邦学习、模拟数据迁移、前沿量化、低剂量 CT、点云补全、眼底血管分割 |
> **趋势 1 – 可靠性 + 校准**：在驾驶员监控、武器检测等安全关键任务中，单纯追求高精度已不够，**置信度标定 (ECE)、误报抑制** 成为评估新方法的核心度量。  
> **趋势 2 – 开放词汇 & 视觉‑语言解释**：从 **OVSeg3R** 的 3D 开放词汇实例分割，到 **NeuroAdapter** 的脑‑图像直接解码，研究正围绕**让模型直接利用原始语义信息**展开，跨模态解释性逐步提升。  
> **趋势 3 – 高效大模型化**：大量工作聚焦 **量化 (QAT, 低位激活)、稀疏化、混合精度、分层剪枝**（如 **RobuQ**, **QuantSparse**, **LUQ**, **AutoPrune**），旨在把**百亿级视觉‑语言模型**压到边缘设备可运行的水平。  

---

### 二、方向细分与代表性工作  

#### 1. 安全关键视觉感知与可靠性  

| 编号 | 论文 | 任务/场景 | 方法亮点 | 实验/指标 |
|------|------|-----------|----------|-----------|
| **[1]** | *Calibrated and Resource‑Aware Super‑Resolution for Reliable Driver Behavior Analysis* | 驾驶员监控（倦怠、手机使用） | **自适应超分辨率框架** + 轻量artifact检测 (0.3 M 参数，5.2 ms)；目标优化 **模型校准** 与 **PR**；资源感知设计 | ECE 5.8 %（优于 6.2 %），AUPR 0.78（优于 0.74），PR 0.74（优于 0.71） |
| **[34]** | *Confidence Aware SSD Ensemble with Weighted Boxes Fusion for Weapon Detection* | 公共场所武器检测 | SSD 多模型集成（VGG16 / ResNet50 / EfficientNet / MobileNetV3）+ **Weighted Boxes Fusion** (max‑confidence) | mAP 0.838（相对提升 2.948 %） |
| **[33]** | *HomeSafeBench: A Benchmark for Embodied Vision‑Language Models in Free‑Exploration Home Safety Inspection* | 家居安防巡检（嵌入式 VLM） | **动态第一人称视角** 数据集，12 900 条样本，5 类安全隐患；评估 **F1 10.23 %**（表现仍不足） |  |
| **[64]** | *PCRI: Measuring Context Robustness in Multimodal Models for Enterprise Applications* | MLLM 对视觉上下文的鲁棒性 | **Patch Context Robustness Index**：对比局部 patch 与全图表现 | 19 个模型中仅 InternVL2‑26B、Qwen2VL‑72B 具备较好鲁棒性 |
| **[30]** | *RCI: A Score for Evaluating Global and Local Reasoning in Multimodal Benchmarks* | 多模态基准的全局 vs. 局部推理 | **Region Comprehension Index**：量化数据集对全局信息的依赖 | 13 类基准中大多偏向局部推理 |
| **[28]** | *HIVTP: A Training‑Free Method to Improve VLMs Efficiency via Hierarchical Visual Token Pruning* | VLM 推理加速 | 中间层注意力‑导向重要性评分 → **层次化 token 剪枝**（全局+局部） | TTFT 降 50 %（LLaVA‑v1.5‑7B），吞吐提升 60.9 % |

**共性分析**  
- **标定/置信度** 成为安全任务的硬指标（如 ECE、AUPR），而 **轻量检测器** 用于抑制 SR‑产出伪影。  
- **评估工具**（RCI、PCRI、HomeSafeBench）专门衡量 **模型在噪声/背景干扰下的鲁棒性**，显示现有 MLLM 仍显脆弱。  
- **剪枝/稀疏化**（HIVTP）直接在 **visual token 维度** 降低计算，兼顾精度。

#### 2. 开放词汇 / 跨模态解释与可解释性  

| 编号 | 论文 | 任务 | 方法 | 关键贡献 |
|------|------|------|------|----------|
| **[2]** | *OVSeg3R: Learn Open‑vocabulary Instance Segmentation from 2D via 3D Reconstruction* | 3D 开放词汇实例分割 | 2D 开放词汇 mask → 3D 投影 + **View‑wise Instance Partition** + **2D Instance Boundary‑aware Superpoint** | ScanNet‑200 +7.1 mAP（新类） |
| **[5]** | *Towards Interpretable Visual Decoding with Attention to Brain Representations* | 脑‑图像解码 | 直接将 **fMRI 表征** 条件化 **Latent Diffusion** + **IBBI** 解读 cross‑attention | 与已有方法同等重建质量，提供脑区贡献可视化 |
| **[20]** | *LightFair: Towards an Efficient Alternative for Fair T2I Diffusion via Debiasing Pre‑trained Text Encoders* | 文本‑图像生成公平性 | 仅微调 **text embedding**；**协同距离约束** + 两阶段采样 | Stable‑Diffusion v1.5 上 SOTA 去偏，训练成本 ¼ |
| **[41]** | *LUQ: Layerwise Ultra‑Low Bit Quantization for Multimodal Large Language Models* | MLLM 低位量化 | **层级选择** 激活量化（< 4 bit）+ 多模态 token PTQ | LLaVA‑1.5、Qwen‑2.5‑VL 内存下降 31‑40 %，MME 下降 < 10 % |
| **[45]** | *ResAD++: Towards Class‑Agnostic Anomaly Detection via Residual Feature Learning* | 类无关异常检测 | **残差特征** + **特征球面约束** + **log‑barrier OCC loss** | 8 大真实数据集上显著优于 SOTA |
| **[52]** | *GroupCoOp: Group‑robust Fine‑tuning via Group Prompt Learning* | VLM 微调抗子群偏差 | **组特定文本 Prompt** 作为子类分类器 | 只调 0.016 % 参数即在 5 基准上领先 |

**共性分析**  
- **开放词汇** 越来越多地结合已有 **2D 语义模型** 与 **3D 几何约束**（如 **OVSeg3R** 通过 2D‑3D 投影）。  
- **可解释性** 通过 **cross‑attention 解析**（NeuroAdapter、IBBI）或 **概念‑层融合**（GroupCoOp、CE‑FAM）实现，从黑盒向“可追溯”转变。  
- **公平/偏差** 方向聚焦 **前端文本编码器微调**（LightFair）或 **Prompt‑level 组学习**（GroupCoOp）而非全模型训练，显著降低成本。

#### 3. 神经渲染、真实感场景与三维表示  

| 编号 | 论文 | 目标 | 方法概述 |
|------|------|------|----------|
| **[3]** | *From Fields to Splats: A Cross‑Domain Survey of Real‑Time Neural Scene Representations* | 综述 3DGS 与 NeRF 的最新进展 | 系统比较 **渲染质量、几何保真度、计算效率**；阐释 3DGS 在 SLAM、机器人、内容生成中的优势 |
| **[54]** | *Controllable Generation of Large‑Scale 3D Urban Layouts with Semantic and Structural Guidance* | 大规模城市场景生成 | 结合 **几何属性** 与 **语义属性**，在图结构中加入 **edge weight、建筑高度**，实现 2D→3D 受控布局 |

**趋势**：**3D Gaussian Splatting** 正在取代 **NeRF** 成为实时渲染与下游任务（SLAM、机器人）首选，兼具 **高效** 与 **可拓展**（如大城市场景生成、交互式重建）。

#### 4. 医疗影像联邦学习、模拟迁移与自监督  

| 编号 | 论文 | 任务 | 方法亮点 |
|------|------|------|----------|
| **[4]** | *Pancreas Part Segmentation under Federated Learning Paradigm* | MRI 胰腺（头、体、尾）分割 | 7 家机构合作 **FedAvg / FedProx**；对比 **U‑Net、Attention U‑Net、Swin UNETR**；**解剖感知 loss** |
| **[8]** | *Multi‑Level Heterogeneous Knowledge Transfer Network on Forward Scattering Center Model for Limited Samples SAR ATR* | SAR 目标识别（样本稀缺） | **FSCM** 物理模型 + **MHKT**（特征/分布/类别层次迁移）+ **TAIS** 过滤噪声 |
| **[11]** | *MAN: Latent Diffusion Enhanced Multistage Anti‑Noise Network for Efficient and High‑Quality Low‑Dose CT Image Denoising* | LDCT 去噪 | **Latent Diffusion** 条件 U‑Net + 60× 推理加速；PSNR/SSIM 接近原始 DDPM |
| **[15]** | *BioVessel‑Net and RetinaMix: Unsupervised Retinal Vessel Segmentation from OCTA Images* | OCTA 血管分割（无标签） | **生成式结构 + 半监督 adversarial** + **Radius‑guided**；公开 **RetinaMix** 基准 |
| **[38]** | *DiffPCN: Latent Diffusion Model Based on Multi‑view Depth Images for Point Cloud Completion* | 点云补全 | **Depth‑LDM** 生成多视深度 → 粗点云 → **点去噪网络 + Association‑Aware Upsampler** |
| **[66]** | *Extendable Generalization Self‑Supervised Diffusion for Low‑Dose CT Reconstruction* | LDCT 重建（自监督） | **子数据自增强相似性** + **知识蒸馏 + 像素级自校正融合**；跨剂量泛化显著 |

**共性**  
- **联邦学习** 与 **模拟/物理模型迁移** 结合（Pancreas、SAR）是当前 **数据隐私** 与 **样本稀缺** 双重约束下的主流解决方案。  
- **扩散模型** 在医学图像（LDCT、点云、OCTA）中从 **pixel‑space** 向 **latent / depth‑space** 迁移，以降低计算并保留高质量。  
- **无监督/自监督** 方法（BioVessel‑Net、EGenDiff、DiffPCN）显著削减对标注的依赖，形成 **“标签‑免费”** 趋势。

#### 5. 视觉‑语言大模型、量化与推理加速  

| 编号 | 论文 | 目标 | 核心技术 |
|------|------|------|----------|
| **[6]** | *RobuQ: Pushing DiTs to W1.58A2 via Robust Activation Quantization* | 将 DiT 量化至 **2 bit** 激活 | **Hadamard 归一** + **AMPN**（activation‑only mixed‑precision） |
| **[21]** | *EfficientMIL: Efficient Linear‑Complexity MIL Method for WSI Classification* | WSIs 多实例学习 | **Adaptive Patch Selector** + **Mamba / GRU / LSTM** 替代 quadratic attention |
| **[28]** | *HIVTP* | VLM token 剪枝 | 中间层注意力‑重要性评分 + **层次化全局/局部保留** |
| **[32]** | *QuantSparse* | Video Diffusion Transformer 压缩 | **Multi‑Scale Salient Attention Distillation** + **Second‑Order Sparse Attention Re‑parameterization** |
| **[41]** | *LUQ* | MLLM 超低位量化 | **Layerwise 超低位 (≤ 4‑bit) 量化**，针对多模态 token 方差进行层次选择 |
| **[42]** | *FastViDAR* | 360° 深度估计（四鱼眼） | **Alternative Hierarchical Attention**（视图内外分窗口）+ **ERP 融合** |
| **[43]** | *HieraTok* | 多尺度 ViT Tokenizer | **多尺度下采样 + scale‑causal attention**；在图像重建/生成上显著提升 |
| **[50]** | *MTGRR* | 城市多模态图建模 | **模态专属 GNN (MoE)** + **空间感知融合** |
| **[58]** | *2nd Place Report of MOSEv2 Challenge* | 视频目标分割 | **Segment Concept(LVLM)** 提供语义概念理解，零-shot 39.7 JFn |

**共性**  
- **激活量化** 与 **注意力稀疏化** 是压缩 **Diffusion Transformers**（DiT、Video‑DiT）最有效的手段。  
- **层次/混合‑精度**（RobuQ、LUQ、QuantSparse）通过 **理论分布转化**（Hadamard、二阶残差）保证低比特激活仍能维持生成质量。  
- **线性‑复杂度** MIL（EfficientMIL）和 **token‑层次剪枝**（HIVTP、AutoPrune）为 **大规模 VLM 推理** 提供可部署路径。

#### 6. 生成式图像/视频增强、编辑与控制  

| 编号 | 论文 | 应用场景 | 创新点 |
|------|------|----------|--------|
| **[7]** | *VividFace: High‑Quality and Efficient One‑Step Diffusion For Video Face Enhancement* | 视频人脸增强 | **单步 Flow‑Matching** + **Joint Latent‑Pixel Face‑Focused Training** + **MLLM‑驱动数据过滤 (MLLM‑Face90)**
