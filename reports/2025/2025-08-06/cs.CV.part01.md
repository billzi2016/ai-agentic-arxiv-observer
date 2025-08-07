# 2025-08-06 · cs.CV · Part 1/1

> 论文数：129 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑06 计算机视觉（cs.CV）每日研究动态报告  
**全文采用中文撰写，所有专有名词、模型、数据集、方法名称均保留原文（英文）**  

---

## 一、热点方向概览

| 序号 | 热点方向 | 关键技术/方法 | 代表性论文 (编号) |
|------|----------|----------------|-------------------|
| 1 | **大规模预训练与迁移学习** | Vision Transformer (ViT) 大规模公共数据集（ImageNet、COYO） vs 私有数据集（JFT‑300M） | ① |
| 2 | **半/弱监督医学图像分割** | Slice‑Block Shuffle、Confidence‑Guided Displacement、自适应拷贝‑粘贴、两路不确定性增强 | ②、⑫、⑟、⑲、⑲、⑲、⑳、⑳ |
| 3 | **跨模态大模型（LMM/MLLM）能力评估** | 输入审查（ISEval）、遮挡感知（O‑Bench）、视觉误判检测（ViFP） | ⑤、⑱、⑲、⑱ |
| 4 | **Diffusion / Transformer 量化与轻量化** | 量化视频扩散 Transformer、稀疏 Token 蒸馏、后训练量化框架 | ④、⑱、⑲、⑲ |
| 5 | **视觉‑语言模型 Prompt/适配** | 双提示学习（DCAR）、CLIP‑Vehicle、NEARL‑CLIP、Robust Prompt（ANPrompt） | ⑦、⑮、⑲、⑲ |
| 6 | **文本‑到‑CAD 与 CAD 评估** | 编译器即评审模块、代理生成 | ③ |
| 7 | **3D 表示、几何重建与渲染** | 3D Gaussian Splatting、k‑space 插值 Transformer、Gaussian‑Splatting‑增强、3D Consistent 超分辨率 | ②1、②2、②3、②4、②5、②6 |
| 8 **多模态/视觉推理基准** | VisualTrans、O‑Bench、VER‑Bench、VisualTrans、MUM‑Web | ⑪、⑱、⑲、⑲ |
| 9 | **跨域/跨视角目标检索** | CORE‑ReID V2、CLIPVehicle、COM‑Object Retrieval、SPLIT‑Gaussian、PIS3R | ⑨、⑬、⑭、⑮、⑮ |
| 10 | **文档/表格/光学图像增强** | Uni‑DocDiff、DocVCE、SSD‑Net、UE‑Image‑Enhance、SPJFNet | ⑥、⑩、⑽、⑽ |
| 11 | **新型数据集/挑战** | SVC‑2025 多模态欺骗检测、视觉变换推理（VisualTrans）等 | ⑳、⑳ |
| 12 | **异常检测 & 安全** | AD‑FM、RAIDX、Obliviate、MLLM‑UMLM、MLM‑Unlearning | ⑩、⑬、⑭、⑯、⑰ |
| 13 | **轻量化/训练‑自由/少样本** | UniFGVC、TopKD、FrEVL、ProtoN、MuGS | ⑭、⑭、⑭、⑮、⑮ |
| 14 | **跨媒体/长视频理解** | TSPO、VITAL、GAT、Video‑Text‑VQA、Temporal Sampling Policy | ⑧、⑧、⑧、⑧、⑧ |
| 15 | **图像恢复/去噪/暗图像** | SPJFNet、U2CLLIE、GAVN、RetinexDual、QuantVSR | ⑩、⑩、⑩、⑩、⑩ |

> **整体趋势**：  
> - **大模型（ViT/Transformer、Diffusion、LMM）与可解释/可压缩技术的结合** 越来越普遍，尤其在 **计算资源受限的真实场景**（移动端、AR、车载）中。  
> - **医学图像** 仍是半监督/跨域分割的热土，**数据增强**（Slice‑Block Shuffle、Copy‑Paste）和 **自适应不确定性建模** 成为主流手段。  
> - **跨模态大模型** 的 **输入审查、误判检测、遮挡感知** 等安全和鲁棒性评估框架开始系统化。  
> - **多模态/多任务学习** 通过 **LoRA 融合、Meta‑学习、任务向量算术** 等元学习技术提升 **泛化** 与 **多任务适配**。  
> - **3D 视觉**（Gaussian Splatting、k‑space 插值、3D 超分辨率）与 **光学/射频**（Radar NLoS、SAR）在 **真实世界几何重建** 与 **感知** 中取得突破。  

---

## 二、代表性工作细分

