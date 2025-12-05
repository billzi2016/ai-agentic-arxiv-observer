# 2025-12-03 · cs.CV · Part 1/1

> 论文数：133 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑03 cs.CV 每日研究动态报告  

**文献总量：133 篇**（全部来自 arXiv 的 Computer Vision（cs.CV）板块）  

---

## 1. 引言  

今天的 cs.CV 版面呈现出 **四大热点**：  

1. **自动驾驶与在线地图 / 场景感知**（NavMapFusion、CSMapping、ThinkDeeper、DrivePilot 等）。  
2. **医学影像与可解释诊断**（ProtoEFNet、Hierarchical Attention、A Hybrid Deep Learning Framework、LM‑CartSeg、PULSE 等）。  
3. **扩散模型在三维/四维生成、幻觉评估与加速**（HallU​Gen、GalaxyDiT、GeoVideo、SeeU、FloodDiffusion、ConvRot、TwinFlow 等）。  
4. **多模态大模型（LLM / VLM）在视觉语言、跨模态检索、鲁棒性与公平性**（V‑ITI、Text‑Printed Image、Multi‑Aspect Knowledge‑Enhanced VLP、Fairness‑Aware Fine‑Tuning、AdaptVision、TempR1 等）。  

其中 **跨模态、可解释与高效** 仍是贯穿全版的技术驱动因素。以下对每篇论文的核心贡献、技术要点、实验场景进行分组梳理，力求完整呈现而不遗漏任何工作。

---

## 2. 自动驾驶、地图构建与空间感知  

| 论文编号 | 标题 | 核心贡献 | 方法亮点 | 任务/数据 |
|---|---|---|---|---|
| **[1]** | **NavMapFusion** | 首次将 **扩散去噪** 用作 **导航地图 + 高清传感器** 融合框架，实现在线 HD 地图实时生成。 | - 将低精度 SD 导航图视为噪声分布的先验；<br>- 通过 diffusion 的迭代去噪自然抑制过时道路段。 | nuScenes；以 OpenStreetMap 路线为 coarse prior，100 m 位置误差提升 21.4%。 |
| **[31]** | **CSMapping** | 用 **latent diffusion** 学习 HD 地图生成先验，无需配对低质/高质标注，实现 crowd‑sourced 数据的噪声鲁棒映射。 | - 采用 **Gaussian‑basis reparameterization + MAP** 优化；<br>- 兼顾语义图与道路中心线拓扑。 | nuScenes、Argoverse 2、内部大规模数据集。 |
| **[21]** | **ThinkDeeper** | 引入 **World‑Model‑Inspired** 多模态 grounding，先对场景做 latent 未来状态推演，再做目标定位。 | - **Spatial‑Aware World Model (SA‑WM)**；<br>- **Hypergraph‑guided解码器** 捕获高阶空间关系。 | 新建 **DrivePilot** 多源指令数据集；在 Talk2Car、MoCAD 等 6 项基准中居首。 |
| **[10]** | **MOS** | 解决 **光学‑SAR 船舶 ReID** 的模态差距，提出 **Modality‑Consistent Representation Learning** 与 **Brownian‑Bridge Diffusion** 生成跨模态样本。 | - 类别级噪声去除 + 类别对齐 loss；<br>- 跨模态合成用于特征融合。 | HOSS ReID 数据集，R1 提升最高 16.4%。 |
| **[24]** | **Procedural Mistake Detection via Action Effect Modeling** | 通过 **Action Effect Modeling (AEM)** 同时建模动作执行与其视觉/语义结果，提升一次性错误检测。 | - 先选取 **最具信息的 effect frame**；<br>- 融合视觉 grounding 与符号 scene graph；<br>- Prompt‑based 检测器。 | EgoPER、CaptainCook4D（单类异常检测）。 |
| **[46]** | **CloseUpAvatar** | 在 **全身可动画 Avatar** 中引入 **Mixture of Multi‑Scale Textures**，根据相机距离动态切换高‑频纹理，兼顾渲染质量与实时性。 | - 双层纹理 (low‑freq + high‑freq)；<br>- 纹理激活机制基于相机深度。 | ActorsHQ 数据集，FPS > 60。 |
| **[69]** | **AdaptVision** | 首次让 **Vision‑Language Model** 自主判断每帧所需视觉 token 数量，实现 **自适应视觉采样**。 | - 两阶段 **Coarse‑to‑Fine** token 处理；<br>- **DTPO**（Decoupled Turn Policy Optimization）分离工具学习与答案提升奖励。 | 多种 VQA 基准，token 使用率下降 30%+，性能不降。 |
| **[73]** | **Lean Unet** | 通过 **平坦通道设计** 打破传统 UNet “每降采样层通道翻倍” 的假设，实现参数 30×压缩仍保持医学分割精度。 | - 只保留关键层的 channel；<br>- 兼容多种 backbone (CNN、ViT)。 | MRI、CT 多中心数据集，mIoU 与标准 UNet 持平。 |

