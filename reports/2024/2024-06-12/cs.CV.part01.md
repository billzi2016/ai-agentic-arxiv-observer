# 2024-06-12 · cs.CV · Part 1/1

> 论文数：107 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑12 cs.CV 当日研究动态报告**  
（共 107 篇论文，全文中文撰写，所有专有名词、模型、数据集、方法均保留原英文）  

---

## 一、热点方向概览  

| 序号 | 研究主题（关键词） | 代表论文（篇号） |
|------|-------------------|-------------------|
| 1 | **扩散模型与高分辨率视频/图像生成** | 2、10、12、37、51、78、95、101、100、31、36、45 |
| 2 | **神经渲染 / NeRF 与少视角重建** | 5、29、46、49、59、66（未列出但关联） |
| 3 | **Vision Transformer（ViT）效率与鲁棒性** | 19、34、61、106、31、94 |
| 4 | **知识蒸馏 / 数据‑Free 蒸馏** | 18、54、55、94 |
| 5 | **多模态 UI、对话与交互理解** | 4、8、14、40、62、82、63、71 |
| 6 | **可解释 AI 与评价指标** | 3、25、52、55、70 |
| 7 | **少样本学习、元学习与跨域适应** | 23、68、57、30、31 |
| 8 | **三维感知、LiDAR 与点云** | 6、29、41、60、61、62、72、84 |
| 9 | **新数据集、基准与评估** | 20、33、36、38、43、45、71、88、92 |
| 10| **其他创新（自监督、光学、混合‑CNN‑ViT、医疗图像等）** | 1、9、15、16、22、24、27、31、34、35、39、42、44、47、48、53、56、58、65、70、73、80、81、86、97、102、103、104、105、107 |

> **总体趋势**：  
> - **扩散模型**正从单帧图像向 **高分辨率、长时视频、跨模态** 迁移，出现 **层级‑Patch Diffusion、文本引导、去噪逆向、参数压缩** 等技术。  
> - **NeRF 与混合表示**变得更轻量，**Few‑shot、空间‑频率退火** 成为提升稀疏视角渲染质量的关键。  
> - **ViT** 结构的 **动态卷积、块跳过、适配器** 被用于 **加速、降低参数、提升鲁棒性**。  
> - **数据‑Free 蒸馏** 与 **小规模合成数据** 的使用显著提升了训练效率，体现“**少量但高质量**”的理念。  
> - **多模态 UI、对话、跨‑App 导航** 逐步形成完整的 **数据‑模型‑评估闭环**，数据集规模从 **千级到万级** 快速增长。  
> - **XAI 评价** 与 **对抗样本** 的研究提醒人们 **评价指标本身的可靠性** 仍需深度审视。  
> - **跨域少样本**、**多教师元学习**、**可扩展的预训练**（如 A²‑MAE） 正在推动 **通用视觉表示** 向更广泛的遥感、医学、工业场景迁移。  

---

## 二、代表性工作深度解读（按主题分组）

