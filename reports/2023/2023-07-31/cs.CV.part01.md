# 2023-07-31 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑31 计算机视觉（cs.CV）每日研究动态报告**  
（共 62 篇论文，全文基于摘要原文，无任何捏造）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 方向 | 涉及论文（题目/序号） |
|------|------|------------------------|
| 1 | **对抗鲁棒性与安全防御** | ① Benchmarking and Analyzing Robust Point Cloud Recognition (1)  \|  ⑦ RCS‑YOLO (7) \|  ⑫ Detecting OOD Objects Using Neuron Activation Patterns (12) \|  ⑧ DDG‑Net (8) \|  ⑥ HiREN (6) \|  ⑩ DRAW (10) \|  ④⁰ Universal Adversarial Defense in Remote Sensing (47) \|  ⑭⁸ BAGM (16) |
| 2 | **大语言模型（LLM）+ 多模态推理** | ② AntGPT (2) \|  ⑤ Bridge‑Architectures (5) \|  ②⁰ Transferable Decoding with Visual Entities (20) \|  ①⁶ MovieChat (15) \|  ③⁰ UniVTG (37) \|  ③¹ LLaVA 零样本实验 (5) |
| 3 | **3D/多模态感知与融合** | ④ JOTR (4) \|  ①⁹ MRA‑GNN (9) \|  ②¹ EchoFusion (21) \|  ③⁰ FULLER (30) \|  ⑦ RCS‑YOLO (7) \|  ⑧ DDG‑Net (8) \|  ①⁸ MRA‑GNN (9) \|  ③⁶ Adaptive Radar‑Fusion |
| 4 | **扩散（Diffusion）与生成模型** | ③ MobileVidFactory (3) \|  ３⁵ DiffPose (35) \|  ５⁰ Disruptive Autoencoders (50) \|  ５⁶ DAVIS (53) \|  １６ BAGM (16) \|  ４⁶ SAMFlow (28) |
| 5 | **长时视频理解 & 视频‑语言** | ①⁶ MovieChat (15) \|  ③⁷ UniVTG (37) \|  ２⁸ SAMFlow (28) \|  ４³ DPMix (43) \|  ４⁴ VQT (44) |
| 6 | **医学影像专用方法** | ３³ Conditional Latent Optimization for Sparse‑View CT (33) \|  ３⁶ Latent Density Segmentation (36) \|  ３⁴ Guiding Image Captioning (34)（医学影像） \|  ３⁸ Domain Adaptation for Medical Image Segmentation (32) \|  ５⁰ Disruptive Autoencoders (50) |
| 7 | **自监督/表征学习与鲁棒性** | １１ Subspace Distillation (11) \|  ５⁹ CDUL (31) \|  ５⁸ VG‑SSL (52) \|  ５⁹ Stochastic Positional Embeddings (59) \|  ６⁰ Self‑Supervised Robustness (60) |
| 8 | **轻量/高效网络** | ⑦ RCS‑YOLO (7) \|  ４⁰ YOLOD (40) \|  ４¹ SRPose (41) \|  １９ Select2Col (19) \|  ４⁸ 低精度 Adapter (48) |
| 9 | **数据稀缺/小样本合成** | ４⁹ Image Synthesis under Limited Data (49) \|  ５０ Disruptive Autoencoders (50) \|  ４⁵ Random Sub‑Samples for Self‑Supervised Denoising (45) |
| 10| **应用驱动的视觉任务** | ２² Malnutrition Monitoring (39) \|  ４⁰ Artificial‑Leather Defect Detection (40) \|  ４⁶ Glow Removal (42) \|  ４⁸ Multi‑Spectral Stitching (38) \|  ４⁷ Smart‑Malnutrition (39) \|  ６¹ Surgical Gesture Segmentation (61) \|  ６² Cataract Instrument Classification (62) |

