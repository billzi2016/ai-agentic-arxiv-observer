# 2024-06-26 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑26 cs.CV 每日研究动态报告  
**数据来源**：本日 arXiv cs.CV 第 1/1 部分（共 68 篇）论文的标题与摘要。  
**撰稿**：arXiv 学术舆情分析师（中文）

---

## 一、整体概览与热点方向  

| 序号 | 研究热点 | 关键关键词（出现频次） | 关联论文（代表） |
|------|----------|------------------------|-------------------|
| 1 | **3D 重建、渲染与高效 Gaussian Splatting** | 3D Gaussian, Splatting, 渲染, 动态, 大规模, 训练加速, 稀疏化 | 22 Real‑time Structure Flow、24 VDG、25 GS‑Octree、26 Trimming the Fat、55 MultiDiff、57 On Scaling Up 3D Gaussian Splatting、62 Dynamic Gaussian Marbles |
| 2 | **多模态大语言模型（MLLM）与视觉‑语言交互** | MLLM, foundation model, prompt, 视频‑语言, 时序定位, 跨模态, 视觉‑语言异常检测 | 14 Chrono、18 BiRD、22 MammothModa、23 Human‑Free Prompting for Vision‑Language Anomaly Detection、24 VDG、28 Guiding Video Prediction with Procedural Knowledge、31 ConStyle v2、34 CAS、36 EO Foundation Model Evaluation、56 MatchTime |
| 3 | **遥感、地球观测与数据高效利用** | remote sensing, change detection, synthetic data, domain adaptation, EO foundation, confidence assessment | 2 Changen2、19 SynRS3D、34 CAS、36 Evaluating and Benchmarking EO Foundation Models、15 CTS、41 XLD、44 DoubleTake |
| 4 | **医学影像、少样本/持续学习与高保真分割** | few‑shot, segmentation, prototype, continual learning, domain generalization, surgical phase, pathology SR | 6 SMG‑Learning、12 DSPNet、13 MFDNet、42 SDSeg、48 Few‑Shot Open‑Set Object Detection、52 Robust Surgical Phase Recognition、53 Denoising as Adaptation |
| 5 | **人体行为、交互与姿态/动作理解** | skeleton, action recognition, pedestrian trajectory, HOI, referring expression, sign language, video captioning | 3 Expressive Keypoints、8 MGNet、7 ScanFormer、38 Continuous Sign Language Recognition、60 GeoHOI、56 MatchTime、29 GUIDE |
| 6 | **异常检测与安全监控** | anomaly detection, pixel‑wise, view‑invariant, prompt‑optimization, synthetic anomalies | 4 Scene AD (ToyCity & OmniAD)、23 Human‑Free Prompting for Vision‑Language Anomaly Detection |
| 7 | **模型压缩、低资源部署与能效** | quantization, 1‑bit, spiking neural network, data‑efficient, few‑shot, pruning | 9 ViT‑1.58b、21 VIPriors 4、40 On Reducing Activity for Energy‑Efficient SNN、26 Trimming the Fat、31 ConStyle v2 |
| 8 | **其他创新**（图匹配、打印机指纹、太空组件检测等） | multi‑graph matching, inkjet printer classification, spacecraft component detection, deep‑fake attribution | 27 Unlocking the Potential of Operations Research for Multi‑Graph Matching、33 Generalized Deepfake Attribution、61 SpY、68 Classification of Inkjet Printers |

> **整体趋势**：① **大规模合成数据 + 自监督** 正在驱动遥感、医学、视频等领域的标签稀缺问题；② **Vision‑Language 基础模型** 正向 **任务无关**、**跨模态推理** 迈进；③ **3D Gaussian Splatting** 与 **Diffusion** 成为高质量渲染和新视角合成的主流技术；④ **低位量化 / 结构稀疏化** 继续向极致压缩，以满足边缘/实时部署需求。

---

## 二、热点方向深度解析  

### 1️⃣ 3D 重建、渲染与高效 Gaussian Splatting  
**共性挑战**：  
- **几何细节保留 vs. 计算/存储成本**：在强光、高光泽或大规模场景下，传统点云或 mesh 重建往往出现几何失真或渲染卡顿。  
- **动态场景的时空一致性**：单视角视频、动态物体的运动捕获对时序一致性要求极高。

**代表性工作 & 关键创新**  