### 2.1 扩散模型与高分辨率视频/图像生成  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 关键实验结果 |
|------|----------|----------|--------------|---------------|
| **[2] Hierarchical Patch Diffusion Models for High‑Resolution Video Generation** | 首次实现 **端到端训练** 的 256² 视频生成；提出 **Deep Context Fusion** 进行跨尺度信息传递；**自适应计算** 让粗粒度占据更多算力。 | 两层次的 **Patch‑to‑Patch** 结构 + 计算自适应（粗尺度→细尺度） | UCF‑101 256²，文本‑to‑video 微调至 64 × 288 × 512 | FVD = 66.32（提升 >100%），Inception Score = 87.68 |
| **[10] Improving Compositional Attribute Binding …** | 揭示 **CLIP 文本编码空间** 对属性绑定的局限；提出 **线性投影微调** 在少量组合对上提升属性‑对象绑定。 | 只调节 **CLIP 投影层**（参数极少） | Stable‑Diffusion 系列 + 组合图‑文本对 | 组合属性错误率显著下降，FID 不变 |
| **[12] DiffPop: Plausibility‑Guided Object Placement Diffusion** | 首个 **对象摆放** 的扩散框架，使用 **结构可行性分类器** 进行人‑机协同弱监督。 | 两阶段：① 自监督学习放置参数的 Unguided Diffusion；② 人类标注的 plausibility classifier 作为 **guidance** | Cityscapes‑OP、OPA | 生成的合成图像在多样性和真实感上优于基线，支持数据增强 |
| **[37] CFG++: Manifold‑constrained Classifier Free Guidance** | 通过 **逆问题视角** 解决 CFG 导致的 **off‑manifold** 与 **模式崩溃**；提出 **CFG++** 只在采样阶段加入 **结构约束**。 | 兼容高阶采样器，轻量‑“fix” | 文本‑to‑image（Stable‑Diffusion、DDIM） | 在所有 guidance scale 上比原始 CFG 提升样本质量 5‑10% |
| **[51] Diffusion‑Promoted HDR Video Reconstruction** | 将 **HDR‑LDM** 与 **Temporal‑Consistent Alignment Module (TCAM)** 结合，实现 **低延迟 HDR** 视频恢复。 | 将 HDR 颜色映射到 **latent diffusion**，并用 **Zero‑Init Cross‑Attention** 融合时序信息 | 常用 HDR‑video 数据集 | 超越现有回归‑only 方法的 ghosting 抑制与细节保持 |
| **[78] Diffusion Soup: Model Merging for Text‑to‑Image Diffusion Models** | 提出 **模型平均**（几何均值）实现 **continual learning / unlearning**，无额外推理开销 | 只需重新 **weight‑averaging** 即可加入/剔除数据域 | 多域（风格、审美）分片数据 | 在 Image Reward 上提升 30%，IR ↑ 59%，去记忆效果显著 |
| **[95] DiTFastAttn: Attention Compression for Diffusion Transformer Models** | 通过 **空间、时间、条件** 三维冗余削减，实现 **高分辨率（2k×2k）** 生成加速 1.8×，FLOPs 降 76% | 窗口注意 + Step‑Sharing + CFG‑Sharing | DiT、PixArt‑Sigma、OpenSora | 兼容多种 Diffusion‑Transformer，保持图像质量 |
| **[101] Vivid‑ZOO: Multi‑View Video Generation with Diffusion Model** | 将 **多视角图像 diffusion** 与 **2D 视频 diffusion** 解耦，利用 **对齐模块** 跨模态对齐潜在空间，实现 **多视角、时序、视觉一致性**。 | 视角‑时间分离式设计，复用预训练模型 | 新建的 **captioned multi‑view video** 数据集 | 生成视频在视觉一致性、运动流畅度上领先基线 |
| **[100] TC‑Bench: Benchmarking Temporal Compositionality in Text‑to‑Video** | 首个 **时间组合性** 基准，提供 **起止状态描述** 与 **转变完成度** 评估指标。 | 通过真实视频对齐，构造 **起‑终状态** 帧，度量 **组件转变完整度** | 多种文本‑to‑video 生成模型 | 现有模型仅完成 <20% 的时序组合，提供改进方向 |
| **[31] Fewer Tokens and Fewer Videos (FTFV‑LVLM)** | 通过 **加权 token 采样** 大幅压缩每帧 token 数，并只使用 **10% 视频** 进行指令微调；引入 **时间‑理解指令** 强化学习。 | Token‑level 采样 + 少量视频教学 | 基于 **image‑LVLM** 的视频‑LVLM 训练 | 在视频/图像 benchmark 上均获 SOTA，显著降低算力 |
| **[36] MWIRSTD: A MWIR Small Target Detection Dataset** | 首个 **中波红外 (MWIR)** 小目标真实数据集，填补合成‑或低分辨率数据的空白。 | 14 条视频、约 1053 张标注，3 类目标 | 传统小目标检测方法、深度学习方法基准 | 提供统一评估平台，推动 MWIR 检测发展 |

