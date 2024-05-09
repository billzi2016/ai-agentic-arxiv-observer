# 2024-05-08 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑08  cs.CV 研究动态报告**  
（共 58 篇论文）

---

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术点 |
|------|-------------------|-----------|
| 多模态视觉‑语言 & 跨模态检索 | 2、4、5、6、12、18、20、24、25、34、37、48、49、53 | 冻结大模型/知识融合、视觉‑语言对齐、跨模态特征共享、Prompt‑驱动、图结构推理 |
| 生成模型与扩散加速 | 13、25、42、45、56、57 | 条件扩散、噪声逆向蒸馏、注意力剪枝、梯度高斯 splatting、噪声标签估计 |
| 3D/点云、NeRF 与稀疏重建 | 13、29、52、56、57、62 | 条件扩散上采样、特征场融合、几何感知候选、稀疏梯度表示 |
| 超分辨率、图像增强与质量评估 | 1、22、27、31、32、41、46、55 | Dust 去除、频率‑Mamba、Hybrid‑Transformer、轻量化调色、细粒度 Prompt、Hallucination 评测 |
| 半监督 / 自监督学习 | 6、16、24、30、33、36、44、47、58 | 伪标签生成、对比学习、分割‑伪标注、熵最小化、偏差消除、变量投影、无标注海底影像 |
| 行为、姿态与异常检测 | 5、14、15、21、28、35、39、51、54、57 | CLIP‑异常、情感步态、LLM 轨迹、工业缺陷、RGB‑事件追踪、雷达姿态、重尾行为、航拍定位 |
| 网络结构创新（Transformer、Mamba、Hybrid） | 8、22、27、28、31、32、36、41、56 | Encoder‑实现、空间‑状态模型、Hybrid‑Multi‑Axis、跨模态池化、轻量化全局映射、状态空间图像风格、稀疏 Gaussian splatting |
| 评估基准、审视与综述 | 23、30、34、40、46、54 | 综述、熵行为解释、智能摄像、占用感知、Hallucination 基准、天体摄影定位 |

> **总体趋势**：① 大规模预训练视觉‑语言模型（CLIP、ImageBind、InternVL）正被“冻结‑微调”或“空间融合”式地迁移到细粒度任务（ReID、异常检测、建筑功能识别）；② 扩散模型的加速与轻量化成为工业落地的关键，出现了 **注意力剪枝**、**逆向蒸馏**、**梯度‑稀疏** 三大技术流；③ 对 3D 点云/NeRF 的 **跨域迁移学习** 与 **稀疏化** 正在突破数据稀缺瓶颈；④ **自监督/半监督** 通过 **伪标签生成、对比学习、熵优化** 等手段显著降低标注成本；⑤ 对 **多模态推理、图结构理解**（VisionGraph、OpenESS）和 **LLM 赋能的场景认知**（Traj‑LLM、Transfer‑LMR）展开了新一轮探索。

---

## 二、代表性工作深度解读  