| 编号 | 论文 | 任务/场景 | 创新点 | 实验/性能亮点 |
|------|------|-----------|--------|---------------|
| 22 | **Real‑time Structure Flow** | 结构流场（像素级 3D 速度）| 用 PDE 描述结构流演化；预测‑更新双阶段，兼容 RGB + 深度 | 600 Hz（512×512）实时，合成/真实驾驶序列验证 |
| 24 | **VDG: Vision‑Only Dynamic Gaussian** | 动态 Gaussian Splatting（仅 RGB）| 自监督视觉里程计 (VO) 融入 pose & depth 初始化；无需 SfM 预计算 | 对比新基准在速度、规模上领先 |
| 25 | **GS‑Octree** | 基于 Octree 的 3D Gaussian + SDF | 四阶段：Octree‑SDF → Gaussian 引导 → SDF 优化 → 再次 Gaussian 修剪 | 在强光下显著提升几何重建准确度 |
| 26 | **Trimming the Fat** | 3D Gaussian 剪枝 | 梯度驱动的迭代剪枝，最多删 75% Gaussians，压缩 50× | 仍保持或提升渲染 PSNR，推理速率↑至 600 FPS |
| 55 | **MultiDiff** | 单图多视点合成（Novel View Synthesis）| 以单目深度预测 + 视频‑Diffusion 为先验，统一生成多个视角 | 在 RealEstate10K、ScanNet 上实现更好几何一致性、推理时间降低 10 倍 |
| 57 | **On Scaling Up 3D Gaussian Splatting** | 大规模 3DGS 训练 | 分布式稀疏 All‑to‑All 通信（Grendel），支持 batch 训练 & 参数规模扩展 | 16 GPU、40 M Gaussians → PSNR 27.28（Rubble 数据集） |
| 62 | **Dynamic Gaussian Marbles** | 单目随手视频的动态 4D Gaussian | 使用各向同性 “marble” 及层次化 divide‑and‑conquer + 先验跟踪损失 | 在 Nvidia Dynamic Scenes、DyCheck iPhone 数据集上接近非 Gaussian 基线 |

**相互关系与差异**  
- 22、24、25、26、57 侧重 **渲染/几何**，聚焦 **实时性** 与 **几何精度**。  
- 55 将 **Diffusion** 与 **深度先验** 融合，突破纯 Gaussians 对未观测区域的概率建模缺陷。  
- 62 针对 **单目动态视频** 的稀疏约束，展示了 **模型简化 + 先验约束** 的有效性。  

**应用前景**：AR/VR 实时渲染、自动驾驶模拟、游戏场景快速原型、数字孪生等。

---

### 2️⃣ 多模态大语言模型（MLLM）与视觉‑语言交互  
**共性挑战**  
- **跨任务统一**：从视觉问答、视频检索到指令式生成，模型需兼容不同输入长度、分辨率、时间尺度。  
- **时序与空间定位**：视频任务尤其需要理解“何时何地”发生的事件。  
- **数据稀缺与零样本能力**：大多数视觉‑语言任务缺少标注——需要 **Foundation** 能力。

**代表性工作**  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 评测/效果 |
|------|------|----------|----------|-----------|
| 14 | **Chrono** | “时间蓝图”统一序列建模，与任意 Image‑Text 预训练模型兼容 | 仅在 **序列层** 添加时间位置信息；无需专门模块 | 在 Charades‑STA、QVHighlights、ActivityNet Captions、NExT‑GQA 上刷新 SOTA（zero‑shot & finetune） |
| 18 | **BiRD** | 首个 **Biomedical Refer‑and‑Ground** 多模态 LLM | 构建 **Med‑GRIT‑270k** 数据集（8 种医学模态 + 对话） + 多任务指令学习 | 在医学图像问答、标注任务上显著优于通用 MLLM |
| 22 | **MammothModa** | 通过 **Visual Attention Experts**、**Visual Merger Module**、双语大规模数据实现跨模态高分 | 扩展上下文窗口降低高分辨率输入 token 数；双语去除视觉幻觉 | 统一超越 LLaVA‑系列，兼容多模态基准 |
| 23 | **Human‑Free Prompting for Vision‑Language Anomaly Detection** | 完全自动 prompt 学习，无需人工标签 | OAGM 合成异常；MPTS 通过元梯度调节 Prompt；Locality‑Aware Attention 修正 ViT 局部特性 | 对比传统 prompt 方法提升像素级 F1 超 60% |
| 24 | **VDG**（同上） | 将 **Dynamic Gaussian** 与 **YOLO‑style** 视频‑语言两塔模型融合，形成专用 egocentric 基础模型 | 通过自监督 VO 与动态 Gaussian，提升 egocentric 视频表示 | 在 Ego4D、EPIC‑Kitchens 多任务上表现领先 |
| 28 | **Guiding Video Prediction with Explicit Procedural Knowledge** | 将 **过程知识** 编码进视频预测网络的计算图 | 通过潜在空间解
