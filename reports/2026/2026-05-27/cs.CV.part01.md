# 2026-05-27 · cs.CV · Part 1/1

> 论文数：103 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑27 计算机视觉（cs.CV）每日研究动态报告**  

**概览**  
本日共收录 103 篇 cs.CV 论文，涉及 **多模态大模型适配与安全、参数高效微调、联邦学习与视觉‑语言模型、Egocentric 视频理解、生成式视频与动画、三维几何与姿态重建、医学多模态指令数据、扩散模型可解释性与公平性、城市交通感知、低资源自监督学习、强化学习驱动的细粒度视觉推理** 等多个热点方向。下面按照主题进行归纳，并逐篇给出核心贡献、技术要点、实验场景与评测结果，力求让非专业读者也能把握每篇工作的实质意义。  

---

## Ⅰ. 多模态大模型适配、鲁棒性与公平性（热点方向）

### 1. 代表性工作与共性趋势
| 方向 | 关键技术 | 代表论文 |
|------|----------|----------|
| **视觉‑语言模型（VLM）跨模态/跨任务适配** | 多塔多模态知识图谱、文本‑视觉对齐层、Prompt‑路由、结构化模态融合 | [1]、[6]、[9]、[12]、[16]、[20]、[21] |
| **安全防御与对抗鲁棒** | 跨模态扰动抑制、结构引导中和、图像‑工具安全向量 | [15]、[16]、[28]、[42] |
| **公平性与偏差消除** | 指导尺度公平约束、价值（value）层偏差校正、训练数据安全过滤 | [28]、[38]、[42]、[67] |

> **共性**：大多数工作以 **“保持大模型语义能力的同时降低计算/标注成本”** 为目标，采用 **轻量化插件（plug‑and‑play）**、**结构化知识图** 或 **自监督预训练** 进行适配；在安全/公平性方面，则倾向于 **不改变原模型权重**、**在推理阶段插入校正或约束**。

### 2. 逐篇核心贡献

| 编号 | 题目 | 贡献要点 | 任务/场景 | 实验/结果 |
|------|------|----------|-----------|----------|
| **[1]** | *CuriosAI Submission to the CASTLE Challenge at EgoVis 2026* | 两套方法：<br>① **SVA**（Search‑Verify‑Answer）三阶段管线，利用 **多模态时间线、说话人分离的转录、VLM‑Caption Ensemble**，并通过四条 **anti‑confabulation** 规则过滤错误；② **TMKG**（Temporal‑Multimodal‑Knowledge‑Graph）构建 **时间‑多模态知识图**，单一 VLM 回答。 | 185 条多选题的 **egocentric video QA**（600+ 小时同步多视角） | SVA 在排行榜上取得 **0.50** 的准确率（最高），TMKG 为 **0.35**。 |
| **[6]** | *Reflective Dialogue between Teacher and Solver Agents for Video Question Answering* | **Reflective Dialogue (RD)**：Teacher 对每个 support QA 提问并反馈正确性；Solver 给出答案并提供 **视觉 grounding 解释（reflection）**；对话历史在推理时作为 **上下文注入**。| EgoCross 基准的 **跨域视频 Q&A** | 在 EgoCross Challenge Open‑source Track 中获得 **第 3 名**，显著超越零 shot 与传统 in‑context learning。 |
| **[9]** | *Towards Unified Vision‑Language Models with Incomplete Multi‑Modal Inputs* | 首次提出 **统一的 incomplete VLM**，在训练时显式加入 **缺失模态噪声**，在推理时可自动适配 **仅文本、仅图像或两者缺失** 的输入。| 多模态推理、跨任务 VLM | 将该模块作为 plug‑and‑play 加入任意 VLM，7 个下游任务平均提升 **4.2%**（F1）以上。 |
| **[12]** | *Rethinking Video‑Language Model from the Language Input Perspective* | 生成 **positive / negative 文本**，采用 **属性‑驱动文本推理**；引入 **self‑weighted loss** 让视频对文本进行交叉约束。| 视频文本检索、跨模态对齐 | 在 6 大 VLM 基准上 **平均提升 2.7%**，尤其在模板变化大的情况下提升显著。 |
| **[15]** | *Structure‑Induced Guided Neutralization (SIGN)* | 利用 **先验结构提取** 与 **动态导向中和** 两阶段：① 对图像提取边缘/结构特征；② 通过 **dynamic guided neutralization** 抑制对抗扰动，仅改动 **0.5%** 像素，耗时 **0.16 s**。| LVLM 对抗防御 | 防御成功率 **>87%**，对正常任务几乎无影响（Top‑1 下降 <0.3%）。 |
| **[16]** | *When Think‑with‑Image Meets Safety* | 系统性比较四类 **think‑with‑image** 推理流程，发现 **显式图像‑tool 交互** 能将 **jailbreak 成功率** 降低约 **30%**。提出 **image‑tool safety vector** 框架，解释图像‑tool 调用在隐藏层上产生的 **安全方向位移**。| 多模态安全性评估 | 在 5 大 VLM 上均验证下降趋势，图像‑tool 交互的 **ASR**（攻破率）最低。 |
| **[28]** | *StayFair: Ensuring Group Fairness in Diffusion Models Across Guidance Scales* | 将 **bias** 分为 **model bias** 与 **guidance bias**，提出 **fair guidance**：① 分类器指导时统一 **output distribution**；② classifier‑free 时对 **null embedding** 加 **prompt‑dependent offset**。| 文本‑到‑图像生成公平性 | 在多种数据集（class‑conditional、text‑to‑image）上 **保持图像质量**（FID 差异 <0.2）且 **公平度**（demographic parity）在 **全尺度** 均保持。 |
| **[38]** | *No Safe Dose: How Training Data Drives Unsafe Image Generation* | 通过 **严格控制数据中不安全图像比例**（0%‑9.6%）进行大规模实验，发现 **比例** 而非 **绝对数量** 决定不安全率；即使 0% 数据仍有 **16.6%** 基线不安全，来源于 **文本编码器**。| 文本‑图像生成安全性 | 使用 **SafeCLIP** 可把基线降至 **9.6%**，且 **FID、CLIPScore、ImageReward** 不受影响。 |
| **[42]** | *DebFilter: Eradicating Biases Stashed in Value* | 只在 **cross‑attention 的 value** 部分加入 **固定偏置**，把 **bias‑embedding slice** 向 **unbiased 方向** 移动，实现 **无训练、无数据** 的 **推理时 bias 消除**。| 文本‑图像生成偏差校正 | 在 5 大公开偏差测评基准上 **F1/IoU** 提升 **11‑12%**，且生成质量基本不变。 |
| **[67]** | *BiasEdit: A Training‑Free Bias‑Detect‑and‑Edit Framework for Learning Fair Visual Classifiers* | 全流程 **bias 检测 → 文本‑指导图像编辑 → 重构数据**，不需要已知 bias 属性；利用 **vision‑language 大模型** 生成 **bias‑conflict** 样本。| 图像分类公平性 | 在 3 大公开数据集上实现 **SOTA** 去偏，尤其在极端不平衡场景（bias‑aligned 90%）仍保持 **>80%** 准确率。 |