### 1. 大规模预训练对下游任务的影响  
**① Investigating the Impact of Large‑Scale Pre‑training on Nutritional Content Estimation from 2D Images**  
- **任务**：仅用 2D 食物图像估算营养信息（MAE、MAE%）  
- **方法**：在 ImageNet、COYO 两个公开大规模数据集上预训练 ViT，并与 InceptionV2、ResNet‑50 以及基于私有 JFT‑300M 的 SOTA 方法对比。  
- **结论**：JFT‑300M 预训练的模型显著领先；COYO 甚至不如 ImageNet，说明 **预训练数据的规模、领域匹配度、标注质量** 对迁移学习至关重要。  

### 2. 医学图像分割的创新数据增广与半监督框架  

| 编号 | 关键创新 | 任务/数据集 | 主要贡献 |
|------|----------|-------------|----------|
| ② | **JanusNet**：Slice‑Block Shuffle + Confidence‑Guided Displacement | 3D 多器官分割（Synapse、AMOS） | 只用 20% 标注数据即实现 4% DSC 提升；兼顾全局解剖连续性与局部困难区域。 |
| ⑫ | **IPA‑CP**：迭代伪标签 + 自适应拷贝‑粘贴 | CT 肿瘤分割（内部+公开） | 两路不确定性驱动的自适应增强，使小体积、稀疏肿瘤分割显著优于现有 SSL 方法。 |
| ⑟ | **TCSAFormer**：Compressed Attention + Dual‑Branch FFN | 多医学数据集（ISIC‑2018、CVC‑ClinicDB、Synapse） | 通过 token‑压缩 + 像素级稀疏注意降低计算，仍保持 SOTA 结果。 |
| ⑱ | **Dual‑Prompt Learning (DCAR)**：属性‑类别共同加权 | Fine‑class Described Retrieval Dataset (FDRD) | 解决 Image‑Text Retrieval 中细粒度属性辨别，同步调节视觉/文本 Prompt，达成 SOTA。 |
| ⑳ | **CORE‑ReID V2**：CycleGAN 合成 + ECAB/SECAB 高效融合 | Person/Vehicle UDA Re‑ID | 通过高质量合成桥接域差距，融合局部/全局特征，提升 mAP/Rank‑k。 |
| ⑳ | **PDSSNet**：Prototype‑Driven Structure Synergy | 遥感图像语义分割（高 intra‑class variance） | 通过 Adaptive Prototype Extraction & Semantic‑Structure Coordination 捕获类语义 + 空间结构， surpass SOTA。 |
| ②0 | **SPJFNet**：自挖掘先验 + 双频增强 | 暗图像恢复 | 完全去除外部先验，使用 wavelet + Fourier 双频模块，兼顾性能与效率。 |
| ②1 | **SLDSR‑VDiT**：Salient Data + Sparse Token Distillation | 视频扩散 Transformer 量化 | 通过 Hessian‑aware 重要数据选择 + 稀疏注意的 Token 蒸馏，实现 W4A6 下 **无损** 性能与 3.9× 压缩。 |
| ②2 | **ICM‑Fusion**：元学习 + LoRA 融合 | 多任务 LoRA 适配 | 任务向量算术在潜在空间平衡冲突，Fusion VAE 重建多任务 LoRA，显著降低多任务损失。 |
| ②3 | **VisualTrans**：真实场景 VTR 基准 | 12 任务 472 条问答 | 首个真实‑交互式 VTR 基准，揭示现有 VLM 在多步动态推理上仍薄弱。 |
| ②4 | **DE‑GS**：Depth & Edge‑aware 正则化 | 3D Gaussian Splatting 稀疏视角 | 分层几何深度监督 + 语义边缘约束，提升稀疏视角几何重建的细节保真度。 |

### 3. 大模型输入审查、遮挡感知与推理可靠性  

| 编号 | 数据集/基准 | 方法 | 关键结论 |
|------|-------------|------|----------|
| ⑤ | **ISEval**（7 类错误前提 + 3 指标） | 对 10 种 LMM 进行系统评估 | 绝大多数模型在未提示时难以主动检测文本错误；逻辑谬误检测较好，视觉‑文本信任度差异显著。 |
| ⑱ | **O‑Bench**（1,365 张合成遮挡图像 + 4,588 QA） | 22 种 MLLM 对比人类基准 | 仍有显著 “保守偏差”、脆弱的整体感知和定量任务缺失；模型规模无法根本弥补。 |
| ⑲ | **ViFP**：多轮 QA 追踪推理路径 | 通过路径一致性检测 FP  并进行纠正 | 在 A‑OKVQA、OK‑VQA、FVQA 上提升 5.4% 准确率并显著降低 FP 率。 |
| ⑭ | **CAD‑Judge**：Compiler‑as‑Judge/Review | Text‑to‑CAD 稳定性与奖励 | 通过编译器直接奖励信号，实现高效模型对齐，兼顾生成速度与验证成本。 |
| ⑭ | **AD‑FM**：多阶段推理 + 细粒度奖励 | 异常检测（制造缺陷） | 将多阶段推理嵌入 GRPO，显著提升 MLLM 在细粒度异常检测上性能。 |
| ⑭ | **Obliviate**：针对 LVLM 的训练偏差消除（语言头） | 对象幻觉消减 | 只更新 2% 参数，实现大幅 hallucination 降低且可扩展至 72B 模型。 |

