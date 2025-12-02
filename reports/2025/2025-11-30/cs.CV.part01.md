# 2025-11-30 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑30 cs.CV 研究动态报告  

**数据来源**：本日收录的 61 篇计算机视觉（cs.CV）论文的标题与摘要。报告严格依据摘要内容编写，未加入任何未出现的信息。专有名词、模型、数据集、方法名称均保持原英文，方便检索与引用。  

---

## 1. 引言  

2025 年底，计算机视觉的研究呈现出 **大模型化、跨模态融合、低标注高效学习、3D 表示压缩与可解释性** 四大主流趋势。本报告将围绕这些热点，对同一方向的多篇工作先做共性概括，再逐篇阐明各自的创新点、实验验证以及潜在影响，帮助读者快速捕捉全局脉络与细节亮点。

---

## 2. 热点方向概览  

| 序号 | 方向 | 代表性工作（≥1 篇） | 关键技术关键词 |
|------|------|---------------------|----------------|
| 1 | 基础模型与跨模态大模型 | **FoundationGait**, **TAP‑CT**, **NeuroFM**, **MM‑ACT**, **SwiftVLA**, **SocialFusion**, **OmniFD** | 自监督预训练、统一 token 空间、任务无关特征、跨模态共享、轻量化 VLA、社会感知 |
| 2 | 3D Gaussian Splatting（3DGS）及压缩/光学增强 | **PolarGS**, **Smol‑GS**, **Feed‑Forward 3DGS Compression**, **Binary‑Gaussian**, **LISA‑3D**, **EmoDiffTalk** | 极坐标偏振、八叉树编码、长上下文自回归、二进制编码、语言引导掩码、情感‑AU 扩散 |
| 3 | 文本驱动编辑与生成（Diffusion/Transformer） | **Dynamic‑eDiTor**, **Multi‑GRPO**, **Lotus‑2**, **TalkingPose**, **Look‑Recite‑Then‑Answer** | 4D‑GS + MM‑DiT、优势估计、确定性流、反馈‑diffusion、知识提示 |
| 4 | 幻觉/鲁棒性抑制 & 偏差发现 | **Optimizing LVLMs**, **IRPO**, **Look‑Recite‑Then‑Answer**, **TRoVe**, **SocialFusion** | On‑policy 偏好、后训练 GRPO、知识提示、静态特征偏差、社会退化 |
| 5 | 新基准与大规模数据集 | **MDW**, **FigEdit**, **HanDyVQA**, **CycliST**, **ChromouVQA**, **DEJIMA**, **ProSeg**, **SlotSPE**, **GMPG (MedGrounder)** | 多数字手写、结构化图表编辑、手‑物交互 QA、循环状态、色盲伪装、日语 V&L、专家多标注、事件建模、通用医学短语 grounding |
| 6 | 低标注或无标注学习 | **TrajDiff**, **DeepPriorCBCT**, **Open4DHOISolver**, **Multilingual Training‑Free Captioning**, **STC**, **Speed‑RL** | BEV‑Diffusion、稀疏视图 CBCT、稀疏接触标注、检索‑增强提示、层次 token 压缩、强化学习加速 |
| 7 | 高效推理、模型压缩与参数共享 | **GroupedMLP / ShallowMLP**, **AFRAgent**, **STC**, **IRPO**, **Speed‑RL**, **CAR‑Net**, **EAG3R**, **PolarGS** | 参数共享、宽度削减、适应性特征归一化、缓存‑剪枝、后训练强化学习、角度不确定性、事件增强、光学先验 |
| 8 | 安全与对抗（物理攻击） | **TESP‑Attack** | 边缘‑Patch、颜色/纹理约束、频域平滑、跨模型迁移 |
| 9 | 视觉‑物理逆向 & 动力建模 | **Seeing the Wind**, **EAG3R**, **PolarGS** | 可微逆渲染、事件‑增强几何、偏振先验 |
| 10| 医疗影像与多模态融合 | **Deep Learning‑Based Early Cancer Detection**, **ProSeg**, **SlotSPE**, **NeuroFM**, **Provenance‑Driven Semantic Reconstruction**, **MedGrounder**, **OmniFD** | 多模态放射基因、专家随机变量、结构化事件、域专用 FM、区块链溯源、通用医学短语、统一伪造检测 |

---

## 3. 方向 1 – 基础模型与跨模态大模型  

### 3.1 共同特征  
- **自监督预训练**：多数工作利用海量无标注数据（图像、视频、3D、医学）进行对比学习或聚类任务，最大化特征通用性。  
- **统一 Token/空间**：将视觉、语言、动作（或 3D）信息映射到同一 token 序列，便于多任务共享。  
- **轻量化或任务‑agnostic**：在保持大模型表达力的同时，强调“少调参、快速迁移”的需求。  

