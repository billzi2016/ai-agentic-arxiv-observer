# 2025-12-23 · cs.CV · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑23 cs.CV 研究动态报告**  
（共 73 篇论文，约 12 KB 内容）

---

## 一、热点方向总览

| 序号 | 主题 | 关键技术/模型 | 代表性论文 |
|------|------|----------------|------------|
| 1 | **Vision Transformer（ViT）理论与加速** | Block‑Recurrent 结构、二阶 Hessian 剪枝、KAN‑Enhanced FPN‑Stem | ① *Block‑Recurrent Dynamics in Vision Transformers*； ② *HEART‑ViT*； ③ *KAN‑FPN‑Stem* |
| 2 | **生成式扩散模型在图像/视频/3D 中的适配** | Diffusion‑Adapter、两阶段解码、跨模态控制、低比特率生成 | ② *SE360*； ⑧ *MIVA*； ⑮ *FlashLips*； ③0 *Generative Latent Coding*； ④2 *SmartSplat* |
| 3 | **多模态融合与跨域感知** | 多传感器注意力、跨模态对齐、双流图‑网、统一视听任务 | ⑪ *Driver‑Facing/ Dual‑View Distraction*； ⑳ *WSD‑MIL*； ②2 *MAPI‑GNN*； ②5 *DDAVS*； ②8 *SigLino* |
| 4 | **视频基础模型的 3D 感知** | 3D property read‑out、动态空间推理、物理力特征 | ③ *How Much 3D Do Video Foundation Models Encode?*； ④8 *Beyond Motion Pattern*； ⑤5 *DSR Suite* |
| 5 | **大规模医学/病理影像分析** | Pathomics‑Wide Association、MIL‑层级注意、图神经网络、噪声不确定性量化 | ④ *HistoWAS*； ⑤ *WSD‑MIL*； ⑫ *MAPI‑GNN*； ③1 *UbiQVision* |
| 6 | **遥感/土地利用高分辨率分割** | 双分支局部‑全局框架、层级监督、空间‑光谱注意、跨尺度特征融合 | ⑦ *DDTM*； ⑩ *SegEarth‑R2*； ⑽ *BiCoR‑Seg*； ⑾ *OccuFly* |
| 7 | **低算力下的模型压缩与加速** | 动态注意/令牌裁剪、渐进式压缩、三维高分辨率高效表示 | ②4 *HEART‑ViT*； ⑭ *Progressive Learned Image Compression*； ④3 *SmartSplat*； ④0 *FlashVLM* |
| 8 **新兴任务&数据集** | 360°全景编辑、低光/水下图像增强、 pavement 统一数据、文档检索、 低剂量 PET 重建、苹果姿态标注、零样本计数 | ② *SE360*； ⑨ *PaveSync*； ⑨ 9 *NL‑DIR*； ⑨ 0 *LiDARDraft*； ⑨ 6 *Enhancing annotations for 5D apple pose*； ③ 5 *CoDi* |
| 9 | **解释性、鲁棒性与安全** | 不确定性量化、对抗式误差检测、多模态虚假信息检测、异常检测‑LLM、可解释视觉‑语言推理 | ① 8 *UbiQVision*； ③ 6 *LADLE‑MM*； ④ 5 *Chain‑of‑Anomaly‑Thoughts*； ④ 6 *Skin Lesion Classification* |
|10 | **交叉模态大模型与提示学习** | 多模态检索增强的图像描述、视觉‑语言大模型的 token‑selection、提示‑驱动的跨模态推理 | ⑯ *Beyond Vision*； ④1 *CRAFT*； ④0 *FlashVLM*； ④4 *VL4Gaze* |

