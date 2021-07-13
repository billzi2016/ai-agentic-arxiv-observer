# 2021-07-12 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑12 计算机视觉 (cs.CV) 研究动态报告**  
*共 36 篇论文（第 1/1 部分）*  

---  

## 一、当日热点方向概览  

| 热点方向 | 涉及篇数 | 主要技术趋势 |
| -------- | -------- | ------------ |
| **人类行为感知**（表情、姿态、动作、意图） | 5 | 多模态时空建模（CNN + RNN / Transformer），跨模态注意力，零样本/少样本学习，仿真数据生成 |
| **医学影像智能化**（分割、重建、定量测量、解释） | 9 | CNN 与 Transformer 结合、跨模态生成（CycleGAN、对抗学习），自监督/约束学习提升小样本可用性，端到端可解释网络 |
| **文档/结构化信息抽取**（表格、芯片文字、公式） | 4 | 视觉‑语言融合、层次化分割‑合并、Anchor‑free 检测、数据增强与大规模基准 |
| **三维感知与点云**（LiDAR、场景图、神经视图合成） | 4 | 大规模合成数据库、跨域生成（PCT、SynLiDAR），基于 Transformer 的图‑交互模块 |
| **跨模态生成与对抗学习**（视觉‑触觉、CT‑CT、光散射） | 4 | 条件 GAN、残差‑融合、特征匹配、感知损失、光学随机散射前端 |
| **模型结构创新 & 系统加速**（Self‑Attention、NAS、实时超分） | 5 | 把 Self‑Attention 拆解为局部+全局项（LESA），整数线性规划驱动的 NAS（LANA），轻量化 VSR（EGVSR），有效感受野驱动的多分辨率光流网络 |
| **少样本 / 零样本学习** | 3 | 全局关联蒸馏（GRDD），跨属性‑对象结构（EpiCA），跨域通用嵌入（Structured Latent Embedding） |
| **数据集/资源发布** | 4 | AxonEM（脑皮层轴突）、SynLiDAR（合成 LiDAR）、SIMS4ACTION（游戏合成 ADL）、ICText（芯片文本） |

> **整体趋势**：  
> 1️⃣ **跨模态融合**（视觉‑文本、视觉‑触觉、视觉‑医疗）正成为提升鲁棒性和降低标注成本的关键手段。  
> 2️⃣ **Transformer 与 CNN 的混合架构**（TransClaw U‑Net、GiT、LESA）在医学分割、目标辨识、全局‑局部特征平衡方面显示出显著优势。  
> 3️⃣ **大规模合成数据 + 迁移/跨域学习**（SynLiDAR、AxonEM、SIMS4ACTION）为解决数据稀缺提供了新路径。  
> 4️⃣ **端到端、可解释和实时化**（AutoFB、EGVSR、LANA、Interpret‑Mammography）正向实际部署迈进。  

---  

## 二、代表性工作细分（按方向逐篇解读）

### 1. 人类行为感知  

| 编号 | 题目 | 任务场景 | 方法亮点 | 关键数据 / 评价 |
|------|------|----------|----------|-------------------|
| **[1]** | *Spatial and Temporal Networks for Facial Expression Recognition in the Wild Videos* | 7 类表情分类（ABAW 2021） | - 采用 **预训练大规模人脸识别模型** 迁移到野外视频； <br> - **三支 ensemble**：CNN、CNN‑RNN、CNN‑Transformer，分别捕获纯空间、时序、全局时空信息。 | 验证集 **F1=0.4133，Accuracy=0.6216，Final metric=0.4821**（较基线有明显提升）。 |
| **[2]** | *Zero‑Shot Compositional Concept Learning* | 零样本属性‑对象组合识别（ZSCL） | - **EpiCA**：跨模态 **cross‑attention** + **episode‑based训练**； <br> - **Gated pooling** 生成图像/概念的上下文化表示； <br> - 两阶段训练（“transductive”阶段利用未标记测试样本）缓解数据匮乏。 | 在 **MIT‑States** 与 **UT‑Zappos** 两大 ZSCL 基准上均取得 **SOTA**（相对提升约 3‑5%）。 |
| **[3]** | *Early warning of pedestrians and cyclists* | 汽车紧急刹车前的行人/自行车意图预警 | - 通过 **姿态+轨迹预测**（未公开细节）构建 **早期意图估计**； <br> - 强调 **位置预测的困难**，实现 **演示系统** 而非完整算法。 | 系统演示已在实验车辆上跑通，报告未给出量化指标。 |
| **[15]** | *Human‑like Relational Models for Activity Recognition in Video* | 细粒度动作（something‑something 子集） | - 仿人类 **阶段式观察**：将视频划分为顺序时间阶段并抽取 **对象‑手部关系**； <br> - 关系特征输入 **随机森林** 分类器，突破纯 CNN 的时空建模局限。 | 在该子集上 **相对提升 2‑4%**，对难辨别活动显著鲁棒。 |
| **[27]** | *Let’s Play for Action: Recognizing Activities of Daily Living by Learning from Life Simulation Video Games* | ADL 识别（智能助理/机器人） | - 利用 **《The Sims 4》** 游戏生成 **SIMS4ACTION** 数据库（动作、视角、主体可自由切换）； <br> - 采用两种主流视频动作识别网络作基线； <br> - 同时提出 **Gaming→Real** 跨域评测基准。 | 在真实 ADL 数据集上 **mAP 下降 ~10%**，显示跨域迁移仍具挑战，提供全新研究方向。 |

