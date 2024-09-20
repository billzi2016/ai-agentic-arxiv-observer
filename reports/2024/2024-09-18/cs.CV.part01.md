# 2024-09-18 · cs.CV · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑18 cs.CV 每日研究动态报告  

**报告结构**  
1. **总体概览**  
2. **热点方向与子主题**  
   - ① 多模态与跨模态学习  
   - ② 扩散/生成模型在特定视觉任务的创新  
   - ③ 医疗影像与诊断辅助（包括病理、牙科、脑功能等）  
   - ④ 3D 重建、姿态估计与多目标跟踪  
   - ⑤ 视觉‑语言大模型（VLM）与 Prompt／Adapter 技术  
   - ⑥ 数据增强、域适应与自监督学习  
   - ⑦ 其它重要趋势（评估基准、伦理与可解释性）  
3. **代表性工作逐篇概述**（按主题排列）  
4. **趋势洞察与未来可能的研究热点**  

> **注**：以下所有专有名词、模型名称、数据集名称均保留英文原文，确保与原文对齐。报告严格依据摘要内容撰写，未出现的推断均已省略。

---

## 1. 总体概览  

本日 75 篇 cs.CV 论文覆盖范围极广，主要聚焦以下几个大方向：

| 方向 | 包含篇数 | 主要技术 | 关键任务 |
|------|---------|----------|----------|
| 多模态与跨模态学习 | 4 | 对比学习、蒸馏、跨模态对齐 | Generalized Category Discovery、视觉‑语言文本识别、道路侧视 BEV、航天姿态估计 |
| 扩散/生成模型创新 | 9 | Diffusion、Stable Diffusion、PoseDiffusion、NeRF、Gaussian Splatting | 痛感合成、姿势骨骼生成、3D 场景分割、视频语义压缩、图像编辑、NeRF‑based说话人生成 |
| 医疗影像/诊断 | 9 | 多实例学习、GAN、Distillation、跨域适应 | 病理 WSI、隐匿疾病自动检测、指纹/牙齿增强、脑‑fMRI 重建、低分辨率人脸识别 |
| 3D 重建 & 姿态估计 | 13 | Transformer、Mamba、Gaussian Splatting、融合网络、RANSAC‑style 2D→3D | 6DoF 物体姿态、SLAM/视觉里程计、3D 目标跟踪、MOT、姿态迁移、手部重建 |
| VLM & Prompt/Adapter | 9 | CLIP、软提示、LLM‑wrapper、Mixture of Prompt | 文本指向识别、场景文本识别、视觉‑语言检索、视频语义压缩、跨模态评估 |
| 数据增强 / 域适应 / 自监督 | 8 | MK‑MMD、Mask Denoise、MoCo‑like 对比学习、Self‑Supervised 用于 fMRI、Source‑Free DA | 红外‑可见图像融合、事件相机 Aug、跨域医疗图像、BDN 视频压缩等 |
| 其它（评估基准、伦理、可解释性） | 3 | 统计评估、Riemannian Langevin、Human‑like Memory | 大模型对齐、远程身份验证公平性、视频生成评估 |

从整体来看，**跨模态、扩散模型、以及大模型的高效适配**是本日最为突出的大趋势。医学影像仍保持强劲创新，尤其在 **弱标注 + 多实例学习** 以及 **跨域迁移** 上取得突破。3D 场景重现方面，**Gaussian Splatting** 与 **Mamba（SSM）** 成为新兴主流，结合 **Diffusion/NeRF** 构建了不少“从 2D→3D” 的跨任务管线。

---

## 2. 热点方向与子主题深入解析  

### 2.1 多模态与跨模态学习  

| 编号 | 论文题目 | 关键创新 | 对齐方式 | 数据集 / 性能提升 |
|------|----------|----------|----------|-------------------|
| 1 | **Multimodal Generalized Category Discovery** | 首个 **MM‑GCD** 框架，把特征空间与输出空间同时对齐；使用 **对比学习 + 蒸馏** 完成跨模态信息融合 | 同时对齐 **feature** 与 **output** 两层 | 在 **UPMC‑Food101** (+11.5%) 与 **N24News** (+4.7%) 达到 SOTA |
| 4 | **Relax DARTS** | 将 **DARTS** 约束放宽，引入 **独立 α 参数训练** 与 **模块输入权重 β**，解决权重共享导致的过拟合 | 通过 **β** 实现细胞对输入的自选 | 四个眼动数据库上实现 SOTA，且可迁移至其他时序多特征任务 |
| 5 | **VL‑Reader** | **Masked Visual‑Linguistic Reconstruction (MVLR)** 与 **Masked Visual‑Linguistic Decoder (MVLD)**，全流程保持 **Vision‑Language** 双向交互 | 编码‑解码阶段统一视语言掩码 | 六大公开场景文字数据集整体 **97.1%**，较前 SOTA +1.1% |
| 13 | **RopeBEV** | 首个针对 **路侧** 多摄像头 BEV 感知系统；提出 **BEV Augmentation**、**CamMask / ROIMask** 以及 **Camera Rotation Embedding** 解决摄像头姿态多样性 | 对齐 **相机坐标系 → BEV**，并使用遮罩机制实现 **可变相机数** | 在真实高速数据集 **RoScenes** 夺冠，验证于 600+ 摄像头、50+ 交叉口的私有数据 |
| 58 | **Qwen2‑VL** | **Naive Dynamic Resolution** + **M‑RoPE**；可动态抽取 **不同分辨率的视觉 token**，并实现统一的图像‑视频处理流 | 采用**多尺度视觉 token**，兼容多分辨率输入 | 2B / 8B / 72B 参数模型，在多模态基准中匹配 **GPT‑4o / Claude3.5‑Sonnet** 水平 |

