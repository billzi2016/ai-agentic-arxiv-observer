# 2025-10-11 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑11 cs.CV 每日研究动态报告**  
（共 55 篇论文，约 25 000 字）

---

## 一、整体概览  

本日 cs.CV 版块呈现出三大热点：  

1. **图像质量提升与去噪** —— 包括水下图像增强、光晕/闪烁去除、低光/超分辨率等，伴随 **物理‑信息驱动的数据合成** 与 **控制网络（ControlNet）** 的广泛使用。  
2. **多模态大模型与交互式学习** —— 医学视觉‑语言模型（VLM）实现了 **迭代推理**、**视觉‑文本双向 grounding**，并在 **检索增强**、**人‑在‑环路** 交互中提升分割/诊断鲁棒性。  
3. **3D 重建与稠密姿态估计** —— 以 **3D Gaussian Splatting (3DGS)** 为核心的系列工作，围绕 **时空预测、压缩、稀疏视图容错** 以及 **颜色可控化** 进行创新，推动了实时渲染与移动端部署。  

以下分主题详细梳理每篇论文的核心贡献、方法与实验设置，并在同一方向下进行横向比较。

---

## 二、图像质量提升与去噪  

| 论文编号 | 方向 | 关键技术 | 贡献要点 | 实验/数据 |
|---|---|---|---|---|
| **[1] Denoising Diffusion as a New Framework for Underwater Images** | 水下图像增强 | **Diffusion‑based生成** + **ControlNet** | ① 使用 **去噪扩散模型** 合成多样的水下数据（单目、立体、广角、宏观、特写）以弥补真实数据的多样性不足；② 用 **ControlNet** 对生成图像进行质量评估与提升，帮助构建更贴近海洋生态研究的标准数据集。 | – 论文仅提出方案，未给出具体数值实验；强调对 *Marine ecosystem* 研究的潜在推动。 |
| **[7] FlareX: A Physics‑Informed Dataset for Lens Flare Removal** | 镜头光晕去除 | **2‑D 参数化模板 + 3‑D 物理渲染** | ① 三阶段生成：参数化模板 → 受光照约束的 2‑D 合成 → 基于物理引擎的 3‑D 渲染；② 产出 9 500 条 2‑D 模板 + 3 000 对 3‑D 渲染图像，兼顾光晕形状、强度、色彩的真实分布；③ 引入 **遮罩‑去噪** 测量真实场景去除效果。 | 实验显示在真实光晕图像上显著提升去除质量，基准模型普遍受益。 |
| **[8] BurstDeflicker: A Benchmark Dataset for Flicker Removal in Dynamic Scenes** | 滚动快门闪烁去除 | **Retinex‑合成 + 真实采集 + 绿幕运动补帧** | ① 提供 **合成、真实、绿幕三类** 数据，总计 4 000 张真实闪烁图；② 通过 Retinex 公式可精细调控 **强度、面积、频率** 参数，构造多样化的闪烁模式；③ 为 **动态场景**（如人走动）提供 **运动对齐** 方案。 | 基准实验证明该数据集能显著提升现有去闪烁模型的泛化性。 |
| **[25] DeepFusionNet: Autoencoder‑Based Low‑Light Image Enhancement and Super‑Resolution** | 低光增强 + 超分 | **双任务自编码器**（增强 + 超分） | ① 在 *LOL‑v1* 数据集上实现 **SSIM 92.8 % / PSNR 26.30**（仅 2.5 M 参数）; ② 超分支仅 0.1 M 参数，PSNR 25.30、SSIM 80.7 %（验证集）; ③ 采用 **轻量级特征融合** 与 **多尺度残差** 设计，提高 **计算效率**。 | 与 GAN‑类超分方法对比，参数量下降 90 % 以上，仍保持竞争性视觉质量。 |
| **[51] Local‑Global Context‑Aware and Structure‑Preserving Image Super‑Resolution** | 超分辨率（Diffusion） | **Local‑Global Context‑Aware Attention** + **分布‑感知 pixel‑space 条件** | ① 通过 **局部‑全局注意力** 同时捕获细粒度纹理和全局结构；② 提出 **像素空间的分布‑与感知对齐** 机制，防止噪声放大与内容偏差；③ 在多个 SR 基准上实现 **高保真、结构一致** 的重建。 | 与 Stable Diffusion‑based SR 方法相比，显著降低 **噪声放大** 与 **不合适的内容生成**，定量提升 PSNR/SSIM（具体数值未披露）。 |

