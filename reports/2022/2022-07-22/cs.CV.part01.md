# 2022-07-22 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# **2022‑07‑22 计算机视觉（cs.CV）每日研究动态报告**  
**共 66 篇论文**（第 1/1 部分），涵盖 **生成、少样本学习、视觉安全、跨模态融合、三维感知、医学影像、数据合成与自监督等** 多个前沿方向。以下报告在不增添、推断摘要外信息的前提下，系统梳理每篇论文的核心贡献、技术要点与应用场景，并对当天的热点趋势进行归纳与展望，帮助非专业读者快速把握研究脉络。

---

## 1. 当日热点方向概览

| 热点方向 | 代表性论文（标题） | 关键技术点 | 主流任务 / 应用 |
|----------|-------------------|------------|----------------|
| **少样本 / Few‑Shot 学习** | 2、8、29、49、50、51、53 | 离散内容表示、4D Swin Transformer、Counting‑DETR、MoFSOD 基准、共通性蒸馏、二值化聚类、数据‑free replay | 图像生成、语义分割、目标计数检测、跨域少样本检测 |
| **视觉安全与鲁棒性** | 1、7、15、61、65 | 旋转后门、对比自监督易受攻击、解耦对抗对比学习、CNN vs Transformer 鲁棒性比较、感知对齐梯度 | 后门攻击、对抗鲁棒性、模型安全评估 |
| **跨模态 / 多模态学习** | 3、4、5、12、13、20、24、30、31、32、38、41、68 | 跨模态随机网络预测、时空可变形注意力、原型‑Guided 持续适配、双向像素‑原型对比、3D ROM 数据增强、动态局部聚合、正交投影姿态、图‑基传感器布局优化、元‑registration、手部去遮挡、视觉语言同步、Neural Uncertainty | 医学分割、视频去模糊、域适配、行人定位、异常检测、3D姿态、传感器布置、SLAM、手部交互 |
| **三维点云与实例分割** | 6、16、51、57、58、60、62 | Geodesic‑Guided Transformer、动态球查询 (DBQ)、点‑层二值化、全景场景图 (PSG)、Synthetic MOT、动态图推理 | 点云实例分割、3D 目标检测、跨模态场景图、目标追踪 |
| **医学影像与健康应用** | 11、22、26、56、48、55、63、64 | 公平剪枝、跌倒检测综述、髋部骨折风险 (FORM)、超参数进化 (GA‑E2E)、甲烷源标注 (METER‑ML)、多视角人脸渲染 (Multiface)、NeRF‑驱动合成、停车位标注策略 | 人脸属性、跌倒预警、骨折预测、乳腺癌筛查、环境监测、数据标注效率 |
| **视觉 Transformer 与自监督进化** | 3、8、14、25、42、43、44、45、46、47、59、66 | CRNP、4D Swin、未来上下文融合、QueryProp、零样本视频字幕、DeVIS、TransDIC、AGFN、InfiniteNature‑Zero、ASCL、Video Swin、TokenLearner | 多模态融合、少样本分割、图像/视频描述、目标检测、视频实例分割、情感建模、结构保持、对比学习 |
| **数据合成、合成‑真实桥接** | 39、48、58、61、63、66 | EM‑生成光流、跨传感器甲烷标注、Synthetic MOT、CNN vs Transformer 公平比较、NeRF‑闭环合成、Vision Transformer for distracted driving | 光流标注、环境监测、目标追踪、鲁棒性基准、合成训练、驾驶安全 |
| **任务级跨领域融合** | 5、9、10、18、19、21、23、30、33、34、35、36、37、40、41、50、52、54、70（未列出） | 原型‑Guided 持续适配、多任务情感估计、对应‑cut 过程、点‑线混合 SLAM、Gumbel‑Loss、尺度‑依赖卷积、纹理‑RTV 融合、Taguchi 优化、POP 预测、元数据基线、去标识视频共享、结构保持人脸老化、MobileDenseNet、Poker‑Face ViT、视觉语音感知、共通性蒸馏、权重融合、Neural Groundplans | 域增量、情感多任务、程序学习、动态 SLAM、长尾检测、核酸分割、RGB‑NIR 融合、硬件约束、时尚预测、人格识别、隐私共享、老化编辑、移动检测、情感 disentangle、口语驱动 3D 重建、知识蒸馏、模型融合、持久场景表示 |

