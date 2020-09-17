# 2020-09-16 · cs.CV · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑09‑16 Computer Vision（cs.CV）每日研究动态报告**  
（共 40 篇论文，约 3400 字，信息密度高，兼顾非专业读者的理解）

---

## 1. 本日热点方向概览  

| 序号 | 方向 | 关键技术/概念 | 代表性论文（编号） |
|------|------|---------------|-------------------|
| A | **极致轻量化与边缘 AI** | Network Candidate Search、EfficientNet‑eLite、Tiny Object Detection Challenge、Pooling 进化 | 1、15、11 |
| B | **二次信息（Seed）可信度与自适应采样** | Seed rejection、DAER、噪声种子判别 | 2 |
| C | **多标签/多模态活动理解与 egocentric 场景** | Activity‑specific 特征、知识驱动自监督、饮食行为发现、音乐‑舞蹈合成 | 3、9、28、27 |
| D | **手写脚本识别与跨语言 OCR** | Chain Code Histogram、DFT、Gabor‑wavelet、Quad‑tree | 4、5 |
| E | **检索、哈希与跨域适应** | Weakly‑supervised Online Hashing、Domain‑invariant SIM、相似度数据挖掘、视觉定位 | 6、20、21、30、31 |
| F | **文本/场景文字的字体无关特征** | Font‑embedding、Attention‑guided glyph 生成 | 7 |
| G | **零样本学习与生成式对抗** | 信息瓶颈 (IB)、双向嵌入、Style‑Latent GAN | 8、19、32 |
| H | **视频/图像中的时空一致性建模** | ConvLSTM‑Residual (Deepfake)、Parallax‑Attention、GOCor、Dual‑semantic fusion、Layered Neural Rendering | 10、13、34、40、36 |
| I | **人物再识别的上下文/多分辨率注意力** | Contextual Mutual Boosting、Hybrid‑Attention、Mask Generator | 12、18 |
| J | **医学/三维分割的 NAS 与不确定性** | UXNet、层次化脑区划分、Uncertainty 分支 | 14、22 |
| K | **公平性、偏差消除与评测指标** | CogTree、FairFace Challenge、HOTA | 16、37、33 |
| L | **人脸防伪、化妆迁移与压缩** | Deep RL‑FAS、SLGAN、协同蒸馏+Kernel‑Decomposition、Multi‑Exemplar 超分辨 | 17、19、24、35 |
| M | **其它创新** | 细粒度脚本‑块级识别、食物行为发现、RGB‑based机器人可通行性估计、感知时间提示的无监督多模态元学习、图形形态学骨架化、视觉定位的Grad‑SAM | 4、5、21、38、39、30 |

> **总体趋势**：① **轻量化**仍是硬件受限场景的核心驱动力；② **二次信息可信度**和 **开放域推理**（seed rejection、Zero‑Supervision）逐步渗透到视频追踪、动作识别等任务；③ **跨域/跨模态适应**（domain‑invariant, unsupervised meta‑learning）与 **自监督** 结合，解决标注稀缺问题；④ **公平性与偏差**评估体系（CogTree、FairFace）进入主流；⑤ **注意力/匹配模块的结构创新**（Parallax‑Attention、GOCor、Hybrid‑Attention）提升时空关联建模能力；⑥ **生成式模型**不再局限于图像合成，开始服务于 **风格迁移、化妆、动作合成** 等高层语义任务。

---

## 2. 代表性工作细分

### 2.1 极致轻量化与边缘 AI  

| 论文 | 主要贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[1] EfficientNet‑eLite** | 提出 **Network Candidate Search (NCS)**：通过概念分组与淘汰赛在 **width / depth / resolution** 多维度上系统探索 EfficientNet‑B0 的轻量化子族。 | 1. NCS 能够在 **任意网络结构** 上通用；2. 生成两条子族：**EfficientNet‑eLite**（极致轻量）和 **EfficientNet‑HF**（ASIC‑友好，硬件友好层结构）。 | 在 ImageNet 上， **eLite‑S** 参数比最优 MnasNet 少 1.46×，精度提升 0.56%。代码已开源。 |
| **[15] Tiny Object Detection Challenge** | 首次组织 **TinyObject**（TinyPerson）挑战，聚焦 **极小目标**（尤其是 tiny person）检测。 | 提供 36 支队伍的公开提交，列出 **TOP‑3** 方法的网络结构、特征金字塔设计、采样策略等。 | 数据集 1610 张图、72651 框已公开，推动小目标检测基准的形成。 |
| **[11] Pooling Methods Review** | 系统回顾 **Pooling** 的经典与最新变体（Max, Avg, Stochastic, Mixed, Learnable 等），并对 **参数削减 vs 表示保留** 之间的权衡进行理论分析。 | 通过大量实验对比不同池化在 ImageNet、COCO 上的影响，为轻量网络 **设计池化策略** 提供依据。 | 为 **EfficientNet‑eLite**、**TinyDet** 等提供池化层选择的参考。 |

**共性**：均聚焦 **降低 FLOPs 与参数** 同时 **保持精度**，通过 **搜索/挑战/理论评估** 三种不同路径。  
**差异**：NCS 强调 **多维度缩放** 与 **硬件适配**（ASIC），挑战赛侧重 **数据与评价体系**，综述则为 **方法学层面的指导**。

---

### 2.2 二次信息（Seed）可信度与自适应采样  