> **整体趋势**：  
> 1. **从“模型即模型”向“模型即动力系统”转变**——Vision Transformer 的递归解释（BRH）和 Hessian‑驱动剪枝让模型内部的计算过程可解释化、低复杂度化。  
> 2. **生成模型从全局到局部、从单模态到跨模态**——MIVA、FlashLips、SegEarth‑R2 等工作展示了“轻量子模块+专用控制”模式，显著降低训练/推理成本。  
> 3. **多模态感知的跨传感器注意力机制成为标配**——WSD‑MIL、MAPI‑GNN、DDAVS 等通过层级/跨模态注意力把视觉、语音、雷达、热感、文本等信号统一建模。  
> 4. **大规模、跨域、标注‑稀缺数据集的自动化生成**——SE360、PaveSync、NL‑DIR、LiDARDraft、CoDi、CHAMMI‑75 等用 LLM、VLM、3D 重建等技术自建训练集，缓解标注瓶颈。  
> 5. **解释性与安全性被系统性量化**——UbiQVision、Chain‑of‑Anomaly‑Thoughts、LADLE‑MM 等把不确定性、偏差、欺骗检测嵌入训练/评估流程。

---

## 二、代表性工作深度解析（按主题分组）

### 1. Vision Transformer 理论与加速

| 论文 | 核心贡献 | 方法亮点 | 实验/任务 | 影响 |
|------|----------|----------|-----------|------|
| **Block‑Recurrent Dynamics in Vision Transformers** | 提出 **Block‑Recurrent Hypothesis (BRH)**：ViT 的深层可以用少量**可循环块**复现；实现 Raptor（块递归近似）在仅 2 块下恢复 96 % DINOv2 Linear‑probe 精度。 | 1) 通过 **层间相似度** 发现相邻相似相位； 2) 训练 **Raptor** 进行递归近似； 3) 动态解释：角度槽收敛、类相关基底、低秩收敛。 | ImageNet‑1k DINOv2 线性探针、 CIFAR‑100、 小规模 ViT 实验 | 为 ViT 低复杂度实现提供 **理论框架**，开启 **动态系统视角** 的解释与模型压缩新方向。 |
| **HEART‑ViT** | 首个 **二阶 Hessian‑导向** 的 **统一 token‑&‑head 剪枝** 框架，兼顾 **动态注意** 与 **令牌裁剪**，在 ViT‑B/16、DeiT‑B/16 上实现最高 **49.4 % FLOPs** 减少、**36 % 延迟**下降。 | 利用 **Hessian‑Vector Product** 高效估计 **曲率加权敏感度**，对每张输入自适应决定剪枝比例；提供 **显式 loss 预算** 的剪枝策略。 | ImageNet‑1k、ImageNet‑100、 边缘机器 AGX Orin 部署测试 | 把 **二阶信息** 引入 ViT 剪枝，极大提升 **可解释性 + 实际部署** 的兼容性。 |
| **KAN‑FPN‑Stem** | 通过在 **FPN 融合后的线性 3×3 卷积** 替换为 **KAN（可微分核逼近网络）**，显著提升 ViT‑Pose（ViTPose‑S） **+2.0 AP**，证明 **特征融合非线性度** 才是前端瓶颈。 | ① 分析发现 Fusion‑stage > Attention‑stage 为性能瓶颈；② KAN 具备 **高阶非线性学习** 能力，自动纠正融合过程产生的“伪影”。 | COCO Pose、 人体姿态基准 | 为 ViT 类密集预测任务提供 **轻量且通用的前端增强模块**。 |

> **趋势点评**：从**结构解释**（BRH）到**二阶感知剪枝**（HEART‑ViT），再到**融合非线性强化**（KAN‑FPN‑Stem），ViT 研究正从“更深、更宽”转向“更懂、更轻”。未来可能出现 **递归‑自适应‑非线性三位一体** 的统一框架。

---

### 2. 生成式扩散模型与跨模态控制