### 1. 多模态视觉‑语言与统一表示  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务与实验 |
|------|------|----------|----------|------------|
| **2** | **All‑in‑One Framework for Multimodal Re‑identification** | 第一次实现 **四模态**（RGB、IR、Sketch、Text）统一检索，无需对编码器再训练 | 采用 **冻结的大模型** 作为通用 encoder，所有模态经统一 token 化后进入同一特征空间；设计 **跨模态 head ensemble** 引导学习 | 在 **跨模态 & 多模态 ReID** 基准上取得 **零样本** 与 **域泛化** 最佳成绩 |
| **4** | **Exploring Vision Transformers for 3D Human Motion‑Language Models** | 引入 **Motion Patches** 将骨架序列映射为 “颜色图” 供 ViT 直接处理，实现 **跨模态动作‑文本** 对齐 | 通过 **部位排序** 生成不依赖骨架拓扑的 patch，利用 **Image‑pre‑trained ViT** 的迁移学习提升动作表征 | **Text‑to‑motion 检索、跨骨架识别、零样本动作分类** 均刷新 SOTA |
| **5** | **Dual‑Image Enhanced CLIP for Zero‑Shot Anomaly Detection** | 首次在 CLIP 框架中引入 **双图** 交叉参考，增强视觉上下文而非仅依赖文本 Prompt | 使用 **joint vision‑language scoring** 处理图像对，加入 **test‑time adaptation**（合成异常） | 在多种工业异常检测数据集上 **匹配 SOTA**，兼顾分类与定位 |
| **6** | **SemiCD‑VL: Visual‑Language Model Guidance Makes Better Semi‑supervised Change Detector** | 将 **单时相 VLM** 扩展至 **双/多时相**，通过 **mixed change event generation** 产生伪标签 | 设立 **双投影头** 去耦 VLM 伪标签 与 Consistency‑regularization（FixMatch）信号；两路分支解耦双时相语义并加入 **特征对比** | 在 **WHU‑CD / LEVIR‑CD** 上 5% 标注下 **IOU** 提升 **+5.3 / +2.4**，无监督 CEG 超越现有方法 |
| **12** | **FreeBind: Free Lunch in Unified Multimodal Space via Knowledge Fusion** | 将 **多专家空间**（Image‑Text、Audio‑Text）与 **ImageBind** 通过 **Space‑Bond** 做自由融合 | 设计 **Displacement Bond** 与 **Combination Bond**，支持 **Sequential & Parallel** 复合 | 绑定后模型在 **5** 项音‑图‑文下游任务跨 **9** 数据集实现 **全线 SOTA**，并可通过 **定制推理** 调整融合度 |
| **18** | **Harnessing the Power of MLLMs for Transferable Text‑to‑Image Person ReID** | 利用 **大规模多模态 LLM** 自动生成多样化文字描述，解决标注瓶颈 | 通过 **模板对话** 获得结构化句式；基于 **图‑文本相似度** 检测噪声词并 **mask‑重加权** 训练 | 在多个目标 ReID 数据集上 **迁移零样本** 直接超越传统方法，兼具 **few‑shot** 与 **跨域** 能力 |
| **20** | **VisionGraph: Leveraging Large Multimodal Models for Graph Theory Problems in Visual Context** | 首个 **视觉图论** 基准，涵盖 8 类图算法任务 | 采用 **Description‑Program‑Reasoning (DPR)**：先生成图结构文字描述 → 再生成算法代码 → 多步推理 | GPT‑4V‑DPR 在 **多步骤图推理** 上领先 Gemini‑Pro，显露 LMM 对 **结构感知** 仍不足 |
| **24** | **End‑to‑End Semi‑Supervised approach with Modulated Object Queries for Table Detection** | 融合 **一对一** 与 **一对多** 匹配策略提升伪标签质量，克服 Transformer 伪标签噪声 | 采用 **Modulated Object Queries** 与 **双阶段匹配**，早期阶段快速收敛 | 在 **PubLayNet / TableBank** 上仅用 **30%** 标签实现 **mAP 95.7% / 97.9%**，刷新 SOTA |
| **25** | **Discrepancy‑based Diffusion Models for Lesion Detection in Brain MRI** | 引入 **分布差异特征** 替代传统像素/图像级标注，保留 **像素级不确定性** | 使用 **DDMD** 将图像级不一致映射为 **分布差异**，实现隐式分割 ensemble | 在 **BRATS2020** 上相较 SOTA 取得显著提升，证明 **diffusion+分布差** 的医学诊断潜力 |
| **34** | **Reviewing Intelligent Cinematography** | 首次系统梳理 **AI 驱动摄像** 各生产环节（通用、虚拟、直播、航空） | 综合 **生成模型、目标检测、相机标定、3‑D 重建** 进度，分析技术趋势与伦理风险 | 对 **虚拟制作** 与 **LED‑Stage** 方向的潜在产业冲击作出前瞻性预测 |
| **37** | **Multi‑scale Bottleneck Transformer for Weakly Supervised Multimodal Violence Detection** | 解决 **信息冗余、模态失衡、时序不同步** 三大痛点 | 采用 **MSBT**：少量 Bottleneck Token 逐步聚合‑融合；加入 **Temporal Consistency Contrast** 对齐 | 在 **XD‑Violence** 数据集上实现 **SOTA**，展示 **弱标签+多模态** 的可行路径 |
| **48** | **OpenESS: Event‑based Semantic Scene Understanding with Open Vocabularies** | 首次把 **CLIP** 知识迁移至 **事件相机**，实现 **开放词汇** 场景分割 | 采用 **帧‑到‑事件对比蒸馏** + **文本‑到‑事件语义一致性** 正则 | 在 **DDD‑17 / DSEC‑Semantic** 上分别达 **53.93% / 43.31% mIoU**，且 **无需任何事件标签** |

