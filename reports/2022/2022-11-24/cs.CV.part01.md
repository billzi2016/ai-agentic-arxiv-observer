# 2022-11-24 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑24 计算机视觉（cs.CV）每日研究动态报告**  
（共 61 篇论文，全文基于摘要，仅保留原始专有名词、模型、数据集等英文原词）

---

## 一、热点方向概览

| 序号 | 方向 | 关键技术/关键词 | 代表性论文（编号） |
|------|------|------------------|-------------------|
| 1 | **3D 人体 / 手部姿态与网格重建** | Mesh‑Pre‑Training、MoCap 热图、Transformer、Sim2Real 3D 手/物接触、UV‑Contact‑Map | 1、4、7、30 |
| 2 | **硬件布局的强化学习** | 像素级视觉表示、MaskPlace、稠密奖励、零重叠布局 | 2 |
| 3 | **目标定位、检测与少样本 / 长尾** | One‑Shot Localization、MaskPlace、CPPF++、Mask‑Based DA、Few‑Shot Detection、长尾实例分割、噪声标签 | 3、4、5、8、19、20、34 |
| 4 | **跨模态 Vision‑Language 预训练** | 语义补全学习（SCL）、最大概念匹配（MCM）、Mask‑Based VLP、M2I2 | 9、10、30 |
| 5 | **医学影像报告生成与 VQA** | CLIP‑编码、细粒度编码、MIMIC‑CXR、Medical VQA 自监督预训练 | 11、30 |
| 6 | **细粒度动作识别、手部/手‑物交互** | 骨骼对比学习 (HiCLR)、手‑物接触 UV‑Map、Hand‑Guided 高分辨率特征、动作分段 (CombiNet) | 12、13、14、36、37 |
| 7 | **模型压缩、边缘计算与分布式推理** | 注意力特征压缩 (AECNN)、轻量化事件光流 (IDNet)、HALP 分布式推理、RAW 水印、C‑Bi​oU 追踪器、网络剪枝 | 42、38、50、32、57、48 |
| 8 | **生成式模型、NeRF 与三维渲染** | Immersive NeRF、ScanNeRF、Diffusion‑SDF、Corgi（Shifted Diffusion） | 18、47、46、58 |
| 9 | **安全、鲁棒与可解释性** | Deepfake 联合重建‑分类、OOD 检测 (MCM)、SAGA 几何对抗攻击、Shortcut 检测、Explainable Face Verification | 6、10、49、61、41 |
| 10 | **新数据集与基准** | Roboflow‑100、DiversePose‑300、ChangeIt、SeaDronesSee v2、VideoLT、Imbalanced‑MiniKinetics200、42Street | 24、4、20、21、14、52 |

---

## 二、代表性工作详细评述

### 1. 3D 人体 / 手部姿态与网格重建  

| 论文 | 任务 | 创新点 | 实验 |
|------|------|--------|------|
| **[1] MPT** | 单幅图像 → 3D 人体姿态+网格 | 利用大规模 **MoCap** 数据进行 **Mesh Pre‑Training (MPT)**；输入为 **MoCap‑生成热图**；引入 **Masked Heatmap Modeling**；无需微调即可直接推理，微调进一步提升精度。 | 在 **Human3.6M**、**3DPW** 上超越 SOTA；同一预训练方案迁移至 **3D 手部重建**，取得有竞争力的结果。 |
| **[4] CPPF++** | Sim2Real 目标姿态估计（仅 CAD） | 将原 CPPF 点对投票模型概率化；通过 **N‑point tuple** 扩充上下文； **Vote 不碰撞** 通过建模每对点在标准空间的概率分布；加入 **noisy pair filtering、online alignment、tuple feature ensemble**。 | 在新建 **DiversePose‑300** 类别级别姿态数据集上远超现有 Sim2Real 方法，且在其他新数据集上保持或提升性能。 |
| **[7] UV‑Based 3D Hand‑Object Reconstruction** | 单张 RGB → 手形 + 手‑物抓取优化 | 使用 **UV 坐标图** 表示密集接触区域；在推理阶段通过 **grasp optimization** 精细调节手‑物交互；实现手形纹理生成。 | 在 **Ho3D、FreiHAND、DexYCB** 上超越现有 SOTA。 |
| **[30] Self‑supervised VLP for Medical VQA**（虽为 VQA，但同属跨模态）| 医疗图像问答 | 采用 **M2I2**（Masked image & language modeling、Image‑Text matching、Contrastive alignment）进行自监督预训练；随后在三大医疗 VQA 数据集上微调。 | 在三个公开医学 VQA 基准上均达 **SOTA**。 |

