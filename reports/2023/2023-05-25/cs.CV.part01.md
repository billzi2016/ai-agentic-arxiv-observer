# 2023-05-25 · cs.CV · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑05‑25 cs.CV 当日研究动态报告  

**文献总量**：92 篇  
**报告原则**  

1. **严格依据摘要**，不加入未出现的推断。  
2. **专有名词、模型、数据集**保持英文原文。  
3. **信息密度高**：每篇论文均给出核心任务、方法要点、实验/数据体现。  
4. **结构化呈现**：热点方向 → 代表性工作 → 细分论文 → 趋势与展望。  
5. **科普说明**：对非专业读者解释关键概念（如“diffusion model”“online unsupervised”）。  

---

## 1. 当日热点研究方向概览  

| 方向 | 关键技术关键词 | 代表性任务/应用 |
|------|----------------|-----------------|
| **在线/无监督异常检测** | LeMO、对比学习、DDAD、Conditioned Diffusion | 工业视觉缺陷定位、图像质量检测 |
| **Diffusion‑Driven 生成与编辑** | DDPM、Stable Diffusion、ControlNet、Upsampling Diffusion、Prompt‑Free | 手写中文字符合成、文本驱动图像编辑、跨模态 3D 生成、低成本采样 |
| **多模态感知与跨模态对齐** | 视频复制检测、LiDAR Grounding、Radar‑Camera BEV Fusion、Open‑Vocabulary Occupancy、ChatBridge | 视频版权、自动驾驶 3D 语言定位、雷达‑相机融合、开放词汇语义占据 |
| **3D 目标姿态与几何推理** | 6DoF Pose, SE(3) Diffusion, Promptable Pose Estimation (POPE), SyntheticP3D, CC3D | 机器人抓取、AR/VR、少样本姿态估计、域适应 |
| **时序行为/动作识别** | Transformer‑Self‑Attention、Action Sensitivity, Cross‑View Self‑Attention, Frame‑Event Fusion | 人体动作检测、Egocentric 行为、快速运动跟踪 |
| **持续学习与公平性** | Fairness‑Continual Learning, Prototypical Contrastive Clustering, Identity Knowledge Evolution | 语义分割、人员 Re‑ID、避免灾难性遗忘 |
| **知识蒸馏（KD）** | DiffKD、VanillaKD、Triplet KD, Prototypical Contrastive Clustering (作为 KD) | 小模型提升、跨任务特征对齐 |
| **文本驱动 3D 生成/风格迁移** | CLIP3Dstyler、T2TD、CommonScenes、NAP、ZeroAvatar | 3D 场景风格化、从文字生成完整 3D 模型 |
| **交互式/可解释视觉系统** | ReactFace、CUEING、PEARL、Mask Attack Detection, SAM 鲁棒性分析 | 多样化表情生成、驾驶员注意力、鲁棒分割、面部伪造检测 |
| **数据增强与合成** | ALIA、Custom‑Edit、Custom‑Edit、CENSUS‑HWR、SimHaze | 低资源手写、雨雾合成、自动化数据扩增 |
| **其他垂直任务** | 医学图像分割、无人机检测、海底垃圾检测、车距预测、车流跟踪等 | 细分域的实际工程需求 |

> **科普小贴士**  
> - **Diffusion Model**：通过向数据加噪声再逐步“去噪”得到新样本，类似于把图像拆成细小噪声粒子后重新拼装。  
> - **Online Unsupervised**：模型在数据流入时即时学习，不需要预先收集完整数据集，适用于工业生产线上不断产生的新图像。  

---

## 2. 代表性工作深度解读  

### 2.1 在线无监督异常检测  
| 编号 | 方法 | 创新点 | 实验/效果 |
|------|------|--------|-----------|
| **[1] LeMO** | **Le**arnable **M**emory for Online anomaly detection | 使用正交随机噪声初始化的可学习记忆，无需大量离线数据；基于对比学习的损失实现内存‑特征的联合在线优化。 | 在工业视觉在线设置中超越现有方法；离线时亦与 SOTA 持平，少样本（few‑shot）表现优秀。 |
| **[36] DDAD** | **D**enoising Diffusion **A**nomaly Detection | 通过条件去噪扩散（target image 作为条件）实现无缺陷的重建；再用像素‑特征差异定位异常；加入基于生成样本的域适配提升特征比较。 | MVTec 图像级 AUROC 99.8%，VisA 98.9%，显著领先同类方法。 |

