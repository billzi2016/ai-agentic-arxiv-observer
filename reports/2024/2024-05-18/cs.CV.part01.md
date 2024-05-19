# 2024-05-18 · cs.CV · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑18 cs.CV 研究动态报告  
（共 26 篇论文，涵盖 SLAM、视觉‑语言、多模态大模型、医学影像、目标检测、3D 生成等前沿方向）

---

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 关注焦点 |
|------|-------------------|----------|
| **基于 3D Gaussian Splatting / NeRF 的 SLAM 与 3D 生成** | 1、12、13、15 | 低内存、高保真 3D 场景/人物建模，结合优化、稀疏表示、纹理分离等技术，实现实时定位、高清纹理、跨模态控制。 |
| **视觉‑语言大模型的可靠性与安全** | 2、4、6、8、9、10、18、20 | 通过上下文筛选、对抗鲁棒、层次化偏好学习、指令推理数据、双向跨模态引导、SVD‑LoRA、统一攻击框架等，提升模型的可信度、可解释性和防御能力。 |
| **医学/生物图像分析** | 3、17、20、22 | 多尺度信息共享、边界注意、少样本异常检测、全模态基础模型、植物生长追踪等，以提升临床诊断、科研分析的精准度。 |
| **小目标/稀疏样本检测** | 14、16、21、24、26、25 | 引入自重建差分图、原型对比、无监督相机关联、SAR 轻量 Transformer、样本梯度偷盗等，专注于提升在稀疏、噪声、跨域场景下的检测鲁棒性。 |
| **深度估计、姿态与动作生成** | 5、7、15 | 夜间立体深度自监督、基于小波池化的手势 Transformer、文本驱动的多模态 Avatar 生成，解决低光、计算成本、跨物种动作生成等难题。 |
| **主动学习 & OOD 检测** | 19 | 将主动学习与分布外检测统一到同一特征距离框架，兼顾标注效率与安全性。 |
| **可解释性与时间序列分析** | 23 | 将 Transformer 与时空注意力结合，实现基于梯度的时间序列解释（如医疗活动视频）。 |
| **公平性与安全评估** | 11、25 | 对特殊人群（唐氏综合症）的面部识别公平性评估、利用超像素梯度提升模型偷盗效率。 |

> **总体趋势**：  
> 1. **跨模态、跨任务统一框架** 逐渐成为主流（如双向视觉‑语言引导、统一攻击/防御、统一主动学习+OOD）。  
> 2. **轻量化与高效表示** 继续发力——3D Gaussian Splatting、轻量 Vision Transformer、Wavelet‑Pool Transformer 等在保证精度的同时显著降低算力需求。  
> 3. **少样本 / 增量学习** 受到关注，尤其在遥感、医学、植物表型等数据获取成本高的领域。  
> 4. **可信 AI**（context‑aware abstention、层次化偏好、对抗鲁棒）成为视觉‑语言模型的必经之路。  

---

## 二、代表性工作与核心贡献（按主题展开）

### 1. 基于 3D Gaussian Splatting 的 SLAM 与 3D 生成  

