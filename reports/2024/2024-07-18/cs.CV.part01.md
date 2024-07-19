# 2024-07-18 · cs.CV · Part 1/1

> 论文数：117 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑18 cs.CV 日度研究动态报告**  
（共 117 篇论文，按主题划分，力求覆盖每篇工作的核心贡献、方法要点、实验场景与数据集）

---

## 🔥 本日热点方向概览

| 方向 | 关键技术 / 模型 | 代表性任务 / 场景 | 新颖点 / 趋势 |
|------|----------------|-------------------|--------------|
| **1. 视频理解 & 时序建模** | S6、Selective State Space Model、Counterfactually Augmented Data、Temporal‑Semantic Dual‑Branch、KFD‑NeRF、Streetscapes、RCAD、Feint6K | 动作定位、视频‑文本检索、长视频生成、动态 NeRF、跨帧因果推理 | ① 引入 **状态空间模型 (S6)** 以高效捕获长程依赖；② **对抗式计数数据 (counterfactual) ** 评估视频‑文本模型真实理解能力；③ 将 **多模态检索** 与 **视频生成** 结合，开启长视频生成新范式；④ **Kalman‑过滤** 与 **NeRF** 融合，实现高质量动态场景重建。 |
| **2. 零‑Shot / 泛化学习** | EZ‑AVGZL、Unified‑EGformer、GGSD、Open‑Vocabulary 3D (Diff2Scene、Open‑Vocab 3D‑Seg)、VA‑GVP、KFD‑NeRF、VA‑GVP、Sa‑DVAE、ADAPT PointFormer、GPSFormer、GroupMamba、FADE | 音频‑视觉 GZSL、混合曝光图像增强、3D 场景开放词汇、点云/网格对象识别、姿态估计、Transformer 加速 | ① **对齐音频‑视觉与文本嵌入**（EZ‑AVGZL）简化 GZSL 流程；② **轻量化 Transformer**（Unified‑EGformer）在混合曝光提升实时性；③ **几何引导自蒸馏**（GGSD）让 2D 大模型的开箱即用优势迁移到 3D；④ **大模型驱动的统一特征提升**（GroupMamba、FADE）让 SSM 与 Transformer 在视觉任务中共存。 |
| **3. 生成式扩散模型安全与版权** | Safe‑SD、LogoSticker、GeometrySticker、BEAF、HazeCLIP、Safe‑SD、Safe‑SD、Safe‑SD、Safe‑SD（多次出现） | 隐形可追踪水印、logo 注入、所有权声明、幻觉评估、去雾、真实‑场景适配 | ① **在生成过程插入不可感知水印**（Safe‑SD）让版权可追溯；② **针对性 logo 定制**（LogoSticker）解决高频纹理难学问题；③ **几何层嵌入的版权签名**（GeometrySticker）抵御颜色重渲染攻击；④ **视觉‑语言模型幻觉评价**（BEAF）提供结构化度量指标。 |
| **4. 多模态感知与自监督** | LMDIR、FT‑SR、LLM‑teacher、LLM‑teacher、LMDIR、LLM‑teacher、MM‑LOST、GM‑X‑Classifier、MA‑Distill、LR²PPO、MLM‑VLM、SegPoint、LLM‑teacher | 图像修复、视觉‑语言对齐、标签排序、跨模态蒸馏、通用 3D 场景理解 | ① **大模型驱动的多模态先验**（LMDIR）实现“一站式”图像恢复；② **LLM‑teacher** 用大语言模型的知识提升视频‑文本语义对齐；③ **强化学习驱动标签排序**（LR²PPO）把人类部分顺序引入多标签学习；④ **语言引导的 3D 场景自蒸馏**（GGSD）展示 2D‑3D 跨模态互惠。 |
| **5. 自动驾驶/智能感知** | OE‑BevSeg、Real‑Time 3D Occupancy (GSDBN)、Boosting Online 3D MOT (CRAFTBooster)、Camera‑Radar Fusion (CRAFTBooster)、Occlusion Segmentation (Hybrid‑DL),  | BEV 语义分割、占用网格预测、3D 多目标跟踪、跨模态融合、重症监护遮挡分割 | ① **全局环境感知 + 局部目标增强**（OE‑BevSeg）在 BEV 语义分割实现新 SOTA；② **几何‑语义解耦**（GSDBN）兼顾实时性与精度；③ **相机‑雷达交叉检查**（CRAFTBooster）在 MOT 中提升 5‑6% IDF1；④ **混合深度学习 + SAM**（Hybrid‑DL）针对 PICU 监护遮挡进行高精度分割。 |
| **6. 医学影像 / 临床 AI** | LIDIA、NODER、HPPP、SAM‑Driven Nodule Seg，SUT‑CLIP，Data Alchemy，VLG‑CBM，GSD，Alex‑SNR etc. | 肝肿瘤诊断、医学序列回归、图像恢复、结节分割、跨站点病理检测、概念瓶颈模型 | ① **多相 CT 迭代融合 + 不对称对比学习**（LIDIA）大幅提升肝肿瘤 AUC；② **神经 ODE 回归**（NODER）在 ADNI、ACDC 数据上实现前沿 3D 图像预测；③ **Plug‑and‑Play 预训练去噪器**（HPPP）带来加速的图像恢复；④ **跨站点数据校准**（Data Alchemy）提升病理分类的 AUPR。 |
| **7. 基础模型压缩 & 多任务蒸馏** | DFMSD、Make a Strong Teacher (LAD)、Label‑Assisted Distillation、HPPP、DFMSD、LAD、LAD、LLM‑teacher、KFD‑NeRF、Ongoing 等 | 对象检测蒸馏、语义分割蒸馏、图像恢复、动态 SLAM、3D 目标检测 | ① **双特征遮罩 + 阶段式适配**（DFMSD）在异构学生‑教师结构下提升检测蒸馏效果；② **标签噪声协助的教师训练**（LAD）提升轻量教师表现；③ **Halpern‑迭代的 PPP**（HPPP）为 PnP 去噪提供加速收敛的理论保证。 |
| **8. 对抗与安全** | Structural Membership Inference Attack、Safe‑SD、LogoSticker、GeometrySticker、MUSE (MISINFO)、Cross‑Task Attack、R‑MIM, etc. | 隐私泄露、生成式水印、伪造检测、跨任务对抗 | ① **结构级成员推断**（Structural MIA）突破像素级 MIA 限制；② **多任务跨模态对抗**（Cross‑Task Attack）展示 AI 系统多任务协同的安全漏洞。 |
| **9. 新颖数据集 / 基准** | Feint6K、TXL‑PBC、LRMovieNet、Sts‑MICCAI‑2023、PetFace、Qalam、RSVP、Instruct3D、Visual Haystacks、Mask2Map、BEAF、NTU 等 | 视频‑文本检索、血细胞检测、标签顺序基准、牙科分割、动物人脸识别、阿拉伯 OCR、遥感多模态、指令 3D 分割、视觉‑语言幻觉、HD 地图构建 | 这些数据集为新任务提供了 **大规模、细粒度、跨模态** 的实验平台，推动模型向更真实的应用场景迁移。 |

