# 2023-06-30 · cs.CV · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑30 cs.CV 研究动态报告  

**报告结构**  
1. 本日热点方向概览  
2. 代表性工作与核心贡献  
3. 方法创新亮点（按技术类别）  
4. 值得关注的趋势与未来展望  

> **说明**：以下全部内容严格基于提供的标题和摘要，未加入任何未出现的推断。所有专有名词、模型、数据集均保留原英文形式。

---

## 1. 本日热点方向概览  

| 方向 | 涉及篇数 | 主要研究任务 | 代表性技术/数据集 |
|------|----------|--------------|-------------------|
| **基础模型与提示优化** | 5（5, 30, 31, 44, 40） | 零‑shot/弱监督分割、检测、VQA、计数 | Segment Anything Model (SAM)、Grounded Language‑Image Pre‑training (GLIP)、CLIP、Prompt Learning |
| **3D 感知、重建与跟踪** | 11（8, 22, 23, 24, 25, 26, 27, 28, 29, 20, 38） | 3D 单目标跟踪、Burst 超分辨、点云/TOF 深度、稀疏 3D 重建、人体网格、位置编码 | STTracker、RBSR、Razor SNN、S.T.A.R‑Track、Polarimetric iToF、Sphere2Vec、Magic123、SpATr |
| **医学影像与跨域迁移** | 6（3, 12, 17, 18, 30, 43） | 病理切片生存预测、视觉‑语言因果推理、跨域预训练、手语识别、核酸检测、膝关节定位 | HVTSurv、CausalVLR、RadNet‑12M、Manga109Dialog（虽然是漫画，但提供跨域标注技术）、Parts‑Based Registration Loss |
| **模型压缩、量化与高效推理** | 5（10, 21, 39, 47, 14） | 三值化、图卷积剪枝、CNN‑ViT 迁移、可拼接 ViT、检测‑分割轻量化 | TQuant / MQuant、Miniaturized GCN、Patch Mixing、SN‑Netv2、MultiTask V3 |
| **鲁棒性与安全防御** | 4（7, 9, 32, 33） | 对抗云攻击、防后门、开放集半监督学习、少量视图新视点合成 | Adversarial Cloud、Natural Gradient Fine‑tuning (NGF)、Open‑Set SSL、FlipNeRF |
| **生成式视觉与内容控制** | 6（2, 4, 19, 41, 38, 46） | 阴影合成、眼睛/视线控制、计数引导的文本‑图、舞蹈生成、单图 3D 生成、层次化 CAD 生成 | DMASNet、EyeBAG、Counting Guidance、DISCO、Magic123、Hierarchical Neural Coding |
| **跨模态理解与推理** | 4（6, 31, 35, 37） | 音视频融合、生成式 VQA、多模态 Prompt 检索、冻结 LLM 跨模态生成 | QuAVF、MPR、Look‑Remember‑Reason、SPAE |
| **数据集与标注资源** | 3（13, 16, 45） | 漫画对话标注、3D 检测子集选择、无人机火灾烟雾时序分割 | Manga109Dialog、MONSPeC、FLAME2‑衍生数据集 |
| **理论与方法论** | 1（1） | 向量形态学中总序列与不规则性关系 | — |

> **整体趋势**：本日投稿聚焦在“**大模型 + Prompt/多模态**”的零‑shot/弱监督应用、**3D 感知**（尤其是利用点云、TOF、NeRF）以及 **模型高效化**（量化、剪枝、可拼接网络）三大方向。与此同时，针对 **安全/鲁棒性**（对抗云、后门）和 **生成式控制**（阴影、眼睛、舞蹈、3D 网格）也出现了大量创新。

---

## 2. 代表性工作与核心贡献  

### 2.1 基础模型与 Prompt 优化  

| 编号 | 题目 | 任务 | 方法亮点 |
|------|------|------|----------|
| **5** | *Topological Data Analysis Guided Segment Anything Model Prompt Optimization for Zero-Shot Segmentation in Biological Imaging* | 零‑shot生物图像分割 | 用 **拓扑数据分析 (TDA)** 替代网格搜索，依据拓扑显著性自动挑选 SAM 的点提示；显著提升小目标分割精度并降低计算量 |
| **30** | *Zero-shot Nuclei Detection via Visual-Language Pre-trained Models* | H&E 病理切片核检测（零‑shot） | 基于 **GLIP** 与自动 Prompt 生成（借助 **BLIP**）进行自训练伪标签迭代；在无标注情况下超越同类方法 |
| **31** | *Multimodal Prompt Retrieval for Generative Visual Question Answering* | 生成式 VQA（医学等低资源领域） | 采用 **多模态 Prompt 检索 (MPR)** 将检索到的文本/视觉提示与生成模型结合，实现 **few‑shot** 迁移，提升医学 VQA 准确度近 30% |
| **44** | *Prompting classes: Exploring the Power of Prompt Class Learning in Weakly Supervised Semantic Segmentation* | 弱监督语义分割 | 只调节 **class token** 而非上下文，即可显著提升 CAM；提出 **POLE** 策略实现 SOTA 性能 |
| **40** | *Training-free Object Counting with Prompts* | 零训练计数 | 将 **SAM** 视作分割引擎，在其上加入 **三类先验**（几何、语义、大小）实现训练‑free 计数；同时支持文本指令计数 |

### 2.2 3D 感知、重建与跟踪  

