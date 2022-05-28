# 2022-05-26 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑05‑26 cs.CV 研究动态报告  

**总览**：本日共收录 53 篇计算机视觉（Computer Vision）方向的最新论文，覆盖 **自监督/弱监督学习、语义通信、跨模态/多传感器融合、医疗影像、模型安全与鲁棒性、轻量化与高效结构、可解释/可视化、以及新数据集与基准** 等八大热点。下面按照主题进行归类、概括核心贡献，并对每篇工作进行细致解读，帮助非专业读者快速捕捉技术要点与未来趋势。  

---  

## 1️⃣ 热点方向概览

| 方向 | 代表性论文（编号） | 研究动机 | 关键技术 |
|------|-------------------|----------|----------|
| **自监督与弱标签学习** | 1、2、8、10、19、44、48 | 标注成本高、数据规模大 | 语义感知表示混合、回归/对比预训练、混合‑Mask 自动编码、层次语义表示、可扩展动态路由、稀疏窗口注意、视觉‑语言预训练分析 |
| **语义通信 / 深度联合源‑信道编码** | 4、7、34 | 传统通信关注像素保真度，忽视语义意义 | 对抗感知损失、时序条件编码、跨模型迁移（TransBoost） |
| **跨模态/多传感器融合** | 11、14、26、27、47、51 | 单一模态信息不足，需融合空间/光谱/深度等 | 4D 重采样、金字塔相关网络、对象关系图、全景鱼眼视角、鸟瞰视图（BEV）统一表示、金字塔特征融合 |
| **医学影像 & 生存预测** | 2、14、17、23、31 | 复杂临床任务对精度、可解释性要求高 | 自监督回归/对比预训练、解耦金字塔相关、未知偏差消除、超复数卷积网络 |
| **模型安全与鲁棒性** | 4、18、37、39、50 | 对抗/后门攻击威胁实际部署 | 感知‑对抗 JSCC、压缩系统的比特率攻击、量化‑对比 Trojan、光学 3D 人脸攻击、利用 NMS 的延时攻击 |
| **高效轻量化架构** | 15、44、45、46、48 | 计算/存储受限场景（边缘、手机） | HiLo 注意力、绿色 MIM、相位嵌入（PREF）、适配模块（AdaptFormer） |
| **可解释/可视化 & 结构分析** | 12、20、28、30、32、35、40、41、48 | 需要理解模型内部表征或行为 | 局部维度估计、深度聚焦 Meme 检测、特征谱放大、社交可解释树、跨结构对比学习、位置‑身份分离、无卷积时序模型、脉冲神经网络 |
| **数据集/基准贡献** | 24、33、25、53 | 缺乏大规模、真实场景数据 | 视频事故数据集 VIDI、RGB‑D 路面裂缝/坑洞、热成像分割综述、文本化道路情景解释 |

> **简要科普**：  
> - **自监督**：让模型自己生成“伪标签”学习特征，不需要人工标记。  
> - **语义通信**：直接在无线链路上传输“语义信息”而非完整像素，提升效率。  
> - **跨模态融合**：把相机、激光雷达、深度相机、热成像等信息拼在一起，提高感知完整性。  
> - **对抗攻击**：通过微小噪声或触发器让模型输出错误结果，检测与防御是安全关键。  

---  

## 2️⃣ 代表性工作深度解读  

### 2.1 自监督 & 弱标签学习  

| 编号 | 题目 | 关键贡献 | 采用数据集 / 实验 |
|------|------|----------|-------------------|
| **1** | Dual‑Perspective Semantic‑Aware Representation Blending for Multi‑Label Image Recognition with Partial Labels | – 提出 **DSRB**：从 **实例视角**（IPRB）与 **原型视角**（PPRB）两条路径混合已知/未知标签的语义表征，解决标注稀疏导致的性能下降。<br>– 通过位置感知的原型混合，将跨图像的已知类信息迁移至未知标签。 | 在 **MS‑COCO、Visual Genome、Pascal VOC 2007** 上对不同已知标签比例进行实验，均显著超越 SOTA。 |
| **2** | Learning to segment with limited annotations: Self‑supervised pretraining with regression and contrastive loss in MRI | – 两种自监督预训练：① **回归损失** 捕获图像空间依赖；② **对比损失** 捕获语义相似性。<br>– 迁移至肝脏和前列腺 T2‑weighted MR 分割任务，证明在标注极少的情况下仍能保持竞争性能。 | 在 **腹部 T2‑MRI** 与 **前列腺 T2‑MRI** 数据上分别 fine‑tune，比较不同预训练方式的 DSC/HD。 |
| **8** | MixMAE: Mixed and Masked Autoencoder for Efficient Pretraining of Hierarchical Vision Transformers | – 传统 MIM 使用 `[MASK]` 会导致 **训练效率低** 并产生 **预训练‑微调不匹配**。<br>– **MixMAE** 用另一幅图像的 **可见 token** 替代被遮挡的 token，形成 **混合图像**，并**双重重建**两幅原图，显著加速预训练。<br>– 在 **Swin‑B/W14** 上预训练 600 epoch，ImageNet‑1K top‑1 85.1%。 | 对 **6 大下游数据集**（包括检测、分割）进行迁移实验，展示 FLOPs/性能的更佳折中。 |
| **10** | HIRL: A General Framework for Hierarchical Image Representation Learning | – **层次化表示**：通过 **概率因式分解** 学习从 **细粒到粗粒** 的多层语义。<br>– 结合现有 SSL 方法（如 MoCo、SimCLR）得到 **细粒表示**，再加入 **语义路径判别** 学习粗粒层级。 | 在 **6 大 SSL 基线** 上实验，六个下游任务均得到提升，验证层次学习的普适性。 |
| **19** | Task‑Customized Self‑Supervised Pre‑training with Scalable Dynamic Routing | – **SDR**：一次训练 256 子网络，每个子网络仅见 **任务相关子集** 数据。<br>– 通过 **数据感知的渐进式训练** 与 **动态路由**，在推理时挑选最匹配下游任务的子网。 | 在 **ImageNet** 上一次训练，随后在 **11 个分类** 与 **PASCAL VOC 检测** 任务上超越统一模型，取得 SOTA 平均精度。 |
| **44** | Green Hierarchical Vision Transformer for Masked Image Modeling | – 为层次 ViT 设计 **稀疏窗口注意**（Group Window Attention）与 **稀疏卷积**，只在 **可见 patches** 上计算，显著降低显存/计算。<br>– 训练速度提升 **2.7×**，显存降低 **70%**，在 ImageNet、COCO 上保持竞争性能。 | 兼容 **Swin、Twins** 等层次 ViT，实验覆盖分类与目标检测。 |
| **48** | Revealing the Dark Secrets of Masked Image Modeling | – 系统性对比 **MIM** 与 **监督预训练** 的 **注意力多样性** 与 **局部/全局特征倾向**。<br>– 发现 MIM 在所有层保持更强的 **局部归纳偏置** 与 **注意力多样性**，解释其在 **几何、运动、细粒分类** 任务上的优势。 | 在 **SwinV2‑L** 上进行多任务评测：姿态估计、深度估计、目标跟踪等均刷新记录。 |