> **趋势解读**：  
> - **时空多模态**（CNN‑RNN‑Transformer）已成为表情/动作识别的标准组合；  
> - **零样本 & 跨域** 通过 **episode‑based** 训练或 **模拟游戏** 数据，尝试摆脱大规模标注依赖；  
> - **关系建模**（随机森林、手部‑物体交互）被证实能提升对细粒度动作的辨析能力。

### 2. 医学影像智能化  

| 编号 | 题目 | 目标任务 | 创新点 | 数据集 / 实验 |
|------|------|----------|--------|----------------|
| **[4]** | *TransClaw U‑Net: Claw U‑Net with Transformers for Medical Image Segmentation* | 多器官 CT 分割（Synapse） | - **Encoder** 同时并行 **CNN**（浅层局部特征）和 **Transformer**（全局序列关系）; <br> - **Claw** 结构保持 U‑Net 的上采样细节； <br> - **自注意力** 捕获长距离空间依赖。 | 在 Synapse 数据集上 **Dice 领先 1‑2%**，消融实验证实 Transformer 贡献显著。 |
| **[7]** | *Training of deep cross‑modality conversion models with a small dataset, and their application in megavoltage CT to kilovoltage CT conversion* | MVCT → kVCT 图像转换 | - 基于 **CycleGAN**，加入 **结构保持约束** 与 **少量未配对图像** 训练机制； <br> - 对 **数据规模** 进行系统实验（16‑2745 slices），显示 **数百切片即可收敛**。 | 医师评价 **轮廓绘制精度提升**，统计指标（MAE、SSIM）均优于原始 MVCT。 |
| **[8]** | *Modeling Explicit Concerning States for Reinforcement Learning in Visual Dialogue* | 视觉对话（VD）中的状态建模 | - 引入 **Explicit Concerning States (ECS)**，通过 **多模态特征** 明确标记本轮关注的视觉区域； <br> - 基于 ECS 设计 **两种可解释奖励**（多样性、信息量），提升对话质量。 | 在 **VisDial v1.0** 上 **BLEU、METEOR** 均提升，人工评审显示对话更具视觉连贯性。 |
| **[9]** | *AutoFB: Automating Fetal Biometry Estimation from Standard Ultrasound Planes* | 胎儿生物测量自动化 | - **全流程**：先采用 **语义分割**（多模型对比）定位胎儿头/腹/股骨； <br> - 再通过 **几何拟合 + 像素‑比例恢复** 计算 BPD、HC、AC、FL； <br> - 4‑fold交叉验证 **349 张图**（42 例孕妇）。 | 最佳分割模型的 **IoU≈0.93**，对应 **生物测量误差 < 5%**，低于临床容许误差。 |
| **[10]** | *Learned super resolution ultrasound for improved breast lesion characterization* | 超分辨率超声（微血管成像） | - 使用 **深度网络** 替代传统 **PSF‑依赖** 重建，**无需 UCA 分离**； <br> - 网络利用 **信号结构先验**（类似稀疏表示）实现 **快速重建**。 | 在三例临床病例上 **重建时间 < 1 s**，微血管结构与组织学对应，提升 US 对乳腺病灶的特异性。 |
| **[21]** | *Anatomy‑Constrained Contrastive Learning for Synthetic Segmentation without Ground‑truth* | 跨模态（CT ↔︎ CBCT/MRI/PET）无标注分割 | - **Anatomy‑constraint** + **Patch‑Contrastive** 双塔学习，保持解剖结构； <br> - 只需 **源模态带标注** 与 **目标模态未配对图像**。 | 在 **CBCT、MRI、PET** 多数据集上 **Dice 提升 3‑5%**，优于 CycleGAN、SynSeg‑Net。 |
| **[23]** | *Context‑aware virtual adversarial training for anatomically‑plausible segmentation* | 半监督分割的解剖一致性 | - 将 **Virtual Adversarial Training (VAT)** 与 **Reinforce** 结合，生成违背解剖约束的对抗样本； <br> - 网络在学习过程中主动 **纠正** 这些错误，提高 **连通性、无孔洞** 等拓扑质量。 | 两个临床数据集（肺部、心脏）上 **HD、Connectivity** 指标显著改善，同时保持 **Dice**。 |
| **[26]** | *Interpretable Mammographic Image Classification using Case‑Based Reasoning and Deep Learning* | 乳腺癌恶性度解释 | - **Case‑based Reasoning**：先学习 **原型**（protopyical patches）对应临床特征（肿块边缘、密度）； <br> - 通过 **原型匹配** 同时输出 **预测 + 解释**； <br> - 与纯黑盒 CNN 对比，解释更贴合放射科医师认知。 | 在公开乳腺癌数据集上 **AUC 0.92**，解释准确率 **> 85%**。 |
| **[32]** | *Bayesian Atlas Building with Hierarchical Priors for Subject‑specific Regularization* | 脑 MRI 规范化与模板构建 | - **层级贝叶斯先验** 自动为每个受试者选择光滑度正则化参数； <br> - 通过 **Monte Carlo EM** 将正则化参数视为潜在变量并积分掉。 | 在 3D 脑 MRI 上生成的 **Atlas Sharpness** 超越常规单惩罚方法，且 **无需手动调参**。 |
| **[33]** | *Fast and Explicit Neural View Synthesis* | 稀疏视角下的 3D 物体新视角渲染 | - 采用 **体素化显式表示**（非隐式 NeRF），实现 **400× 渲染加速**； <br> - **类目无关** 训练，可直接迁移到未见类别。 | 与 **NeRF、MVS‑NeRF** 在 **PSNR/SSIM** 相近，但渲染时间从 **数秒 → 毫秒**。 |
| **[34]** | *Detect and Defense Against Adversarial Examples in Deep Learning using Natural Scene Statistics and Adaptive Denoising* | 对抗样本检测与去噪 | - **NSS**（自然场景统计）特征用于 **AE 检测**； <br> - **BM3D** 去噪器阈值由 **CNN** 预测，实现 **自适应去噪**； <br> - 两阶段（检测→去噪）兼容 **黑盒/白盒** 多种攻击。 | 在 **MNIST/CIFAR‑10/Tiny‑ImageNet** 上 **近 90%** 检测率，整体鲁棒性提升 **≈30%**。 |
| **[35]** | *LANA: Latency Aware Network Acceleration* | 实时推理的 NAS 与蒸馏 | - **层级特征蒸馏** 训练每层多种备选算子； <br> - 使用 **约束整数线性规划** 在 **秒级** 完成 **NAS**，可直接加入 **延迟预算**； <br> - 支持 **搜索空间 10^100**。 | 在 **EfficientNet‑V1/V2、ResNeST** 上 **Latency‑budget** 达标的同时 **Acc↑3%**，搜索时间 **< 5 min**。 |
| **[36]** | *Improvement of image classification by multiple optical scattering* | 物理光学前端 + 机器学习 | - 将 **随机光学散射（LCD + RGB 激光）** 视作 **固定随机投影**； <br> - 通过 **光散射产生的 speckle** 直接喂入 **线性分类器（ridge）**，实现 **94%+** 的分类准确率； <br> - 系统具 **高速、低功耗、边缘可部署** 特性。 | 在医学、农业、环境等 **4 大公开数据集** 上均超过 **94%**，展示光学‑计算融合的潜力。 |

> **整体医学影像趋势**：  
>
