# 2023-11-28 · cs.CV · Part 1/1

> 论文数：145 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑11‑28 cs.CV 每日研究动态报告**  
（共 145 篇论文，已按研究主题进行归类，力求完整呈现每篇工作的核心贡献、方法细节、实验场景及潜在应用）

---

## 1. 热点方向概览

| 序号 | 研究热点 | 关键技术/模型 | 代表性论文（标题） |
|------|----------|---------------|-------------------|
| 1 | **文本驱动的图像/视频编辑** | 预训练 Text‑to‑Image Diffusion + 区域/布局推理、语言模型辅助的布局、跨模态约束 | Text‑Diffuser‑2、LEDITS++、LEDITS++、Ranni、Text‑Driven Image Editing via Learnable Regions、MotionZero |
| 2 | **多模态扩散模型与高效实现** | 部分共享 U‑Net、Joint Data Infilling、降噪步数自适应、蒸馏/GAN‑finetune、低步数/单步采样 | Efficient Multimodal Diffusion Models Using Joint Data Infilling, MobileDiffusion, Adversarial Diffusion Distillation, ADD, DiffusionTalker |
| 3 | **视频理解与跨视角知识转移** | 稠密视频字幕、视图不变学习、跨模态注意力、统一框架 (UVCOM) | Exo2EgoDVC, Centre Stage, UVCOM, MotionZero, SparseCtrl, MVBench |
| 4 | **NeRF/神经辐射场的可扩展与改进** | 方向积分改造、层次化大规模重建、密度引导渲染、实时 SLAM 集成、光场视角解耦 | Rethinking Directional Integration in Neural Radiance Fields, SCALAR‑NeRF, DGNR, UC‑NeRF, Photo‑SLAM, LiveNVS |
| 5 | **脉冲神经网络 (SNN) 与 Vision Transformer 结合** | 动态时间步分配、二值时间步掩码、能耗优化 | Spiking Neural Networks with Dynamic Time Steps for Vision Transformers |
| 6 | **大模型·LLM 与视觉的跨模态融合** | LLM‑指令化、视觉语言对齐、概念嵌入、对话式编辑 | AvatarGPT, Large Language Models Meet Computer Vision: A Brief Survey, Vision‑Contrastive Decoding, HA‑DPO, EMMA |
| 7 | **域泛化、鲁棒性与安全** | 关键‑基防御、噪声标签分离、对抗鲁棒、解释性原型、层次化蒸馏 | Efficient Key‑Based Adversarial Defense, Clean Label Disentangling, HandyPriors, Visual Contrastive Decoding, Rethinking Mixup |
| 8 | **高效轻量模型与硬件部署** | 过滤剪枝、几何中心、轻量化 ViT、mobile‑CLIP、filter‑pruning、跨模态蒸馏 | Filter‑Pruning of Lightweight Face Detectors, MobileDiffusion, MobileCLIP, DyRA, DyRA |
| 9 | **三维人体/姿态/交互生成** | 统一多模态多部位生成、离线纹理、可微渲染、Diffusion‑based 动作控制 | A Unified Framework for Multimodal, Multi‑Part Human Motion Synthesis, Egocentric Whole‑Body Motion Capture, ReMoS, HumanRef |
| 10| **医学影像与专业任务** | 噪声标签消除、HD‑Map 泛化、手‑对象交互、脑影像跨对比、分割校准 | Clean Label Disentangling for Medical Image Segmentation, HD Maps are Lane Detection Generalizers, Brain‑ID, I‑MedSAM, PHG‑Net |

> **趋势解读**  
> - **语言模型→视觉任务** 已从“语言描述”向“完整生成管线”和“细粒度控制”跃迁（如 Text‑Diffuser‑2、Ranni、AvatarGPT）。  
> - **多模态扩散** 正在突破单一模态的瓶颈，采用 **部分共享网络**、**跨模态数据填充** 等手段提升效率与生成质量。  
> - **NeRF 系列** 继续向 **大规模、实时、可编辑** 演进，Rethinking Directional Integration 只需几行代码即可提升视角依赖效果。  
> - **跨视角视频描述** 通过 **视图不变学习**（Exo2EgoDVC）解决了 egocentric 与 exocentric 数据稀缺的问题。  
> - **安全/鲁棒** 仍是主流方向：从 **key‑based 防御**、**噪声标签分离** 到 **概念‑级解释**（PCX），体现对真实部署的关注。  

---

## 2. 代表性工作细分

### 2.1 文本/语言驱动的图像/视频编辑

