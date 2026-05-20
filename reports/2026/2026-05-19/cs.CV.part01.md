# 2026-05-19 · cs.CV · Part 1/1

> 论文数：154 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑19 cs.CV 当日研究动态报告  

**全文基于 arXiv 当日 154 篇论文摘要撰写，全部采用中文表达，遵守“不造假、不推断”原则，专有名词、模型、数据集、方法名称均保留英文原文。**  

---  

## 一、热点方向概览  

| 方向 | 关键技术 / 研究点 | 代表性论文（编号） |
|------|-------------------|-------------------|
| 医疗影像压缩、去偏与多模态解释 | 量化、蒸馏、Age‑Confounding、功能网络先验、噪声负例抑制 | 1、6、10、24、27、30、31 |
| 视觉‑语言模型（VLM）在多模态理解、鲁棒性、跨模态对齐中的新进展 | 统一层级对齐基准、旋转对齐通道剪枝、事件相机融合、Meta‑RA、HAVEN、RE‑VLM、MetaRA | 2、4、5、14、18、22、25、34 |
| 大规模三维场景表示与渲染（3D Gaussian Splatting、NeRF、World‑Model） | 10×压缩、全局 OT 聚合、物理‑忠实视频生成、稀疏视觉世界模型、Sparse‑World‑Model、MMGS、PhyWorld、SWEET | 13、17、23、31、33、36、37、41、57 |
| 高效推理（Token/Channel/Key 剪枝、稀疏注意、低比特量化） | RotateK、DynaTok、Rotate‑K、SplitQ、Block‑Sparse Attention、SEATS | 4、15、45、91、65、102 |
| 生成模型（文本‑图像、视频、3D）质量提升与安全控制 | TextAlign、FlowErase‑RL、ABSS、SCDiff、SEGS、LIFT‑PLACE、StitchVM、AdaMaG | 16、70、40、44、85、68、78、106 |
| 大模型搜索、自动化结构化与开放式 NAS | LLM‑驱动结构化、FairNAD、Structuring Open‑Ended NAS | 8、9、10 |
| 新基准与数据集：森林测量、遥感、医学、视频、文档、施工安全、航空等 | SmartPhone Circular Plot、deadtrees、WV‑Benchmark、EgoCoT‑Bench、CutVerse、LPS、Aero‑Bench、Synth‑Seg 等 | 3、49、46、66、32、47、67、71 |
| 连续学习、迁移学习、少样本适配 | iGSP、PrAda、iGSP、Neural‑Architecture‑Search, … | 12、55、56、59, 69、71、72 |

> **整体趋势**：  
> 1. **跨模态大模型正向融合**（语言‑图像‑事件‑深度‑三维），在统一的层级对齐或显式的物理约束下提升推理鲁棒性。  
> 2. **模型压缩与高效推理并行发展**：量化、蒸馏与结构化剪枝相结合，同时在 KV‑Cache、Token、Channel 三个维度上寻找稀疏化空间。  
> 3. **物理‑忠实生成成为生成模型安全的核心**（PhyWorld、FlowErase‑RL、SEGS），通过对运动、光照、几何约束的显式约束，显著降低幻觉与偏差。  
> 4. **大规模基准与数据集持续拓展**，从森林测量到航空视频、从医学 X‑Ray 到卫星遥感，多模态任务的评测日趋细粒度、层级化。  

---  

## 二、代表性工作细分（按主题归类）  

### 1️⃣ 医疗影像与跨模态诊断  

