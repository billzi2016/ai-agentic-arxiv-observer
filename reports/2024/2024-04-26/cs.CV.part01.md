# 2024-04-26 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑04‑26 cs.CV 当日研究动态报告  

**摘要**  
本报告对 2024‑04‑26 当天 arXiv cs.CV 版块的 56 篇论文进行系统梳理。按照技术主题划分为七大热点方向，并在每个方向内先概括共同点，再逐篇呈现核心贡献、方法亮点、实验对象与应用场景。报告面向非专业读者，兼具科普解释与高信息密度，力求完整呈现作者在摘要中披露的所有信息，且保留所有专有名词、模型、数据集名称。

---  

## Ⅰ、热点方向总览  

| 序号 | 热点方向 | 代表性关键词（保留英文原词） | 论文数量 |
|------|----------|----------------------------|----------|
| 1 | **安全与鲁棒性**（对抗攻击、异常检测、协同感知的隐私保护） | adversarial defense, federated learning, uncertainty‑based failure detection, open‑set recognition, domain adaptation | 9（[1],[2],[5],[27],[28],[34],[37],[44],[45]） |
| 2 | **生物特征识别与合成**（指纹、虹膜、合成面孔） | fingerprint distortion field, 3D fingerprint unfolding, iris GAN, synthetic face dataset, dense registration | 9（[3],[6],[7],[9],[25],[50],[52],[53] 以及 6/7/9/10 里涉及的指纹工作） |
| 3 | **多模态/跨域学习与大模型**（CLIP、Vision‑Language、Prompt‑Learning、低标注学习） | CLIP, Vision Transformer (ViT), Prompt Learning, Self‑Supervised Learning (SSL), Hyperbolic Entailment Filtering (HYPE) | 10（[2],[11],[14],[16],[21],[24],[38],[42],[44],[46]） |
| 4 | **生成模型与合成数据**（Diffusion、GAN、数据蒸馏、合成材质） | Diffusion, StyleGAN, Latent Diffusion, Dataset Distillation, Material Graph Generation | 9（[3],[19],[25],[36],[48],[51],[52],[53],[55]） |
| 5 | **高效训练与低资源视觉**（压缩采样、低数据 SSL、参数高效微调） | Compressed Sampling, Low‑Data SSL, Block Expansion, LoRA, Fast Fourier Convolutions, Bayesian Optimization | 9（[10],[16],[20],[21],[30],[38],[54],[56],[57?]） |
| 6 | **特殊场景感知**（低光、雾、道路抓地、遥感、医学影像） | Low‑Light Enhancement, Fog Imaging, Road Grip Map, Multi‑spectral Fusion, Radiomics, Optical Doppler Tomography | 10（[35],[43],[29],[47],[39],[45],[55],[59?]） |
| 7 | **3D/几何感知与NeRF**（深度估计、点云、姿态、虚拟试穿） | Spike‑Transformer, NeRF, Multi‑View Diffusion, Virtual Try‑On, 3D Generation, Depth Estimation | 8（[30],[33],[36],[49],[31],[32],[45],[48]） |

> **注**：论文数量为在对应方向中出现的摘要涉及的篇目，部分论文跨多方向，已在主要方向中计入一次。

下面依次展开每个热点方向的技术共性与代表性工作。

---  

## Ⅱ、热点方向详解  

### 1. 安全与鲁棒性  

