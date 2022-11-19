# 2022-11-18 · cs.CV · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑18 计算机视觉（cs.CV）每日研究动态报告**  
（共 50 篇论文，按研究主题归类并逐篇概述核心贡献）

---

## 一、热点方向概览

| 序号 | 热点方向 | 主要研究议题 | 关键技术/模型 |
|------|----------|---------------|----------------|
| 1 | **恶劣天气下感知鲁棒性** | 雨、雪等自然降水对摄像头 / LiDAR 的干扰；算法安全性与实用性 | Universal Rain‑removal Attack (URA)；StereoIRR 的 Dual‑view Mutual Attention；LiSnowNet；雨/雪去除的跨视差特征融合 |
| 2 | **Embodied AI 与第一人称（Egocentric）视觉** | 机器人/智能体向人类求助、音视频转录、视频理解、查询定位 | Ask4Help、AVATAR、Masked Autoencoders for Ego4D、CocoFormer、VQ3D 摄像头位姿估计 |
| 3 | **视频理解、时序分割与追踪** | 长视频实例分割、异常检测、动作识别、视频摘要 | IDOL、AFNet、Contrastive Positive Sample Propagation (CPSP)、Pedestrian Spatio‑Temporal Fusion、LVOS 基准 |
| 4 | **Vision Transformer 与自监督预训练** | 结构压缩、架构搜索、跨视图完成、解释性分析、任务残差调优 | α‑DARTS + Masked Image Modeling、Castling‑ViT、CroCo v2、TaskRes、BEVFormer v2、ViT 解释工具 IAV |
| 5 | **3D 人体/姿态生成与重建** | 文本到动作、无监督姿态迁移、全身/局部 3D 重建、6D 位姿估计 | 文本驱动 3D 动作生成、X‑DualNet、UnconFuse、Magic3D、Mixed‑reality 6D Pose 数据集 |
| 6 | **工业缺陷检测与异常检测** | 表面缺陷、焊点、异常场景的时空建模 | NDP‑Net、SolderNet、Defect‑aware reconstruction、Pedestrian Anomaly Detection |
| 7 | **对比学习在多模态/像素层面的创新** | 音视频事件定位、视频摘要、像素级对比、深度辅助对比 | CPSP、CTVSUM、PixPro‑Depth、Contrastive Positive Sample Propagation、Self‑supervised Positive Sample Propagation |
| 8 | **新数据集与基准** | 长时序 VOS、海龟再识别、滑坡密度、医学影像、细胞显微镜等 | LVOS、SeaTurtleID2022、Deep‑Landslide SAR、Task‑aware Few‑shot Microscopy、Meta‑pipeline for Fish Specimen Images |

---

## 二、代表性工作深度解析

### 1. 恶劣天气下的感知安全  
- **Universal Rain‑removal Attack (URA)**  
  - 通过生成一种 **非加性空间扰动**（对人眼几乎不可感知），统一攻击多张图像，显著削弱最先进单图雨去除算法的恢复质量（场景修复下降 39.5%，图像质量下降 26.4%）。  
  - 揭示了当前雨去除网络在 **鲁棒性** 方面的盲点，为后续防御提供了基准测试。  

- **StereoIRR**（Stereo Image Rain Removal）  
  - 提出 **Dual‑view Mutual Attention (DMA)**，左/右视图相互作为 Key，生成互注意图；并在基本块中加入长程跨视差交互，克服雨丝方向/密度的复杂分布。  
  - 在多个雨天数据集上超过单目与已有立体雨去除方法。  

- **LiSnowNet**（Real‑time Snow Removal for LiDAR）  
  – 基于 **深度卷积网络** 的无监督去噪，速度提升 52×（可在 GPU 实时运行），同时在点云去噪指标上优于最近的最近邻搜索方法。  

**趋势**：从单模态图像去噪向 **跨模态、跨视差** 融合演进，且安全攻击（URA）提醒业界在部署前必须进行 **鲁棒性评估**。

### 2. Embodied AI 与 Egocentric 视觉  
- **Ask4Help**  
  - 在不改动原有智能体参数的前提下，训练一个 **Ask4Help policy**，使智能体能够主动请求 **专家帮助**（如人类）并在得到少量帮助后显著提升任务成功率（目标导航 52% → 86%），并在房间重排上将 7% 提升至 90.4%。  
  - 提供了 **帮助成本–性能** 的显式权衡机制，适用于真实用户交互场景。  

- **AVATAR**（Ego4D Audio‑Visual Speech Transcription）  
  - 使用 **早期融合** 的音频谱图与 RGB 帧的 **Encoder‑Decoder** 架构，对 Ego4D 音视频语音转录任务实现 **WER 68.40**，相较基线提升 43.7% 并夺冠。  

- **Ego4D 视觉查询定位（CocoFormer）**  
  - 通过 **Conditioned Contextual Transformer** 扩展标注、动态丢弃候选框，在 VQ2D/VQ3D 中分别提升 AP、3D 定位分数，夺得 **第二/第一** 名。  

- **Masked Autoencoders for Ego4D**  
  - 将 **MAE** 引入两大任务（对象状态变化分类、PNR 时间定位），在两项任务上均获得 **第二** 名，展示了 **自监督掩码学习** 对第一人称视频的强迁移能力。  

