# 2024-10-29 · cs.CV · Part 1/1

> 论文数：93 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑29 cs.CV 研究动态报告  

## 一、概览  
2024‑10‑29 的 cs.CV 预印本共计 93 篇，围绕 **3D/几何重建、扩散生成模型、跨模态视觉‑语言、目标再识别与跨域适应、医学影像、点云配准、异常检测与安全防护、以及新兴感知硬件（事件相机、LiDAR）** 等八大热点展开。整体趋势可以概括为：

| 热点方向 | 代表性创新 | 主要技术趋势 |
|---|---|---|
| 3D/隐式表示 | OFER、Neural Experts、SIREN 误差预测、Gradient Distance Function | 多模态扩散、Mixture‑of‑Experts、误差可预测、可微分几何 |  
| 扩散模型 | Factor Graph Diffusion、Bright‑Ending Attention、IntLoRA、Capacity‑Control、Watermark、GRADE | 条件可控、记忆检测与定位、整数低秩微调、模型容量约束、版权水印、样本多样性度量 |
| 跨模态/视觉‑语言 | FG‑DM、MADM、TGA‑ZSR、BenchX、VL‑Cache、IDEATOR、Vision‑Mamba | 因子图联合建模、文本‑图像双向对齐、注意力强化、统一 benchmark、KV‑Cache 稀疏压缩、自动化 jailbreak |
| Re‑ID / 跨域适应 | CC‑ReID、MGR‑GCL、ReMix、PK‑YOLO、Discriminative Pedestrian Features | 裁剪不变特征、层次对抗注意力、混合监督、预训练知识引导、伪标签自适应 |
| 医学影像 & 预测 | EI‑Nexus、EI‑Nexus、Volumetric Conditioning Module、Enhanced Survival Prediction、NCA‑Morph、Brain Age From dMRI | 跨模态特征匹配、轻量空间控制、注意力块融合、神经元自动形变、微结构专注年龄估计 |
| 点云 & 3D 注册 | Overlapping Region Sampling、Micro‑Structures Graph、Fast‑OMRA、Memory‑Efficient Point Cloud Registration、PF3plat | 稀疏采样、微结构图、在线运动分辨率、GPU 内存削减、姿态‑自由 3DGS |
| 异常检测 & 安全防护 | Fingerprints of SR Networks、Scene Text Removal、RuleVAD、FakeFormer、Text‑Guided Attention (TGA‑ZSR)、Watermarking | 指纹识别、Diffusion‑驱动去噪、轻量规则系统、Transformer‑驱动假脸检测、注意力约束、扩散过程水印 |
| 事件相机 & 动作预测 | Active Event Alignment、Spatio‑Temporal Transformers for AU, MotionGPT‑2 | 事件流距离估计、时空 Transformer、离散动作 tokens |

下面逐项展开，**每篇论文的核心贡献、实验设置、数据集以及与同类工作之间的差异**均有明确描述，帮助读者快速定位感兴趣的技术细节。

---

## 二、3D 重建与隐式神经表示（13 篇）

