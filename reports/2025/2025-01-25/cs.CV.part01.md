# 2025-01-25 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑25 cs.CV 研究动态报告**  

**概览**  
本日共收录 34 篇计算机视觉（Computer Vision）最新论文，涵盖 **安全与鲁棒性、跨模态大模型、三维表示与渲染、运动/姿态感知、数据高效利用、行业专用应用以及新型网络结构** 等七大热点方向。下面按照主题对所有工作进行归类、概括核心贡献，并在每个板块后给出该方向的总体趋势与值得关注的技术动向。

---

## 1. 安全与鲁棒性  
### 1.1 代表性工作  
| 论文编号 | 题目 | 关键贡献 | 实验/数据 |
|---|---|---|---|
| **[1] VideoPure** | Diffusion‑based Adversarial Purification for Video Recognition | 首个针对视频的扩散‑based 对抗净化框架。引入 **Temporal DDIM Inversion** 生成时序一致的分布；在 DDIM 去噪过程中进行 **空间‑时间引导优化**，并通过多步投票提升鲁棒性。 | 在 Kinetics‑400、UCF‑101 等主流视频分类数据集上，对黑箱、灰箱、适配攻击均实现领先的防御水平。 |
| **[20] SpikeDet** | Better Firing Patterns for Accurate and Energy‑Efficient Object Detection with SNNs | 设计 **MDSNet** 通过调节膜电位分布改善神经元发放模式；提出 **SMFM** 跨尺度融合；给出 **Local Firing Saturation Index (LFSI)** 量化局部饱和。 | COCO、GEN1、URPC‑2019、ExDARK、CrowdHuman 上 AP 提升 3.3% 且能耗下降约 50%。 |
| **[26] Dual Frequency Branch Framework** | AI‑Generated Image Detection via Reconstructed Sliding Windows Attention | 采用 **滑窗局部注意力 + 重构** 捕获窗口内部元素关系；结合同步的 **DWT 四子带** 与 **FFT 相位** 双频域特征。 | 在 65 种生成模型的 2.6 M 张图像上检测准确率提升 2.13%。 |
| **[27] PM‑AFL** | Communication‑Efficient Adversarial Federated Learning | 利用 **预训练教师模型** 同时进行 **干净/对抗混合蒸馏**；加入 **全局‑局部一致性正则**；保持通信成本不变。 | 在 CIFAR‑10、CIFAR‑100、Tiny‑ImageNet 的非 IID 联邦设置中，鲁棒性提升 6–9% 并保持或提升原始精度。 |
| **[5] Robust Unsupervised Attention Prediction** | 用于自动驾驶的注意力预测 | 通过 **Uncertainty Mining Branch** 融合多模型共识； **Knowledge Embedding Block** 引入驾驶知识；提出 **RoboMixup** 数据增强，兼顾腐蚀鲁棒与中心偏置。 | 在 BDD‑A‑C、DR(eye)VE‑C、DADA‑2000‑C 三大基准上，腐蚀降解分别减少 58.8% / 52.8%，中心偏置提升 11–12%。 |

### 1.2 趋势解读  
1. **扩散模型已向安全领域渗透**：从图像净化到 **视频**（VideoPure）以及 **数据生成**（零样本异常合成）都采用扩散采样的逆过程来抑制对抗噪声。  
2. **神经形态计算的实用化**：SpikeDet 通过对 SNN 发放模式的细粒度控制，显著降低能耗，说明在嵌入式/边缘视觉中 SNN 正在迈向真实部署。  
3. **多频域特征与局部结构**成为检测合成图像的关键手段，双频域（DWT+FFT）与窗口重构的组合提升了跨模型泛化。  
4. **联邦学习安全化**：PM‑AFL 用“教师‑学生”蒸馏跨域对抗知识的方式，有效兼顾通信开销与模型鲁棒性。  

---