> **总体观察**  
> 1. **少样本学习**成为最热议题，出现**离散内容字典、跨尺度 Swin、计数‑DETR**等新颖方案，且有大量工作尝试评估 **跨域 / 多任务** 的可迁移性。  
> 2. **安全与鲁棒**研究在**后门攻击**、**对比自监督的脆弱性**、**对抗对比学习的解耦**、**感知对齐梯度**等层面形成完整链条，暗示模型安全正从攻击手段、理论分析到防御策略全链路展开。  
> 3. **Transformer** 的渗透已不局限于图像分类，**跨模态随机网络、4D Swin、DeVIS、PF‑ViT、InfiniteNature‑Zero**等工作展示了 Transformer 在**多模态融合、时空稀疏、视角生成**等任务的强大适配性。  
> 4. **三维感知**（点云实例分割、3D 检测、姿态估计）继续突破 **几何约束（Geodesic、动态球查询）** 与 **稀疏表示（Dynamic Local Aggregation、PBNet）** 的瓶颈。  
> 5. **医学/健康应用**与 **合成数据** 的结合日益紧密，**真实‑合成桥接（RealFlow、Neural‑Sim）**、**多传感器环境监测（METER‑ML）** 为行业落地奠定了数据层面的可持续基石。  

下面对每个方向进行细致拆解。

---

## 2. 代表性工作按方向细分

### 2.1 少样本 / Few‑Shot 学习

| 论文编号 | 任务 | 创新点 | 实验/数据 |
|----------|------|--------|-----------|
| **2** “Few-shot Image Generation Using Discrete Content Representation” | 少样本图像生成 | 将少样本图像翻译的 **Style‑Content** 思路迁移至生成；通过 **离散内容向量字典** 替代存储原图；使用 **自回归模型** 解决 style 与 content 的不匹配 | 在三大真实数据集上实现更高多样性与保真度 |
| **8** “Cost Aggregation with 4D Convolutional Swin Transformer for Few‑Shot Segmentation” | 少样本语义分割 | **4D Convolutional Swin Transformer** 先用局部卷积补足 token 化的局部上下文缺失，再层次金字塔聚合；结合 query 外观嵌入过滤噪声 | 在所有标准少样本分割基准上刷新 SOTA |
| **29** “Few-shot Object Counting and Detection” | 计数 + 检测 | 两阶段训练：① 伪标注生成；② **Counting‑DETR** 兼顾计数与定位并引入 **不确定性感知** 处理伪标注噪声 | 新建 FSCD‑147、FSCD‑LVIS 两套数据集，显著领先强基线 |
| **49** “Rethinking Few‑Shot Object Detection on a Multi‑Domain Benchmark” | 跨领域少样本检测 | **MoFSOD** 基准（10 个域），系统评估 **冻结层、网络结构、预训练数据** 的影响；发现 **Fine‑Tuning** 本身已是强基线，且 **预训练数据选择** 对下游影响巨大 | 通过两项简易改进实现该基准 SOTA |
| **50** “Multi‑Faceted Distillation of Base‑Novel Commonality for Few‑Shot Object Detection” | 少样本检测 | 明确建模 **三类类‑无关共性**（语义、定位、分布），利用 **Memory Bank** 实现 **统一蒸馏**，可无缝接入现有 FT 框架 | 在 COCO‑FS、LVIS‑FS 上显著提升 |
| **51** “Divide and Conquer: 3D Point Cloud Instance Segmentation With Point‑Wise Binarization” | 点云实例分割（与少样本关联） | **PBNet** 通过点‑层二值化将高密度/低密度点分离，后续 **邻域投票** 完成实例恢复；可直接替换传统距离聚类并提升 mAP | 在 ScanNetV2 官方榜单上夺冠 |
| **53** “Few‑Shot Class‑Incremental Learning via Entropy‑Regularized Data‑Free Replay” | 少样本增量学习 | **Data‑free replay**：生成器在 **熵正则** 下产生高不确定样本；采用 **一热‑like 标签** 使网络仅需交叉熵，避免多目标蒸馏冲突 | 在 CIFAR‑100、miniImageNet、CUB‑200 上验证有效性 |