**解读**：扩散模型正从 **“单帧生成 → 高分辨率/多视角/长时视频”** 逐步演进。两大技术趋势尤为突出：  
1. **层级/跨尺度上下文融合**（Patch Diffusion, Deep Context Fusion）以保证细节与全局一致；  
2. **可控 Guidance（CFG++、DiffPop）** 与 **模型压缩（Diffusion Soup、DiTFastAttn）** 兼顾生成质量与算力。

---

### 2.2 神经渲染 / NeRF 与少视角重建  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 | 关键实验 |
|------|----------|----------|--------------|----------|
| **[5] Spatial Annealing for Efficient Few‑shot Neural Rendering (SANeRF)** | 在 **Hybrid NeRF** 上提出 **空间域频率退火**（调制采样 kernel），显著提升少视角渲染质量与 700× 重建速度。 | 只需一行代码即可实现，兼容现有 Hybrid 表示 | Blender 少视角合成数据 | 超越 FreeNeRF，达到相同或更好 PSNR |
| **[29] OpenObj: Open‑Vocabulary Object‑Level Neural Radiance Fields** | 引入 **Part‑level 特征** 与 **Open‑Vocabulary** 检索，完成 **Object‑Level NeRF** 的细粒度语义理解。 | 结合视觉语言模型 (VLM) + 细粒度 part‑features | 多数据集的 **zero‑shot 语义分割/检索** | 在零样本任务上优于 SOTA，支持机器人操作 |
| **[46] CT3D & CT3D++: Keypoint‑induced Channel‑wise Transformer for 3D Object Detection** | 将 **Transformer 编码器 + Channel‑wise Decoder** 直接用于点云 3D 检测；CT3D++ 进一步加入 **几何‑语义融合嵌入** 与 **双向编码**。 | 纯 Transformer 结构，无额外 hand‑crafted模块 | KITTI、Waymo Open Dataset | 达到 SOTA 检测精度 |
| **[49] Category‑level Neural Field for Partially Observed Objects** | 利用 **类别级神经场** 共享共性形状信息，采用 **子类化** 与 **光线不确定性** 进行未观测部分重建。 | 对部分可见对象实现 **自动配准 & 形状补全** | 模拟与真实室内数据集 | 相比单对象 NeRF，提升未观测部分重建质量 |
| **[59] Outdoor Scene Extrapolation with Hierarchical Generative Cellular Automata (hGCA)** | 将 **Cellular Automata** 与 **条件 3D 生成** 结合，实现 **稀疏 LiDAR** 场景的 **几何外推**。 | 分层递进的局部 kernel + 轻量规划器确保全局一致 | 合成场景、Waymo‑Open | 生成 3D 场景细节与完整性显著优于 SOTA |
| **[69] 2.5D Multi‑view Averaging Diffusion Model for 3D Medical Image Translation** | 通过 **轴/冠/矢三视图 Diffusion** 平均输出，实现 **3D PET → CT‑less PET** 翻译，兼顾 3D 质量与采样速度。 | 3‑view averaging + CNN‑prior 加速 | 人体低剂量 PET 数据 | 在多个指标上超越 CNN 与 2D Diffusion 基线 |

**解读**：NeRF 系列正从 **高效、少视角** 向 **语义可解释、跨模态** 转变。**空间‑频率退火**、**层级 Cellular Automata**、以及 **开放词汇化 (OpenObj)** 成为提升稀疏数据渲染与语义检索的关键手段。

---

### 2.3 Vision Transformer（ViT）效率、鲁棒性与自适应推理  

| 论文 | 关键创新 | 实现细节 | 评价任务 |
|------|----------|----------|----------|
| **[