| 编号 | 题目 | 核心贡献 | 关键方法 | 实验/数据 | 与同类差异 |
|---|---|---|---|---|---|
| **[1] OFER** | *Occluded Face Expression Reconstruction* | 首次在单幅图像的 3D 人脸重建任务中引入 **多假设**（multi‑hypothesis）框架；提出 **形状‑扩散** 与 **表情‑扩散** 两个独立的 Diffusion Model，生成系数分布；以及 **Shape‑Ranking** 机制对形状候选进行精准排序。 | 两阶段 Diffusion 生成 + 排序网络 | 引入 **CO‑545**（含强遮挡表达）以及 300K+ 常规基准（AFLW2000‑3D、CelebA‑Mask）。 | 与传统单一序列回归不同，显式建模多模态解空间并在遮挡下仍保持表情多样性。 |
| **[4] Neural Experts** | *Mixture of Experts for Implicit Neural Representations* | 将 **Mixture‑of‑Experts (MoE)** 融入 **INR**，实现局部子函数自适应划分；提出 **gating 预训练 + 条件编码** 两个技巧，显著提升收敛速度。 | MoE‑INR + 新的 gating 预训练 | 3 项任务：**表面重建**（ShapeNet）、**图像重建**（FFHQ）、**音频信号**（VCTK）。 | 与使用单一 MLP 的 **SIREN / NeRF** 相比，MoE 在记忆占用、训练时间均下降 30%~50%，PSNR 提升 0.5‑1 dB。 |
| **[5] On filter design in DCNN** | *过滤器设计在深度卷积网络中的理论分析* | 首次系统化探讨 **卷积核尺寸、形状、数量** 的数学性质；比较 **随机初始化 / He / Orthogonal** 对学习动态的影响；提供 **滤波器超参数的选取建议**。 | 大规模实验（ImageNet、Medical、Agriculture）+ 统计学习理论 | 6 大公开数据集（包括医学 CT、农业作物） | 补全了过去仅在经验层面讨论滤波器的空白，对新模型（Vision Transformer、Mamba）中的卷积块提供可参考的设计原则。 |
| **[6] Predicting the Encoding Error of SIRENs** | *预测 SIREN 编码误差* | 建立 **SIREN 编码误差回归模型**，输入为网络深度、宽度、频率参数 + 待压缩图像特征；训练数据来自 **300k+ SIREN 实例**（公开 COIN‑collection）。 | 误差预测网络（轻量 MLP） | 对比 JPEG、WebP，展示 SIREN 在同等网络规模下误差可预测性，误差波动原因得到解释（窄网络随机波动大）。 | 为实际压缩场景提供 **“先验误差”** 估计，使得在资源受限时快速选取最优 SIREN 参数。 |
| **[15] SS3DM** | *Street‑View Surface Reconstruction Benchmark* | 发布 **SS3DM**（Synthetic Street‑view 3D Mesh）数据集，提供 **精确几何 + 法向** 真值；构建 **六相机 + 五 LiDAR** 采集管线，支持 **RGB‑LiDAR** 融合重建。 | 7 大基准（KITTI、Waymo）对比实验 | 旨在评估 **surface reconstruction**（而非点云）方法的细粒度误差。 |
| **[68] BuildNet3D** | *Semantic Scene Reconstruction for Building Envelope* | 首次将 **SDF‑based 神经表面重建** 与 **语义分割** 融合，用于 **建筑外壳几何特征**（窗墙比、屋顶轮廓）估计。 | 单张多视角图像 → SDF + 语义分支 → 3D 包围盒提取 | 在 **Cambridge、Urbanscapes** 数据集上实现 **窗口/墙体比例误差 <5%**。 |
| **[69] Gradient Distance Function** | *GDF* | 提出 **Gradient Distance Function**，在每个空间点输出 **向量**（方向指向最近表面，模长即无符号距离），解决 **UDF 在表面不可导** 的难题。 | 在 ShapeNet、Multi‑Garment、3D‑Scene 上均优于传统 UDF；兼容 **Auto‑Decoder** 与 **Conditional NeRF**。 |
| **[4] (补) 以及 [1]** | 复合：OFER + Neural Experts | 两篇均展示 **Diffusion + MoE** 在 3D 重建中的互补性，可视为 2024 年 3D 生成的 **两大流派**（生成式分布 vs. 局部专家） |
| **[30] Micro‑Structures Graph** | *点云全局配准* | 通过 **微结构图**（局部几何子结构）实现 **粗配准 → 精配准** 双阶段；使用 **GNC‑Welsch** 在 Lie Algebra 中的鲁棒优化。 | 3DMatch、ETH 数据集 | 相比传统 FPFH + RANSAC，召回率提升 12%~23% 且时间下降 30%。 |
| **[31] HRGR** | *Hierarchical Region‑aware Graph Reasoning* | 将 **内容相关的 irregular region** 作为图节点（对齐特征）而不是固定网格；配合 **层次图推理** 完成 **图像篡改检测**。 | 选取四大篡改数据集（CASIA‑v2、NIST） | 对比**局部块网格**方式，误报率下降 18%。 |
| **[73] Image2Struct** | *结构抽取基准* | 通过 **Round‑trip** 评估 VLM 能否从图像生成 LaTeX、HTML、乐谱等结构；提供 **自动化的度量指标**（LPIPS、SSIM、IOU）。 | 3 大领域（网页、公式、乐谱）共 14 种 VLM | 为 VLM 在 **结构化生成** 方向提供统一评测。 |