| 编号 | 论文 | 贡献要点 |
|------|------|----------|
| **[1]** | **Text‑Driven Image Editing via Learnable Regions** | - 通过**可学习的bounding‑box 生成器**自动定位编辑区域；<br>- 只依赖预训练的 Text‑to‑Image 模型，无需手工遮罩或草图；<br>- 支持复杂长文本、多个对象；<br>- 大规模用户研究证实编辑真实感与文本对应度均领先于 SOTA。 |
| **[40]** | **LEDITS++** | - 采用**逆向推理**（不需 finetune）实现高保真图像编辑；<br>- 支持**多任务同步编辑**，且对模型架构无依赖；<br>- 引入**隐式掩码**限制编辑范围，提升局部保真；<br>- 新的 **TEdBench++** 基准全面评估。 |
| **[73]** | **Ranni** | - 将 **语义面板（Semantic Panel）** 作为文字与视觉的中介，利用大语言模型进行布局规划；<br>- 支持 **交互式修改**（直接编辑面板或语言指令），实现连续生成和聊天式编辑；<br>- 对复杂对象数量、属性绑定等指令有显著提升。 |
| **[9]** | **TextDiffuser‑2** | - 细化 **文本布局预测**：使用大语言模型生成关键字和布局；<br>- 采用 **行级位置/文本编码** 替代字符级约束，提升文本渲染多样性；<br>- 人机实验与 GPT‑4V 验证了布局合理性和多样性。 |
| **[28]** | **MotionZero** | - 在 **Zero‑shot Text‑to‑Video** 中抽取 **LLM‑derived 运动先验**，对每个对象进行独立的运动控制并实现 **motion‑aware attention**，解决运动模式不随文本变化的问题。 |
| **[67]** | **SparseCtrl** | - 在 T2V 生成中加入 **稀疏结构控制（如单帧深度/草图）**，只需极少的控制信号即可引导生成，兼容多种控制模态。 |
| **[59]** | **Optimisation‑Based Multi‑Modal Semantic Image Editing** | - 在推理阶段通过 **两类损失**（局部修改 vs 全局一致）实现图像、姿态、草图等多模态指令的灵活编辑。 |

> **共同点**：均围绕 **大语言模型 + 预训练扩散** 进行指令解析；**编辑范围定位**（bounding‑box、隐式掩码、面板）是提升编辑精度的关键。  
> **差异化**：LEDITS++ 强调 **高效无微调**；Ranni 与 Text‑Diffuser‑2 更关注 **布局生成**；MotionZero 与 SparseCtrl 则把 **运动先验** 引入视频合成。

---

### 2.2 多模态扩散模型的效率与新范式

| 编号 | 论文 | 亮点 |
|------|------|------|
| **[12]** | **Efficient Multimodal Diffusion Models Using Joint Data Infilling with Partially Shared U‑Net** | - **PS‑U‑Net**：文本与图像分支各自拥有专用层/skip‑connection，保留细粒度；<br>- **Joint Data Infilling** 只学习单一联合分布，支持 **跨模态条件生成**，训练/采样更快。 |
| **[22]** | **MobileDiffusion** | - 通过 **架构裁剪 + 蒸馏 + Diffusion‑GAN** 仅需 8/1 步即可生成 512×512 图像，**亚秒级** 推理；<br>- 在移动端实现了 **sub‑second** 推理。 |
| **[80]** | **Adversarial Diffusion Distillation (ADD)** | - 将 **Score Distillation** 与 **对抗损失** 结合，使 **1‑4 步** 采样可保持与 SDXL 相当的质量；<br>- 首次实现 **单步实时** 生成。 |
| **[56]** | **Self‑training solutions for the ICCV 2023 GeoNet Challenge** | - 采用 **source‑free domain adaptation** + **Swin Transformer**，在跨地域图像分类中夺冠，展示了 **大规模视觉 Transformer** 的跨域迁移能力。 |
| **[63]** | **RichDreamer** | - 训练 **通用 Normal‑Depth Diffusion**，配合 **Albedo Diffusion**，解决文本‑to‑3D 中 **法线/深度分布不匹配** 的不稳定问题，显著提升细节丰富度。 |
| **[84]** | **Surf‑D** | - 使用 **Unsigned Distance Field (UDF)** + **点云 AutoEncoder + Latent Diffusion**，实现任意拓扑的高质量 3D 曲面生成。 |

> **趋势**：从 **单模态、单阶段** 向 **跨模态、共享‑专用混合** 网络演进； **蒸馏、对抗** 结合是 **降低采样步数** 的主流手段；**轻量化**（MobileDiffusion、ADD）使得 **移动/边缘部署** 成为可能。

---

### 2.3 视频理解、密集字幕、跨视角迁移

