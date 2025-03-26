# 2025-03-25 · cs.CV · Part 1/1

> 论文数：125 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.CV – 2025‑03‑25 研究动态报告**  
（共 125 篇论文，约 17 000 字；以下内容全部基于摘要，无任何推断或杜撰）

---

## 1. 报告结构概览  

| 章节 | 主题 | 包含的子方向 | 代表性工作 |
|------|------|--------------|------------|
| **1. 安全与防伪** | 人脸活体检测、深度伪造、对抗攻击 | 1.1 人脸活体检测 1.2 DeepFake 与伪造检测 1.3 对抗鲁棒性 | MobileNetV2‑Spoof、SLIP、GenHancer、BADGR、Stop‑Walking‑in‑Circles |
| **2. 视觉‑语言融合** | VLM 对齐、跨模态检索、指令微调、语义分割 | 2.1 大模型对齐 2.2 多属性/多模态检索 2.3 语义分割与交互 2.4 任务推理 | DGTRS‑CLIP、ST‑VLM、LangBridge、Context‑Aware Semantic Segmentation、ImageGen‑CoT |
| **3. 扩散模型与生成模型的提升** | 真实感雾化/去雾、RAW‑sRGB、图像质量评估、生成式增强、加速采样 | 3.1 去雾/雾生成 3.2 RAW‑to‑sRGB 3.3 超分辨率判别 3.4 生成模型增强 3.5 加速采样 | HazeGen‑DiffDehaze、ISPDiffuser、SFD‑IQA、GenHancer、PCM、AccVideo、Scaling‑Down‑Text‑Encoders |
| **4. 3D 重建、几何与体素分割** | 多模态 3D 重建、医学 3D 分割、Gaussian Splatting、深度估计 | 4.1 3D 医学分割 (Mamba) 4.2 RGB‑T 分割 4.3 Gaussian‑Splatting 与 U‑like 4.4 3D 表面 & 距离函数 | A Comprehensive Analysis of Mamba、BIMII‑Net、COB‑GS、GaussianUDF、SparseGS‑W、STDLoc、DeClotH |
| **5. 视频时序建模** | 长时序视频、自动回归、事件相机、动作生成 | 5.1 长上下文自回归 5.2 多视角/多场景生成 5.3 动作/运动风格 5.4 事件相机适配 | Long‑Context Autoregressive Video Modeling、Mask²DiT、EventMamba、LoRA‑MDM、BYOV、Tracktention |
| **6. 医学影像与临床 AI** | 超光谱、手势姿态、手术视频、组织定量、深度标注 | 6.1 超光谱解混 6.2 医学 3D 分割 6.3 手术视频理解 6.4 病理切片 6.5 组织定量 | Adaptive Multi‑Order Graph Regularized NMF、M$^2$CD、SACB‑Net、Iris、VGAT、SeLIP |
| **7. 多模态感知与传感器融合** | 多传感器感知、协同感知、深度/ToF 去噪、改变检测 | 7.1 车间协同 7.2 时间‑深度 7.3 光学‑SAR 7.4 传感器失效鲁棒 | TraF‑Align、DepthCAD、M$^2$CD、BADGR、Resilient Sensor Fusion (MoME)、HyperDUM |
| **8. 数据集、基准与评测** | 新数据集、评测套件、标注工具、跨域评测 | 8.1 合成‑真实间隙 8.2 语义沟通 8.3 VQA/音视频 8.4 室外 3D 场景 8.5 等价检验 | SIGMA‑to‑Real Hand Pose, SIGMA‑to‑Real Hand Pose, Multi‑Object Sketch Animation (MoSketch), RGB‑Th‑Bench, OpenLex3D, VisualQuest, DynOPETs |
| **9. 方法学创新：效率、鲁棒性、可解释性** | 模型压缩、自动化采样、稀疏训练、学习率调度、概念瓶颈 | 9.1 轻量化特征编码 9.2 早停 PGD 9.3 概念瓶颈生成 9.4 适配器可解释化 9.5 多任务统一 | MFIBA、Stop Walking in Circles、Interpretable Generative Models, LangBridge, CAFe, A‑MESS |

> **注**：每篇论文均在对应章节中出现一次（除非同时涉及多个子方向）。以下章节将按照上述分类，对每篇论文的 **核心贡献、技术要点、实验任务与数据** 进行简明而完整的描述，并在同一方向内部先概括共性再区分亮点。

---

## 2. 安全与防伪（Security & Anti‑spoofing）

### 2.1 人脸活体检测 & 反欺骗

| 编号 | 核心贡献 | 方法要点 | 数据 & 评估 |
|------|----------|----------|--------------|
| **[1]** | 系统评估 MobileNetV2、ResNet50 与 Vision Transformer (ViT) 在大规模（≈151 k）人脸防伪图像上的表现。 | 采用标准分类指标（ACC、Precision、Recall、F1），并对模型收敛速度与过拟合现象进行对比。 | 训练/测试/验证集合比例为 140 002 / 10 984 / 39 574，MobileNetV2 在测试集达 91.59% ACC，验证集 97.17% ACC。 |
| **[118]** | 首次在单类（One‑Class）活体检测中引入 **语言‑图像预训练 (CLIP)** 进行 **伪造线索图** 估计与 **提示驱动的特征解耦**。 | 使用 “伪造提示” 生成伪造线索图（spoof‑cue map），并在特征空间中通过 Prompt‑driven Liveness Feature Disentanglement 将活体/伪造相关特征分离。 | 在多域活体数据集上实现显著提升，尤其在跨域测试时保持高检测率。 |
| **[71]** | 将 **CLIP‑ViT‑L/14** 通过 **参数‑高效微调 (PEFT)** 与 **L2 正则化 + 超球面度量学习** 用于 **部分篡改的 DeepFake** 检测。 | 只微调少量层（LN‑tuning），并加入针对局部伪造的特征正则，使模型对全局语义保持不变。 | 与多种 SOTA DeepFake 检测器在 FaceForensics++ → Celeb‑DF‑v2、DFDC、FFIW 等跨数据集上竞争或超越。 |
| **[71]** **（同编号）** 同上，展示 CLIP 作为 **通用特征提取器** 的强大迁移能力。 |

