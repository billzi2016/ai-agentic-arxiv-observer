# 2022-07-27 · cs.CV · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑07‑27 cs.CV 当日研究动态报告  

**全文基于 69 篇论文的标题与摘要撰写，严格遵守原文信息，不进行任何捏造或推断。**  
文中所有专有名词、模型、数据集、方法均保留原英文写法，以便读者检索。报告结构层次分明，兼具科研深度与科普可读性，围绕 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 四大板块展开，力求对每篇论文的核心贡献、技术要点、任务场景、实验对象或应用方向进行完整覆盖。

---

## 1️⃣ 热点方向概览  

| 方向 | 关键技术关键词 | 关注的核心问题 | 代表性论文数量（在本批次中） |
|------|----------------|----------------|------------------------------|
| **自监督预训练 & 变分/离散表示** | Masked Language Modeling、Masked Image Modeling、Vector Quantization、对比学习、离散 VAE、dVAE、CMAE、Point‑BERT、McP‑BERT | 如何在大规模无标签数据上学习通用视觉表征；如何缓解点云、图像、视频等跨模态的 token 歧义 | 4（[1]、[49]、[29]、[13]） |
| **Transformer 与混合架构** | ViT、Hybrid CNN‑ViT、Temporal Patch Shift、Graph Convolutional Network、Self‑attention、跨模态注意力 | ① 计算/内存瓶颈（尤其在视频/3D） ② 缺失局部感受野 ③ 跨模态信息融合 | 12（[6]、[17]、[24]、[34]、[36]、[41]、[46]、[47]、[57]、[65]、[66]、[67]） |
| **跨域/源自由迁移学习** | Source‑Free DA、Domain Randomization、对比图像合成、GPS‑基准、Uncertainty‑based VQA、极化图像合成 | 数据分布差异、标注缺失、隐私/安全限制 | 6（[3]、[4]、[5]、[11]、[12]、[48]） |
| **三维点云 & 3D 视觉** | Point‑BERT、GNN、图谱频谱攻击、6‑DoF Pose、NeRF、NeRF‑Transformer、混合 CNN‑ViT、3D 立体 | 点云的离散化、稀疏标注、对抗鲁棒、实时渲染 | 7（[1]、[20]、[42]、[44]、[45]、[60]、[63]） |
| **视频理解 & 运动分析** | Action Recognition、Temporal Patch Shift、视频帧插值、视频遮罩、视频去模糊、视频异常检测、视频定位、时序记忆 | 长时序建模、空间‑时间计算效率、模糊/异常检测的实时性 | 9（[6]、[26]、[27]、[30]、[57]、[58]、[65]、[68]、[69]） |
| **多模态‑语言‑视觉推理** | KVQA、视觉语言 grounding、自然语言视频定位、视频转场推荐、视觉不兼容检测、跨模态检索| 多源信息融合、语言‑视觉对齐、外部知识噪声 | 7（[4]、[13]、[40]、[41]、[42]、[46]、[62]） |
| **轻量化、可适配与硬件友好模型** | MobileNet‑V2‑PTA、Adaptive Sampling、LPS‑Net、CETNets、Post‑Train Adaptive、模型剪枝、参数压缩 | 在移动/嵌入式端实现高精度低时延 | 8（[33]、[43]、[53]、[54]、[55]、[56]、[58]、[59]） |
| **安全、对抗与鲁棒** | Trojan‑Attack、Bit‑Flip、对抗样本、噪声标签、Hard‑to‑Easy、图谱噪声校正、GAN‑监督、异常检测 | 人工干预、模型可信度、数据噪声、对抗防护 | 9（[20]、[35]、[36]、[38]、[44]、[45]、[50]、[51]、[64]） |

