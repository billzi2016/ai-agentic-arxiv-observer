# 2024-11-30 · cs.CV · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑30 计算机视觉（cs.CV）每日研究动态报告**  
**共收录 40 篇论文 | 约 4 000 字**  

> 本报告全部依据摘要原文撰写，未添加任何未出现的假设。专有名词、模型、数据集均保留英文原词。为帮助非专业读者理解，报告在每篇工作后都提供简要的“科普说明”。整体结构分为 **热点方向概览 → 代表性工作详细解读 → 新颖方法与趋势**，力求信息密度高、层次清晰。

---

## 一、当日热点方向概览

| 方向 | 关联论文（编号） | 关键亮点 |
|------|----------------|----------|
| **① 3D 场景表示、渲染与编辑** | 5、12、26、30、36、38、13、20、34、28、33、31 | 4D Gaussian Splatting + 状态空间／Wasserstein 正则 → 更平滑的动态场景；稀疏像素 / 稀疏原语加速渲染；基于 Gaussian 的 3D 线段、边界分割与编辑；跨模态大模型（Video‑3D LLM）引入位置编码；视觉大模型的自适应/全局 token 剪枝（ATP‑LLaVA、Accelerating‑MLLM）提升推理效率。 |
| **② 大规模多模态语言‑视觉模型（VLM / LVLM）** | 9、18、20、34、8、7、25、15、29、35、37、21、3 | 开放词汇分割（LMSeg）用 LLM‑生成的细粒度文本提升语义对齐；全景 CLIP（Holistic‑CLIP）通过多文本生成突破“一对一”限制；多模态剪枝（ATP‑LLaVA、Accelerating‑MLLM）在保持性能的前提下削减 75%+ token；对齐偏差分析驱动的 Inpainting 改进（FreeCond）；概念持续删除（CCRT）保障版权安全；端到端天气‑降雨预测（Weather4Cast）展示 VLM 在遥感/气象的直接落地。 |
| **③ 多源、跨模态感知融合** | 2、11、24、22、27、14、23、19 | 高光谱 + LiDAR 双线性融合（HSLiNets）；布局生成融合 Diffusion 与 GAN（DogLayout）；基于背景混合的 X‑射线安检增强（BGM）；密度感知局部‑全局注意力点云分割（Density‑aware‑Attention）；硬标签黑盒点云攻击（Hard‑Label‑Black‑Box）突出安全风险；农业多模态基准（AgriBench）第一次系统评估 MM‑LLM 在土地/作物情景下的表现；三维曲面分割的全变差正则化（Two‑Models‑Surface‑Seg）。 |
| **④ 生物与健康视觉** | 1、10、24、22、16 | 野生动物再识别（Grevy’s‑zebra）通过自动过滤流水线实现 4.6% 误差的人口估计；胆囊癌超声诊断（LQ‑Adapter）利用可学习 query 改进小目标定位；皮肤癌诊断结合离散小波 + 群体智能优化器提升 1%+ 准确率；X‑射线安检背景混合也属于医学影像安全；在线教育注意力检测（Learner Attentiveness）将 CNN 多输出分类用于 DAiSEE 数据集，实现实时教师反馈。 |
| **⑤ 联邦学习、隐私与资源受限** | 6、15、21 | EFTViT 用随机遮盖图像块在边缘设备上实现 ViT 的全参数联邦训练，计算与隐私均获得显著改善；FreeCond 通过调节 mask 与图像条件在 Stable‑Diffusion‑Inpainting 中实现“免费”提升；Weather4Cast 使用密集光流+条件 GAN 在 4 h 预测内夺冠，展示在资源受限气象业务中的可行性。 |
| **⑥ 安全、对抗与检测** | 14、25、31、37 | 硬标签黑盒点云攻击（Hard‑Label‑Black‑Box）提出光谱融合与曲率感知决策边界；多模态链路（MML）攻击通过“加密‑解密”打破 GPT‑4o 的安全防护；Human Action CLIPs 通过多模态语义嵌入识别 AI‑生成人物动作；概念持续删除（CCRT）用知识蒸馏保持文本‑图像对齐的同时去除违规概念。 |
| **⑦ 生成模型的高效编辑与控制** | 3、11、13、30、33、39 | Refine‑by‑Align 通过参考图片的语义对齐修复局部伪影；DogLayout 把扩散过程嵌入 GAN，实现离散布局的 175× 采样加速；DreamDance 用 2D 姿态挖掘深度/法线作为几何引导，显著提升人像动画质量；Instant3dit 将 3D 编辑转化为多视图图像 inpainting，3 s 完成全流程；Motion Dreamer 在用户提供的边界条件下进行运动推理与视觉合成；PhyT2V 让文本到视频模型具备物理推理的链式思考能力。 |