| 编号 | 题目 | 主要贡献 | 方法亮点 | 实验与效果 |
|------|------|----------|----------|------------|
| **1** | **MotionGS : Compact Gaussian Splatting SLAM by Motion Filter** | 首个将 **3D Gaussian Splatting（3DGS）** 与 **深度视觉特征**、**双关键帧选择** 结合的 SLAM 系统。 | - 对每帧做特征提取 + **运动过滤**；<br>- 通过 **双关键帧** 实现 **粗到细** 位姿估计；<br>- 引入 **新型损失函数** 促进紧凑高效的 Gaussian 场景表示。 | 在公开 SLAM 基准上实现 **更低的定位误差** 与 **显著减少内存占用**，优于当前 NeRF‑SLAM 与传统 3DGS 方法。 |
| **12** | **Dreamer XL: Towards High-Resolution Text-to-3D Generation via Trajectory Score Matching** | 解决 **Interval Score Matching（ISM）** 产生的伪真值不一致问题，提出 **Trajectory Score Matching（TSM）**。 | - 同一起点生成 **双倒回路径**，降低累计误差；<br>- 将 **Stable Diffusion XL** 作为高分辨率引导；<br>- 通过 **像素级梯度裁剪** 抑制 3D Gaussian Splatting 中的异常复制/分裂。 | 在高分辨率文本‑3D 生成任务上显著提升视觉质量，超越所有公开 SOTA，代码已公布。 |
| **13** | **HR Human: Modeling Human Avatars with Triangular Mesh and High-Resolution Textures from Videos** | 将 **隐式神经表面** 与 **显式三角网格 + 高分辨率 PBR 纹理** 融合，实现 **单目视频** 到可直接在传统渲染引擎中使用的 **高保真人像**。 | - **信息融合策略**：利用单目视频 + 合成多视图图像填补视角稀疏；<br>- **可变形隐式表面 → 初始网格**，随后 **边界/尺寸校正**；<br>- **潜在扩散模型** 在多视图上进行 **纹理蒸馏**。 | 在多模态人物建模基准上展示 **更高的几何与纹理保真度**，并可直接导入游戏/AR 渲染管线。 |
| **15** | **Motion Avatar: Generate Human and Animal Avatars with Arbitrary Motion** | 首个 **基于文本‑LLM 规划** 的 **人/动物 3D Avatar + 动作** 统一生成框架。 | - **Agent‑based 生成模型**，可接受任意文字描述生成 **可动画** 的网格与运动；<br>- **LLM Planner** 将 **“生成+规划”** 转化为 **问答式交互**；<br>- **Zoo‑300K**：300k 文本‑动作对，覆盖 65 类动物，为动物动作生成提供数据基底。 | 在公开的 3D 人体/动物动画基准上实现 **端到端文本驱动** 的高质量 Avatar，显著提升了跨物种生成的可行性。 |

> **科普解释**：  
> - **Gaussian Splatting** 是一种通过一堆高斯函数（类似模糊的点云）来快速渲染 3D 场景的技术，能够在保持细节的同时大幅压缩存储。  
> - **MotionGS** 在此基础上加入运动过滤和双关键帧，让机器人或 AR 设备能够在实时定位的同时，构建轻量的 3D 世界地图。  
> - **Dreamer XL** 通过让模型在同一点上走两条不同的“倒退路径”来校正误差，使得从文字描述直接生成高分辨率 3D 模型更稳健。  
> - **HR Human** 与 **Motion Avatar** 把“看不见的神经网络”转化为我们熟悉的 **三角网格 + 材质贴图**，让艺术家可以直接在常规渲染软件里使用。

---

### 2. 视觉‑语言大模型的可靠性、解释与安全  