**共性**：所有工作均把 **跨模态对齐** 视为核心难点，采用 **对比学习、蒸馏或 mask‑reconstruction** 的方式在 **特征层面** 或 **输出层面** 强化互信息。  
**差异**：  
- MM‑GCD 为 **通用分类发现**（类别发现）提供对齐，聚焦 **类别层面的跨模态一致性**。  
- VL‑Reader 与 Qwen2‑VL 更注重 **语言‑视觉交叉暗示**，通过 **mask‑autoencoding** 维持跨模态语义一致。  
- RopeBEV 将 **几何对齐**（摄像头姿态）与 **稀疏/多摄像头** 结合，突出 **空间几何约束**。  

### 2.2 扩散/生成模型在特定视觉任务的创新  

| 编号 | 论文 | 创新点 | 生成对象 | 关键实验/数据 |
|------|------|--------|----------|----------------|
| 2 | **PainDiffusion** | **连续潜空间** 的疼痛表情合成；引入 **pain expressiveness & emotion** 双向控制 | 面部疼痛表情（可实时生成） | 在 **BioVid HeatPain** 上真实感提升 31.2%（偏好率） |
| 11 | **GUNet / PoseDiffusion** | 首个 **diffusion** + **图卷积** 的姿势骨架生成框架；使用 **Cross‑Attention** 解耦关键点 | 文本驱动的人体骨架 | 在多数据集上显著提升 **stability & diversity** |
| 14 | **Free‑VSC** | 将 **Vision Foundation Models (VFMs)** 的语义迁移到 **无监督视频语义压缩**；引入 **动态轨迹预测** 来降低码率 | 视频压缩码流 | 3 类任务、6 数据集均优于现有方法 |
| 15 | **InverseMeetInsert (GEO)** | **几何累积损失** + **Boosted Image Prompt**；无需梯度微调即可实现高保真编辑 | 任意真实图片编辑（局部/全局） | 基于 **Stable Diffusion**，在多种编辑场景保持高保真 |
| 18 | **Neural Encoding for Image Recall** | 探索 **人类记忆式噪声添加** 方案；使用 **预训练模型的 embedding 层** 进行记忆编码 | 单次曝光后图像回忆 | 自然图像 97% 正确率，纹理图像仅 52%（接近随机） |
| 24 | **SymFace** | 引入 **Facial Symmetry Loss**，在身份验证网络中显式约束左右半脸特征相似度 | 人脸识别 | 对所有主流网络提升表现，达成 SOTA |
| 32 | **Generation of Complex 3D Human Motion** | **动作分解‑再组合**：把复合动作拆解为已有的基本动作（LLM 辅助），再用 **diffusion** 拼接 | 未见动作类的 3D 动作 | 在两大数据集上实现对未见动作的有效生成 |
| 43 | **Mixture of Prompt Learning for VLMs** | **软提示混合 + 路由/门控**，解决单一软提示的表达不足与过拟合性 | 各类视觉‑语言下游任务 | 11 个数据集中在 **few‑shot / domain generalization** 上显著提升 |
| 54 | **MoRAG** | **检索增强生成（RAG）** + **motion diffusion**；通过 **LLM** 纠错检索、**空间拼接** 生成未见文字描述的动作 | 文本驱动的人体动作 | 可即插即用提升 motion diffusion 基准 |

**整体趋势**：  
- **Diffusion** 已从 “无约束图像合成” 逐步渗透到 **任务导向的生成**（如疼痛表情、姿势骨骼、动作复合、视频压缩）。  
- **结构层面的约束**（如图卷积、几何损失、对称约束）被频繁加入，以提升 **可控性与一致性**。  
- **Prompt / Adapter** 成为 **大模型微调** 的轻量化手段，尤其在 **VLM** 与 **diffusion** 领域表现突出。

