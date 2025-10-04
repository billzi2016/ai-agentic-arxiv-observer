# 2025-10-03 · cs.CV · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑03 cs.CV 当日研究动态报告  

**文献数量**：71 篇  
**覆盖范围**：深度生成模型、三维重建、运动合成、医学影像、视觉‑语言模型（VLM）鲁棒性、视频长时序理解、对抗防御、跨模态检索等。  
**报告原则**：  
- 仅依据摘要材料编写，严禁凭空推断。  
- 所有专有名词、模型、数据集名称均保持英文原文。  
- 结构化、层次分明，面向科研工作者与非专业读者，兼具科普与技术深度。  

---  

## 1️⃣ 热点方向概览  

| 方向 | 涉及篇数 | 关键技术/关键词 |
|------|----------|----------------|
| **生成模型的持续学习 & 噪声优化** | 3 | FunLoRA、Smart‑GRPO、Latent Diffusion Unlearning |
| **高效/稀疏视图的 3D 重建（Gaussian Splatting）** | 3 | FSFSplatter、From Tokens to Nodes、Dynamic Prompt Generation |
| **动作/意图驱动的运动合成** | 2 | MoGIC、MonSTeR |
| **医学影像的跨模态分类、检测、分割** | 7 | HGCD‑BT、Align Your Query、Med‑K2N、DuPLUS、PEaRL、LEAML、SpineBench |
| **视觉‑语言模型（VLM）在鲁棒性、适配、解释性方面的进展** | 9 | BCA+、CAW、MaskCD、Reasoning Riddles、Zero‑Shot Robustness、Training‑Free OoD Seg、Prov…等 |
| **长时序视频理解与关键帧采样** | 4 | AdaRD‑Key、Long‑Form Video (TIT‑Score)、Dynamic Prompt (AdaRD‑Key)、Streaming Drag‑Oriented Manipulation |
| **对抗攻击防御、测试时防御** | 4 | Sequence‑Preserving Dual‑FoV、Test‑Time Defense via Stochastic Resonance、UniShield、Test‑Time Adaptation (BCA+) |
| **跨模态检索 & 多模态大模型** | 3 | Retrv‑R1、Multimodal Carotid Risk Stratification、MonSTeR |
| **其它新颖方向** | 13 | 语义‑几何特征在辐射场（SPINE），图像‑文本合成（GeoComplete、ROGR），基于微分隐私的未学习（Latent Diffusion Unlearning）等 |

> **整体趋势**：① **参数高效微调（PEFT、LoRA）** 成为生成模型、医学影像与 VLM 领域的标配；② **几何信息（深度、相机姿态、点云）** 与 **视觉特征** 的联合建模在 3D 重建、图像完成、图像‑文本对齐中显著提升质量；③ **跨模态推理和意图建模** 正从“单向映射”转向 **多模态协同、因果理解**；④ **测试时自适应与无监督防御** 逐渐取代昂贵的离线微调，面向 **实时部署**（自动驾驶、工业检测）变得更可行。

---  

## 2️⃣ 代表性工作细分  

### 2.1 生成模型的持续学习与噪声优化  

| 论文 | 主要贡献 | 方法亮点 | 任务/数据集 | 关键实验/指标 |
|------|----------|----------|--------------|----------------|
| **Deep Generative Continual Learning using Functional LoRA: FunLoRA** | 通过 **功能化 Low‑Rank Adaptation (FunLoRA)**，在增量学习中仅用当前任务真实数据即可防止灾难性遗忘。 | - LoRA 只使用 rank‑1 矩阵；<br>- 通过函数映射在训练时动态提升矩阵秩，实现 **参数高效微调**。<br>- 采用 **flow‑matching** 生成模型（从零训练）。 | 连续图像/文本生成任务（未标明具体数据集），对比基于 **Diffusion** 的 SOTA。 | 在分类准确率上超越 Diffusion 基线，且 **显著降低显存占用与采样时间**（仅使用当前任务数据）。 |
| **Smart‑GRPO: Smartly Sampling Noise for Efficient RL of Flow‑Matching Models** | 首次针对 **Flow‑Matching**（确定性）模型引入 **强化学习 (RL)**，通过 **噪声优化** 改进生成质量与人类对齐。 | - 迭代搜索噪声候选并使用奖励函数评估；<br>- 将噪声分布逐步推向高奖励区域。 | 文本‑到‑图像生成（Flow‑Matching） | 与随机噪声基线相比，**奖励分数与视觉质量** 同时提升，验证 RL 可在确定性框架中实现。 |
| **Latent Diffusion Unlearning** | 在 **潜在扩散模型** 中实现 **模型级未学习**（unlearnable）样本生成，防止未经授权的个性化。 | - 在 **潜在空间** 进行 **轨迹偏移**（latent trajectory shift），交替进行去噪与逆向过程。<br>- 保持高感知质量（PSNR/SSIM 提升 8‑10%），并抵御五类逆向攻击。 | 4 大公开数据集（未列出） | 实现 **图像不可逆** 的防护，兼顾 **视觉保真** 与 **隐私安全**。 |