> **科普解释**：少样本学习的核心是 **在极少标注样本的情况下学会“概念抽象”**，如通过离散内容字典、跨域蒸馏或伪标签生成，使模型能够在新类别或新场景上快速适配，而不必重新大规模标注。

### 2.2 视觉安全与鲁棒性

| 论文编号 | 关键贡献 | 方法亮点 | 防御/评估 |
|----------|----------|----------|----------|
| **1** “Just Rotate it: Deploying Backdoor Attacks via Rotation Transformation” | 仅使用 **旋转** 图像即可植入高效后门 | 将少量对象旋转后错误标记，训练后在推理时触发；在分类、检测上均保持干净性能 | 四种防御与标准数据增强均未能稳健抵御 |
| **7** “Contrastive Self‑Supervised Learning Leads to Higher Adversarial Susceptibility” | 揭示 **对比自监督** 表征更易受对抗攻击 | 归因于 **单位球均匀分布** 与 **假负对**；提出去除假负对的简易策略，缩小 68% 鲁棒性差距 | 在图像、视频分类上大量实验验证 |
| **15** “Decoupled Adversarial Contrastive Learning for Self‑supervised Adversarial Robustness” | 将 **对抗训练 + 自监督** 解耦为 **非鲁棒 SSL** + **伪监督 AT** 两阶段 | 训练时间大幅降低；在无需标签的情况下实现 SOTA 对抗鲁棒性 | 实验显示对比传统端到端对抗对比学习显著提升 |
| **61** “An Impartial Take to the CNN vs Transformer Robustness Contest” | 系统对比 **ConvNeXt** 与 **最新 Transformer** 在分布偏移、不确定性上的表现 | 通过大规模基准（纹理、背景、简易性偏差）评估，发现 **两者性能相当** | 为选择网络结构提供公平基准 |
| **65** “Do Perceptually Aligned Gradients Imply Adversarial Robustness?” | 直接优化 **感知对齐梯度 (PAG)** 来提升鲁棒性 | 设计目标使梯度与人类感知对齐，实验表明 **PAG** 与鲁棒性呈正相关；可与现有 AT 方法叠加 | 多数据集、多网络结构的完整实验验证 |

> **科普解释**：后门攻击相当于在模型“记忆”中植入“陷阱”，只要触发特定输入（如旋转），模型就会产生错误输出。对比自监督方法在特征空间上追求均匀，却意外让模型对细微扰动更敏感。通过 **去假负对、解耦训练、梯度对齐** 等手段，研究者正尝试让模型在安全性与性能之间找到更好的平衡。

### 2.3 跨模态 / 多模态学习与不确定性建模

| 论文编号 | 多模态任务 | 核心技术 | 结果亮点 |
|----------|-----------|----------|----------|
| **3** “Uncertainty‑aware Multi‑modal Learning via Cross‑modal Random Network Prediction” | 2D/3D 医疗图像分割、视觉分类 | **CRNP**：利用随机网络预测特征密度来估计模态不确定性，然后进行 **不确定感知的融合** | 在两个 3D 医疗分割任务和三个 2D 多模态分类任务上表现优异且训练稳定 |
| **4** “Spatio‑Temporal Deformable Attention Network for Video Deblurring” | 视频去模糊 | 引入 **像素级模糊程度** 作为注意力权重，**STDA** 在时空上自适应寻找清