| 编号 | 论文 | 关键创新 |
|------|------|----------|
| **[2]** | **Exo2EgoDVC** | - 构建 **EgoYC2** 数据集，实现 **exocentric → egocentric** 稠密视频字幕的跨视角迁移；<br>- **视图不变学习** 采用 **对抗训练**（预训练+微调），显著缓解视角动态变化。 |
| **[4]** | **Centre Stage** | - 引入 **Centricity Score**（时间点到动作中心距离）提升 **音视频 TAD** 边界精准度；<br>- 通过 **多尺度交叉注意力** 融合音频与视觉。 |
| **[8]** | **UVCOM** | - 统一 **Video Moment Retrieval** 与 **Highlight Detection**，通过 **多粒度 intra/inter‑modality 融合** 与 **多方面对比学习**，在 5 大数据集上显著超越 SOTA。 |
| **[28]** | **MotionZero** | - 通过 **LLM‑抽取对象运动先验**，实现 **Zero‑shot Text‑to‑Video** 中对象独立运动控制和 **Motion‑Aware Attention**。 |
| **[67]** | **SparseCtrl** | - 只需 **稀疏结构信号**（单帧深度/草图）即可对 T2V 进行精细控制，兼容多种模态，降低标注成本。 |
| **[74]** | **MVBench** | - 通过 **静态→动态** 任务转换，系统构建 **20+ 视频多模态任务**，并提供 **VideoChat2** 作为强基线，揭示当前 MLLM 在时序理解上仍明显落后。 |

> **共性**：**跨模态对齐**（视觉↔文本↔音频）仍是提升时序理解的核心。**视图不变学习** 与 **动作先验抽取** 为解决 **视角/动作多样性** 提供了新思路。

---

### 2.4 NeRF 与大规模三维重建

| 编号 | 论文 | 创新点 |
|------|------|-------|
| **[14]** | **Rethinking Directional Integration in Neural Radiance Fields** | - 将 **方向积分** 与 **位置积分** 分离，仅对位置做积分，显著提升视角依赖效果，兼容现有 NeRF 变体。 |
| **[31]** | **SCALAR‑NeRF** | - **Encoder‑Decoder** 分层结构：先全局粗模型 → K‑Means 划分块 → 每块局部模型共享解码器，实现 **大规模场景** 的可扩展训练。 |
| **[32]** | **DGNR** | - **密度空间** 驱动 **点渲染**，无需几何先验，直接学习体素密度并生成高质量驾驶场景，实现 **实时渲染**。 |
| **[34]** | **SplitNeRF** | - 将 **光照积分** （Split Sum Approximation）引入 NeRF，联合估计 **几何、材质、环境光**，只需约 1 小时训练即实现高质量重光照。 |
| **[70]** | **UC‑NeRF** | - 针对 **多相机未标定** 场景，提出 **层级色彩校正、虚拟扭曲、时空约束姿态优化**，提升大型户外驾驶数据的视图合成和深度估计。 |
| **[42]** | **Photo‑SLAM** | - 结合 **显式几何特征** 与 **隐式光照特征**（Hyper‑primitives），实现 **实时**、**光照保真** 的 SLAM，适配 Jetson AGX‑Orin 等嵌入平台。 |
| **[43]** | **Point’n Move** | - 基于 **Gaussian Splatting Radiance Field** 的即时对象编辑，利用 **2D→3D 双阶段自提示分割** 与 **暴露式渲染**，实现实时编辑且无需 per‑edit 训练。 |

> **总体趋势**：从 **光线积分**、**层次化训练**、**密度‑驱动渲染** 到 **实时编辑**（Gaussian Splatting），NeRF 正在向 **大规模、实时、可编辑、光照可分离** 方向快速演进。

---

### 2.5 大模型·LLM 与视觉的深度结合

| 编号 | 论文 | 主要成果 |
|------|------|----------|
| **[10]** | **AvatarGPT** | - 将 **LLM** 视作 **通用指令接口**，所有人类动作任务（理解、规划、生成、插值）均转化为离散 token 序列；<br>- 引入 **无监督视频‑→‑语言描述**，实现 **闭环** 任务迭代。 |
| **[35]** | **Large Language Models Meet Computer Vision: A Brief Survey** | - 系统回顾 **LLM ↔ CV** 双向进展，涵盖 **Transformer‑升级、跨模态数据集、评测基准**；提出 **开放方向**（如多语言、多任务统一）。 |
| **[41]** | **Embodied Multi‑Modal Agent (EMMA)** | - 用 **LLM 解决文本世界** 的策略，**蒸馏** 至 **VLM** 以适配真实视觉世界；<br>- 采用 **DAgger‑DPO** 进行跨模态模仿学习，显著提升 ALFWorld 上的成功率。 |
| **[55]** | **HA‑DPO** | - 将 **幻觉（hallucination）** 视为 **偏好学习** 任务，使用 **正负回答对** 进行直接偏好微调，提升 MiniGPT‑4 在 **POPE / MME** 上的真实性与泛化。 |
| **[64]** | **Visual Contrastive Decoding (