### 2.3 医疗影像与诊断辅助  

| 编号 | 论文 | 任务 | 核心技术 | 数据/实验 |
|------|------|------|----------|-----------|
| 7 | **Agent Aggregator with Mask Denoise (AMD‑MIL)** | WSI 分类 & ROI 定位（弱监督） | **Agent token + Mask / Denoise**，解决注意力的 **实例互信息缺失** | CAMELYON‑16/17、TCGA‑KIDNEY/LUNG，显著领先 SOTA |
| 10 | **Automated detection of underdiagnosed medical conditions via opportunistic imaging** | 利用常规 CT 发掘潜在疾病（肌少症、肝脂肪、腹水） | **Deep Learning** 关联影像表型与报告 / ICD 编码差异 | 2,674 例 CT，发现真实诊断率与编码率之间巨大差距（0.5%‑30.7%） |
| 22 | **Latent fingerprint enhancement** | 潜指纹细化用于 **细粒度特征匹配** | **GAN + min‑utiae + orientation field** 双向约束 | 两大公开数据集，识别率显著提高 |
| 25 | **EFCM** | 大模型在医学图像（视网膜、胸片、病理）上的 **压缩+微调** | **Feature Projection Distillation + TransScan**，两阶段蒸馏 | 在 **RETFound / MRM / BROW** 系列模型上 ACC +4.33%，AUC +5.2% |
| 31 | **LLM‑wrapper** | **黑盒** 适配 VLM 用于 **指代表达理解**（REC） | **LLM 选框 + Zero‑shot VLM**，无需模型内部访问 | 多数据集、跨模型表现显著提升 |
| 51 | **Brain‑Streams** | fMRI → 图像重建（多模态指导） | 将 **语义/视觉信息** 分别映射为 **文本 / 视觉嵌入**，驱动 **LDM** 生成 | 在自然图像 fMRI 数据集上取得更细粒度的重建质量 |
| 62 | **Self‑Supervised Pre‑training for fMRI Time‑series Transformer** | ASD 诊断（功能磁共振） | **随机 ROI 掩码** 预训练 → **Transformer**；比从零训练提升 10.8% AUC | 两公开 fMRI 数据集，5‑fold CV |
| 63 | **Large‑scale study of remote identity verification equity** | 评价 **商业身份验证系统** 的公平性 | 统计对比 **年龄/性别/种族/肤色** 四类指标 | 3,991 人，2 套系统公平，2 套出现显著种族/肤色偏差 |
| 64 | **Large Language Models are Strong AVSR Learners** | 音视频语音识别（VSR/AVSR） | **LLM + Audio/Video encoders + LoRA**，冻结主干仅调投影 | LRS3 上 **WER 0.79%（ASR） / 0.77%（AVSR）**，创下新纪录 |

**共性**：  
- **跨模态特征对齐**（视觉 ↔ 语言 ↔ 生理信号）是提升诊断或重建质量的关键。  
- **弱监督 / 多实例学习**（如 AMD‑MIL）在病理大图这种缺少细粒标注的场景中显著提升可解释性。  
- **蒸馏 / 效率压缩**（EFCM、Free‑VSC、GUNet）是把大模型迁移到资源受限医疗设备的主要手段。  

### 2.4 3D 重建、姿态估计 & 多目标跟踪  

| 编号 | 论文 | 任务 | 方法亮点 |
|------|------|------|----------|
| 3 | **DAF‑Net** | 红外‑可见图像融合 | **Restormer + INN** 双编码 + **MK‑MMD** 对齐 |
| 6 | **SPNv3** | 单目航天姿态估计 | **Vision Transformer + 大规模数据增强 + Transfer‑Learning**, 完全基于**合成**数据桥接域差距 |
| 8 | **Gradient‑Driven 3D Segmentation & Affordance Transfer (Gaussian Splatting)** | 2D mask → 3D 高效分割 + 少量标注的**affordance** 转移 | **Masked gradients** 作为投票，兼具 **Gaussians 剪枝(‑21%)** |
| 9 | **SRIF** | 语义形状配准 | **Diffusion‑based 图像插值 + 3D Gaussian Splatting + Normalizing Flow** |
| 16 | **Exploring Gaze Pattern Differences** | ASD 与 TD 儿童的凝视模式聚类 | **内部聚类有效度指标** (Silhouette 等) + 预测模型，AUC 81% |
| 17 | **RockTrack** | 多摄像头 3D MOT | **Tracking‑By‑Detection** + **置信度引导预处理** + **几何+外观关联**；在 nuScenes 达 59.1%
