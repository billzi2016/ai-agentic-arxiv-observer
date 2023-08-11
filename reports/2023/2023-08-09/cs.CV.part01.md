# 2023-08-09 · cs.CV · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑09 cs.CV 每日研究动态报告  

**总览**  
本日共收录 68 篇原创论文，围绕 **自适应/跨域学习、三维感知、生成式模型、跨模态/多模态融合、数据高效利用（少样本／弱标注/合成数据）、隐私安全、以及高效推理** 等七大热点展开。多数工作在 **方法创新 + 大规模实验 + 开源代码/数据集** 三方面齐头并进，体现了 CV 社区对 **“让模型更聪明、更安全、更轻量、更可解释”** 的综合追求。

下面按主题对全体工作进行系统梳理，先概括共性，再逐篇阐述核心贡献、技术要点、实验设置与应用场景，最后提出值得关注的趋势与未来方向。

---

## 1️⃣ 热点方向概览  

| 热点方向 | 涉及篇数 | 关键技术/关键词 |
|----------|----------|----------------|
| **自适应 / 域迁移** | 3（GeoAdapt, SelectNAdapt, JEDI） | 测试时自监督适配、最小化支持集选择、跨数据集半监督 |
| **三维感知 & 点云** | 7（GeoAdapt, PointMBF, SUnAA, Multi‑View GPR, Neural Depth Fields, WaveNeRF, InstantAvatar） | 点云配准、NeRF 组合、NeDF、波束分解、体素网格 + 表面渲染 |
| **生成式与自监督** | 10（TextPainter, ScoreDVI, GIFD, IDiff‑Face, CRAFT/PTQ, LayoutLLM‑T2I, VAST, WaveNeRF, MixReorg, TSSR） | 动态 Prompt、分数先验、梯度逆向、扩散模型、频率感知 Transformer、跨域文字‑图像布局 |
| **跨模态 / 多模态融合** | 9（Bird’s‑Eye‑View Scene Graph, Continual Road‑Scene, Induction Network, MD‑FRN, LPR4M, HostSG, SGISRF, JEDI, PAT） | BEV 场景图、对称信息共享、音视频对齐、跨尺度特征交互、跨视图对齐 |
| **少样本 / 弱标注 / 合成数据** | 10（SelectNAdapt, SLPT, MixReorg, Multi‑Scale Memory Comparison, FaceSkin, Rapid Training Data Creation, SegMatch, Dense Multi‑Label Action Detection, Density‑Crop SSOD, ICD‑Face） | 伪标签、Prompt‑Tuning、记忆库、合成医学图像、半监督分割 |
| **公平性 / 隐私安全** | 4（Racial Bias in FER, GIFD, FaceSkin, IDiff‑Face） | 种族平衡、梯度逆向攻击、隐私‑安全皮肤块、合成身份生成 |
| **高效推理 / 动态计算** | 9（Dynamic Neural Net for Long‑Distance Gestures, View‑while‑Moving, High‑Level Parallelism, ROMTrack, SAfER, TSSR, SGU‑MLP, VQGAN loss analysis, ICCV‑RCV challenge） | 动态特征采样、层级敏感、并行 & 裁剪、轻量 MLP、激活函数改进、预算感知网络搜索 |

> **共性发现**  
1. **自监督 + 伪标签**：从 GeoAdapt、ScoreDVI、SelectNAdapt 到 MixReorg、SLPT，伪标签生成与自监督学习已成为解决标注稀缺的主流手段。  
2. **跨域/测试时适配**：面对 LiDAR、视频、医学图像等分布漂移，提出 **几何先验、最小化支持集、跨数据集蒸馏** 的方法显著提升稳健性。  
3. **NeRF 与隐式渲染的模块化**：NeDF、WaveNeRF、InstantAvatar 将 **通用加速管线** 与 **场景组合** 抽象为可插拔模块，推动实时渲染和交互式编辑。  
4. **多模态对齐**：通过 **BEV 场景图、跨视图特征传播、音视频对齐向量** 等结构，使模型在视觉‑语言、视觉‑音频、视觉‑3D 多模态场景下表现更统一。  
5. **高效推理的硬件‑感知设计**：从 **动态神经网络、层级敏感评估、并行-嵌套拓扑** 到 **预算感知搜索**，研究显著压缩 FLOPs/参数且保持精度。