> **趋势**：**“安全/公平/鲁棒性 → 推理时轻量化校正”** 正在成为主流，未来可能出现统一的 **多功能插件框架**（如 SIGMA、SIGN 组合），兼容 VLM、LVLM 与 Diffusion 系列模型。

---

## Ⅱ. 参数高效微调与视觉基础模型（PEFT）  

### 1. 共同技术点
- **Scale‑Integrated Global Modulation（SIGMA）**：二级 **scale‑adaptive 融合** + **语义调制**，仅需 **1.72%** 参数即可在密集预测任务上匹配全微调。  
- **结构‑分层抽取 + 语义对齐**（如 **SIGMA**、**Scale‑Integrated Global Modulation Adapter**）让 **视觉基础模型** 在 **分割、检测、深度估计** 等任务上快速适配。  
- **微调碎片化**（如 **FedDTL** 的 encoder 解耦）针对 **VLM** 进行 **跨模态对齐**，兼顾 **全局适配** 与 **局部专化**。

### 2. 逐篇摘要

| 编号 | 题目 | 核心方法 | 适配任务 | 关键实验 |
|------|------|----------|----------|----------|
| **[8]** | *SIGMA: Bridging Structural and Distributional Gaps for Vision Foundation Model Adaptation* | 两模块：① **scale‑adaptive fusion**（解决结构差距），② **semantic modulation**（全局特征对齐）。| Dense prediction（Segmentation、Depth、Detection）| 在 Swin‑V2、Swin‑Transformer、ViT‑G 等 4 种 VFM 上 achieving **+1.5%~+3.2%** mIoU over SOTA PEFT。 |
| **[10]** | *Decoupled Training with Local Reinforcement Fine‑Tuning in Federated Learning* | **FedDTL**：图像与文本 encoder **解耦**，服务器端做 **模态对齐**；本地 **两阶段 fine‑tuning**（监督 + RL）。| FL + VLM downstream tasks（few‑shot / full‑data）| 在 label‑skew 与 feature‑shift 两大常见 FL 场景上 **Avg. accuracy ↑ 4.7%**，并显著降低 **局部过拟合**。 |
| **[22]** | *Bridging the Generalization Gap in Adverse Weather Segmentation* | **训练食谱**（domain‑adaptive fine‑tune、multi‑source mixing、scene‑balanced sampling、synthetic degradation）而非模型放大。| 多天气（blur, dark, snow, haze, glare）下的 **语义分割** | 在 UG2+ Test set 获得 **59.9% mIoU**，验证‑test 差距仅 **6.5**，显著低于更大模型（差距~16）。 |
| **[24]** | *Automated Estimation of Impact Time, Impact Location, and Shuttlecock Speed in Badminton Smashes Using Event Cameras* | 利用 **事件相机** 双目同步捕获，通过 **事件率统计**