### 2.2 高效/稀疏视图的 3D 重建（Gaussian Splatting 系列）  

| 论文 | 主要贡献 | 方法亮点 | 数据集 | 关键指标 |
|------|----------|----------|--------|----------|
| **FSFSplatter: Build Surface and Novel Views with Sparse‑Views within 2 min** | 在 **稀疏自由视图** 场景下实现 **快速表面重建**（≤2 min）。 | - 大 Transformer 编码多视图图像 → **Self‑splitting Gaussian head** 生成稠密 Gaussians。<br>- **Contribution‑based pruning** 消除漂浮点；<br>- 通过 **可微相机参数** 与深度/特征监督抑制过拟合。 | DTU、Replica、BlendedMVS | 在上述 3 大基准上 **显著超越** 现有 SOTA Gaussian‑Splatting 方法。 |
| **From Tokens to Nodes: Semantic‑Guided Motion Control for Dynamic 3D Gaussian Splatting** | 为 **动态场景** 引入 **语义+运动感知** 的点云稠密控制。 | - 将 **Vision foundation model** 提供的 **Patch‑Token‑Node** 对应关系用于 **运动自适应压缩**。<br>- 用 **Spline‑based trajectory** 替代 MLP‑deformation，提升平滑性。 | 未列出（动态图像序列） | 在复杂动态场景中 **重建质量与运算效率** 均有显著提升。 |
| **Dynamic Prompt Generation for Interactive 3D Medical Image Segmentation Training**（虽聚焦交互分割，但使用 **动态体素提示**） | 通过 **体素级交互提示** 与 **内容感知裁剪** 加速 3D 医学图像分割的交互式训练。 | - 模拟真实用户交互的 **提示生成**；<br>- 只在单 GPU 上实现 **实时** 训练。 | Foundation Models for Interactive 3D Biomedical Image Segmentation 竞赛 | 在赛事上取得 **Dice 0.6385，NSD 2.5671** 等领先成绩。 |

### 2.3 动作/意图驱动的运动合成  

| 论文 | 主要贡献 | 方法亮点 | 数据集 | 关键指标 |
|------|----------|----------|--------|----------|
| **MoGIC: Boosting Motion Generation via Intention Understanding and Visual Context** | 将 **意图建模** 与 **视觉先验** 融入多模态运动合成，提升可控性与细节保真度。 | - **Mixture‑of‑Attention** 机制实现局部 token‑motion 对齐。<br>- 新建 **Mo440H**（440 h，21 个数据集）大规模基准。 | HumanML3D、Mo440H | **FID** 分别下降 **38.6% / 34.6%**；在 **motion captioning** 上超越 LLM‑based 方法。 |
| **MonSTeR: a Unified Model for Motion, Scene, Text Retrieval** | 首个 **Motion‑Scene‑Text** 三模态检索模型，捕获 **意图‑场景‑动作** 的高阶依赖。 | - **统一潜在空间** 通过 unimodal 与 cross‑modal 表征耦合。<br>- 支持 **零样本** 场景对象放置与动作描述生成。 | 多任务检索基准（未列出） | 在检索任务上 **显著超越** 仅使用 unimodal 表征的三模态模型。 |

### 2.4 医学影像的跨模态分类、检测与分割  