---

## 2️⃣ 代表性工作细分  

### 2.1 自适应 / 域迁移  
| 编号 | 论文标题 | 核心贡献 | 方法特点 | 场景/数据 | 亮点 |
|------|----------|----------|----------|-----------|------|
| 1 | **GeoAdapt: Self‑Supervised Test‑Time Adaptation in LiDAR Place Recognition Using Geometric Priors** | 在测试时通过**几何一致性**生成伪标签，实现 LiDAR 地点识别的自监督适配。 | 额外 classification head → 伪标签；几何一致性约束提升标签可靠性。 | LiDAR 场景（城市、郊区、GPS‑缺失环境） | 在中至强域偏移下接近全监督 TTA，代码已开源。 |
| 42 | **SelectNAdapt: Support Set Selection for Few‑Shot Domain Adaptation** | 通过 **自监督特征学习 + 类别聚类** 选取最具代表性的 K‑样本，提升少样本适配效果。 | 伪标签驱动的聚类 → 距离评分；支持 K‑shot 设定。 | 多个图像识别 benchmark（DomainNet、Office‑Home 等） | 相比随机抽样显著提升 1‑3% Top‑1。 |
| 40 | **JEDI: Joint Expert Distillation in a Semi‑Supervised Multi‑Dataset Student‑Teacher Scenario for Video Action Recognition** | 跨数据集 **专家教师** 联合蒸馏，在统一半监督训练中提升每个数据集的学生模型。 | 多专家 → 多学生 → 通过特征拼接形成教师；端到端共同训练。 | 四个动作识别数据集（Kinetics‑400、UCF‑101 等） | 同时提升多数据集的泛化，展示 “多任务蒸馏” 潜力。 |

### 2.2 三维感知 & 点云  
| 编号 | 论文标题 | 核心贡献 | 方法特点 | 任务 | 结果 |
|------|----------|----------|----------|------|------|
| 1 | **GeoAdapt**（同上） | LiDAR 位置识别的自适应 | 几何先验伪标签 | Place Recognition | ★ |
| 20 | **PointMBF** | **多尺度双向融合** RGB‑D 特征，实现无监督的点云配准。 | 视觉 ↔ 几何特征双向交互；多尺度特征聚合。 | ScanNet、3DMatch | 新 SOTA，无需标签。 |
| 18 | **SUnAA** | **基于 Archetypal Analysis** 的稀疏光谱解混（非凸） | 端到端主动集优化，鲁棒初始化 | Cuprite 及合成光谱 | 超越传统稀疏解混。 |
| 4 | **A General Implicit Framework for Fast NeRF Composition and Rendering** | 引入 **Neural Depth Fields (NeDF)**，实现 **快速阴影、刚性变换兼容的 NeRF 组合**。 | 交叉射线‑交点神经网；无需显式体素结构。 | 任意 NeRF 作品（Instant‑NGP、DVGO 等） | 首个支持 **交互式** 组合与实时预览。 |
| 25 | **WaveNeRF** | 将 **离散小波分解** 融入 MVS‑NeRF，实现 **无场景微调的通用渲染**。 | 高频‑低频分离 → Hybrid 渲染器 + 频率引导采样 | 三个公开 benchmark（LLFF、NeRF‑Synthetic 等） | 仅三张图即可生成高频细节。 |
| 31 | **InstantAvatar** | **体素网格 + 表面渲染** + 统计 SDF 先验，实现 **秒级全头重建**。 | 体素网格神经场 + SDF 先验模型；100×加速。 | 单张/少张人像 | 精度接近最新全优化方法。 |
| 11 | **Self‑supervised Learning of Rotation‑invariant 3D Point Set Features using Transformer and its Self‑distillation** | **自监督** 生成伪标签 + **Token‑化全局区域**，学习旋转不变点集特征。 | Transformer‑token、Self‑distillation、Multi‑crop / Cut‑mix | ModelNet40、ShapeNet | 超越现有自监督基线。 |

