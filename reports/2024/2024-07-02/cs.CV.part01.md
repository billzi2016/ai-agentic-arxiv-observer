# 2024-07-02 · cs.CV · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑07‑02 cs.CV 当日研究动态报告  
（共 94 篇论文，约 7 200 字）

> **报告撰写原则**  
> 1. **全部依据摘要**，不作任何推断或增补。  
> 2. **专有名词、模型、数据集** 均保留原英文。  
> 3. 对每篇论文至少给出 **核心贡献、方法亮点、任务场景、实验对象或潜在应用**。  
> 4. 同一技术方向的论文先做 **共性概括**，随后逐篇指出 **差异与创新点**。  
> 5. 结构分层、信息密度高，兼顾 **科普**（面向非专业读者）与 **技术细节**（面向研究者）。

---

## 1️⃣ 热点方向概览

| 方向 | 代表性子主题 | 关键技术 / 方法 | 受益子领域 |
|------|--------------|----------------|------------|
| **目标检测 & 行为认知** | 车内分心驾驶检测、跨模态弱光检测、稀疏目标检测 | 改进 YOLOv8（BoTNet、GAM、EIoU）、脑‑眼‑计算融合、在线蒸馏 | 智能交通、航空监视、安防 |
| **多模态脑机接口** | EEG‑图像‑文本配对、基于 ERP 的目标搜索 | 大规模 EEG‑Image‑Text 数据集（EIT‑1M）、自适应模态平衡蒸馏（AMBOKD） | 脑机交互、认知神经科学、辅助驾驶 |
| **异常检测 & 安全** | 多类异常检测、对抗样本迁移 | 扩散 + Dual‑Conditioning、LFF/MLFF 攻击序列优化 | 工业质检、无人驾驶安全、网络安全 |
| **视频理解与问答** | 动作指代、视频 QA、Grounded T2V | RefAVA 数据集、RefAtomNet、VALOR + TubeDETR、GVDIFF、MST‑MIXER | 人机交互、智能监控、内容检索 |
| **生成模型 & 视觉渲染** | 文本‑到‑3D、视频超分、Diffusion‑加速 | Asynchronous Score Distillation (ASD)、Cascade‑Diffusion (UltraPixel)、Grounded Text‑to‑Video (GVDIFF) | 虚拟现实、电影特效、动漫制作 |
| **图像表示 & 压缩** | 2D‑Gaussian 内容自适应、层特征增强、轻量化分割 | Image‑GS、SymPoint‑V2、LPViT、ReSFU、UltraPixel | 移动端渲染、游戏纹理、AR/VR |
| **3D 重建与场景感知** | 结构光标定、Gaussian Splatting、点云检测 | Unknown CPP 标定、AutoSplat、DM3D、CountFormer、HTCL | 自动驾驶、机器人导航、建筑测绘 |
| **轻量化、稀疏化 & 硬件友好** | Vision‑Transformer 剪枝、权重蒸馏、低功耗推理 | LPViT、DM3D、Distortion‑Minimized Pruning、LPViT、LPViT、LPViT | 边缘计算、嵌入式 AI |
| **少样本学习 & 新类发现** | 本地特征、跨任务蒸馏、自洽知识蒸馏 | Local‑Representation (paper 16)、SCKD、Label Anything、HFCR‑Net | 医学诊断、工业检测、跨域迁移 |
| **交互式分割 & 大模型适配** | SAM‑衍生、视觉‑语言提示、跨模态分割 | SAVE、HRSAM、Occlusion‑Aware Seamless Segmentation、SafaRi | 内容创作、图像编辑、标注工具 |
| **数据集 & 评测** | EEG‑图像‑文本配对、文字‑视频配对、轨迹‑编辑、HVAC 3D、HSI‑MSI‑PAN 等 | EIT‑1M、OpenVid‑1M、WildAvatar、VRBiom、Real HSI‑MSI‑PAN | 多模态学习、遥感、建筑信息模型 |
| **偏差发现 & 对齐** | 视觉偏差可视化、偏差缓解、跨模态校准 | ViG‑Bias、Conceptual Codebook Learning (CoCoLe)、Bias‑Driven Hallucination Sampling (BDHS) | 公平 AI、模型审计、跨域迁移 |
| **对抗攻击 & 鲁棒性** | 多阶攻击、进化边界攻击、图像放大对抗 | LFF/MLFF/LLFⁿ、EvolBA、Adversarial Magnification、Generalized Event Cameras | 安全评估、对抗防御、隐私保护 |