**共性**：均围绕 **数据不足**（缺少配对标注、仅 CAD）进行 **大规模无标签/弱标注预训练**，并通过 **跨模态或几何约束** 将学习到的通用特征迁移到目标任务。  

**差异**：  
- MPT 侧重 **热图‑Transformer** 的大规模预训练，强调 **无需微调**；  
- CPPF++ 采用 **概率投票**、**tuple** 增强上下文；  
- UV‑Based 通过 **UV 坐标映射** 捕获细粒度接触，并在 **推理时进行优化**；  
- M2I2 在医学领域加入 **多任务（图像‑文本）对齐**，体现跨域自监督的优势。

### 2. 强化学习在芯片布局  

| 论文 | 任务 | 创新点 | 实验 |
|------|------|--------|------|
| **[2] MaskPlace** | 自动芯片放置（数百万模块） | 将布局问题转化为 **像素级视觉表示**，实现 **高分辨率画布 + 大动作空间**；使用 **稠密奖励** 替代稀疏复杂奖励；采用 **Mask‑based布局** 取代超图表示。 | 在公开基准上实现 **60%–90% 线长（wirelength）降低**，且**零重叠**；性能优于最新 RL 方法。 |

### 3. 目标定位、检测与少样本 / 长尾  

| 方向 | 代表性论文 | 关键技术 | 实验/数据 |
|------|-----------|----------|-----------|
| **One‑Shot 物体定位** | **[3] OneLoc** | **投票式中心‑尺度估计**（仅单位方向 + 相对尺寸），引入 **dense equalized voting** 解决小纹理物体；支持 **多实例检测、非刚性对象**。 | 在 **OnePose**、**LINEMOD** 两数据集上实现 SOTA。 |
| **Sim2Real 物体姿态** | **[4] CPPF++** | 如上所述，重点在 **不依赖真实标注**，仅使用 **CAD**。 | 在 **DiversePose‑300** 上显著领先。 |
| **雾天目标检测 & 域适应** | **[5] Foggy‑DA** | 对齐特征时 **保留深度 & 背景信息**；加入 **depth‑transmission consistency loss**；通过 **重建无雾背景** 抑制假目标；**半监督** 利用目标域未标记数据。 | 在 **Foggy Cityscapes** 上 mAP 47.6 %（>44.3 % SOTA），多数据集均领先。 |
| **Deepfake 检测** | **[6] Joint Reconstruction‑Classification** | 双支 **Convolutional AutoEncoder**，共享编码器；同时做 **重建** 与 **二分类**，相互强化特征；端到端训练。 | 在三大数据集跨数据集评估均为 **SOTA**。 |
| **长尾实例分割 + 噪声标签** | **[8] Noisy‑LVIS** | 建立 **大词汇、长尾 + 噪声** 实例分割基准；评估现有算法的鲁棒性。 | 实验显示噪声显著削弱稀有类学习，呼吁更鲁棒方法。 |
| **Few‑Shot 检测** | **[19] FSRC** | 通过 **Resemblance Group** 先划分易混类，再对其执行 **Refined Contrastive Learning** 增大类间距离，提升均匀性。 | 在 **PASCAL VOC、COCO** 上超越当前 SOTA。 |
| **多任务对象状态变化学习** | **[20] Multi‑Task State‑Change** | 同时预测 **状态局部化** 与 **动作**；自监督利用 **视频‑级噪声标签**；设计三种多任务网络结构。 | 在 **ChangeIt、COIN** 上相对提升 40 %，在 **EPIC‑KITCHENS、Ego4D** 零样本实验中表现优异。 |
| **跨域噪声对比学习** | **[45] Contrastive Pretraining with Noisy Pairs** | 证明在遥感 **xBD** 这类 **噪声正样本**（灾后 vs 灾前）上，语义分割仍可受益或不受影响。 | 实验证明无需过滤噪声正对，甚至可主动加入。 |