| 论文 | 主要贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[2] Ground‑truth or DAER** | 首次正式提出 **seed rejection** 任务：判断提供的 “seed” 是否应被丢弃，以免导致下游性能下降。 | 1. 给出 **形式化定义**（基于期望性能退化）；2. 设计 **两阶段训练**：误差因果分析 + 对噪声种子的鲁棒响应；3. 提出 **DAER (Difference between Actual and Expected Risk)** 评估指标。 | 在 **viewpoint estimation** 与 **fine‑grained classification** 两个种子依赖任务上，种子审核量下降 **>23%**，性能保持或提升。 |

**趋势**：随着视觉系统越来越依赖 **外部提示**（追踪框、关键点等），对 **提示质量的自动评估** 成为提升系统鲁棒性的关键。后续可与 **自监督 seed generation** 结合，形成闭环。

---

### 2.3 多标签/多模态活动理解与 egocentric 场景  

| 论文 | 任务 | 核心创新 | 实验 |
|------|------|----------|------|
| **[3] Multi‑Label Activity Recognition** | 视频中 **多活动** 同时出现（如 Charades） | 为每个活动学习 **独立特征描述子** + **活动间相关性**（图结构），模块化可接入任意基网络。 | 在四大多标签数据集上 **显著超越** SOTA。 |
| **[9] Knowledge Guided Learning** | **Egocentric** 动作识别（GTEA Gaze、GTEA Gaze+）在 **开放域、零监督** 条件下 | 基于 **Grenander Pattern Theory** 将 **注意力** 与 **常识知识** 融合，实现 **自监督新动作发现**；提出 **Zero‑Supervision** 训练框架。 | 在两数据集上 **与最优基线持平**，在未见动作上仍保持较好检测。 |
| **[28] Eating Habits Discovery** | **无监督** 从 **egocentric photo‑stream** 中发现饮食行为模式 | 使用 **Dynamic‑Time‑Warping** 度量日常相似度 + **Isolation Forest** 检测异常饮食日；在 **food‑related分类** 上取得 70% Acc、63% F1。 | 结合 **时间序列聚类** 与 **异常检测**，为健康监测提供新思路。 |
| **[27] ChoreoNet** | **Music‑to‑Dance** 合成 | 两阶段：① **CAU（Choreographic Action Unit）** 预测模型，将音乐映射到 **舞蹈单元** 序列；② **空间‑时间补全** 模型将 CAU 转为连续动作。 | 在自建数据集上 CAU‑BLEU=0.622，用户评价 1.59（人类优于基线）。 |

**共性**：均**突破单标签假设**，通过 **结构化活动单元（Activity-specific/CAU）** 或 **知识图谱** 来捕捉 **多活动交互** 与 **跨模态关联**。  
**亮点**：  
- **[3]** 将 **活动特征独立化**，并显式学习 **活动相关性图**；  
- **[9]** 引入 **Pattern Theory** 与 **commonsense**，实现 **零标注新动作发现**；  
- **[28]** 将 **时间序列相似性** 与 **异常检测** 结合，关注 **行为健康**；  
- **[27]** 使用 **两步编排** 模仿人类编舞流程，提升合成自然度。

---

### 2.4 手写脚本识别与跨语言 OCR  

| 论文 | 目标 | 特征/方法 | 结果 |
|------|------|-----------|------|
| **[4] Handwritten Script Identification** | 文本行级 **手写脚本** 识别（7 印度官方脚本 + Roman） | **Chain Code Histogram (CCH)** + **Discrete Fourier Transform (DFT)** 组合特征 → **SVM** 分类。 | 800 行样本，**95.14%** 平均识别率。 |
| **[5] Quad‑Tree Script Identification** | 块级 **手写脚本** 识别（11 官方脚本） | **Gabor 小波** 提取方向能量 & 熵 → **Quad‑tree** 分块；六种分类器实验，最佳 **MLP** 达 **96.86%**（3‑fold CV）。 | 强调 **纹理方向信息** 与 **层次分割** 的协同效应。 |

**共性**：均采用 **手工特征**（CCH、DFT、Gabor） + 经典分类器，突出 **对低资源、少样本场景的可解释性**。  
**差异**：① **[4]** 侧重 **线级** 连续特征，适用于文本行识别；② **[5]** 引入 **Quad‑tree** 进行 **块级局部化**，对噪声更鲁棒并提升了多脚本的辨识度。

---

### 2.5 检索、哈希与跨域适应  

| 编号 | 任务 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **[6] Weakly‑Supervised Online Hashing (WOH)** | **流式社交图像** 检索 | 1. 利用 **标签语义** 进行弱监督；2. **离散在线优化** 保证实时性。 | 在两大真实流数据集上优于 5+ 现有哈希基线。 |
| **[20] Similarity‑based Data Mining for Sonar ATR** | **声纳目标识别** 在线域适应 | 基于 **视觉相似度** 的 **样本挑选** 替代硬负采样，提升在线微调效率。 | 多种仿真环境下显著提升收敛速度与精度。 |
| **[21] Domain Adaptation for Robot Traversability** | **RGB‑基可通行性估计** | ① **Gradient‑reversal** 的无监督域自适应；② **Safety‑Preserving Loss** 强化对碰撞错误的惩罚。 | 在未见场景中保持高通过率，安全性指标优于普通域自适应。 |
| **[30] DISAM (Domain‑Invariant Similarity Activation Map)** | **基于检索的长期视觉定位** | 1. 多域图像翻译产生 **domain‑invariant 特征**；2. **Grad‑SAM** 损失提升局部匹配细度；3. **Adaptive Triplet** 进行自监督对比学习。 | 在 CMU‑Seasons、Robot