| 论文 | 主要贡献 | 方法亮点 | 数据集 | 关键指标 |
|------|----------|----------|--------|----------|
| **Hierarchical Generalized Category Discovery for Brain Tumor Classification (HGCD‑BT)** | 首次在 **层级化 GCD** 框架下处理脑肿瘤的已知‑未知类别发现。 | - **层级聚类 + 对比学习**；<br>- **半监督层级聚类损失**。 | OpenSRH（Raman 病理）、Digital Brain Tumor Atlas（H&E） | **准确率提升 28%**；对未见类别识别显著增强。 |
| **Align Your Query: Representation Alignment for Multimodality Medical Object Detection** | 引入 **Modality Tokens** 与 **MoCA**（Multimodality Context Attention）对 **DETR‑style** 检测器的查询进行跨模态对齐。 | - **QueryREPA** 预训练阶段使用 **对比损失** 对齐查询与模态 token。 | 多模态医学数据（CXR、CT、MRI） | 在 **AP** 上持续提升，且 **无额外架构改动**。 |
| **Med‑K2N: Flexible K‑to‑N Modality Translation for Medical Image Synthesis** | 解决 **K→N** 多模态医学图像生成中的 **贡献权重、质量控制、模态一致性** 三大难题。 | - **PreWeightNet / ThresholdNet / EffiWeightNet** 三模块自适应学习权重；<br>- **CMIM**（Causal Modality Identity Module）通过 **VLM** 保持模态身份。 | 多个公开医学数据集（未具体列） | 在所有基准上 **显著领先** 现有方法。 |
| **DuPLUS: Dual‑Prompt Vision‑Language Framework for Universal Medical Image Segmentation and Prognosis** | 将 **层级文本 Prompt** 融入 **vision‑language** 统一框架，实现 **跨模态分割 + 预后预测**。 | - **双 Prompt（层级+任务）**；<br>- 参数高效微调支持 **快速新任务适配**。 | 10 种医学任务（30+ 器官/肿瘤） | 在 8/10 数据集上 **超越** SOTA，预后任务 CI = 0.69。 |
| **PEaRL: Pathway‑Enhanced Representation Learning for Gene and Pathway Expression Prediction from Histology** | 用 **通路激活**（ssGSEA）代替单基因，提升跨模态解释性。 | - **Transformer** 编码通路向量；<br>- **对比学习** 对齐组织学特征。 | 3 大癌症 ST 数据集（乳腺/皮肤/淋巴结） | **Pearson** 相关提升 **58.9%（基因）/20.4%（通路）**。 |
| **LEAML: Label‑Efficient Adaptation to Out‑of‑Distribution Visual Tasks for MLLMs** | 通过 **伪问答生成 + caption distillation** 在少量标注下适配医学 VLM。 | - 只更新 **question‑answer 相关神经元**；<br>- 兼顾 **无标签数据的自监督**。 | 胃肠内镜 VQA、体育 VQA | 在极低标注下 **持续优于** 标准微调。 |
| **SpineBench / SpineMed‑450k**（两篇合并） | 创建 **脊柱层级多模态** 数据集（450k 指令）与 **SpineBench** 基准，评估 LVLM 在 **脊柱部位推理** 的表现。 | - 多模态（X‑ray/CT/MRI）+ 细粒度 **部位标签**；<br>- 基于 LLM‑LLM 双阶段生成的 **临床指令**。 | SpineMed‑450k（450k 指令） | 现有 LVLM 在 **部位‑层级推理** 明显不足；专门微调后 **显著提升**。 |

### 2.5 视觉‑语言模型（VLM）在鲁棒性、适配与解释性方面的进展  

| 论文 | 主要贡献 | 方法亮点 | 数据集/任务 | 关键实验 |
|------|----------|----------|-------------|----------|
| **Bayesian Test‑time Adaptation (BCA+) for Object Recognition and Detection with VLMs** | **训练‑无关** 的 **贝叶斯后验** 适配框架，统一 **识别 + 检测**。 | - **动态缓存** 保存类嵌入、尺度、先验；<br>- 通过 **不确定性‑加权融合** 实现双适配。 | CLIP / Grounding‑DINO 基础模型 | 在多个识别与检测基准上 **SOTA**（不需反向传播）。 |
| **Zero‑Shot Robustness of Vision‑Language Models Via Confidence‑Aware Weighting (CAW)** | 通过 **Confidence‑Aware loss** 与 **特征对齐正则** 提升 **零样本对抗鲁棒性**。 | - 对 **不确定** 对抗样本放大 KL 散度；<br>- 保持 **语义一致性**。 | TinyImageNet + 14 其他数据集，攻击采用 **AutoAttack** | 在 **Clean / Robust** 准确率上均超过 **PMG‑AFT、TGA‑ZSR**，且显存更省。 |
| **MaskCD: Mitigating LVLM Hallucinations by Image Head Masked Contrastive Decoding** | 利用 **LVLM 的 Image Head** 进行 **对比解码**，显著削弱幻觉。 | - 将 **Image Head** 掩码化生成对比样本；<br>- 在 **LLaVA‑1.5‑7b、Qwen‑VL‑7b** 上评估。 | CHAIR, POPE, AMBER, MME 等 4 大基准 | 取得