**共性与趋势**  

- **物理信息引入**（[7]、[8]）已从 “纯数据驱动” 向 “光学‑渲染‑约束” 迁移，提升模型在真实光学噪声下的鲁棒性。  
- **生成‑评估闭环**：控制网络（ControlNet）或遮罩‑去噪评估策略被用于 **自监督数据质量提升**（[1]、[7]）。  
- **轻量化自编码器**（[25]）展示了 **参数压缩 + 多任务共享** 的路径，为移动端部署提供了可行方案。  
- **Diffusion 与注意力融合**（[51]）体现了 **大模型渲染能力** 与 **精细结构保留** 的平衡趋势。

---

## 三、3D 重建、稠密渲染与姿态估计  

| 论文编号 | 方向 | 关键技术 | 贡献要点 | 实验/数据 |
|---|---|---|---|---|
| **[11] P‑4DGS: Predictive 4D Gaussian Splatting with 90× Compression** | 动态 3DGS | **空间‑时间锚点预测 + 自适应量化 + 熵编码** | ① 将 **视频压缩** 中的 intra‑/inter‑帧预测思想搬到 3DGS；② 通过 **anchor point‑based 预测** 抓取时空冗余；③ 采用 **上下文熵编码** 实现 **1 MB** 左右存储，合成 **40×（合成）/90×（实景）** 压缩率。 | 在合成与真实动态数据集上，保持 **SOTA 重建质量** 与 **实时渲染**（帧率最高）。 |
| **[18] Gesplat: Robust Pose‑Free 3D Reconstruction via Geometry‑Guided Gaussian Splatting** | 稀疏视角 3DGS | **VGGT 基础模型 + 双位置‑形状优化 + 图‑引导属性细化 + Flow‑Based 深度正则** | ① 用 **VGGT** 替代 COLMAP，实现 **更可靠的初始姿态**；② **双位姿 & 形状** 优化配合 **跨视图匹配一致性**；③ **图‑引导属性** 提升细节恢复；④ **光流深度正则** 抑制稀疏视角下的深度漂移。 | 在前向‑视角与大规模复合场景上超越所有 **pose‑free** 基线。 |
| **[42] Opacity‑Gradient Driven Density Control for Compact and Efficient Few‑Shot 3DGS** | 少视角 3DGS | **不透明度梯度触发的稠密化 + 保守剪枝 + 深度相关损失** | ① 用 **opacity‑gradient** 代替传统 **position‑gradient** 进行稠密化触发，显著降低 **原始原始点数**；② **保守剪枝** 防止过度稀疏导致的重建崩塌；③ 通过 **深度‑相关 loss** 为几何提供外部约束。 | 在 **LLFF 3‑view** 与 **Mip‑NeRF‑360** 上分别实现 **40 %** 与 **70 %** 参数压缩，保持可接受的重建误差。 |
| **[27] Color3D: Controllable and Consistent 3D Colorization with Personalized Colorizer** | 3D 场景上色 | **单视图驱动的个性化色彩器 + Lab‑space Gaussian Splatting** | ① 仅对 **关键视图** 进行上色，并 **微调个性化色彩器** 学习场景‑特定映射；② 该映射在 **新视角/时间步** 上保持 **跨视角一致性**；③ 将 **颜色传播** 与 **Gaussian splatting** 结合，实现 **动态场景** 的一致上色。 | 在多项 3D 上色基准上取得 **更高的色彩多样性** 与 **一致性**（定量指标未披露）。 |
| **[33] HccePose(BF): Predicting Front & Back Surfaces to Construct Ultra‑Dense 2D‑3D Correspondences for Pose Estimation** | 6‑DoF 目标姿态 | **双面坐标预测 + 超密集 2D‑3D 对应 + Hierarchical Continuous Coordinate Encoding (HCCE)** | ① 同时预测 **物体前后表面坐标**，在两表面之间均匀采样，得到 **超密集对应**；② **HCCE** 为坐标提供 **层次化、连续** 编码，提高精度；③ PnP 过程因对应密度提升而显著提升定位误差。 | 在 BOP 官方七大核心数据集上均超越现有 **SOTA**（具体数值未给出）。 |
| **[43] VividAnimator: An End‑to‑End Audio and Pose‑Driven Half‑Body Human Animation Framework** | 人体动画 | **Hand‑Clarity Codebook** + **Dual‑Stream Audio‑Aware Module** + **Pose Calibration Trick** | ① 预训练 **HCC** 捕获高保真手部纹理，解决手部模糊；② **DSAA** 分离 **唇部同步** 与 **头部姿态**，实现交互式音频‑姿态建模；③ **PCT** 对输入姿态进行软约束，提升动作流畅度。 | 在公开的半身动画基准上取得 **SOTA** 定量指标（如 FVD、LPIPS），主观评估显示手部细节与头部运动显著提升。 |