> **趋势小结**：  
> 1. **自监督 + 对比学习** 正在成为点云、图像、视频统一的预训练范式，出现 “多选 Token” (McP‑BERT) 与 “对比‑MAE” (CMAE) 的融合。  
> 2. **Transformer** 仍是热点，但大量工作聚焦 **计算效率**（Temporal Patch Shift、轻量化注意力、插件式模块）和 **局部感受野注入**（卷积嵌入、GCN‑辅助）。  
> 3. **跨域迁移** 趋向 **source‑free** 与 **隐私友好**（如萌芽的 FedSA、Sticker‑Intervention），并结合 **几何约束**（GPS‑GLASS、NeRF‑Transformer）。  
> 4. **3D 与点云安全** 研究从 **编码/解码层** （点云攻击、NeRF 统一）延伸到 **几何物理约束**（光学逆合成、GAN‑指引的判别器）。  
> 5. **视频任务** 正在向 **单帧‑多任务、记忆增强** 与 **实时轻量化**（Temporal Patch Shift、MMP‑guided 去模糊）方向收敛。  
> 6. **多模态推理** 逐步加入 **知识不一致度**、**显式知识融合**（KVQA、VICTOR）以及 **自监督语言‑视觉对齐**（SiRi、Visual Grounding）。  
> 7. **轻量化设计** 通过 **结构化搜索、硬件感知的卷积嵌入**、**动态采样** 等手段实现 **秒级推理** 与 **高效训练**（PTA、LPS‑Net、CETNets）。  
> 8. **安全/可信** 关注从 **对抗噪声**（bit‑flip Trojan）到 **标注噪声**（NICEST）再到 **概念漂移**（ADAPTIVE GMM），呈现**完整生态链**。

---

## 2️⃣ 代表性工作细分与核心贡献  

下面按照上述热点方向，对同一方向的多篇论文先给出 **共性概括**，随后逐篇阐述 **差异化亮点** 与 **实验细节**。

### 2.1 自监督预训练与多样化 Token 表示  

| 论文 | 关键创新 | 任务/数据集 | 主要实验结果 |
|------|----------|--------------|--------------|
| **[1] McP‑BERT** | 在 Point‑BERT 基础上取消单选 token 限制，提供 **多选 token** 作为监督；利用 transformer 高层语义进一步精炼 token 监督。 | 点云分类（ModelNet40、ScanObjectNN）、Few‑shot 分类、Part Segmentation | ModelNet40 94.1%（突破 94%），ScanObjectNN 最难设置 84.28%，在 few‑shot 场景刷新 SOTA。仅带来 **几乎无额外计算**。 |
| **[29] Deep Clustering with Features from Self‑Supervised Pretraining** | 将 **更大规模的自监督特征提取模型**（如在 ImageNet 上预训练的 ViT）直接迁移到聚类阶段，省去二阶段自监督微调。 | CIFAR‑10/100、STL‑10（聚类准确率） | 分别取得 94.0% / 55.6% / 97.9% 的聚类准确率，显著超过前作 84.3% / 47.7% / 80.8%。 |
| **[49] Contrastive Masked Autoencoders (CMAE)** | 将 **对比学习** 与 **Masked Image Modeling** 融合：在线支路做 MAE 重构，动量支路做对比；引入 **pixel shifting** 与 **feature decoder** 使 CL 与 MIM 兼容。 | ImageNet分类（Top‑1 85.3%），ADE20K 语义分割（mIoU 52.5%） | 在 ImageNet/ ADE20K 均刷新 SOTA，说明 **实例辨别性 + 局部感知性** 的统一表征更强。 |
| **[13] Object‑ABN** | 在 Attention Branch Network 基础上加入 **实例分割掩码 supervision**，通过 **mask loss、PC loss** 生成更锐利的注意图；提升对动作的解释性。 | UCF101、SSv2（动作识别） | 生成的注意图在定性和定量上均优于原 ABN，分类准确率提升数点。 |

**共性**：这些工作均聚焦 **“如何在缺乏显式标签的情况下获得更高质量的语义 token/特征”**，分别在点云、图像聚类、图像重建、动作解释四个子领域实现突破。共同趋势是 **将自监督目标多样化**（对比+重构、单/多选 token、对齐掩码），以提升表征的 **辨别性** 与 **几何一致性**。

### 2.2 Transformer 与混合架构的效率提升  

