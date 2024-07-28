# 2024-07-26 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑07‑26 cs.CV 每日研究动态报告  
**数据来源**：当天 arXiv cs.CV 类别共 49 篇论文（标题 + 摘要）。报告全部基于摘要内容撰写，未进行任何捏造或推断，所有专有名词、模型、数据集均保留原文英文形式。  

---

### 一、当天的研究热点概览  

| 热点方向 | 涉及篇数 | 关键议题 |
|----------|----------|----------|
| **模型压缩与高效推理** | 3（[1]、[12]、[37]） | Vision Transformer 量化、非因果 State‑Space、量子非局部网络 |
| **深度视觉‑多模态融合** | 9（[2]、[4]、[5]、[9]、[10]、[13]、[31]、[35]、[41]） | 深度估计、医学诊断、红外舰船检测、缺失标签多标签、点云跨域、领域通用分割、场景图、跨模态对齐、持续类别发现 |
| **医学影像专项** | 7（[6]、[11]、[26]、[27]、[28]、[32]、[46]） | 情绪调节‑fMRI、皮肤癌‑ViT、LBP 优化、眼科超声、细胞核分割、快捷学习防止 shortcut、深度伪造检测 |
| **生成模型与视觉编辑** | 7（[7]、[8]、[24]、[25]、[34]、[44]、[48]） | Answerability Fields、事件‑视频自监督、Auto‑DragGAN、Diffusion‑Robust、可扩展舞蹈生成、Gaussian‑Splatting、增广对比解码 |
| **3D 重建与视角推理** | 6（[14]、[19]、[30]、[38]、[39]、[47]） | NLOS 成像、增量视角选择、三相相机数据、无监督 Canonical Map、对象‑地面共同重建、点击式对象分割 |
| **高分辨率/大规模视觉任务** | 5（[20]、[23]、[42]、[43]、[45]） | Dilated Strip Attention、Gigapixel 跟踪、稀疏细化分割、漫画理解、灵活 GCN‑姿态 |
| **鲁棒性、迁移与对抗** | 5（[10]、[25]、[33]、[36]、[40]） | 关系先验蒸馏、Diffusion‑对抗鲁棒、历史一致性、源‑自由主动适配、图‑LLM 解绑 |
| **新数据集与基准** | 5（[5]、[20]、[21]、[30]、[43]） | 红外舰船+场景、图像恢复、图像‑事实验证、三相相机、漫画理解 |

> **趋势解读**  
1. **“Transformer → State‑Space → Quantum”**：在追求更低时间/空间复杂度的同时，研究者正从 ViT 量化（[1]）转向 SSM/SSD（[12]）并探索量子并行（[37]）的潜在加速路径。  
2. **“多模态融合＋阶段式成本控制”**：从医学 AD 诊断（[4]）到深度估计（[2]）再到场景图生成（[31]），普遍采用 **逐阶段/可选模态** 的设计，以在保证性能的前提下降低采集成本。  
3. **“自监督+隐式神经表示”**：事件‑视频重建（[8]）和 NLOS 成像（[14]）均通过**隐式网络（INR）**直接建模物理过程，摆脱对合成标签或光流的依赖。  
4. **“大模型+细粒度评估”**：图像描述评估（[15]）和漫画理解（[43]）等工作显示，随着大语言模型/大视觉模型的出现，传统的单一指标已难以满足解释性需求，出现 **层次化、局部化** 的新评估体系。  
5. **“数据驱动的安全与公平”**：从依赖数据的对抗增强（[25]）到 **无源数据的主动适配**（[36]）再到 **依赖大语言模型的因果 disentangle**（[40]），安全与公平已成为新的技术驱动点。

---

### 二、按主题详细拆解（每篇的核心贡献、方法特点、实验场景与亮点）