**共性**：均把 **“重建 = 正常」** 作为异常检测的核心假设，只是实现手段不同（记忆‑对比 vs 条件‑扩散）。  
**差异**：LeMO 侧重 **在线学习** 与 **内存机制**，适用于工业流水线；DDAD 则利用 **条件扩散** 在离线大规模数据集上获得极高的检测精度。

---

### 2.2 Diffusion‑Driven 生成与编辑  

| 编号 | 模型 | 目标 | 关键技术 |
|------|------|------|----------|
| **[2]** | DDPM‑based 手写字符合成 | 从字体库印刷字形转化为手写风格，支撑 80k+ 字符全集 | 小规模手写训练 → 条件映射印刷→手写，生成多样逼真的手写样本 |
| **[23] Custom‑Edit** | 定制化 Diffusion + 文本编辑 | 只微调“语言相关参数”，在少量参考图像上实现高相似度编辑 | 通过增广 Prompt 只调少量参数，实现参考图像相似度提升 |
| **[55] Prompt‑Free Diffusion** | 仅视觉输入的图像生成 | 用 **SeeCoder**（视觉编码器）取代文本编码；支持参考图+结构 conditioning，无需文字 | 超越已有 exemplar‑based 方法，兼容动漫、虚拟试穿等下游任务 |
| **[57] UDPM** | **U**psampling Diffusion Probabilistic Model | 在前向扩散中先降维再加噪，逆过程同步升采样，显著缩减采样步骤 | 3 次网络评估即可生成 FFHQ，FID 6.86，算力比单步 DDPM 还低 |
| **[73] Uni‑ControlNet** | 多模态控制的统一 Diffusion 框架 | 同时接入局部控制（边缘、深度、分割）与全局 CLIP 特征；仅添加 2 个适配层即可在冻结模型上实现 | 在图像质量、可控性、模块组合性上均优于现有专用控制模型 |

**共性**：均围绕 **扩散模型**（Diffusion）开展，目标是 **降低对文本 Prompt 的依赖** 或 **提升对少量参考图的利用效率**。  
**创新对比**：  
- **[2]** 把扩散用于 **跨域字符合成**（印刷 → 手写）。  
- **[23]、[55]** 通过 **微调少量参数** 或 **全视觉编码** 把“文字”环节省掉。  
- **[57]** 通过 **维度上采样** 改变扩散的计算结构，实现 **极快采样**。  
- **[73]** 把 **多种局部/全局控制** 统一进一个模型，突显 **可组合性**。

---

### 2.3 多模态感知、跨模态对齐与开放词汇  

| 编号 | 方法 | 任务 | 亮点 |
|------|------|------|------|
| **[3] SAM** | Similarity Alignment Model | 视频复制片段匹配（CVPR 2023 Video Similarity Challenge） | 0.108 / 0.144 的绝对领先，代码开源 |
| **[20] MSSG** | Multi‑modal Single Shot Grounding | LiDAR point‑cloud 语言定位（LiDAR Grounding） | 直接在检测头融合语言特征，省去后处理；兼容图像特征提升 |
| **[31] RC‑BEVFusion** | Radar‑Camera BEV Feature Fusion | 雷达‑相机融合用于 3D 检测 | 新的 Radar Encoder（BEVFeatureNet）提升 nuScenes 检测分数 28% |
| **[48] OVO** | Open‑Vocabulary Occupancy | 任意类别的 3D 语义占据预测，无需 3D 标注 | 2 步知识蒸馏（2D 开放词汇分割 → 3D 占据）+ 像素‑体素过滤 |
| **[45] ChatBridge** | 多模态语言模型 | 只用语言‑配对数据连接所有模态，支持 16 种任务 | 两阶段训练：模态‑语言对齐 → 多模态指令微调，代码将开源 |