| 论文 | 关键创新 | 任务/数据集 | 主要实验结果 |
|------|----------|--------------|--------------|
| **[6] Temporal Patch Shift (TPS)** | 在时间维度上对部分 patch 做马赛克式平移，将 **空间自注意力** 直接转化为 **时空自注意力**，几乎不增加计算/显存。 | Something‑Something V1/V2、Diving‑48、Kinetics‑400（动作识别） | 与 SOTA 方法相当但计算/显存仅 2% 增长，效率显著。 |
| **[17] Convolutional Embedding Makes Hierarchical Vision Transformer Stronger** | 深入分析 **宏观卷积嵌入 (Convolutional Embedding, CE)** 对层次 ViT 的提升机制，提出 **CETNets**（嵌入优化版的 ViT） | ImageNet‑1K（Top‑1 84.9%），COCO 检测（box mAP 48.6%），ADE20K（mIoU 51.6%） |
| **[36] Rethinking Efficacy of Softmax for Lightweight Non‑Local Neural Networks** | 发现非局部（Non‑local）块的 **softmax** 对 **key 向量 magnitude** 过度敏感，提出 **scaling factor 替代 softmax**，提升轻量 NL 的表现。 | CIFAR‑10/100、Tiny‑ImageNet | 在相同 FLOPs 下提升 1‑2% 准确率，且多头注意力无需额外计算。 |
| **[34] TransNorm** | 将 Transformer 融入 **Encoder + Skip‑Connection** 双路径 U‑Net，**Spatial Normalization** 通过 Transformer 进行自适应特征重新标定。 | 肝脏 CT、肺部 MRI、心脏 MRI（三大医学分割任务） | 相比纯 CNN U‑Net，在 DSC / HD 上提升 2‑4%。 |
| **[24] Inverse Airborne Optical Sectioning (IAOS)** | 把 **逆合成孔径成像**（类 ISAR）引入光学域，利用 Radon 变换滤波抑制植被遮挡，提供 **运动参数估计**。 | 模拟森林监测（静态相机） | 与传统航拍图像比，可在 **遮挡率 >80%** 的情况下恢复目标轨迹。 |
| **[41] Debiasing‑TSG (D‑TSG)** | 为 Temporal Sentence Grounding 引入 **多模态去偏**（feature distillation + contrastive negative sample）来削弱数据中出现频率的偏见。 | ActivityNet‑Caption、TACoS、Charades‑STA | 在稀有查询上提升约 **8%**，整体 SOTA。 |
| **[46] AutoTransition** | 首个 **视频转场推荐** 系统，将 **多模态检索**（视觉 + 音频）映射到转场库，使用 **多模态 Transformer** 融合。 | 自建 300k 视频转场数据 | 与专业剪辑师评分相当，推断速率提升 300×。 |
| **[57] Meta‑Interpolation** | 通过 **双元学习** 为任意时间点生成自适应卷积核，实现 **时任意帧插值**（非固定 1/2）。 | X‑VID、Vimeo‑90K（插值质量） | 在 PSNR/SSIM 上超过现有 SOTA，且可自由指定 **t ∈ (0,1)**。 |
| **[65] Look at Adjacent Frames** | 完全 **在线学习**（随机初始化 MLP）在帧‑频域重构后检测异常，无需离线训练。 | UCSD Ped2、CUHK Avenue | 在 AUC 上接近离线方法，且可处理长序列异常。 |
| **[66] Pose‑NDF** | 使用 **神经距离场 (Neural Distance Field)** 学习 **高维姿态流形**，可直接投影任意噪声姿态回到合法流形。 | Human3.6M、AMASS、3DPW | 在姿态去噪、遮挡恢复、姿态采样上均超越 VAE‑based 先前方法。 |
| **[67] FastMETRO** | 将 **Transformer 编码‑解码** 与 **注意力掩码 + mesh upsampling** 融合，显著降低参数与推理时延。 | Human3.6M、3DPW、FreiHAND | 在 MPJPE 上比原 METRO 下降约 **10%**，推断 3× 加速。 |

**共性**：  
- **计算效率** 是 Transformer 在 CV 中的第一痛点。多数工作通过 **局部化改造**（Patch Shift、卷积嵌入、软max 替代、空间归一化）或 **模块化插件**（TPS、PTA、CETNets）实现 **2–4×** 的 FLOPs/显存削减，同时保持或提升精度。  
- **跨模态注意力**（视觉‑语言、视觉‑音频）在 Multi‑Modal Transformer（AutoTransition、ViCTOR）中成为提升交互式任务的关键。  

### 2.3 跨域 / 源自由迁移学习  

| 论文 | 方法亮点 | 所解决的关键难点 | 数据集/实验 |
|------|----------|-------------------|------------|
| **[3] CISFA** | 使用 **单向生成模型 + 加权 Patch‑wise 对比损失** 将 CT↔MRI **形状约束** 注入；对生成图像与原图做 **双向对比学习**，取代对抗学习的 “隐式” 域适配。 | 跨模态医学分割的 **结构保持** 与 **特征对齐** 难题 | 腹部 CT/MRI、全心脏 CT/MRI；在 Dice 上超过 SOTA 约 3‑5%。 |
| **[4] Uncertainty‑based VQA** | 引入 **语义不一致度**（基于 caption 不确定性 与 语义相似度），用于 **外部知识同化**，兼顾显式/隐式知识。 | 过多外部知识导致的噪声干扰 | OK‑VQA