| 编号 | 题目 | 任务 | 方法亮点 |
|------|------|------|----------|
| **8** | *STTracker: Spatio‑Temporal Tracker for 3D Single Object Tracking* | 点云 3D 单目标追踪 | 将 **多帧点云** 切成 **patch**，利用稀疏注意力编码时空关联；在 KITTI / NuScenes 上取得竞争性成绩 |
| **22** | *RBSR: Efficient and Flexible Recurrent Network for Burst Super‑Resolution* | Burst SR（多帧超分） | 基于 **递归网络** 将基准帧作为“提示”，并引入 **隐式加权 loss** 适应可变帧数；在真实/合成数据上优于 SOTA |
| **23** | *Razor SNN: Efficient Spiking Neural Network with Temporal Embeddings* | 事件流（DVS）稀疏化 | 通过 **全局时间嵌入** 逐层剔除无效帧，在训练阶段自适应稀疏化，推理时实现层级二进制掩码；在四大 DVS 基准上保持竞争性能 |
| **24** | *S.T.A.R‑Track: Latent Motion Models for End‑to‑End 3D Object Tracking* | 3D 多目标跟踪 | 引入 **潜在运动模型 (LMM)** 在 latent space 中对视角/光照变化进行补偿；加入 **learnable track embedding** 估计轨迹存在性，显著降低 Identity Switch |
| **25** | *Polarimetric iToF: Measuring High‑Fidelity Depth through Scattering Media* | iToF 在雾/散射介质中的深度测量 | 将 **偏振** 与 **散射感知模型** 结合，估计非极化散射光相位，从而校正 MPI（多路径干扰）误差；实验表明对雾环境深度误差大幅降低 |
| **26** | *Sphere2Vec: A General‑Purpose Location Representation Learning over a Spherical Surface* | 大规模地理坐标编码 | 基于 **DFS（Distance‑Preserving Fourier Series）** 的多尺度编码，理论上 **保留球面距离**；在 20+ 合成数据及 7 个真实地理任务中误差降低最高 30.8% |
| **27** | *Achieving RGB‑D level Segmentation Performance from a Single ToF Camera* | 单 ToF 相机实现 RGB‑D 水平语义分割 | 使用 **深度专用卷积** 并行进行 **红外 + 深度** 多任务学习；在车内场景分割上匹配 RGB‑D 基准，成本仅单摄像头 |
| **28** | *Neural 3D Scene Reconstruction from Multiple 2D Images without 3D Supervision* | 无 3D 监督的室内场景重建 | 引入 **signed distance + color + probability fields**；利用 **稀疏深度 + 平面约束** 引导可微光线漫游；在 ScanNet 上不依赖 3D 数据仍接近有监督方法 |
| **29** | *Implicit 3D Human Mesh Recovery using Consistency with Pose and Shape from Unseen‑view* | 单视角人体网格恢复 | 通过 **Neural Feature Fields** 在特征层面隐式渲染未见视角；利用 **姿态/形状一致性** 进行自监督或有监督训练；提升 3D 检测精度 |
| **20** | *SpATr: MoCap 3D Human Action Recognition based on Spiral Auto‑encoder and Transformer Network* | 3D 动作识别（MOcap） | 对 **固定拓扑网格** 使用 **螺旋卷积 auto‑encoder** 提取空间特征，随后 **Transformer** 捕捉时序；在 Babel、MoVi、BMLrub 上取得竞争成绩 |
| **38** | *Magic123: One Image to High‑Quality 3D Object Generation Using Both 2D and 3D Diffusion Priors* | 单图到高质量 3D 网格 | 两阶段 **Coarse‑to‑Fine**：先用 NeRF 生成粗几何；后用 **可微分网格** 结合 **2D/3D diffusion** 细化纹理；引入 **文本逆向** 与 **单目深度正则** 防止退化 |

### 2.3 医学影像与跨域迁移  

| 编号 | 题目 | 任务 | 方法亮点 |
|------|------|------|----------|
| **3** | *HVTSurv: Hierarchical Vision Transformer for Patient‑Level Survival Prediction from Whole Slide Image* | 病理切片（WSI）级生存预测（MIL） | **层次化 Vision Transformer**：局部空间交互 → WSI‑级上下文 shuffle → 患者级 attention pooling；在 6 种 TCGA 癌症上 C‑Index 提升 2.5‑11.3% |
| **12** | *CausalVLR: A Toolbox and Benchmark for Visual‑Linguistic Causal Reasoning* | 因果关系推理（VQA、报告生成等） | 开源 **PyTorch** 实现库，囊括 **因果发现** 与 **因果推断** 多模型，提供预训练权重和统一基准 |
| **17** | *Why does my medical AI look at pictures of birds? Exploring the efficacy of transfer learning across domain boundaries* | 医学 vs 自然图像的迁移学习 | 使用 **RadNet‑12M**（12M CT 切片）进行自监督预训练，对比 ImageNet；发现 **同域转移** 在多实验中提升 0.44‑2.07%；揭示 **域边界通用性差距** |
| **18** | *Towards the extraction of robust sign embeddings for low resource sign language recognition* | 手语识别（低资源） | 系统比较 **OpenPose / MMPose / MediaPipe**；通过 **关键点归一化、缺失点补全、姿势嵌入学习** 实现跨语言迁移；在小数据集上显著提升 |
| **30** | *Zero‑shot Nuclei Detection via Visual‑Language Pre‑trained Models* | 病理核检测（零标注） | 同 5，但针对医学图像，使用 **GLIP** + 自动 Prompt 生成 + 迭代自训练；展示 VL‑LM 在医学无监督检测的潜力 |
| **43** | *A Parts Based Registration Loss for