| 论文 | 贡献 | 方法细节 | 任务/数据 |
|------|------|----------|-----------|
| **SE360** | 首个 **360°全景** 文本/遮罩/参考图像多条件编辑框架。构建 **自动层级数据生成**（VLM+自适应投影），并训练 **Transformer‑Diffusion** 完成对象编辑。 | 1) **Coarse‑to‑fine 数据构造**，无需手工标注；2) **两阶段数据精炼**（去噪+去除擦除伪影）；3) **全景视角一致性** 保证。 | 360°全景编辑、 多视角视觉质量评估 |
| **MIVA (Modular Image‑to‑Video Adapter)** | 轻量 **模块化适配器**，在已有 **图像 Diffusion** 基础上实现 **少样本运动模式学习**（≈10 张样本）。 | 每个适配器捕获一种运动模式，**并行** 可组合；使用 **LoRA‑style** 低秩微调；无需 Prompt‑Engineering。 | 图像‑to‑视频动画、 少样本运动控制 |
| **FlashLips** | **Mask‑free、100 FPS** 的口型同步系统；采用 **重建‑而非 GAN/Diffusion** 的 U‑Net 生成 **lips‑pose 向量**，再经 **Flow‑Matching** 预测。 | 1) **自监督**：用“嘴部篡改”生成伪标签；2) **两段式**：重建 → 流匹配；3) **高度确定性**，不依赖随机采样。 | 高实时度的口型同步、 视频会议、 虚拟主播 |
| **Generative Latent Coding (GLC)** | 将 **VQ‑VAE latent** 作为压缩空间，使用 **生成式** 进行 **超低比特率（<0.04 bpp）** 图像压缩；加入 **categorical hyper‑module** 与 **code‑prediction supervision** 保证语义一致。 | 1) **Latent‑space变换编码**；2) **超分辨率式码本**；3) **多任务（恢复/风格转移）** 同时受益。 | CLIC2020、 人脸压缩、 图像恢复 |
| **SmartSplat** | 受 **3D Gaussian Splatting** 启发的 **2D 超高分辨率** 图像压缩框架；采用 **梯度‑颜色导向变分采样** + **排除式均匀采样**，实现 **DIV8K / 16K** 场景的 **高保真** 重建。 | 1) **特征感知采样**（Grad‑Color‑Guided）；2) **尺度自适应颜色初始化**；3) **端到端高维高效优化**。 | 超高分辨率图片（8K‑16K）压缩、 实时渲染 |

> **趋势点评**：  
> - **数据自动化** + **模块化适配** 成为 **少样本、跨域** 生成的核心策略（SE360、MIVA）。  
> - **重建‑驱动** 取代 **GAN/Diffusion** 成为 **高速、稳定** 的渲染方式（FlashLips、GLC）。  
> - **高维高斯表示** 正在把 **渲染/压缩** 融为一体（SmartSplat），预示 **几何+语义** 双重压缩的未来。

---

### 3. 视频基础模型的 3D 与动态空间推理

| 论文 | 主旨 | 方法要点 | 关键发现 |
|------|------|----------|----------|
| **How Much 3D Do Video Foundation Models Encode?** | 第一次系统化 **模型无关** 评估视频模型的 **3D 感知**（深度、姿态、相对位置）。 | 在 VidFMs 上加入 **浅层读出头**，预测 **3D 属性**；对比 **生成模型** 与 **专用 3D 网络**。 | 大多数 **生成型 VidFM**（如 Imagen‑Video）已隐式学习 **强 3D 表示**，甚至超过专用 3D 骨干。 |
| **Beyond Motion Pattern** | 通过加入 **物理力推断**（关节扭矩、惯性）提升 **步态、动作、视频字幕** 三大任务。 | 将 **力场** 融入 **视觉特征流**；使用 **多任务微调**。 | 在 **CASIA‑B**、**Penn Action**、**Qwen2.5‑VL** 上分别提升 **0.87‑2.7 %**、**2.00‑6.96 %**、**0.029 ROUGE‑L**。 |
| **DSR Suite**（Dynamic Spatial Reasoning） | 为 **4D（时空）推理** 提供 **数据、基准、模型插件**。 | 自动化生成 **几何+运动** QA 对，构建 **DSR‑Train**、**DSR‑Bench**；提出 **Geometry Selection Module (GSM)** 将 **3D