## 2. 跨模态大模型与视觉‑语言（VLM/LLM）  
### 2.1 方法概览  
| 编号 | 题目 | 主要创新点 |
|---|---|---|
| **[3] Comp‑LoRA** | VLM Few‑Shot 分类的低秩适配 | 在 **互补子空间** 学习低秩矩阵，避免破坏原有视觉‑语言对齐，缓解灾难性遗忘。 |
| **[6] CAOS** | 评估 LVLM 幻觉的 Context‑Aware Object Similarities | 将 **对象统计** 与 **语义相似性** 融合；利用 **语言模型‑based 目标识别** 检测跨域幻觉；分析 **生成序列动力学**。 |
| **[18] Finedefics** | 提升 MLLM 细粒度视觉识别 | 在训练时加入 **属性描述**，使用 **对比学习** 同时对 **对象‑属性** 与 **属性‑类别** 进行对齐；硬负例来自相似错误类别。 |
| **[19] Primitive Visual Measurement** | VLM 对原始形状测量的能力研究 | 针对 **2D 基本形状**（位置、旋转、颜色等）构建基准；发现 **句子输出** > **元组输出**；提出 **数值 token 加权** 方案提升数值逼近。 |
| **[14] HumanOmni** | 首个专注人类场景的 Omni‑multimodal LLM | 2.4 M 条人类视频 + 14 M 条指令； **三分支**（视觉、语音、跨模态）自适应融合；在 **情感、表情、动作** 三类任务上刷新 SOTA。 |
| **[11] PatentLMM** | 为专利图纸生成描述的专用大模型 | 构建 **PatentDesc‑355K** 数据集；提出 **PatentMME** 视觉编码器专门捕捉专利结构；结合 **PatentLLaMA** 语言模型。 |
| **[22] Uni‑Sign** | 统一手语理解的大规模预训练框架 | 发布 **CSL‑News** 近 2 k 小时中文手语视频；采用 **生成式预训练+统一翻译式 fine‑tune**；加入 **PGF** 融合姿态与 RGB，突破关键点噪声限制。 |

### 2.2 共性与差异  
- **共性**：均围绕 **“对齐视觉与语言/语音”** 这一核心挑战展开；大量使用 **大规模专用数据集**（HumanOmni、PatentDesc‑355K、CSL‑News）以弥补通用数据的领域偏差。  
- **差异**：  
  - **Comp‑LoRA** 与 **Finedefics** 侧重 **参数高效微调**（低秩适配 vs 属性对齐），前者强调保持零样本性能，后者通过属性信息提升细粒度分类。  
  - **CAOS** 属于 **评价框架**，提供可量化的幻觉检测方式；而 **HumanOmni / PatentLMM** 是 **生成模型**，直接提升下游任务。  
  - **Primitive Visual Measurement** 则聚焦 **输出格式设计** 与 **数值推理**，提供了关于 VLM 设计的新视角。  

### 2.3 趋势解读  
1. **专用数据驱动的“大模型”** 正在快速增长：从 **医学/专利**（PatentLMM）到 **人类行为**（HumanOmni）再到 **手语**（Uni‑Sign），行业瓶颈正被大规模标注或半自动生成的专属语料库突破。  
2. **细粒度属性对齐** 被证实能显著提升 MLLM 在 **FGVR**、**测量** 等任务上的表现；未来可能出现 **属性‑驱动的多模态预训练** 方案。  
3. **评估方法的体系化**（如 CAOS）同样重要，帮助社区量化并定位模型幻觉的根源，为后续消除幻觉提供指导。  

---

## 3. 三维表示、渲染与姿态‑自由重建  
### 3.1 关键工作  
| 编号 | 题目 | 创新点 |
|---|---|---|
| **[2] HuGDiffusion** | 3D Gaussian Diffusion for Single‑Image Human Rendering | 用 **扩散框架** 生成 **3D Gaussian Splatting (3DGS)** 属性；引入 **多阶段生成** 与 **代理真值** (proxy 3D Gaussian) 以缓解端到端优化难度。 |
| **[12] Rob‑GS** | Pose‑Free 3D Gaussian Splatting for Arbitrarily Long Videos | 通过 **相邻姿态追踪** 与 **Gaussian 可视性保持检查** 将长序列划分段落，逐段优化，消除对 SfM 精确位姿的依赖。 |
| **[30] PUFM** | Efficient Point Clouds Upsampling via Flow Matching | 用 **Flow Matching** 直接从稀疏点云流向稠密点云；通过 **EMD 预对齐** 与 **中点插值** 保持几何一致性，显著降低采样步数。 |
| **[32] MambaTron** | Cross‑Modal Point Cloud Enhancement with Aggregate Selective State Space Modeling | 将 **Mamba（状态空间模型）** 迁移到 **跨模态注意力**，实现图像‑点云的视角引导补全；在计算预算上优于传统 Transformer。 |
| **[31] RASO** | Recognize Any Surgical Object (Weakly‑Supervised) | 虽不是纯 3D，但采用 **弱监督** 从手术视频中自动构建 **tag‑image‑text** 对，展示了 **大规模未标注 3D/视觉数据** 的利用潜力。 |