**趋势与洞察**  

- **扩散模型的噪声先验** 正被视作地图或跨模态数据的自然“修正器”，从 **NavMapFusion**、**CSMapping** 可见其在 **实时感知** 与 **噪声鲁棒** 方面的潜力。  
- **World‑Model** 与 **Action Effect** 的回溯式推理正从 **单向感知** 向 **双向因果** 迁移，使得导航指令、任务错误检测等更具前瞻性。  
- **轻量化与自适应采样**（Lean Unet、AdaptVision、CloseUpAvatar）表明硬件受限场景仍是算法创新的关键驱动。

---

## 3. 医学影像、可解释诊断与跨模态预训练  

| 论文编号 | 标题 | 核心贡献 | 方法亮点 | 任务/数据 |
|---|---|---|---|---|
| **[3]** | **ProtoEFNet** | 通过 **prototype learning** 实现 **可解释的心脏射血分数 (EF) 估计**，并在训练中加入 **Prototype Angular Separation (PAS)** 损失，提升 2% F1。 | - 动态时空原型捕获心脏运动模式；<br>- 原型直接映射至临床解释。 | EchonetDynamic 超声视频。 |
| **[5]** | **Hierarchical Attention for Sparse Volumetric Anomaly Detection in Subclinical Keratoconus** | 对 **AS‑OCT** 体数据进行 16 种网络体系对比，发现 **层次化 attention** 在亚临床异常检测上比 CNN、ViT 高 21‑23% 敏感度/特异度。 | - **窗口化层级注意** 对齐异常的空间尺度；<br>- 注意距离度量解释长程交互需求。 | AS‑OCT 数据集（亚临床圆锥角膜）。 |
| **[7]** | **Hybrid Deep Learning Framework with Explainable AI for Lung Cancer Classification** | 将 **DenseNet169+FPN+Focal Loss** 与 **MobileNetV2‑SVM** 两条支路相结合，使用 **Grad‑CAM + SHAP** 提供可视化解释。 | - 两种模型均达 98% 准确率；<br>- 多尺度特征金字塔提升微小结节检测。 | IQOTHNCCD CT 数据集（Normal/Benign/Malignant）。 |
| **[17]** | **LM‑CartSeg** | 两个 3D nnU‑Net 在 **SKM‑TEA** 与 **OAIZIB‑CM** 上训练，零样本融合后通过几何后处理实现 **Cartilage/ Bone 自动分割 + 形状/体积 QC**。 | - **10 mm 皮层带** 与 **PCA+K‑means** 实现 L/M 区划；<br>- 仅 0.36 mm ASSD、0.91 DSC。 | OAIZIB‑CM、SKI‑10 数据集；后续放射组学特征 AUC 0.91。 |
| **[23]** | **Difference Decomposition Networks for Infrared Small Target Detection** | 通过 **Basis Decomposition Module (BDM)** 将特征分解为若干基，再构造 **SD²M / SD³M / TD²M** 针对单/多帧红外小目标。 | - 轻量化可堆叠模块；<br>- 在 MISTD 数据集上 mIoU 87.68%。 | SISTD 与 MISTD 红外小目标数据集。 |
| **[32]** | **FloodDiffusion** | 为 **流式人类动作生成** 设计 **diffusion forcing** 框架，针对时间变化的文本指令实现 **无缝、实时** 动作合成 (FID = 0.057)。 | - 双向注意代替因果；<br>- 低三角时间调度 + 连续文本条件。 | HumanML3D 动作基准。 |
| **[38]** | **CartoMapQA** | 首个 **地图问答** 基准，涵盖 2000+ 样例，评估 LVLM 对 **地图符号、比例尺、路径推理** 的能力。 | - 统一 OCR + 多选/开放式评估；<br>- 发现模型在符号理解与比例推理上仍薄弱。 | 公开数据 + 代码。 |
| **[42]** | **Cross‑Stain Contrastive Learning (CSCL)** | 利用 **5‑ stain 对齐**（H&E + 4 种 IHC）构建 **slide‑level对比学习** 框架，解决跨 stain 位移带来的特征偏移。 | - **Patch‑wise 对齐 loss** + **slide‑level 多实例学习**；<br>- 通过 **跨 stain attention fusion** 融合各 stain 信息。 | 新建 5‑stain 数据集，癌症子类 & 预后预测均获提升。 |
| **[45]** | **HyperRNA** | 用 **超图 Transformer** 对 **RNA 逆折叠** 进行 **3‑bead coarse‑grained** 编码‑解码，实现序列‑结构双向映射。 | - 超图捕获高阶化学依赖；<br>- 端到端自回归解码。 | PDBBind、RNAsolo 基准。 |
| **[47]** | **HBFormer** | 针对 **微肿瘤/微型器官** 分割，提出 **Hybrid‑Bridge Transformer**：U‑Net 结构 + Swin Backbone + **Multi‑Scale Feature Fusion (MFF) Bridge**。 | - 多尺度通道/空间注意；<br>- 在多器官、肝肿瘤、膀胱肿瘤基准上 SOTA。 | 多器官分割公开数据。 |
| **[48]** | **Memory‑Guided Point Cloud Completion for Dental Reconstruction** | 将 **prototype memory** 引入牙齿点云补全，检索最近 **shape prototype** 再做 **confidence‑gated 融合**。 | - 端到端可训练且 **无需部位标签**；<br>- 与多种 backbone 兼容。 | Teeth3DS 基准，Chamfer 距离显著下降。 |
| **[49]** | **Motion4D** | 将 2D foundation model 的 **2D 先验** 融入 **4D Gaussian Splatting**，通过 **运动场 confidence map** 与 **自适应重采样** 实现 **空间‑时间一致** 的场景理解。 | - 两阶段迭代优化（局部 → 全局）；<br>- 语义场与运动场互相校正。 | 多项 4D 场景任务（Tracking、VOS、Novel View）。 |
| **[57]** | **Colon‑X** | 大规模 **ColonVQA**（>1.1 M QA，76 病理指标）+ **ColonReason**（多模态推理数据），并提出 **ColonR1**（R1‑style 任务适配奖励）在少样本下实现 56.6% 总体准确率。 | - 多代理生成描述提升数据质量；<br>- 任务适配奖励缓解 reward collapse。 | 多中心结肠镜视频/图像。 |
| **[64]** | **BlackCAtt** | 提出 **最小因果像素集合** 用于 **黑盒攻击**，兼容任何检测器，显著降低 L0 距离 (0.987→0.072)。 | - 解释性强的因果像素集；<br>- 可作为 **元算法** 与其他攻击结合提升效果。 | COCO/COCO‑Panet 等标准检测基准。 |
| **[71]** | **HieroGlyphTranslator** | 完整三阶段管线（Contour / Detectron2 → Gardiner 码映射 → CNN 翻译）实现埃及象形文字 → 英文自动翻译，BLEU = 42.2。 | - 边缘检测 + 目标检测双路分割；<br>- CNN 直接学习码‑文字映射。 | Morris‑Franken、EgyptianTranslation 数据集。 |
| **[73]** | **Lean Unet** | 通过 **扁平通道层级**（不随分辨率翻倍）实现 30 倍参数压缩，仍保持医学分割水平。 | - 实验证明 “通道翻倍” 并非必要；<br>- 只保留对信息流至关重要的层。 | 多个 MRI/CT 数据集。 |
| **[84]** | **Beyond the Ground Truth** | 构建 **自适应频率掩码** 生成 **增强版 GT**（融合 SR 与原始 GT），用于真实感图像恢复的监督提升。 | - 频域 mask 学习图像‑频率混合；<br>- 输出轻量化 refine net。 | 多种真实退化恢复基准。 |
| **[90]** | **Value‑Guided Iterative Refinement (VIR) & DIQ‑H** | 建立 **DEGRADED IMAGE QUALITY → Hallucination (DIQ‑H)** 基准，评估 VLM 在连续视频流中的误差累积；VIR 通过 **价值引导的迭代** 自动生成高质量 GT，提升 VLM 从 72.2%→83.3%。 | - 细粒度失真、模糊、压缩噪声等组合；<br>- 引入价值一致性度量。 | 多模态 VLM 基准。 |
| **[112]** | **6 Fingers, 1 Kidney** | 收集 **自然对抗解剖**（稀有/异常解剖）影像，构建 **AdversarialAnatomyBench**，揭示 22 种 SOTA VLM 在罕见解剖上从 74% 直跌至 29%。 | - 对比实验表明模型对“典型”解剖的偏见；<br>- 评估直观但未能通过尺度或提示缓解。 | 多