**共性与趋势**  

- **时空预测＋压缩**：从 **视频压缩** 思路（[11]）到 **不透明度梯度触发**（[42]），研究聚焦在 **降低存储/带宽需求**，而不牺牲渲染质量。  
- **姿态／相机自由化**：通过 **视觉基础模型（VGGT）** 或 **双面坐标**（[18]、[33]），逐渐摆脱对 **高质量相机位姿** 的依赖，适用于 **稀疏/无人机** 场景。  
- **个性化/可控上色**：**Color3D** 通过 **单图‑驱动 + 器件微调** 的方式，展示了 **“一图多彩”** 的灵活性，为 **AR/VR** 内容制作提供了新思路。  
- **跨模态驱动动画**：**VividAnimator** 把 **音频‑姿态** 与 **高保真手部纹理** 融合，说明 **多模态生成** 正向真实感动画迈进。

---

## 四、医学影像分析与多模态大模型  

### 1. 连续时空表示与衰老轨迹分类  

| 编号 | 任务 | 方法 | 亮点 |
|---|---|---|---|
| **[2] Semi‑disentangled spatiotemporal implicit neural representations of longitudinal neuroimaging data** | 脑老化轨迹分类（MRI） | **INR（隐式神经表示）** + **空间‑时间参数半解耦** | 将 **T1‑weighted MRI** 看作 **连续函数**，在参数空间直接进行分类；在 **450 受试者** 的不规则采样实验中 **81.3 %** 精度，优于传统深度网络 **73.7 %**。 |

### 2. 检索增强分割（Retrieval‑Augmented Segmentation）  

| 编号 | 任务 | 方法 | 亮点 |
|---|---|---|---|
| **[5] J‑RAS** | 医学图像分割 | **检索‑增强联合训练**（Seg + Retrieval） | 两个子网 **共同优化**，检索模型学习 **分割感知特征**，在 **ACDC** 与 **M&Ms** 数据集上，SegFormer **Dice** 从 0.8708 提升至 **0.9115**，同时 **HD** 降至 1.1489。 |
| **[45] SAM2LoRA** | 视网膜基金图像分割 | **SAM2 + LoRA 低秩适配** + **复合损失**（BCE + SoftDice + FocalTversky） | 只调 **<5 %** 参数，跨 11 项基金图数据集实现 **血管 Dice 0.86 / 视盘 Dice 0.93**；对 **跨数据集** 训练表现尤佳。 |

### 3. 医疗 VLM 与多模态交互  

| 编号 | 任务 | 方法 | 亮点 |
|---|---|---|---|
| **[9] MIMO** | 医学视觉‑语言问答 | **视觉‑指向 Multimodal Input** + **像素‑定位 Multimodal Output** | 引入 **MIMOSeg**（895 K 样本）覆盖 **指令遵循** 与 **复杂问答** 双向输入/输出；实现 **视觉定位 + 文