| 编号 | 题目（核心） | 关键贡献 / 方法 | 任务 & 数据 | 主要实验结果 |
|------|--------------|----------------|------------|--------------|
| **1** | Quantized Machine Learning Models for Medical Imaging in Low‑Resource Healthcare Settings | 提出 **多策略压缩框架**：量化感知训练 + DenseNet‑101 → DenseNet‑32 知识蒸馏 + MobileNetV2 Float16 量化。 | 脑肿瘤 MRI 四分类（胶质瘤、脑膜瘤、垂体瘤、健康）。 | MobileNetV2 量化模型 **82.37%** 验证准确度 ≈ 全精度 **82.20%**，模型体积 **5.76 MB**（压缩 6.14×），无显著精度损失。 |
| **6** | Robust Mitigation of Age‑Dependent Confounding Effects via Sample‑Difficulty Decorrelation | 通过 **样本难度建模 + Huber 加权** 对年龄趋势进行去相关，提出 **Age Coverage Score** 动态调节 penalty。 | 两个放射学分类数据集（年龄/性别/种族不平衡）。 | 减少年龄相关的 TP / FP 差异，AUC 下降 < 0.01，面对更大年龄分布漂移依旧稳健。 |
| **10** | FPED: A Functional‑Network Prior‑Guided Mixture‑of‑Experts Framework for Interpretable Brain Decoding | 引入 **功能网络先验**，将不同功能脑网络建模为专家，使用自适应路由实现视觉语义重建。 | 视觉 fMRI → CLIP 潜空间映射 | 参数 **0.68 B**，在语义重建上与最先进模型持平；路由可解释性显示脑网络 ↔ 语义对应。 |
| **24** | Concept‑Guided Noisy Negative Suppression for Zero‑Shot Classification and Grounding of Chest X‑Ray Findings | 构建 **层级概念本体**（41 个临床概念），进行 **跨患者负样本重标记**（细粒度拆分、噪声过滤、硬负挖掘），并提出 **Concept‑Aware NCE** 损失。 | 多尺度零样本分类 & 定位（胸片） | 同类现有 SOTA 提升 2–4%（具体指标请见原文），显著降低噪声负样本带来的语义歧义。 |
| **27** | Neuron Incidence Redistribution for Fairness in Medical Image Classification | 发现 **Penultimate‑Layer 主导通道** 与人口属性共激活导致诊断偏差，提出 **Neuron Incidence Redistribution (NIR)** 正则化，降低通道偏向。 | HAM10000 皮肤癌、Harvard OCT‑RNFL (视网膜) | 年龄组 TPR 差距 **10.81% → 0.93%**，性别差距 **12.04% → 0.74%**；AUC 轻微提升 0.51%。 |
| **30** | KappaPlace: Learning Hyperspherical Uncertainty for Visual Place Recognition via Prototype‑Anchored Supervision | 通过 **vMF** 变量学习不确定度，使用 **Prototype‑Anchored** 监督学习高斯浓度作为不确定度指标。 | 5 大 VPR 基准 | Expected Calibration Error (ECE@K) 降低最高 50%，检索召回率保持或提升。 |
| **31** | Targeted Downstream‑Agnostic Attack | 在 **下游不可知**（downstream‑agnostic）场景下，提出 **“Threat Image”** 目标，引导生成针对性对抗扰动，使编码器输出与威胁图像特征相同。 | 10 种自监督特征提取器 + 3 个下游数据集 | 在 10%‑20% 的扰动约束下实现 90%+ 成功率，展示编码器在不依赖任务信息时的脆弱性。 |
| **34** | EventPrune: Cascaded Event‑Assisted Token Pruning for Efficient First‑Person Dynamic Spatial Reasoning | 利用 **事件相机** 的高频运动信息引导 **Token Pruning**（三阶段：事件触发抽样、运动显著性过滤、注意力融合）。 | 首人视角空间推理（新建 ESR‑Real 基准） | 80% Token 减少，准确率从 **37.62% → 36.31%**，推理速度提升 1.89×，计算量下降 52%。 |
| **36** | Are Watermarked Images Editable? SafeMark for Watermark‑Preserving Text‑Guided Image Editing | 将 **水印解码损失** 加入 Diffusion 编辑器的训练目标，保证编辑后仍能高位比特恢复水印。 | 多数据集、不同编辑方法、后期失真 | 水印位准率 > 95% 且编辑质量（FID、CLIP）几乎无下降，证明编辑与水印兼容。 |
| **41** | Replacement Learning: Training Neural Networks with Fewer Parameters | **Replace** 被删 Block 通过相邻层参数融合产生轻量算子，保持信息流连续性。 | CIFAR‑10/100、ImageNet、COCO、CityScapes 等多任务 | 参数、显存、训练时间均显著下降，保持或超过基准精度；兼容 INT8 / 深度可分离结构。 |
| **54** | UniRefiner: Teaching Pre‑trained ViTs to Self‑Dispose Dross via Contrastive Register | 将 **spurious token** 明确定义为 “位置‑语义不匹配”，提出 **Contrastive Register** 双目标学习，显式重分配噪声 token。 | ADE20K、COCO‑Stuff 等密集预测 | EVA‑CLIP‑8B Dice 提升 9.4%（51.9% → 61.3%），Zero‑shot 分割提升最高 22%。 |
| **55** | PrAda: Few‑Shot Visual Adaptation for Text‑Prompted Segmentation | 发现 **错误分类** 是少样本提示分割的主因，提出 **Prototype Adaptation**：学习像素‑Transformer 混合原型并与原始文本分割加权融合。 | 5 大分割基准（语义、实例、全景） | 在 1%‑5% 标注比例下提升 4‑8% mIoU，显著优于现有少样本适配方案。 |
| **63** | Physics‑in‑the‑Loop: A Hybrid Agentic Architecture for Validated CAD Engineering Design | 将 **知识库工程工具**（结构分析、负载计算）嵌入 LLM 规划回路，实现 **闭环物理验证**。 | 合成 CAD 任务基准 | 结构复杂度提升 4.2，编译成功率提升 3.5%。 |
| **71** | Real‑World On‑Vehicle Evaluation of Embedding‑Based Anomaly Detection | 基于 **Vision‑Transformer embedding** 与 **单张参考图** 的最近邻异常检测，直接在车上运行。 | Road Anomaly、真实车载场景 | 以轻量实现实时检测，AUC 与基准相当，验证了简单 embedding‑based 方法的实用性。 |
| **84** | Eyes on VLM: Benchmarking Gaze Following and Social Gaze Prediction in Vision Language Models | 评估 **VLM** 在 **凝视跟踪** 与 **社交凝视** 两任务上的表现（0‑shot 与微调）。 | 多数据集（GazeFollow、SocialGaze） | 现有 VLM 在凝视定位上明显落后视觉模型，微调仍不足 20% mAP 提升。 |
| **111** | PixVerve: Advancing Native UHR Image Generation to 100 MP with a Large‑Scale High‑Quality Dataset | 构建 **PixVerve‑95K**（≥ 100 M 像素、7 维标注）并探索 **三种训练方案**，实现原生 100 MP 生成。 | 1K‑2K 常规分辨率基准 + 100 MP 评估 | 在细节保持、语义一致性上领先现有 2 K 方法，评估协议兼容 Human‑LLM 评估。 |
| **124** | WildRoadBench: A Wild Aerial Road‑Damage Grounding Benchmark for Vision‑Language Models and Autonomous Agents | 同时提供 **VLM 直接定位** 与 **Agent 自主搜索** 两条路径的基准。 | UAV 航拍路面破损（AP_50） | 最高闭源模型仍有 50%+ 漏检，Open‑source 远远落后；Agent 受限于预算也未能赶上 VLM。 |
| **147** | NeuroQA: A Large‑Scale Image‑Grounded Benchmark for 3D Brain MRI Understanding | 56 953 条 QA，覆盖 5 临床领域，提供 **3‑Plane 观看器** 与 **图像‑必要性** 检验。 | 12 977