#### 1. 模型压缩与高效推理  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/数据集 | 亮点 |
|------|------|----------|----------|--------------|------|
| **[1]** | Mixed Non‑linear Quantization for Vision Transformers | 提出 **层级非线性量化混合策略**，依据 **SQNR 差分** 为每个非线性层挑选最合适的量化方法。 | 通过对每个非线性操作分别使用 I‑BERT、FQ‑ViT、I‑ViT 中的最优方案，实现 **混合非线性量化**。 | ViT、DeiT、Swin，在 8‑bit 与 6‑bit 两种位宽下评测。 | 在同等位宽下比单一量化提升 **0.6%p（8‑bit） / 19.6%p（6‑bit）**，并在训练时间受限时仍领先。 |
| **[12]** | VSSD: Vision Mamba with Non‑Causal State Space Duality | 将 **State Space Duality (SSD)** 由因果改为 **非因果**，通过 **多扫描（multi‑scan）** 融合实现全局依赖。 | 只保留隐藏状态与 token 交互的相对权重，去除绝对 magnitude，结合多方向扫描实现非因果感受野。 | 在 ImageNet 分类、COCO 检测、ADE20K 分割等多项基准上验证。 | 超越所有现有 SSM‑based 视觉模型，兼具 **性能 + 效率** 双提升。 |
| **[37]** | A Scalable Quantum Non‑local Neural Network for Image Classification | 设计 **Quantum Non‑Local Neural Network (QNL‑Net)**，利用量子纠缠实现高效的全局特征交互。 | 采用量子并行计算代替经典 O(N²) 的非局部相似度计算；在模拟器上实现二分类任务。 | MNIST、CIFAR‑10（二分类）模拟实验。 | 在保持 **更少 qubits** 的前提下取得 **SOTA** 二分类精度，展示量子‑非局部思路的可行性。 |

> **趋势**：从经典位宽量化到基于状态空间的全局建模，再到量子非局部计算，体现了 **“压缩‑全局‑量子”** 的递进路线。

#### 2. 深度视觉‑多模态融合  

| 编号 | 题目 | 任务 & 场景 | 方法核心 | 使用的数据/基准 | 关键实验结果 |
|------|------|-------------|----------|-------------------|----------------|
| **[2]** | HybridDepth: Robust Metric Depth Fusion by Leveraging Depth from Focus and Single‑Image Priors | **稠密深度估计**（融合焦点栈 + 单张图深度先验） | 使用移动设备获取 **focal stack**，并通过 **单图深度网络** 提供结构先验；端到端服务器‑GPU 推理。 | DDFF12、NYU Depth V2、ARKitScenes、Mobile Depth | 在 NYU、DDFF12 上超越 SOTA；零样本迁移到 ARKitScenes **显著提升** 结构细节。 |
| **[4]** | A Progressive Single‑Modality to Multi‑Modality Classification Framework for Alzheimer's Disease Sub‑type Diagnosis | **AD 早期分型诊断**，降低多模态采集成本 | ① **文本 disentanglement 网络** 处理低成本表格数据；② **模态融合模块** 分阶段对齐低‑高成本特征；③ **渐进分类器** 可随新模态加入。 | 公开 AD 数据集 + 自采集在家数据，合计 8280 例 | 在所有子任务上 **显著优于** 现有 SOTA，且实现 **成本‑性能平衡**。 |
| **[5]** | SMPISD‑MTPNet: Scene Semantic Prior‑Assisted Infrared Ship Detection Using Multi‑Task Perception Networks | **红外舰船检测**（复杂海岸场景） | ① **Scene Semantic Extractor (SSE)** 提供专家知识场景先验；② **多任务感知模块**（梯度 + 场景分割）提升小/暗目标检测；③ **Soft Fine‑tuning** 抑制数据增强噪声。 | 新建 **IRSDSS**（红外船只+场景分割）数据集 | 在所有对比 SOTA 上 **显著提升** 检测召回率与误报率。 |
| **[9]** | Text‑Region Matching for Multi‑Label Image Recognition with Missing Labels (TRM‑ML) | **多标签图像识别**（标签缺失） | ① **类别感知区域** 与文本做 **一对一** 匹配（Text‑Region Matching）；② **多模态对比学习** 缩小文本‑视觉差距；③ **多模态类原型** 生成伪标签。 | MS‑COCO、PASCAL VOC、Visual Genome、NUS‑WIDE、CUB‑200‑211 | 在全部基准上 **大幅领先** 现有 VLP‑prompt‑tuning 方法。 |
| **[10]** | Boosting Cross‑Domain Point Classification via Distilling Relational Priors from 2D Transformers | **点云跨域分类**（UDA） | 从大规模 2D **Transformer** 中冻结抽取 **关系先验**，并通过 **在线蒸馏** 正则化 3D 学习；引入 **Mask‑based 自监督** 用多视图图像特征重建点云局部。 | PointDA‑10、Sim‑to‑Real | 统一 **SOTA** 跨域表现，验证 **2D‑3D 关系迁移** 的有效性。 |
| **[13]** | Learning Spectral‑Decomposed Tokens for Domain Generalized Semantic Segmentation | **DGSS**（风格迁移） | 将冻结 VFM 特征 **频域分解** 为 **相位 (content)** 与 **幅度 (style)**，分别经 **可学习 token** 处理；利用 **注意力优化** 在推理时平衡 style‑affected 表征。 | 多源风格转移数据集（如 GTA5 → Cityscapes） | 取得 **SOTA** 跨域分割精度，证明 **频域 token 学习** 的有效性。 |
| **[31]** | BCTR: Bidirectional Conditioning Transformer for Scene Graph Generation | **场景图生成**（实体‑关系交互） | **双向条件因式分解** 在语义对齐空间内实现实体 ↔ 谓词 **互相增强**；加入 **随机特征对齐 (RFA)** 通过预训练模型蒸馏多模态知识。 | Visual Genome、Open Image V6 | **SOTA** 关系预测，尤其在 **未见关系** 的零样本推断上有显著提升。 |
| **[35]** | Unifying Visual and Semantic Feature Spaces with Diffusion Models for Enhanced Cross‑Modal Alignment (MARNet) | **视觉‑语义对齐**（提升分类鲁棒性） | 基于 **Diffusion 重建** 的 **跨模态对齐模块**，对视觉噪声具有自适应平滑；配合 **跨模态重建** 促进特征统一。 | Vireo‑Food172、Ingredient‑101 | 在两套基准上 **显著提升** 分类准确率，且为 **Plug‑and‑Play** 组件。 |
| **[41]** | Effective Prompt Pool Learning for Continual Category Discovery (PromptCCD / PromptCCD++) | **持续类别发现**（开放世界，无标签流） | ① **Gaussian Mixture Prompt (GMP)** 将每个高斯混合分量视作类原型与动态 Prompt；② **Part‑Level Prompting (PLP)** 将 Prompt 池细化为 **部件级**，实现更细粒度的对象表示。 | 多个通用与细粒度数据集（CIFAR‑100、ImageNet‑100 等） | 在 **发现新类别** 的精度、召回率上均领先，证明 **Prompt‑Pool** 在 CCD 中的强大适配能力。 |