### 3.2 代表性工作  

| 论文 | 关键创新 | 实验/应用场景 |
|------|----------|--------------|
| **FoundationGait** | 第一次提出 **0.13B 参数**、自监督的大规模 **gait foundation model**，在 12 个公开数据集（>2M 步态序列）上预训练。支持 **零样本、微调、多任务**（身份识别、脊柱筛查、抑郁预测、属性估计），在 Gait3D（48%）与 OU‑MVLP（64.5%）实现新纪录。 | 人体识别、健康监测 |
| **TAP‑CT** | 将 **ViT + DINOv2** 适配体积 CT，提出 **深度感知位置编码** 与 **体积增强**，在 105K 体积上自监督预训练，冻结后在多任务（分割、检测、分类）上保持强泛化。 | 医学影像诊断、跨任务特征提取 |
| **NeuroFM** | 专为 **脑组织** 训练的 **foundation model**（NeuroFM），覆盖多种神经退行性疾病的 WSIs，显著提升混合痴呆、海马分割、共济失调等任务的准确率。| 病理学诊断、科研协作 |
| **MM‑ACT** | **Vision‑Language‑Action** 统一模型，采用 **re‑mask 并行解码** 与 **Context‑Shared Multimodal Learning**，在 LIBERO、实物 Franka、RoboTwin2.0 上分别达到 96.3%、72.0%、52.38% 成功率。 | 机器人多模态指令执行 |
| **SwiftVLA** | 通过 **4D Visual Geometry Transformer** + **Fusion Tokens**，在保持轻量（≈ 1/4 参数）情况下实现 **4D 时空推理**，并在推理时可 **去除 4D 分支**，实现 18× 速度提升。| 边缘机器人、AR/VR 控制 |
| **SocialFusion** | 发现 VLM 预训练会导致 **social degradation**（社交信息表征受损），提出 **极简连接 + frozen visual encoder** 的 **SocialFusion**，在 5 项社交感知任务上实现正向迁移，接近任务专用 SOTA。| 人机交互、情感计算 |
| **OmniFD** | 统一 **图像/视频分类、空间/时间定位** 四任务的 **Swin‑Transformer** 编码器 + **cross‑task interaction**，参数下降 63% 仍提升或保持 SOTA（图像分类 +4.63%）。| 伪造检测、内容安全 |

### 3.3 影响与趋势  

- **任务无关的特征库** 正成为医学、安防、机器人等细分领域的“通用插件”。  
- **轻量化大模型**（SwiftVLA、AFRAgent、GroupedMLP）显示在 **边缘部署** 中的可行性，尤其是通过 **参数共享 / 宽度削减** 获得更好训练稳定性。  
- **跨模态一致性**（MM‑ACT、SocialFusion）仍是提升 **推理准确性** 与 **安全性** 的关键，未来可能加入 **多语言、社交情境** 进一步扩展。

---

## 4. 方向 2 – 3D Gaussian Splatting（3DGS）及其压缩/光学增强  

### 4.1 共同特征  
- **基于 Gaussian 颗粒的显式 3D 表示**，兼顾渲染速度与几何精度。  
- **压缩/稀疏化**：利用空间层次结构、长上下文或二进制编码大幅削减存储。  
- **光学先验**（偏振、事件流）在 **极端光照或动态** 环境中显著提升几何恢复质量。  

### 4.2 代表性工作  

| 论文 | 创新点 | 实验/结果 |
|------|--------|------------|
| **PolarGS** | 引入 **DoLP/Angle 偏振** 作为光学先验，提供 **光度校正** 与 **Gaussians 密集化** 两个模块，解决反光、纹理缺失区域的几何歧义。 | 在多种光照/反射数据集上几何误差显著降低。 |
| **Smol‑GS** | 采用 **八叉树位置编码** 与 **熵压缩**，对 **splats** 的特征与坐标同步压缩，实现 **数量级存储减小**，渲染质量保持在 SOTA 水准。 | 在标准 3DGS 基准上最高压缩率 + 视觉质量无退化。 |
| **Feed‑Forward 3DGS Compression** | 使用 **Morton 序列化 + 千级上下文**、细粒度 **space‑channel 自回归熵模型** 与 **注意力变换编码**，在 **inference‑only** 状态下实现 **20×** 压缩。 | 与传统 per‑scene 训练压缩方法相比，压缩后保留更多细节。 |
| **Binary‑Gaussian** | 提出 **二进制‑十进制映射** 将每个 Gaussians 的