#### 1.1 共同技术趋势  
- **对抗防御的前置处理**：将“图像净化”(image purification) 作为 **SNN** 前置模块，避免对分类器本身进行结构修改，实现与其他防御手段的兼容（[1]）。  
- **开放集/未知类识别**：在视频表情识别任务中加入 **Human Expression‑Sensitive Prompting (HESP)**，利用 CLIP 的文本/视觉提示提升对未见情感的检测能力（[2]）。  
- **联邦学习解决数据异构**：提出 **FedDWA**（Federated Dynamic Weighted Aggregation）+ **DALoss**（动态调节的 KL‑散度损失），用 **BEV‑Transformer** 在 OpenV2V 上显著提升 IoU，证明在非 i.i.d. 环境下仍可保持感知模型的精度（[5]）。  
- **领域自适应中的样本重加权**：**ARPM** 通过对源域私有类进行 **adversarial reweighting** 与 **α‑power maximization** 两步，既抑制负迁移，又降低目标域的不确定性（[27]）。  
- **不确定性驱动的失败检测**：使用 **定位 aleatoric 不确定性** 与 **softmax entropy** 构建 **成本敏感阈值**，在自动驾驶数据集上把检测失败率提升 36‑60%（[37]）。  
- **大规模数据过滤**：**HYPE** 采用 **超球面嵌入 + entailment cones** 对图文对进行语义过滤，提升 DataComp 基准并可单独生成高质量的“仅图像”子集（[44]）。  
- **NeRF 结构鲁棒化**：在 **GeFu** 中通过 **Adaptive Cost Aggregation**, **Spatial‑View Aggregator**, **Consistency‑Aware Fusion** 三层方案提升对遮挡/反射等几何异常的适应性（[45]）。  

#### 1.2 代表性论文  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | Robust and Efficient Adversarial Defense in SNNs via Image Purification and Joint Detection | 首次在 **Spiking Neural Networks** 中引入图像净化前置，兼容多种防御；提出基于 **Squeeze‑and‑Excitation** 的多层发放 SNN 分类器。 | - 噪声提取网络 + 非盲去噪（Residual U‑Net）<br>- 端到端训练，保持原始分类器结构不变 | 在多个公开数据集上防御效果、训练时间、资源消耗均优于 SOTA |
| **[2]** | Open‑Set Video‑based Facial Expression Recognition with Human Expression‑sensitive Prompting | 定义 **Open‑set V‑FER**（已知+未知表情）任务，提出 **HESP**，显著提升 CLIP 对细微表情的捕捉。 | - 可学习文本 Prompt 增强情感词向量<br>- 表情敏感注意力的视觉 Prompt 捕获时序情感信息<br>- 开放集多任务学习框架 | 在四个 OV‑FER 设置上 AUROC ↑ 17.93%，OSCR ↑ 106.18% |
| **[5]** | On the Federated Learning Framework for Cooperative Perception | 为 **Cooperative Perception (CP)** 设计 **FedDWA** 与 **DALoss**，利用 **KL‑散度** 抵消 Non‑IID 与不平衡数据影响。 | - 动态客户端加权引导收敛<br>- 基于 **BEV‑Transformer** 的感知模型 | 在 **OpenV2V + FedBEVT** 数据集上显著提升平均 IoU |
| **[27]** | Adversarial Reweighting with α‑Power Maximization for Domain Adaptation | 解决 **Partial DA** 中的负迁移，通过 **Adversarial Reweighting** 与 **α‑Power Maximization** 两层机制抑制源私有类。 | - 对源样本分配小权重以识别私有类<br>- α‑Power 损失降低目标域预测不确定性 | 在 Office‑31、Office‑Home、VisDA‑2017、ImageNet‑Caltech、DomainNet 五个基准上超越最新 PDA 方法 |
| **[28]** | Image Copy‑Move Forgery Detection via Deep PatchMatch and Pairwise Ranking Learning | 融合 **深度跨尺度 PatchMatch** 与 **成对排序学习**，实现对高分辨率复制‑移动伪造的像素级定位。 | - 使用高分辨率特征实现点对点精确匹配<br>- Pairwise rank 学习区分源‑目标区域，即使目标与背景高度相似 | 在多种 CMFD 数据集上表现出跨场景的强通用性，显著优于现有深度方法 |
| **[34]** | Frequency‑Guided Multi‑Level Human Action Anomaly Detection with Normalizing Flows | 首次将 **Normalizing Flow** 与 **频域（DCT）** 融合，用于 **Human Action Anomaly Detection**（语义异常动作）。 | - 多层局部子体（body part）特征流<br>- 将时间序列转至频域降低抖动影响 | 在两个人体动作数据集上超越改编自 AD 的 SOTA |
| **[37]** | Cost‑Sensitive Uncertainty‑Based Failure Recognition for Object Detection | 基于 **成本敏感阈值** 的失效识别框架，仅使用 **定位 aleatoric** 与 **softmax entropy** 进行阈值自动调节。 | - 解析不同错误类型（漏检、误检）的预算<br>- 自动化阈值优化最大化失败识别率 | 在三套自动驾驶检测数据集上提升 36‑60% |
| **[44]** | HYPE: Hyperbolic Entailment Filtering for Underspecified Images and Texts | 用 **超球面嵌入 + entailment cone** 过滤噪声图文对，提升 DataComp 过滤效果并可生成仅图像子集。 | - 通过几何约束衡量语义特异性<br>- 对图像‑文本、仅图像两种数据均有效 | 在 DataComp 评测上创下新 SOTA，且对 CLIP‑Score 生成的图像子集表现更好 |
| **[45]** | Geometry‑aware Reconstruction and Fusion‑refined Rendering for Generalizable Neural Radiance Fields | 提出 **Adaptive Cost Aggregation**, **Spatial‑View Aggregator**, **Consistency‑Aware Fusion** 组合，提升 **NeRF** 对未知场景的泛化。 | - 针对遮挡/反射的像素对一致性加权<br>- 3‑阶段渲染：粗‑细两级 | 在多个公开 NeRF 数据集上取得 SOTA 性能 |