| 编号 | 题目 | 关键创新 | 方法要点 | 实验亮点 |
|------|------|----------|----------|----------|
| **2** | **Detecting Multimodal Situations with Insufficient Context and Abstaining from Baseless Predictions** | 构建 **Context‑aware Abstention (CARA)** 与 **CASE** 评估集，显著降低在上下文不足时的错误回答。 | - 收集 **可得上下文** 并训练 **Context Selection Module**；<br>- **CARA** 判断样本是否缺乏足够上下文并选择 **不回答**；<br>- CASE 数据集用于检测上下文不足的样本。 | 在 VQA、OKVQA、GQA 等 7 大基准上均取得 **显著提升**，且 CARA 能跨基准 **零样本泛化**。 |
| **4** | **Revisiting the Robust Generalization of Adversarial Prompt Tuning** | 提出 **CAPT**：在对抗样本上进行 **多模态 Prompt 学习**，保持干净样本准确性的同时提升对抗鲁棒。 | - **自适应一致性目标**：对抗输入与干净输入的特征保持一致；<br>- 通过 **预训练 CLIP** 的强泛化引导细调模型；<br>- 在 14 种数据集、4 种数据稀疏度（1‑shot → 完全）上评估。 | 在 **分布外迁移** 与 **输入分布漂移** 场景中表现领先，证明了 **一致性约束** 对鲁棒性的关键作用。 |
| **6** | **Automated Multi-level Preference for MLLMs** | 首次在 **多模态大语言模型（MLLM）** 中引入 **多层次偏好（superior/medium/inferior）**，并实现 **全自动数据生成**。 | - **AMP** 框架：自动生成多层次偏好数据，无需人工标注；<br>- **MDPO**（Multi‑level Direct Preference Optimization）优化多级比较；<br>- 新建 **MRHal‑Bench** 用于评估幻觉抑制。 | 在公开幻觉基准和 MRHal‑Bench 上均取得 **显著下降的幻觉率** 与 **更高的整体评分**。 |
| **8** | **ReasonPix2Pix: Instruction Reasoning Dataset for Advanced Image Editing** | 发布 **ReasonPix2Pix** 数据集，专注于 **隐式推理指令** 的图像编辑。 | - 3 大特征：**推理指令、细粒度真实图像、输入‑编辑差异大**；<br>- 在该数据集上**监督微调**后，模型在需要推理的编辑任务上表现更好。 | 与现有编辑模型相比，在 **推理需求** 场景下的 **编辑成功率** 显著提升。 |
| **9** | **Fuse & Calibrate: A bi-directional Vision-Language Guided Framework for Referring Image Segmentation** | 引入 **双向** 融合：先 **视觉引导** 融合，再 **语言校准**，提升像素级文本‑图对应。 | - **Vision‑guided Fusion** 产生关注视觉的多模态特征；<br>- **Language‑guided Calibration Module** 对特征进行语义校准；<br>- 与多种主干网络结合，统一送入 **解码器**。 | 在 RefCOCO/RefCOCO+/G‑Ref 上 consistently 超越 SOTA，尤其在细粒度语言描述的目标定位上提升明显。 |
| **10** | **TriLoRA: Integrating SVD for Advanced Style Personalization in Text-to-Image Generation** | 将 **奇异值分解（SVD）** 融入 **LoRA** 参数更新，提升 **风格微调** 的稳定性与细节保留。 | - 在 LoRA 更新中加入 **SVD 低秩分解**，控制过拟合；<br>- 保持 **资源友好**（仍是 LoRA 的轻量特性）。 | 在多个风格迁移数据集上，生成图像的 **多样性、稳定性** 均优于传统 LoRA，且不牺牲推理速度。 |
| **18** | **UPAM: Unified Prompt Attack in Text-to-Image Generation Models Against Both Textual Filters and Visual Checkers** | 首个 **同时攻击文本过滤器与视觉检查器** 的统一框架。 | - **Gradient‑based 优化**；<br>- **Sphere‑Probing Learning (SPL)** 解决模型无输出时的梯度计算；<br>- **Semantic‑Enhancing Learning (SEL)** 强化生成图像的语义对齐；<br>- **Stealthiness** 机制保证攻击不易被检测。 | 在主流 T2I 安全基准上实现 **更高成功率** 与 **更快收敛**。 |
| **20** | **EyeFound: A Multimodal Generalist Foundation Model for Ophthalmic Imaging** | 首个 **跨 11 种眼科影像模态** 的通用基础模型，使用 **2.78M 张未标注图像** 进行自监督预训练。 | - **跨模态自监督** 学习统一表征；<br>- 支持 **诊断、疾病预测、VQA** 等多任务零样本/微调；<br>- 在稀有眼病检测、系统性疾病预测上优于 **RETFound**。 | 在公开眼科基准上取得 **显著提升**（如诊断准确率提升 4‑6%），并验证了 **少标注** 也能获得强泛化。 |

> **科普解读**：  
> - **Prompt Tuning** 类似于给模型加“提示词”，让它在不改动原始权重的情况下适应新任务。**CAPT** 通过让模型在被攻击的图片上也保持与原模型相似的特征，防止对手轻易欺骗模型。  
> - **多层次偏好** 像是给模型提供 “好一点、一般、