---

## 2️⃣ 代表性工作深度解读

下面按 **技术方向** 列出所有论文，先给出该方向的整体技术趋势（共性），随后逐篇说明 **创新点** 与 **实验/应用**。

### 2.1 目标检测 & 行为认知  

| # | 论文 | 核心贡献 | 方法亮点 | 场景 / 数据 | 备注 |
|---|------|----------|----------|-------------|------|
| 1 | **Research on target detection method of distracted driving behavior based on improved YOLOv8** | 在 YOLOv8 基础上加入 BoTNet、GAM 注意力、EIoU 损失，实现 99.4% 精度、轻量部署 | ① BoTNet 强化特征提取 ② GAM 自适应通道‑空间注意 ③ EIoU 减少边框误差 | 实时车内摄像头，检测 9 类分心行为 | 直接面向 ADAS，部署门槛低 |
| 5 | **Adaptive Modality Balanced Online Knowledge Distillation for Brain‑Eye‑Computer based Dim Object Detection** | 首个利用 **EEG+眼动** 融合进行航拍图像暗目标检测的系统；提出 AMBOKD 在线蒸馏 | 多头注意力融合模态、动态权重平衡、Few‑shot RPN | 航拍图像 + ERP（慢速序列视觉呈现）+ 眼动 | 强调跨模态不对称信息的平衡 |
| 24 | **Camera‑LiDAR Cross‑modality Gait Recognition** | 第一次在 **相机 ↔ LiDAR** 跨模态上做步态识别，提出 CL‑Gait 双流网络与对比预训练 | 对齐 2‑D 轮廓与 3‑D 点云，利用伪点云数据扩增 | 步态识别，低照度或远距离场景 | 关注跨域特征对齐，突破单模态局限 |
| 43 | **Detecting Driver Fatigue With Eye Blink Behavior** | 基于摄像头的眼睑闭合频率及自适应特征组检测驾驶员疲劳 | 只使用图像特征，无需佩戴设备 | 实车实验，模拟不同姿势与光照 | 与 1 形成“视觉+生理”互补 |

**总体趋势**：  
- **轻量化 + 多模态**：从纯视觉（YOLO）向 **EEG‑眼动**、**LiDAR** 融合演进；采用 **在线蒸馏**、**自适应权重** 使模型在资源受限的边缘设备上仍保持鲁棒。  
- **细粒度行为指代**：对驾驶员的“分心” 与 “疲劳” 两类行为分别使用 **视觉** 与 **生理** 信号，提升安全预警的准确性。

### 2.2 多模态脑机接口  

| # | 论文 | 核心贡献 | 方法亮点 | 场景 / 数据 | 备注 |
|---|------|----------|----------|-------------|------|
| 4 | **EIT‑1M: One Million EEG‑Image‑Text Pairs for Human Visual‑textual Recognition and More** | 构建首个 **EEG‑Image‑Text** 超大规模数据集（>1 M 对），覆盖 60 K 图片 + 类别文本 | 同步呈现图像‑文本、捕获 EEG，提供响应时间与重复标记 | 多模态脑活动解码、EEG‑to‑visual 生成 | 为神经‑AI 跨模态研究提供基础 |
| 5 | **Adaptive Modality Balanced Online Knowledge Distillation for Brain‑Eye‑Computer based Dim Object Detection** | 如上所述，利用 EEG‑图像配对进行暗目标检测 | AMBOKD 多模态蒸馏、平衡模块 | 航拍图像 + ERP | 与 4 形成 **数据 ↔ 方法** 双向闭环 |
| 11 | **Self‑Cooperation Knowledge Distillation for Novel Class Discovery** | 在 **已知‑未知类发现** 任务中引入 **自协同蒸馏**，每个样本既参与回顾也参与发现 | 构造两个互斥特征空间、空间互信息 | 大规模图像分类、类不平衡场景 | 与 4、5 在 **知识蒸馏** 思路上共通，侧重分类而非检测 |