> **趋势**：**“阶段式多模态，先易后难”**——从低成本单模态到可选高价模态的渐进式框架（[4]、[2]），以及 **“跨域先验蒸馏”**（[10]）等方式，体现了 **成本效益最大化** 的研究导向。

#### 3. 医学影像专项  

| 编号 | 题目 | 医学任务 | 方法亮点 | 数据/基准 | 关键成果 |
|------|------|----------|----------|-----------|----------|
| **[6]** | Neural Modulation Alteration to Positive and Negative Emotions in Depressed Patients | **情绪加工‑抑郁 fMRI** 区分正负情绪 | 构建 **positive/negative emotion atlases (PEA/NEA)**，使用机器学习对 atlas 区域进行分类 | 小样本 fMRI（健康 vs 抑郁） | 使用 PEA/NEA 的分类准确率 **>0.70**，显著优于全脑 Atlas；定位 **8**（负）/**15**（正）功能簇差异。 |
| **[11]** | Skin Cancer Detection utilizing Deep Learning: Classification of Skin Lesion Images using a Vision Transformer | **皮肤癌（黑色素瘤）诊断** | 采用 **ViT‑L32 & ViT‑L16** 预训练模型，与传统 Decision Tree、KNN、CNN 对比 | 公开皮肤病图像库（ISIC 等） | ViT‑L32 **准确率 91.57%**、召回率 58.54%；ViT‑L16 **准确率 92.79%**、召回率 56.10%，展示 **ViT** 在医学图像细粒度分类的潜力。 |
| **[26]** | Local Binary Pattern (LBP) Optimization for Feature Extraction | **纹理特征 (人脸/表情)** 优化 | 将 LBP 分解为 **3 矩阵**，固定两矩阵并用 **SVD** 优化可学习矩阵；得到 **最优 LBP** 组合。 | 人脸图像、表情识别数据集 | 在 **人脸检测 / 表情识别** 上显著提升分类准确率，证明 **数学结构化优化** 可增强传统特征。 |
| **[27]** | A Labeled Ophthalmic Ultrasound Dataset with Medical Report Generation Based on Cross‑modal Deep Learning | **眼科超声 + 报告自动生成** | 构建 **4,858 张三模态（图像、血流、报告）** 数据集