> **核心趋势**：自监督正从单一 “对比” 向多任务、多视角（实例‑原型、回归‑对比、层次路径）迁移；**效率**（MixMAE、GreenMIM）与 **任务适配**（SDR、PREF）成为新焦点。

### 2.2 语义通信 & 端到端无线传输  

| 编号 | 题目 | 关键贡献 | 评价 |
|------|------|----------|------|
| **4** | Perceptual Learned Source‑Channel Coding for High‑Fidelity Image Semantic Transmission | – 在 **Deep JSCC** 框架中加入 **对抗损失** 与 **感知损失**，使传输图像在低比特率下仍保留 **全局语义** 与 **局部纹理**。<br>– 实验显示在相同 **无线带宽** 条件下，主观质量提升约 **50%**。 | 首次在 JSCC 中系统引入人类视觉感知指标，开启“感知驱动”无线传输新方向。 |
| **7** | Wireless Deep Video Semantic Transmission | – 设计 **Deep Video Semantic Transmission (DVST)**：利用 **非线性变换 + 条件编码** 提取跨帧语义特征，并通过 **深度 joint source‑channel coding** 在无线信道上传输。<br>– 引入 **时序先验** 与 **速率自适应**，在各种信道下均优于传统无线视频编码。 | 为未来 **语义驱动的视频通信**（如 AR/VR）提供端到端可训练框架。 |
| **34** | TransBoost: Improving the Best ImageNet Performance using Deep Transduction | – **Transductive learning**：在训练阶段使用 **未标注的测试集**，通过 **大间隔原则** 调整模型输出，使整体测试集预测更一致。<br>– 适用于 **任意预训练模型**（ResNet、ViT、ConvNeXt 等），在 ImageNet 上提升 **0.5%+**，并在多个下游数据集验证有效。 | 展示了 **利用可得测试样本** 提升模型性能的实用技巧，对语义通信系统的 **后处理** 同样适用。 |

> **趋势洞察**：传统 PSNR/MS‑SSIM 已难以衡量低比特率下的感知质量；**感知‑对抗目标** 与 **端到端可训练的时序编码** 正成为语义通信的核心研发方向。  

### 2.3 跨模态 / 多传感器融合  

| 编号 | 题目 | 关键技术 | 典型实验 |
|------|------|----------|----------|
| **11** | Light Field Raindrop Removal via 4D Re‑sampling | – 通过 **4D 重采样** 与 **插值**，直接在 **光场 (LF)** 数据上去除雨滴，利用不同视角的 **视差信息**。<br>– 两阶段：**重采样模块** 生成低雨滴 LF → **细化模块** 修正残余误差。 | 构建 **首个真实场景 LF 雨滴数据集**，在背景恢复与视图一致性上均领先 SOTA。 |
| **14** | Decoupled Pyramid Correlation Network for Liver Tumor Segmentation from CT images | – **金字塔特征编码 (PFE)** + **空间/语义相关注意力 (SpaCor / SemCor)**，分别强化低层全局语义与高层细节。 | 在 **LiTS 2021** 挑战集上 DSC 76.4%（肿瘤）/96.0%（肝脏），显著优于同类 FCN。 |
| **26** | Objects Matter: Learning Object Relation Graph for Robust Camera Relocalization | – 先检测 **图像中的对象**，再构建 **对象关系图 (ORG)** 捕捉 **语义‑空间关联**；与现有位姿回归网络融合提升鲁棒性。 | 在多个室内/室外数据集上，定位误差下降 10%‑20%，在动态场景中表现尤佳。 |
| **27** | Surround‑view Fisheye Camera Perception for Automated Driving: Overview, Survey and Challenges | – 系统性整理 **鱼眼全景相机** 的模型、标定、感知任务及数据集；指出 **10 cm 级精度** 与 **视野畸变