**共性**：均针对 **标注稀缺、长尾分布或跨域差异**，通过 **自监督、对比学习、噪声建模或强化学习奖惩设计** 来提升鲁棒性。  

**亮点**：  
- OneLoc 的 **单位方向 + 相对尺度** 让定位对尺度变换完全免疫；  
- MaskPlace 将 **像素级视觉** 与 **稠密奖励** 结合，实现高分辨率布局；  
- CPPF++ 引入 **概率投票 + tuple** 消除 Vote 冲突；  
- Deepfake 联合 **重建+分类** 完美解决跨数据集泛化；  
- FSRC 的 **Resemblance Group + Refined Contrastive** 针对混淆类专门加大间隔。

### 4. Vision‑Language 跨模态预训练  

| 论文 | 核心任务 | 创新点 | 实验 |
|------|----------|--------|------|
| **[9] SCL** | VLP（图像‑文本、视频‑文本） | **Semantic Completion Learning**：在 **Masked Modeling** 基础上，通过另一模态补全被遮挡语义，实现 **全局‑局部** 对齐。 | 在 **VQA、图文检索、视频检索** 上均为 SOTA。 |
| **[10] MCM** | OOD 检测 | **Maximum Concept Matching**：利用 **视觉特征 ↔ 文本概念** 的对齐做零样本 OOD 检测；提供理论分析与大量实证。 | 对比纯视觉基线提升 13.1 % AUROC（相似语义类）。 |
| **[30] M2I2** | 医疗 VQA | 四路自监督任务（Masked 图像、Masked 语言、Image‑Text Matching、Contrastive Alignment）形成 **全局‑局部** 双向对齐。 | 三大医学 VQA 数据集均达 SOTA。 |

**趋势**：跨模态预训练正在从 **局部‑局部** 的遮挡恢复转向 **全局‑局部**、**概念‑匹配** 的语义补全与概念对齐，以提升 **跨任务迁移** 与 **异常检测** 能力。

### 5. 医学影像报告生成与 VQA  

| 论文 | 任务 | 方法亮点 | 数据 |
|------|------|----------|------|
| **[11] 编码器重要性分析** | Chest‑X‑ray 报告生成 | 系统比较 **四种图像编码**：直接、细粒度、CLIP、Cluster‑CLIP；发现 **细粒度编码** 在 NLP 与临床指标上均最佳；提出 **Cluster‑CLIP** 增强可解释性。 | **MIMIC‑CXR** 大规模数据集。 |
| **[30] M2I2** | 医疗 VQA | 如上所述的四路自监督预训练；帮助在 **少量标注** 场景下提升问答性能。 | 三个公开医学 VQA 数据集。 |

### 6. 细粒度动作识别、手部/手‑物交互  

| 论文 | 任务 | 创新点 | 实验 |
|------|------|--------|------|
| **[12] HiCLR** | 骨骼动作自监督 | **层次一致对比学习**：渐进式增大 augment 强度，生成多层正对；**不对称损失** 实现弱‑强视图一致性。 | 在 **NTU‑60、NTU‑120、PKU‑MMD** 上显著超越 SOTA。 |
| **[13] TCT** | 零样本视觉搜索 | 目标‑上下文双模调制的 **Target‑Context‑aware Transformer**；目标模化为 **局部 patch‑wise 相关性**，上下文为 **全局调制**。 | 在三大自然场景数据集上匹配或超越人类水平。 |
| **[14] MOVE** | 视频长尾识别 | **Minority‑Oriented Vicinity Expansion**：依据类频率估计近邻分布；两层可学习特征聚合（snippet‑→ video）。 | 在 **VideoLT**、**Imbalanced‑MiniKinetics200** 上对头部／尾部类分别提升 18 %/58 %。 |
| **[36] Hand‑Guided High‑Res Feature** | 细粒度装配动作分割 | 利用 **手部定位** 引导 **高分辨率特征增强**；离线‑实时混合采样与 **时序标签清洗**。 | 在真实装配