> **趋势解读**：  
> - **生成式分布**（Diffusion）与 **局部专家划分**（MoE）正成为 3D/几何任务的两大技术路线。  
> - 对 **误差可预测性** 与 **滤波器数学可解释性** 的需求不断提升，为模型压缩、实时部署提供理论依据。  
> - **高精度合成基准**（SS3DM、CO‑545、BuildNet3D）正填补真实标注稀缺的空白，推动方法对 **几何细节** 及 **语义一致性** 的双重评估。

---

## 三、扩散模型：可控合成、记忆检测与版权保护（13 篇）

| 编号 | 题目 | 关键创新 | 方法亮点 | 实验/数据 | 与同类对比 |
|---|---|---|---|---|---|
| **[2] Factor Graph Diffusion (FG‑DM)** | *改进 Prompt 合规性与可控图像合成* | 用 **因子图** 将 **图像** 与 **条件变量**（语义分割、草图、深度、法线）共同建模；实现 **高召回**（+15%）与 **半自动精细编辑**。 | 采用 **Stable Diffusion** 预训练权重 + **Attention Distillation** 损失 | 仅在 **COCO** 上微调，评测对象包括 **多对象、文本嵌入、空间约束** 场景。 |
| **[9] Bright Ending (BE) Attention** | *局部记忆定位* | 发现 **“bright ending”**：在最后一步的 cross‑attention 中，**记忆区域对最终 token 的注意力显著升高**；该现象可用来 **定位局部记忆**。 | 将 BE 统计嵌入现有记忆检测框架 | 在 **Stable Diffusion, Stable Diffusion XL** 上对 3k+ 生成图进行评估，局部记忆检出率提升 37%。 |
| **[11] Investigating Memorization in Video Diffusion Models** | *视频扩散模型记忆* | 明确定义 **Content‑Memorization** 与 **Motion‑Memorization**；构建 **Prompt‑Driven Memorization 数据集**；提出 **两类专用度量**（帧级内容相似度、运动轨迹相似度）。 | 多个开源 VDM（e.g., **AnimateDiff**, **VideoLDM**) | 首次系统性展示 VDM 与 IDM 同样存在 **大尺度记忆风险**。 |
| **[20] IntLoRA** | *整数低秩适配* | 在 **量化 Diffusion** 模型上直接加入 **int‑type LoRA**；无需 **后置 PTQ**，训练即保持整数权重，推理时可直接 **合并**。 | 在 **Stable Diffusion** 上量化到 **4‑bit**，推理速度提升 2.3×，PSNR 下降 <0.1 dB。 |
| **[53] Capacity Control** | *容量约束降低记忆* | 通过 **Parameter‑Efficient Fine‑Tuning (PEFT)**（LoRA、Adapter）限制微调过程的参数增长；实验证明相比全参数微调记忆率下降 45%。 | **MIMIC‑Chest‑Xray** (文本‑图像对) | 同时提升 **生成质量**（FID 改善 6%），显示**容量控制**兼顾隐私与性能。 |
| **[70] Embedding Watermarks in Diffusion Process** | *全程水印嵌入* | 在 **扩散迭代** 的噪声引入阶段注入 **隐蔽水印**，理论证明最终图像不携带显式水印信息；通过 **统计检测** 在内部样本上恢复水印。 | 在 **Stable Diffusion**、**Stable Diffusion XL** 实验，检测 **误报率 <2%**。 |
| **[81] GRADE** | *文本‑图像多样性度量* | 使用大型语言模型与 VQA 系统抽取 **概念‑属性轴**，计算 **熵** 作为多样性指标；在 12 个模型、720k+ 样本上发现 **“默认行为”**（如几乎全部圆形曲奇）普遍存在。 | 公开代码与评估脚本 | 为 **生成模型** 提供可解释的 **多样性基准**，有助于防止模式坍塌。 |
| **[71] Addressing Issues with Working Memory in VOS** | *工作记忆自适应更新* | 引入 **突变检测函数** 判别是否应刷新记忆帧，显著提升在 **摄像头切换、突发场景** 下的对象分割鲁棒性。 | 在 **DAVIS‑2017**、**YouTube‑VOS** 受干扰片段上提升 5.7% mIoU。 |
| **[34] Multi‑step Feature Fusion for Disaster Damage Assessment** | *卫星灾后建筑损毁评估* | 采用 **多层特征融合**（水平、垂直）并加入 **Fuse Module** 适配任意 CNN；在 **IDA‑BD、xView2** 上提升 3% 以上的分类准确率。 | 迁移至 **Vision Transformer** 仍保持领先。 |
| **[45] Benchmarking Human