### 2.3 生成式模型与自监督图像处理  
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务 | 结果 |
|------|----------|----------|----------|------|------|
| 2 | **Long‑Distance Gesture Recognition using Dynamic Neural Networks** | 动态网络 **聚焦手势区域**，实现长距离手势识别的 **计算效率** 与 **准确率** 双提升。 | 区域选择模块 → 只对手势区域进行深层特征提取。 | LD‑ConGR 数据集 | 超越 SOTA，显著降低 FLOPs。 |
| 3 | **Which Tokens to Use? Investigating Token Reduction in Vision Transformers** | 系统比较 **10 种 token 削减** 方法，发现 **Top‑K 剪枝** 竟是强基线，提供 reduction pattern‑performance 关系分析。 | 大规模实验 + 模式相似性度量 | ImageNet‑sub、CIFAR‑10/100 | 为 ViT 轻量化提供实证指引。 |
| 7 | **Score Priors Guided Deep Variational Inference for Unsupervised Real‑World Single Image Denoising** | 通过 **非 i.i.d. 高斯噪声混合模型** + **score prior** 引导的 **深变分推断**，实现实景去噪。 | 采用现成低 MSE 去噪器生成 score，噪声感知权重自适应。 | 实景噪声数据（SIDD、DND） | 超越多数单图方法，逼近基于大数据的无监督。 |
| 8 | **Rapid Training Data Creation by Synthesizing Medical Images for Classification and Localization** | 将真实数据 **转换为合成图像**，用于 **弱/强监督** 病理定位，几乎免去人工标注。 | 在尿样显微镜图上生成合成标注；可直接用于强监督 localization。 | 人体尿样显微镜 | Weak‑supervised 准确率显著提升，强监督接近真实标注水平。 |
| 9 | **GIFD: A Generative Gradient Inversion Method with Feature Domain Optimization** | 逆向梯度攻击 **从 GAN 的特征层** 而非 latent 搜索，提升 **像素级恢复** 与 **通用性**。 | 多层逐层优化 + L1 球约束；支持 OOD 场景。 | FEMNIST、CIFAR‑10 等 FL 场景 | 超越现有梯度逆向，兼容多种防御。 |
| 12 | **TextPainter** | 多模态文本‑图像生成器，利用 **视觉‑语义和谐** 与 **文本理解** 生成海报文字图。 | 背景全局‑局部提示 → 文本‑风格变体；构建 **PosterT80K** 数据集。 | 海报设计 | 生成的文字图在视觉与语义上均与背景匹配。 |
| 24 | **Joint‑Relation Transformer for Multi‑Person Motion Prediction** | 将 **骨骼距离 & 约束** 作为显式关系注入 Transformer，提升多人体未来姿态预测。 | Relation‑aware attention + 关系预测监督 | 3DPW‑SoMoF/RC、CMU‑Mocap、MuPoTS‑3D | VIM / MPJPE 达到 13‑18% 改进。 |
| 27 | **MixReorg** | 通过 **跨图像混合 patch** 学习 **像素‑语义对齐**，得到可直接 zero‑shot 开放世界分割模型（无需微调）。 | 生成 fine‑grained patch‑text 对，混合图像‑恢复损失 + 对比损失。 | PASCAL VOC、COCO、ADE20K 等 | 超越 GroupViT 5‑6% mIoU。 |
| 28 | **VAST** | **零样本表情风格迁移**：从任意视频 prompt 提取风格向量并注入聊天头像渲染器。 | 变分风格增强 + 表情解码器 | 说话人头像 | 生成头像更生动、风格多样。 |
| 29 | **TSSR: Truncated and Signed Square Root Activation Function** | 提出 **奇函数、单调、连续梯度** 的激活函数，提升 **数值稳定性**。 | **TSSR**