### 3.2 共性与技术走向  
- **去除姿态依赖**：Rob‑GS 与 HuGDiffusion 均通过 **时序/单图先验** 替代传统 SfM，提升了在 **任意相机轨迹** 或 **单张输入** 场景中的可用性。  
- **高效几何流映射**：PUFM 的 **Flow Matching** 和 MambaTron 的 **状态空间跨模态注意力** 共同体现了 **从稀疏到稠密** 的高效映射思路，兼顾 **计算效率** 与 **几何保真度**。  
- **数据弱标注**：RASO 展示了在 **外科手术** 这种高度专业化的 3D 场景中，利用 **视频元数据** 与 **自监督标签** 进行大规模模型训练的可行性。  

### 3.3 趋势解读  
- **扩散模型成为 3D 表示的统一生成器**：从 **HuGDiffusion** 的人物 3DGS 到 **Rob‑GS** 的姿态自由长视频，扩散采样已成为处理 **时空复杂性** 的核心技术。  
- **状态空间模型（Mamba）正向 3D 视觉渗透**，提供更长序列的计算可扩展性，预计将在 **点云‑图像跨模态** 与 **实时渲染** 中获得更广泛使用。  

---

## 4. 运动、姿态与动态感知  
| 编号 | 题目 | 贡献 |
|---|---|---|
| **[8] KETA** | Kinematic‑Phrases‑Enhanced Text‑to‑Motion Generation | 将 **Kinematic Phrases (KP)** 作为语言‑物理的桥梁；在 **Diffusion T2M** 基础上加入 **文本‑KP 对齐损失** 与 **多轮解码器细化**。 |
| **[10] STDPose** | SpatioTemporal Learning for Human Pose Estimation in Sparsely‑Labeled Videos | 引入 **Dynamic‑Aware Mask** 捕获长程运动上下文；通过 **时空特征聚合** 同时提升 **姿态传播** 与 **姿态估计**。 |
| **[5] Robust Unsupervised Attention Prediction** | 同上（自动驾驶注意力） | 在 **多模型不确定性** 与 **知识嵌入** 的帮助下，无监督学习得到稳健关注区域。 |
| **[17] TranStable** | Transformer‑CNN 联合的像素级在线视频稳像 | **TransformerUNet (TUNet)** + **Hierarchical Adaptive Fusion** 实现全局‑局部信息的协同；**Stability Discriminator** 提供像素级真实性约束。 |
| **[15] MEVC** | Leveraging Motion Estimation for Efficient Bayer‑Domain CV | 将 **块级运动估计** 嵌入卷积层，实现 **跨帧冗余削减**，在 **Bayer 原始域** 上直接完成语义分割、深度估计、目标检测。 |

### 4.1 综合分析  
- **语言—运动桥接**：KETA 通过 **KP** 将自然语言的描述分解为物理可执行的运动片段，实现了更精确的 **文本→动作** 对齐。  
- **稀疏标注学习**：STDPose 表明 **时空动态掩码** 与 **跨帧特征聚合** 能在仅 26.7% 标注率下逼近全标注水平，凸显 **半监督时序学习** 的潜力。  
- **跨域注意力**：TranStable 用 **Transformer‑CNN 混合** 解决了传统稳像对局部细节的忽视；MEVC 则利用 **运动估计** 把 **帧间冗余** 当作加速点，展示了 **硬件感知层面的优化**。  

### 4.2 趋势  
1. **时空一致性成为生成与估计的核心约束**（KETA、STDPose、VideoPure、Rob‑GS）。  
2. **多模态提示（Prompt）** 开始渗透运动领域：KETA 通过