> **总体趋势**：  
> - **跨模态**（视频‑文本、图像‑语言、视觉‑语言）依旧是热点，尤其是 **大模型**（LLM、VLM）在 **知识蒸馏、对抗评估、生成式安全** 中的二次利用。  
> - **状态空间模型（S6、GroupMamba）** 与 **Transformer** 正在向 **低计算、实时** 方向扩展，以满足 **自动驾驶、嵌入式设备** 的需求。  
> - **零‑Shot / 泛化** 的思路从 **属性对齐** 演进到 **几何/语义自蒸馏**，在 **3D、点云、网格** 场景取得突破。  
> - **隐私与版权** 逐渐从 **后处理水印** 演化为 **生成过程嵌入**（Safe‑SD、GeometrySticker），标志着生成式 AI 的法律合规开始进入模型层面。  
> - **医学/临床 AI** 趋向 **少样本、弱监督**（如使用盒子做伪标签、噪声标签校正），并依赖 **大模型先验**（LLM/ViT）提升跨站点鲁棒性。

---

## 1️⃣ 视频理解与时序建模

| 论文 | 任务 | 方法亮点 | 实验/数据 |
|------|------|----------|-----------|
| **Enhancing Temporal Action Localization: Advanced S6 Modeling with Recurrent Mechanism** | 动作定位（TAL） | 将 **Selective State Space Model (S6)** 与 **双向 Bi‑S6**、**Feature Aggregated Bi‑S6** 结合；加入 **循环机制** 强化时序/通道依赖；参数量不增。 | THUMOS‑14 (mAP 74.2%), ActivityNet (42.9%), FineAction (29.6%), HACS (45.8%). |
| **Rethinking Video‑Text Understanding: Retrieval from Counterfactually Augmented Data** | 视频‑文本检索（RCAD） | 新建 **Feint6K** 对抗数据集；提出 **LLM‑teacher**，用大语言模型提取动作语义并引导对比学习；展示现有模型在逆向数据上易被误导。 | 在 Feint6K 上显著提升检索 mAP；对比人类表现。 |
| **Tree semantic segmentation from aerial image time series**（虽为语义分割，但为**时序数据**） | 树种分割（时序） | 引入 **时序卷积块** 与 **层级损失**（species‑genus‑taxa） ，利用一年时序航空图提升分割。 | 对比单帧模型，mIoU 提升 3‑5%。 |
| **KFD‑NeRF: Rethinking Dynamic NeRF with Kalman Filter** | 动态 NeRF | 将 **Kalman Filter** 纳入 **动态系统** 表述；采用 **浅层 MLP + 三平面编码**；引入 **预测‑观测** 双源约束，提升渲染质量。 | 合成与真实数据集，渲染 PSNR 与 SSIM 超过前沿动态 NeRF。 |
| **Streetscapes: Large‑scale Consistent Street View Generation Using Autoregressive Video Diffusion** | 长视频生成 | **AR‑Video Diffusion** + **时序插值**（Temporal Imputation）保证长轨迹一致；使用 **Google Street View + Map** 进行大规模训练。 | 生成 10+km 城市视角，保持时空连贯性，视觉评测优于同类模型。 |
| **Multi‑sentence Video Grounding for Long Video Generation** | 视频生成 + 检索 | 首次将 **多句子视频检索** 与 **编辑** 结合，实现 **长视频生成**；通过 **分段检索‑编辑‑拼接‑形变** 降低显存。 | 在 MegaVideo 数据上展示 30% 内存占用下降，质量保持。 |