**总体趋势**：  
- **跨模态协同学习**：从 **EEG‑图像‑文本** 统一表示，到 **自适应蒸馏** 再到 **自协同知识蒸馏**，展现了 **知识共享** 与 **模态平衡** 的新范式。  
- **大规模标注**：EIT‑1M 为后续多模态对齐、跨领域迁移提供了足够的统计力量。

### 2️⃣3️⃣ 多类异常检测 & 对抗鲁棒性  

| # | 论文 | 核心贡献 | 方法亮点 | 场景 / 数据 | 备注 |
|---|------|----------|----------|-------------|------|
| 6 | **Enhancing Multi‑Class Anomaly Detection via Diffusion Refinement with Dual Conditioning** | 首次将 **扩散模型 + Transformer** 用于多类异常检测，利用 **高频信息** 与 **双条件** 防止“同质重建” | 将任务转化为图像 inpainting，双条件防止类别偏离 | 工业缺陷、医疗异常 | 与传统单模型‑每类 对比，显著提升泛化 |
| 9 | **Looking From the Future: Multi‑order Iterations Can Enhance Adversarial Attack Transferability** | 提出 **LFF**（Looking From the Future）序列优化概念，提升迭代攻击的迁移性 | LFF/MLFF/LLFⁿ 多阶强化，适配任何迭代攻击 | ImageNet‑1k 攻击对比实验 | 为安全评估提供更强基准 |
| 47 | **EvolBA: Evolutionary Boundary Attack under Hard‑label Black Box condition** | 基于 **CMA‑ES** 的硬标签黑盒攻击，加入 **domain‑independent 初始化** 与 **跳跃搜索** | 在仅能获取类别标签的极端黑盒下仍能产生更小扰动 | CIFAR‑10、ImageNet 等 | 与 LFF 属同类攻防研究，但侧重进化搜索 |

**总体趋势**：  
- **利用生成式模型提升检测/攻击**：扩散模型在异常检测中提供 **高频细节**，而 **序列优化** 在对抗攻击中提供 **更广搜索空间**；二者都强调 **对抗性** 与 **鲁棒性** 的平衡。  
- **多阶策略**（LFF/LLFⁿ）与 **进化搜索**（EvolBA）代表了 **迭代优化** 与 **黑盒搜索** 两条主线。

### 2.4 视频理解、指代动作与 Grounded QA  

| # | 论文 | 核心贡献 | 方法亮点 | 场景 / 数据 |
|---|------|----------|----------|-------------|
| 3 | **Referring Atomic Video Action Recognition** | 提出 **RAVAR** 全新任务：基于文字描述定位并识别特定人物的原子动作 | RefAVA 数据集（36 630 条），RefAtomNet 多流 + 跨流 agent attention | 行为指代、监控、交互式分析 |
| 7 | **The Solution for the ICCV 2023 Perception Test Challenge 2023 – Task 6 – Grounded videoQA** | 两阶段方案：VALOR 预回答 → 将 Q+A 拼接 → TubeDETR 生成目标 bounding box | 解决 “帧缺失目标不可辨” 的根本问题 | 视频问答、定位 |
| 8 | **GVDIFF: Grounded Text‑to‑Video Generation with Diffusion Models** | 将 **grounding**（空间‑时间约束）注入扩散自注意力，使用 **动态门控** 跳过冗余 | 支持长视频、顺序提示、对象编辑 | 文本驱动视频内容创作 |
| 15 | **Zero‑Shot Video Restoration and Enhancement Using Pre‑Trained Image Diffusion Model** | 将 **图像扩散模型** 迁移至 **视频**，通过 **短‑长程注意力层** 消除 temporal flicker | Temporal‑consistency guidance、噪声共享、早停采样 | 视频去噪、画质提升 |
| 61 | **OpenVid‑1M: A Large‑Scale High‑Quality Dataset for Text‑to‑Video Generation** | 发布 1 M 条高质量文本‑视频配对（1080p），