---

## 二、代表性工作细节解读（按主题聚类）

### 1. 3D 场景渲染与动态表示

| 编号 | 题目 | 方法核心 | 数据/实验 | 关键结果 | 科普说明 |
|------|------|----------|----------|----------|----------|
| **5** | *Gaussians on their Way: Wasserstein‑Constrained 4D Gaussian Splatting with State‑Space Modeling* | 将 **State‑Space Model** 与 **Wasserstein 距离** 结合，提出 **State Consistency Filter** 与 **Wasserstein 正则**，使 3D Gaussian 随时间平滑移动并捕捉形变。 | 合成动态场景基准 (如 Mip‑NeRF 360) | 渲染质量显著提升，运动更自然，时间一致性优于现有 4D Gaussian 方法。 | 传统 3D 渲染往往只能静态重建，本工作给每个 Gaussian 加上“物理惯性”，让它们在时间轴上像真实物体一样连贯移动。 |
| **12** | *GradiSeg: Gradient‑Guided Gaussian Segmentation with Enhanced 3D Boundary Precision* | 引入 **Identity Gradient Guided Densification (IGD)** 与 **Local Adaptive K‑NN (LA‑KNN)**，利用梯度信息在 **3D Gaussian Splatting** 中细化边界。 | 公开 3D 语义分割数据集 | 边界精度大幅提升，分割准确率提升且不牺牲渲染质量。 | 在点云/体素分割时，边缘往往模糊。GradiSeg 用 “梯度指路”，让高斯云在物体轮廓上自动收紧。 |
| **26** | *LineGS : 3D Line Segment Representation on 3D Gaussian Splatting* | 结合 **几何引导的 3D 线段重建** 与 **Gaussian Splatting**，先从传统几何算法得到粗线，后用高密度 Gaussians 沿边缘细化。 | 多视图城市/室内场景 | 线段几何误差明显下降，模型更紧凑。 | 线段是建筑、道路等结构的骨架。LineGS 把它们嵌进高斯渲染框架，让场景既可渲染也可做精确几何测量。 |
| **36** | *Speedy‑Splat: Fast 3D Gaussian Splatting with Sparse Pixels and Sparse Primitives* | 两大加速技术：① 仅在 **局部像素** 上定位 Gaussians，② **稀疏原语剪枝** 训练时同步删除冗余高斯。 | Mip‑NeRF 360、Tanks & Temples、Deep Blending | 渲染速度提升 **6.71×**，模型体积与训练时间同步下降。 | 以前渲染一帧需要上百毫秒，Speedy‑Splat 把不必要的高斯直接剔除，几乎实时。 |
| **20** | *ATP‑LLaVA: Adaptive Token Pruning for Large Vision Language Models* | **Adaptive Token Pruning (ATP)**：在每层 LLM 解码时依据实例自适应计算重要度并裁剪 token；配合 **Spatial Augmented Pruning (SAP)** 考虑空间冗余。 | 7 大 LVLM 基准 | 平均 token 数削减 75%，性能下降仅 1.9%。 | 在大模型里，每张图可能产生数千个视觉 token，ATP‑LLaVA 学会“只看关键点”，大幅省算力。 |
| **34** | *Accelerating Multimodal Large Language Models by Searching Optimal Vision Token Reduction* | 观察 **各层注意力分数排序稳定**，提出 **Greedy Search (G‑Search)** 与 **Parametric Sigmoid (P‑Sigmoid)**，利用贝叶斯优化寻找每层最佳保留 token 数。 | LLaVA、InternVL2 系列 | 推理速度提升 **>2×**，在受限预算下仍保持或提升精度。 | 类似在河流上建桥，只保留最重要的“石头”，后面层的桥墩不需要重新加固。 |
| **28** | *Video‑3D LLM: Learning Position‑Aware Video Representation for 3D Scene Understanding* | 将 **3D 位置信息** 编码进 **视频序列**，并训练大型多模态 LLM，将 3D 场景视为动态视频，使用 **Maximum Coverage Sampling** 控制计算。 | ScanRefer、Multi3DRefer、Scan2Cap 等 3D 语言任务 | 在所有基准上取得 SOTA，显著提升空间‑语言对齐。 | 传统 LLM 只能看 2D 图，Video‑3D LLM 让模型“看见”三维空间的深度与位置，懂得在 3D 场景里回答“这里有什么”。 |
| **33** | *Motion Dreamer: Boundary Conditional Motion Reasoning for Physically Coherent Video Generation* | 两阶段：① **Instance Flow**（稀疏→稠密）整合用户提供的局部运动；② **Motion Inpainting** 推断未指定对象的运动，实现 **Boundary Conditional Motion Reasoning**。 | 多种自动驾驶 / 虚拟人物数据集 | 运动合理性与视觉真实感均大幅领先基线。 | 想让 AI 按用户给的“起点‑方向”自动生成完整剧情？Motion Dreamer 能在只给一点动作提示的情况下完成整个视频的合成。 |
| **13** | *DreamDance: Animating Human Images by Enriching 3D Geometry Cues from 2D Poses* | 构建 **TikTok‑Dance5K** 数据集；使用 **Mutually Aligned Geometry Diffusion** 预测深度/法线作为 3D 引导； **Cross‑domain Controller** 融合多层次指导完成高质量人像动画。 | 5 K 舞蹈视频（姿态、深度、法线） | 在动画连贯性、细节保真度上实现 SOTA。 | 只输入 2D 骨骼动作，DreamDance 自动补全被遮挡的身体形状与深度，让动画看起来像真实拍摄的舞蹈。 |
| **30** | *Instant3dit: Multiview Inpainting for Fast Editing of 3D Objects* | 将 3D 编辑**转化为多视图图像 inpainting**，在同一 diffusion 模型中同时进行生成与修补；创新 **mask 设计** 模拟用户编辑操作。 | 多种 3D 表征（网格、NeRF、Gaussian） | 编辑时间从数小时降至约 **3 s**，效果优于前沿方法。 | 类似 Photoshop 里“刷子”一次性在所有视角上填补空洞，Instant3dit 把这一步搬到 3D 场景里实现秒级编辑。 |
| **31** | *Human Action CLIPs: Detecting AI‑generated Human Motion* | 多模态语义嵌入（视觉+动作描述）对比真实 vs. AI‑生成视频，稳健抵御分辨率/压缩攻击。 | DeepAction 数据集（7 种 Text‑to‑Video 模型） | 准确率高，兼容常见后处理手段。 | 随着 AI 能生成逼真的舞蹈、体育动作，检测其是否为机器产出变得关键，Human Action CLIPs 通过语言与视觉的双重“指纹”辨别真假。 |
| **14** | *Hard‑Label Black‑Box Attacks on 3D Point Clouds* | **Spectrum‑aware Decision Boundary**：在光谱域学习类‑间融合策略；**Curvature‑aware Boundary Search** 在决策边界上迭代优化坐标。 | 多个公开点云分类/检测模型 | 在只获得预测标签的情况下，成功制造几乎无感知的对抗样本，性能优于传统白箱/黑箱攻击。 | 想象攻击者