**共性**：采用 **跨帧信息**（时间卷积、递归、Kalman）或 **跨模态对齐**（语言模型/检索）来克服单帧视觉的歧义；强调 **高效计算**（不增参数、浅 MLP）满足实时/大规模需求。

---

## 2️⃣ 零‑Shot / 泛化学习

| 论文 | 任务 | 方法 |
|------|------|------|
| **Audio‑visual Generalized Zero‑shot Learning the Easy Way (EZ‑AVGZL)** | 音‑视 GZSL | 单一 **对比损失** 对齐 **音‑视特征 ↔ 文本嵌入**；**差分优化** 将类名向更可分空间转换。 |
| **Unified‑EGformer: Exposure Guided Lightweight Transformer** | 混合曝光图像增强 | 轻量 Transformer（0.1M 参数）+ **曝光感知注意**（Guided Attention）定位过/曝光区；局部‑全局两段式调节。 |
| **Geometry‑Guided Self‑Distillation (GGSD)** | 开放词汇 3D 场景理解 | **几何引导蒸馏** 将 2D CLIP/MAE 迁移至 3D；随后 **自蒸馏** 使用 3D 几何优势进一步提升。 |
| **Open‑Vocabulary 3D Semantic Segmentation with Diffusion Models (Diff2Scene)** | 3D 语义分割（无标注） | 利用 **冻结 Diffusion + 文本‑图像对齐**，结合 **显著‑几何掩码** 实现 3D 场景 open‑vocab 分割。 |
| **Open‑Vocab 3D Scene Understanding (GGSD)** (与上同) | 同上 | 同上 |
| **GroupMamba: Efficient Group‑Based Visual State Space Model** | 图像分类/检测/分割 | **四组** 进行 **VSSS**（Visual Single Selective Scanning）并加入 **通道调制**，实现 **SSM + Transformer** 的高效融合。 |
| **FADE: Task‑Agnostic Upsampling Operator** | 上采样（Seg/Matting） | **三层融合**： encoder/decoder + **半位卷积** + **门控**，兼顾 **语义保留** 与 **细节恢复**，可即插即用。 |
| **SCAPE: A Simple and Strong Category‑Agnostic Pose Estimator** | 类别无关关键点定位 | 纯 **自注意力层 + MLP** → **全局关键点感知** + **关键点注意细化**，取得 1‑shot/5‑shot PCK 新纪录。 |
| **GPSFormer** | 点云形状分类/分割 | **全局感知模块 (GPM)** + **局部结构卷积 (LSFConv)**（Taylor 系列）捕获局部‑全局几何。 |
| **Adapt PointFormer** | 3D 点云分析 | 用 **少量参数** 将 **2D 预训练 Transformer** 适配点云，**点嵌入 → 序列化**，随后微调。 |
| **SA‑DVAE** | 零‑shot 骨骼动作识别 | **双模态 VAE** 将 **骨骼特征** 分离为 **语义‑非语义** 两部分，提升特征对齐。 |
| **KFD‑NeRF**（同上） | 动态 NeRF | 用 Kalman 预测‑观测双通道强化时序一致性。 |

**趋势**：从 **特征对齐**（音‑视‑文字）到 **结构自蒸馏**（几何‑2D模型）再到 **轻量化状态空间**（GroupMamba），目标是 **更少标注、更广泛任务**（跨模态、跨域、跨尺度）的零‑shot/泛化。

---

## 3️⃣ 生成式模型安全、版权与幻觉检测

| 论文 | 目标 | 方法 |
|------|------|------|
| **Safe‑SD** | 生成式图像水印（不可见） | 在 **Stable Diffusion** 扩散过程里直接注入 **文本触发器**（如 QR 码），单网络同步 **注入‑检测**，配合 **λ‑采样 & 加密** 兼顾图像质量。 |
| **LogoSticker** | 将 Logo 融入 Diffusion | 两阶段：① **Actor‑Critic 关系预训练** 学习 Logo 空间位置/交互；② **解耦身份学习** 精准定位 & 保持 Logo 细节。 |
| **GeometrySticker** | 为 NeRF 添加几何层水印 | 将二进制信息