> **趋势解读**：安全与鲁棒性研究正从“单一模型防御”向**前置净化+跨模态提示**、**联邦学习权重调节**、以及**不确定性驱动的成本感知**方向演进；在大规模自监督数据过滤方面，**超球面几何**提供了新的可解释过滤手段；对 **NeRF** 的几何感知提升表明多视角特征融合与一致性检验仍是提升跨域渲染质量的关键。

---

### 2. 生物特征识别与合成  

#### 2.1 共同技术趋势  
- **直接密集畸变场估计**：用 **自参考网络** 替代传统主成分（PCA）表示，直接回归全分辨率畸变场，显著提升指纹矫正精度（[6]/[50]）。  
- **姿态约束的 3D 指纹展开**：通过 **pose‑specific unfolding** 将 3D 指纹展开为与平面指纹同姿态的 2D 图，提升匹配分数（[7]）。  
- **双分支细粒度配准**：**Phase‑aggregated Dual‑branch Registration Network (PDRNet)** 将 **高分辨率相关图** 与 **低分辨率纹理特征** 多阶段交互，实现密集配准的 SOTA（[9]）。  
- **GAN 合成虹膜**：综述 **StyleGAN、RaSGAN、CIT‑GAN、iWarpGAN、StarGAN** 等在生成真实且可用于 **iris matcher / presentation attack detector** 的合成虹膜图像的表现（[3]）。  
- **合成人脸数据**：**SDFD** 通过**系统化 Prompt 设计**并利用 **最新文本‑到‑图像 Diffusion**（如 Stable Diffusion）生成涵盖外观、发型、配饰等多属性数据，形成比传统数据更具挑战性的评估集（[25]）。  
- **数据蒸馏与解耦**：**Low‑Rank Knowledge Decomposition (LoRKD)** 将大型医疗基础模型拆解为轻量专用专家，实现任务专化同时保持资源经济（[13]）。  

#### 2.2 代表性论文  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[3]** | Synthesizing Iris Images using GANs: Survey and Comparative Analysis | 首次系统化评估 **StyleGAN、RaSGAN、CIT‑GAN、iWarpGAN、StarGAN** 等在 **iris 合成** 中的真实度、唯一性和生物效用。 | - 完整方法表格与对比分析<br>- 关注合成图在 **虹膜匹配** 与 **Presentation Attack Detection** 两方面的实用性 | 提供定量评估与可视化样例，揭示各 GAN 的优势与局限 |
| **[6]** / **[50]** | Direct / Regression of Distortion Field from a Single Fingerprint Image | 使用 **self‑reference based network** 直接回归密集畸变场，摒弃低维 PCA 表示，支持多姿态、复杂畸变。 | - 端到端密集场输出<br>- 收集了更大规模的多姿态扭曲指纹库