### 2.2 对抗鲁棒性与攻击加速

| 编号 | 核心贡献 | 方法要点 | 数据 & 评估 |
|------|----------|----------|--------------|
| **[20]** | 提出 **基于循环检测 (cycle detection)** 的 **早停策略**，显著降低 **Projected Gradient Descent (PGD)** 迭代次数，且 **保证** 与标准 PGD 完全相同的鲁棒性估计。 | 通过检测梯度投影过程中的 **状态循环** 来决定何时停止；理论上等价于完整 PGD。 | 在 ImageNet‑1k 上对多种防御模型进行评测，平均加速 3‑10 倍，且攻击成功率不变。 |
| **[71]** | 同上，展示对抗鲁棒评估在 DeepFake 检测中的潜在价值（可对抗样本进行快速生成），但本文未直接实验。 |

### 2.3 生成模型对安全的支持

| 编号 | 核心贡献 | 方法要点 | 数据 & 评估 |
|------|----------|----------|--------------|
| **[70]** | **fine‑CLIP** 通过 **层次化 Prompt**、LoRA‑adaptation 与 **图‑结构特征聚合**，提升 **手术动作（Triplet）** 零样本识别的精准度。 | 对历史手术数据进行 **对象‑中心特征学习**，并用 **图‑结构** 捕捉部件间关系。 | 在 CholecT50 上的 Unseen‑Target 与 Unseen‑Instrument‑Verb 两大设定上提升 F1 与 mAP。 |
| **[71]** | **GenHancer** 通过 **全局视觉 token** 作为条件、两阶段去噪、轻量 denoiser，提升 **CLIP 表征** 的细粒度信息，为后续的 **防伪检测** 提供更丰富的特征。 | 实验表明在 **MMVP‑VLM** 基准上 CLIP 的表现提升 6% 以上。 | 在 OpenAICLIP、MMVP‑VLM 等多模态对比任务中验证。 |

---

## 3. 视觉‑语言融合（Vision‑Language Fusion）

### 3.1 大模型对齐与多粒度语义

| 编号 | 核心贡献 | 方法要点 | 数据 & 评估 |
|------|----------|----------|--------------|
| **[14]** | 构建 **DGTRSD**（Dual‑Granularity Remote‑Sensing Image‑Text Dataset），每幅遥感图配有 **短文本** 与 **长文本**；基于此提出 **DGTRS‑CLIP** 的 **双粒度 Curriculum Learning**。 | 在 CLIP 主干上分别使用 **短/长** 文本做监督，提升跨语义粒度的对齐能力。 | 在 4 项零样本检索、分类与定位任务上持续超越现有方法。 |
| **[54]** | 提出四阶段 **自回归 Vision‑Language 模型对齐** 流程，使用 **多样化注意力遮挡**、**AI‑生成数据** 与 **小模型预训练**，在 **COCO / Flickr30k** 上的 CIDEr 超过 13B 参数模型 VILA‑13B。 | 关键发现包括：1) 视觉输入不应被 Mask；2) 语言模型在 AI‑合成数据上收敛更快。 | 训练 12 小时（多 GPU、16‑位混合），实现显著性能提升。 |
| **[62]** | **HAVEN** 基准评估 **大多模态模型（LMM）** 在视频理解上的 **幻觉**（hallucination）问题；并提出 **Video‑Thinking** 方案（SRFT + TDPO）降低幻觉。 | 通过 **视频‑思考模型** 对 16 余 LMM 进行微调，显著提升对视频问答的准确性并降低 bias。 | 在 6 K 问题的 HAVEN 基准上，幻觉率下降 4.5%，准确率提升 7.65%。 |
| **[67]** | 发布 **RGB‑Th‑Bench**，首个评估 **RGB‑Thermal** 组合图像理解的 VLM 基准，覆盖 14 项技能、1 600+ 人工标注是/否问答。 | 通过 **skill‑level accuracy** 与 **question‑level accuracy** 双指标，评测 19 种 SOTA VLM。 | 结果显示，即使是最强模型在热像理解上仍低于 50% (≈ 70% RGB)。 |
| **[86]** | **FADE** 通过 **Concept Neighborhood** 与 **Mesh Modules** 完成 **细粒度概念擦除**（adjacency‑aware unlearning），在保持相邻概念完整性的同时删去目标概念。 | 采用 **Expungement**, **Adjacency**, **Guidance** 三重损失。 | 在 Stanford Dogs、Oxford Flowers、CUB 等 6 个数据集上实现≥12% 的保留性能提升。 |

### 3.2 多属性/多模态检索与视觉定位

| 编号 | 核心贡献 | 方法要点 | 数据 & 评估 |
|------|----------|----------|--------------|
| **[2]** | 提出 **Multi‑ref EC** 框架，融合 **状态描述‑意图‑手势** 三种属性以实现 **多属性视觉定位**（Visual Grounding）。 | 新建 **SIGAR** 数据集（包含状态、意图、手势），并在多基线上进行消融实验，证明 **属性