> **总体趋势**：  
> 1. **安全防御**继续分化：从 3D 点云、医学影像、遥感到通用图像，都出现了“利用已有模型或生成模型进行防御/检测”的方案；  
> 2. **LLM 与跨模态**进入视频与动作预测的核心阶段，尤其是 AntGPT 和 MovieChat 将 LLM 的先验知识直接注入时序预测任务；  
> 3. **扩散模型**不再局限于图像生成，已扩展至视频生成、姿态估计、音视频分离等；  
> 4. **自监督 / 表征学习**在噪声、分布漂移、低精度量化等真实部署场景中被系统性评估；  
> 5. **多模态融合**（Radar‑Vision、点云‑Depth、视觉‑语言）通过图神经网络或特征对齐实现了明显的性能提升；  
> 6. **轻量化 & 实时化**在医疗、工业检测等高时效需求场景持续涌现。

---

## Ⅱ. 代表性工作详解  

### 1. 对抗鲁棒性与安全防御  

| 论文 | 核心贡献 | 方法亮点 | 关键实验/数据集 |
|------|----------|----------|------------------|
| **① Benchmarking and Analyzing Robust Point Cloud Recognition** | 建立了首个 **点云对抗鲁棒性基准**，系统评估防御与攻击的交互；提出 **“Bag of Tricks”** 的组合以及 **混合对抗训练**，在多种攻击上实现 **83.45%** 平均准确率。 | 1）系统化收录 **添加 / 位移 / 删除** 三类点云攻击 2）通过 **数据增强** + 多种防御技巧（如噪声平滑、随机采样）构建强防御框架 3）开源代码库。 | PointCloud‑Attack Benchmark（GitHub） |
| **⑦ RCS‑YOLO** | 在脑肿瘤检测任务上，将 **Re‑parameterized Convolution + Channel Shuffle** 融入 YOLO，提出 **RCS‑OSA** 结构，实现 **1%** 精度提升并将 **FPS 提升 60%**（114.8 FPS）。 | 1）特征级别 **RCS** 与 **One‑Shot Aggregation** 兼顾信息丰富与计算效率；2）在 Br35H 脑肿瘤数据集上超越 YOLOv6/v7/v8。 | Br35H 脑肿瘤数据集 |
| **⑫ Detecting Out‑of‑Distribution Objects Using Neuron Activation Patterns (NAPTRON)** | 首次针对 **目标检测** 场景提出 **Neuron Activation Patterns** 进行 OOD 检测，构建 **最大规模公开基准**（3 种检测器 × 2 种 OOD 场景）。 | 通过 **神经元激活模式** 捕捉分布外特征，无需修改检测网络；保持 ID 性能。 | COCO‑based 目标检测模型 |
| **⑧ DDG‑Net** | 引入 **Discriminability‑Driven Graph Network**，在 Weakly‑Supervised Temporal Action Localization 中显式建模 **模糊片段** 与 **判别片段** 的图连接，利用 **特征一致性损失** 防止特征同化。 | 1）图结构抑制 **模糊信息传播** 2）在 **THUMOS14** 与 **ActivityNet1.2** 上创下 SOTA。 |
| **⑥ HiREN** | 通过 **HR 质量增强分支** 与 **质量估计模块** 提升 **Scene‑Text Image Super‑Resolution**（STISR）监督质量；使用 **文本识别器反馈** 进行弱监督。 | 1）双支路（LR 恢复 + HQ 生成） 2）**核‑引导增强网络** 处理多样退化；3）质量估计对错误监督进行加权。 | TextZoom 数据集 |
| **⑩ DRAW** | 将 **不可见水印** 嵌入相机原始 **RAW**，通过轻量 **Multi‑frequency Partial Fusion Network (MPF‑Net)** 实现对抗图像篡改的源端防御；可在任意 ISP 流程后保持防护并定位伪造区域。 | 1）频域特征学习 2）部分特征融合降低计算；3）与 **RAISE / FiveK / SIDD** RAW 数据集实验验证。 |
| **④⁰ Universal Adversarial Defense in Remote Sensing (UAD‑RS)** | 利用 **预训练扩散模型** 进行 **通用对抗净化**：先注入高斯噪声再用扩散模型去噪，配合 **Adaptive Noise Level Selection (ANLS)** 通过 **Frechet‑Inception Distance** 自动挑选最佳噪声水平。 | 单一扩散模型即可防御七类常见对抗扰动；在 **scene classification** 与 **semantic segmentation** 的四个异构遥感数据集上超越所有 SOTA 防御。 |
| **⑭ BAGM** | 首个针对 **文本‑到‑图像生成模型** 的 **后门攻击** 框架，分三层 **surface / shallow / deep** 攻击，分别在 **Tokenizer / LLM / Diffusion** 阶段植入隐藏触发器；提供 **量化指标** 评估后门有效性。 | 在 **Stable Diffusion、DALL·E‑2、Imagen** 等模型上实现 5 倍以上的目标偏向；发布 **Marketable‑Foods** 数据集。 |
| **⑥ Transferable Attack for Semantic Segmentation** | 研究 **语义分割** 攻击的 **迁移性**，提出 **数据增强 + 平移不变特征** 与 **稳定优化** 两大要素；实现 **ensemble attack** 在多模型间的高转移率。 | 代码公开于 GitHub，提供多模型对比实验。 |