**共性**：**跨模态对齐** 是核心——将 **语言/文字** 与 **视觉/点云/雷达** 信号统一表示。  
**细分亮点**：  
- **[20]** 采用 **单阶段** 检测‑语言联合，突破传统两阶段（检测 → 语言匹配）框架。  
- **[48]** 把 **2D 开放词汇分割模型** 直接迁移到 **3D 占据** 上，解决标注成本瓶颈。  
- **[45]** 通过 **仅两模态‑语言对齐数据** 打通全部模态，展示了语言的“桥梁”功能。  

---

### 2.4 3D 姿态、几何推理与少样本学习  

| 编号 | 方法 | 任务 | 关键点 |
|------|------|------|--------|
| **[13] POPE** | Promptable Object Pose Estimation | 零‑shot 6DoF 姿态估计，仅需 1 张参考视图 | 利用大规模 2D 视觉基础模型，层次特征 + 3D 几何；在 LINEMOD、OnePose 上误差下降 52% |
| **[30] Score‑Based Diffusion on SE(3)** | 6DoF 姿态消歧 | 对称或遮挡物体的姿态二义性 | 首次将 **扩散模型** 移植至 **SE(3) 群**，使用 Stein‑score 加速收敛 |
| **[46] CC3D** | Synthetic‑P3D + Contrastive Inverse Rendering | 用合成数据+少量真实数据实现类别级 3D 位姿 | 通过 **对比学习** 引导域适应，仅 10% 实际标注即可超越 SOTA |
| **[6] OccupancyM3D** | Monocular 3D 目标检测 | 通过稀疏 LiDAR 生成体素占据标签，增强特征 | 在 KITTI、Waymo 上实现新 SOTA，代码将公开 |
| **[68] NAP** | Neural 3D Articulation Prior | 生成可动部件的 3D 物体（如机器人手臂） | 基于 **关节树图** 与 **扩散‑图注意网络**，支持 Articulation 生成与条件生成 |

**共性**：**利用 2D/弱标注 + 3D 生成 / 逆渲染** 来降低对大规模 3D 标注的依赖。  
**差异**：  
- **[13]、[30]** 关注 **姿态估计**（单张 / 零样本）；  
- **[46]** 通过 **合成 CAD** + **对比学习** 实现 **域适应**；  
- **[6]** 将 **占据信息** 直接作为监督，提升单目检测；  
- **[68]** 则聚焦 **生成** 可动物体，提供 **新型 3D 先验**。

---

### 2.5 行为 / 动作识别  

| 编号 | 方法 | 任务 | 创新 |
|------|------|------|------|
| **[5]** | 综述 (Deep Neural Networks in Video Human Action Recognition) | 视频动作识别 2020‑2022 综述 | 汇总 2D/3D 网络、数据集、性能趋势 |
| **[7] CVAR** | Cross‑view Action Recognition | 将大规模 **外观(transverse) 视频** 知识迁移到 **自视(e.g., Egocentric)** | 基于相机位置的几何约束加入 Transformer 自注意力；跨视图自注意力损失 |
| **[9] ASL** | Action Sensitivity Learning | Temporal Action Localization | 轻量 **Action Sensitivity Evaluator** 预测帧重要性，梯度重新加权 + Sensitivity‑Contrastive Loss |
| **[4] FE‑240hz** | Frame‑Event Alignment & Fusion | 高帧率目标追踪（240 Hz） | 跨模态（RGB + Event）对齐+融合模块，显著提升高速场景追踪 |
| **[70] MUTR** | Multi‑modal Unified Temporal Transformer | 视频对象分割 (VOS) 使用文字或音频参照 | 单一 Transformer 同时处理 **文本/音频 + 视频**，两阶段时间信息融合 |

**共性**：强调 **时间信息的精准建模**（帧重要性、跨视角、事件对齐）。  
**区别**：  
- **[4]** 融合 **事件