### 4. Diffusion / Transformer 量化、压缩与高效推理  

| 编号 | 方法 | 目标 | 关键技术 |
|------|------|------|----------|
| ④ | **S$^2$Q‑VDiT** | V‑Diffusion Transformer 8‑bit 量化 | Hessian‑aware 关键数据挑选 + Attention‑guided Sparse Token Distillation，保持 **无损** 性能。 |
| ⑭ | **QuantVSR** | 视频超分辨率低位量化 | 时空复杂度感知（STCA） + 学习式偏置对齐（LBA），实现 4‑bit 实时 VSR。 |
| ⑭ | **HierarchicalPrune** | 文本‑图像 Diffusion 大模型压缩 | 基于块层次重要性做位置剪枝 + 敏感度蒸馏，压缩 77% 参数，几乎无感知质量下降。 |
| ⑭ | **TAlignDiff** | 牙齿对齐的扩散变换学习 | 首先点云回归 + 扩散矩阵去噪，双向反馈提升临床可解释性。 |
| ⑭ | **Retention‑based 3D Gaussian Splatting 系列 (DET‑GS、MuGS、SplitGaussian)** | 新视角渲染、稀疏视角几何 | 深度/边缘正则化、跨视角深度融合、静态‑动态解耦，提高几何一致性与渲染速度。 |
| ⑭ | **3D‑SR** | 3D 高分辨率重建 | 结合 2D Diffusion 超分辨率与 3D Gaussian Splatting，保持视角一致性，无需微调。 |
| ⑭ | **GAT (Gather and Trace)** | 视频 TextVQA 端到端实例化 | 实例聚合 + 轨迹追踪，提升 3.86% 准确率，推理速度 10× 提升。 |

### 5. Vision‑Language 大模型的 Prompt/适配创新  

| 编号 | 方法 | 任务 | 亮点 |
|------|------|------|------|
| ⑦ | **Dual‑Prompt Learning (DCAR)** | Image‑Text Retrieval (FDRD) | 通过属性权重 (基于互信息) 与负样本多视角加权，实现细粒度匹配。 |
| ⑭ | **NEARL‑CLIP** | 医学 V‑L 对齐 | USEformer 动态跨模态查询 + Orthogonal Cross‑Attention Adapter (OCA) 只增 1.46M 参数，实现高效跨模态知识融合。 |
| ⑭ | **CLIPVehicle** | 端到端车辆检索 | 双粒度语义‑区域对齐 + 多层身份学习，兼顾检测与 Re‑ID，显著超越单独检测+检索流水线。 |
| ⑭ | **ANPrompt** | Robust Prompt Tuning | 引入弱语义噪声 cluster 与噪声抵抗视觉 prompt，配合 logits‑层对齐损失，显著提升对未见类别的鲁棒性。 |
| ⑭ | **FrEVL** | 冻结 Embedding 高效推理 | 仅 68.4M 可训练参数即可达到 85‑95% SOTA，提供 2.3× 速度提升与 52% 能耗下降的“冻结+轻调”方案。 |
| ⑭ | **TopKD** | Logit‑层知识蒸馏 | Top‑K Scaling + Top‑K Decoupled Loss，在 CNN/ViT 上均能超越现有 KD 方法，尤其在 Transformer 上提升显著。 |
| ⑭ | **ProtoN** | 多印象耳识别 | 通过 Prototype‑Node GNN 把多张印象聚合到同一原型节点，实现 99.6% Rank‑1 与 0.025% EER。 |

### 6. 3D 表示、几何插值与稀疏视角渲染  

| 编号 | 方法 | 应用 | 关键点 |
|------|------|------|--------|
| ②1 | **GPI‑WT** | k‑space 插值（MRI） | 将全局可解释的低秩 SLR 模型转换为白盒 Transformer，显著提升插值精度并提供解释性。 |
| ②2 | **DET‑GS** | 稀疏视角 3D Gaussian Splatting | 层级深度监督 + 语义边缘正则化，改善稀疏视角几何精度。 |
|