> **趋势解读**：防御手段正从“单模型微调”转向 **跨模态、数据驱动、生成模型结合** 的全链路方案；评估基准也逐渐向 **更真实的应用场景（如遥感、医疗 RAW、3D 点云）** 迁移。

---

### 2. 大语言模型（LLM）+ 多模态推理  

| 论文 | 任务 | 核心思路 | 创新点 | 实验/数据集 |
|------|------|----------|--------|--------------|
| **② AntGPT** | **长时动作预测（LTA）** | 将 **Large Language Models (LLM)** 视为 **“过程先验”**，两阶段：① 识别已执行动作；② 用 LLM 通过 **conditioned generation** 或 **chain‑of‑thought** 推理长远目标并规划。 | - Bottom‑up **autoregressive** 与 top‑down **goal inference** 双视角  <br> - 通过 LLM 的 **procedure 文本** 预训练知识提升预测 | Ego4D‑LTA v1/v2、EPIC‑Kitchens‑55、EGTEA GAZE+ |
| **⑤ Bridge‑Architectures** | **复杂视觉推理（NLVR2）** | 将 **图像嵌入 → 文本空间** 的 “桥梁” 结构与 **LLM** 生成式能力相结合，尝试在 **对象层级特征** 上细粒度推理。 | - 加入 **object‑level features**（实验表明无显著提升） <br> - 强调 **多模态预训练** 对细粒度推理的重要性 | NLVR2、LLaVA 零样本实验 |
| **②⁰ Transferable Decoding with Visual Entities (ViECap)** | **零样本图像描述** | 在 **LLM** 解码阶段注入 **entity‑aware hard prompts**，强制注意图像中出现的 **视觉实体**，显著抑制 **object hallucination**。 | - **硬提示** 与 **实体感知** 的结合  <br> - 在 **跨域**（in‑domain → out‑of‑domain）场景保持性能 | COCO、Flickr30K 等跨域评估 |
| **⑮ MovieChat** | **长视频理解** | 受 **Atkinson‑Shiffrin 记忆模型** 启发，用 **Transformer token** 充当记忆单元，配合专属 **稀疏记忆机制**，实现对 **千帧级别** 长视频的高效推理。 | - 从 **密集 token → 稀疏记忆** 的降维设计 <br> - 发布 **MovieChat‑1K** 基准（1 K 长视频、14 K 标注） | 在 **MovieChat‑1K** 上达 SOTA |
| **③⁶ UniVTG** | **统一视频‑语言时间定位** | 将 **Moment Retrieval / Highlight Detection / Video Summarization** 的标签统一为 **时序定位**，利用 **伪标签生成** 与 **通用 grounding 模型** 同时完成多任务。 | - 统一标签体系 <br> - 大规模 **伪监督** + **零样本预训练** | QVHighlights、Charades‑STA、TACoS、Ego4D、YouTube Highlights、TVSum、QF