> **共性**：所有工作均围绕 **“冻结大模型+轻量化适配”** 或 **“跨模态知识融合”** 两大思路展开；**Prompt / Template** 生成、**伪标签质量控制**（Mask‑ing、双投影、噪声纠正）成为提升零样本/少样本性能的关键技术。

---

### 2. 生成模型、扩散加速与稀疏表示  

| 编号 | 题目 | 创新点 | 关键方法 | 实验/性能 |
|------|------|--------|----------|----------|
| **13** | **Fast LiDAR Upsampling using Conditional Diffusion Models** | 条件扩散 **稀疏‑密集** 上采样、图像‑形式条件掩码 | 采用 **条件去噪扩散概率模型** + **inpainting mask**，在 KITTI‑360 上实现 **采样速度提升 + 质量提升** | 与 SOTA 扩散上采样比较，**采样步数** 与 **PSNR** 均显著领先 |
| **25** | **Discrepancy‑based Diffusion Models for Lesion Detection in Brain MRI** | 用 **分布差异** 代替像素标注，实现 **无标签** 病灶检测 | 将 **图像级不一致** 映射为 **分布差异特征**，保留像素不确定性并实现隐式分割 ensemble | BRATS2020 上超越所有 SOTA 方法 |
| **42** | **Imagine Flash: Accelerating Emu Diffusion Models with Backward Distillation** | **Backward Distillation** + **Shifted Reconstruction Loss** + **Noise Correction**，实现 **1‑3 步** 生成 | 学生模型在 **自身逆向轨迹** 上学习，动态调节时步损失 | 与 **Stable Diffusion XL** 等对比，3 步即可达到老师模型 99% 质量 |
| **45** | **Attention‑Driven Training‑Free Efficient Diffusion Model (AT‑EDM)** | **运行时 token 剪枝**，无需再训练 | 基于 **G‑WPR** 对注意力图进行 **冗余 token 排名**，并在不同 denoise 步采用 **DSAP** 调整剪枝预算 | 在 **Stable Diffusion XL** 上实现 **38.8% FLOPs** 减省、**1.53×** 加速，FID 与 CLIP score 基本持平 |
| **56** | **GDGS: Gradient Domain Gaussian Splatting for Sparse Representation of Radiance Fields** | 将 **信号梯度** 进行 **Gaussian Splatting**，实现 **稀疏化**| 只存储梯度的 Gaussian splat，渲染时解 Poisson 方程恢复图像 | 相比传统 **dense Gaussian** 方案 **100‑1000×** 加速，适用于 **人体模型、室内场景** |
| **57** | **Estimating Noisy Class Posterior with Part‑level Labels for Noisy Label Learning** | 引入 **部件级标签** 与 **单‑多转移矩阵**，提升噪声标签学习 | 将图像裁剪为若干部件，对每部件生成局部标签，帮助模型关注 **多部件信息** | 在 **synthetic/real noisy** 基准上显著提升 **准确率** 与 **稳健性** |
| **30** | **The Entropy Enigma** | 系统解释 **熵最小化** 的 **短期提升 / 长期崩溃** 现象，提出 **基于嵌入变化的准确率估计** | 通过追踪 **测试时嵌入漂移** 估测模型在未标数据上的准确率 | 在 **23** 数据集上 MAE 仅 **5.75%**，刷新该任务 SOTA |

> **趋势**：**“加速‑轻量化‑稀疏化”** 成为生成模型落地的核心，**注意力剪枝** 与 **逆向蒸馏** 两条主线分别从 **推理层面** 与 **训练层面** 大幅削减计算；**梯度‑稀疏** 与 **分布