**趋势**：**跨模态协作**（语音+视觉）、**人机交互求助**、**自监督预训练** 成为提升 Egocentric AI 性能的关键手段。

### 3. 视频理解与时序分割  
- **IDOL + 伪标签 + 对比学习**（YouTube‑VIS 长视频挑战）  
  - 采用 **在线实例分割** 的 IDOL 框架，加入 **伪标签驱动的对比学习** 以强化跨帧实例嵌入的时间一致性，最终在长视频数据集上取得 **AP 40.2**（第二名）。  

- **AFNet（Ample‑Focal Network）**  
  - 两支路结构：**Ample Branch** 处理全部帧以获取丰富信息，**Focal Branch** 通过 **Navigation Module** 动态聚焦关键帧；两者结果自适应融合，实现 **更少帧数却更高准确率**。  

- **CPSP（Contrastive Positive Sample Propagation）**  
  - 利用 **完整/弱标签** 构造精准的正负样本，对 **音视频事件（AVE）** 进行 **段级、视频级** 对比学习，显著提升特征可分性；在 **AVE** 与新收集的 **VGGSound‑AVEL100k** 上验证有效性。  

- **CTVSUM（Contrastive Losses for Unsupervised Video Summarization）**  
  - 直接用 **对比损失** 评估帧重要性，提出 **局部不相似、全局一致、唯一性** 三个度量；仅凭 ImageNet 预训练特征即可获得竞争性能，并通过轻量投影进一步提升。  

- **LVOS 基准 & DDMemory**  
  - 首个 **长时序 VOS** 数据集（220 视频，平均时长 1.59 min），提供多样属性（重现、跨时相似等）。在此基础上提出 **DDMemory**（三记忆库）并系统评估现有算法的优势/短板。  

**趋势**：**时序一致性** 与 **跨帧对比学习** 成为提升长视频分割/追踪的主流方法；轻量化的 **帧选择** 与 **伪标签** 技术帮助在计算受限环境中保持准确度。

### 4. Vision Transformer & 自监督预训练  
- **α‑DARTS + Masked Image Modeling**  
  - 在 DARTS 搜索阶段加入 **Masked Image Modeling**（“补丁恢复”）作为额外语义约束，使搜索网络在 **CIFAR‑10/100、ImageNet** 上实现 **SOTA**，摆脱了对人工正则化的依赖。  

- **Castling‑ViT**  
  - 训练时并行使用 **线性‑角度注意** 与 **Masked Softmax**，推理阶段仅保留 **线性‑角度注意**，实现 **1.8%** 准确率提升或 **40%** MACs 减少；通过 **角度核分解** 保持全局与局部信息。  

- **CroCo v2**（Cross‑view Completion）  
  - 解决了 **真实跨视图配对难** 与 **Transformer 对密集任务的适配**：① 大规模收集真实双目对；② 引入 **相对位置嵌入**；③ 放大模型规模。首次在 **Stereo Matching** 与 **Optical Flow** 上不依赖传统相关体、金字塔等技巧，直接靠 **跨视图完成任务** 达到 SOTA。  

- **TaskRes（Task Residual Tuning）**  
  - 对 **Vision‑Language Model** 的文本分类头保持冻结，仅学习 **任务残差** 参数，使先验知识保留更完整，在 11 个下游基准上显著超越 Prompt Tuning 与 Adapter Tuning。  

- **BEVFormer v2**  
  - 引入 **Perspective Supervision**，使 BEV 检测器可以快速适配现代 **2D 图像 backbone**，在 **nuScenes** 达到新 SOTA。  

- **IAV（Input‑Attribution & Attention Score Vector）**  
  - 通过对比 **Attention Map** 与 **输入归因** 的相似度，提供 **ViT 预训练偏差** 的可解释度量；能够区分监督与无监督预训练模型的注意力模式。  

**趋势**：**自监督 + 结构搜索** 正在融合；**注意力压缩** 与 **跨视图自监督** 为提升 Transformer 在密集视觉任务（如立体匹配、光流、BEV）中的表现提供了新思路。

### 5. 3D 人体/姿态生成与重建  
- **文本驱动 3D 动作生成**  
  - 先用 **预训练语言模型** 进行文本分类，将句子映射到 **手势动作标签**，再通过 **门控循环单元（GRU）自回归** 产生 3D 动作；创新 **嵌入空间损失**、**数据增强** 与 **停止 token** 让生成长度可变，实验表明生成的动作在 **感知自然** 与 **跨数据集** 上均有优势。  

- **X‑DualNet（Unsupervised 3D Pose Transfer）**  
  - 引入 **跨视图最优传输** 学习形状对应，使用 **弹性实例归一化（ElaIN）** 完成姿态迁移；通过 **交叉一致性学习** 与 **双重重建** 在无监督条件下达到与有监督 SOTA 相当的精度。  

- **UnconFuse（Avatar Reconstruction from Unconstrained Images）**  
  - 基于 **MVP‑Human** 框架，针对 **ECCV 2022 WCPA** 赛题做了多视角 3D 身体重建的专属改进，最终在官方测试集上 **0.93** 的分数夺冠。  

- **Magic3D**  
  - 两阶段优化：① 使用 **低分辨率扩散先验 + 稀疏 3D 哈希网格** 快速得到粗模型；② 用 **高分辨率潜在扩散模型** 与可微渲染器细化 **纹理化 3D 网格**。仅 **
