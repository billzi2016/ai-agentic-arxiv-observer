# 2024-12-02 · cs.CV · Part 1/1

> 论文数：140 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑02 cs.CV 每日研究动态报告**  
（共 140 篇论文，依据摘要逐条归纳核心贡献、方法要点、任务场景及实验重点， 并在同一方向下进行横向对比，最后提炼热点、趋势与后续研究建议）

---

## Ⅰ. 本日热点方向概览

| 热点方向 | 代表性工作（编号） | 关注点 |
|----------|-------------------|--------|
| **1️⃣ Diffusion / 生成模型的“隐私·效率·可控化”** | 1、2、6、12、13、25、26、32、33、36、48、58、62、65、70、87、92、97、99、104、112、115、138、139 | ① 多模态 In‑context 学习（InstaManip）<br>② 细节恢复（Feature Dequantization）<br>③ 运动‑音频驱动视频（FLOAT、MoTrans）<br>④ 零标注评估/自适应训练（GTF SfM/SLAM）<br>⑤ 数据复制防护（LoyalDiffusion）<br>⑥ 高效层剪枝（TinyFusion）<br>⑦ 动态调度（TPDM）<br>⑧ 概念定位与安全替换（Concept Replacer、NegToMe）<br>⑨ 单步高保真（NitroFusion）<br>⑩ 知识蒸馏加速（Multi‑View 3D Reconstruction） |
| **2️⃣ 多模态大语言模型（LMM / VLM）在专业/古文字等新场景的评估与应用** | 22、31、42、43、44、45、52、53、54、58、68、71、84、90、92、98、106、119、124、128 | ① 古文字识别基准 OBI‑Bench（古代甲骨）<br>② SAM / SAM 2 对上下文依赖概念的系统性评估<br>③ 训练‑免费视觉感知融合（VisionFuse）<br>④ 大场景 3D‑VLM（LSceneLLM）<br>⑤ 多模态查询检索（OBI‑Bench、Cross‑modal relocalization）<br>⑥ 视觉‑语言对话安全（FacePosion、VideoQA 等） |
| **3️⃣ 3D 感知 / 结构化光 / 高效渲染** | 4、8、18、21、23、36、56、57、58、59、62、81、89、100、111、115、118、124、130、136 | ① 通用对象姿态‑形状估计（CRISP）<br>② 双路频率分解的降水预报（DuoCast）<br>③ 动态场景高光谱 3D 成像（DDSL）<br>④ 类别‑无关时空 3D 关键点提升（Object‑agnostic 3D Lifting）<br>⑤ 双支图 Transformer 人体网格重建（DGTR）<br>⑥ 大规模 Gaussian Splatting（ULSR‑GS、RGBDS‑SLAM 等） |
| **4️⃣ 视频理解与交互** | 15、16、30、46、69、70、71、78、85、86、90、94、106、111、113、114、115、119、121、122、123、136、137 | ① Traffic‑Video QA（VideoLLaMA‑2）<br>② 语言‑对齐轨迹选择（SOLA）<br>③ 插件式局部 Prompt（PainterNet）<br>④ 事件相机点跟踪（MATE）<br>⑤ 多粒度视频分割（MUG‑VOS）<br>⑥ 低资源医疗图像‑质检（MeasureNet）<br>⑪ 长视频扩散生成（Presto）<br>⑫ 视觉推理与常识（PhysGame）<br>⑬ 视频‑LLM 推理增强（AoTD） |
| **5️⃣ 边缘/实时 AI 与轻量化模型** | 5、38、39、40、41、45、46、55、57、60、63、64、70、74、75、76、78、80、83、98、101、108、111、118、124、127、129、131、134 | ① 手机端步态分类（Privacy‑preserving Gait AI）<br>② 在线动作识别（EdgeOAR）<br>③ 纯视觉 GUI 自动化（Ponder & Press）<br>④ 跨模态对齐蒸馏（Align‑KD）<br>⑤ Mask‑free Layout Control（MFTF）<br>⑥ 低功耗手势识别（HandOS）<br>⑦ 高效 Transformer 轻量化（TinyFusion、MambaU‑Lite）<br>⑧ 低延迟目标追踪（EdgeOAR） |
| **6️⃣ 数据集 / 评估基准 新建或扩充** | 5、12、22、31、44、53、60、73、84、101、102、103、107、111、115、119、120、123、131、139、140 | ① 大规模移动步态数据集（7 类 743 条视频）<br>② Ground‑Truth‑Free SfM/SLAM 评估<br>③ OBI‑Bench（古文字）<br>④ SAM‑CD 概念评估<br>⑤ ClimateTV Frame 集群（MP 框架）<br>⑥ 医学图像分布度量（FRD）<br>⑦ 手势 1M 图像数据（HaGRID‑v2）<br>⑧ 大规模 3D 视频合成数据（LongTake‑HD）<br>⑨ EMG 手势基准（emg2pose） |

> **总体趋势**：  
> 1) **生成模型向“安全、可解释、轻量化”** 方向快速演进；  
> 2) **多模态大语言模型正从通用转向专业任务（医学、古文字、工业等）**；  
> 3) **3D 感知与高效渲染（Gaussian Splatting、Structured Latent）** 成为主流技术基石；  
> 4) **实时/边缘 AI 需求推动模型压缩、层剪枝、主动适配**；  
> 5) **数据与评估基准不断细化，推动跨模态、跨域、跨任务的系统性研究**。

---

## Ⅱ. 方向详细归纳（按热点顺序）

### 1️⃣ Diffusion 与生成模型的隐私‑效率‑可控化

| 编号 | 论文标题 | 核心贡献 & 方法亮点 | 任务 / 数据 | 实验/结论 |
|------|----------|-------------------|-------------|-----------|
| 1 | **InstaManip** | - 多模态自回归模型实现 **in‑context few‑shot 图像编辑**；<br>- **Group Self‑Attention** 将学习与应用两阶段解耦；<br>- **Relation Regularization** 消除示例中无关内容的干扰。 | 文本 + 视觉少样本图像编辑 | 人类评测提升 ≥19%；示例数量/多样性提升模型性能 |
| 2 | **Feature Dequantization Module (FDM)** | 针对 VQGAN‑based Pluralistic Image Inpainting 中 **特征量化导致细节丢失**，提出 **特征去量化** 与高效训练方案。 | 多样化图像填补 | 显著提升细节质量，训练/推理开销几乎不增 |
| 6 | **FLOAT** | 将 **Motion Latent Flow Matching** 与 **Transformer ‑ vector‑field predictor** 融合，实现 **音频驱动的说话头像**；支持情绪增强，具备时序一致性与高速采样。 | 音频‑驱动视频生成 | 超越 SOTA 方法，在视觉质量、运动保真度、效率上全面领先 |
| 12 | **Ground‑Truth‑Free Tuning of SfM / VSLAM** | 通过 **噪声/原图采样敏感度估计** 替代几何 GT，实现 **GTF 超参调优**；与传统 GT 评测高度相关。 | SfM / VSLAM 参数调优 | 省去昂贵标注，支持大规模在线自监督调优 |
| 13 | **LoyalDiffusion** | 发现 **U‑Net Skip‑Connection** 与数据复制的权衡；提出 **RAU‑Net**（信息转移块）并在特定时间步 **选择性激活**，实现 **48.63%** 复制率下降且保持图像质量。 | 生成式图像复制防护 | 在多项复制检测基准上领先 |
| 25 | **InstantSwap** | 针对 **概念交换（CCS）** 中 **形状差异大、前后景一致性** 问题，利用 **bbox‑mask 与 cross‑attention** 进行前景/背景独立处理；**周期性梯度计算** 减少推理成本。 | Text‑to‑Image 概念交换 | 建立基准，展示出更高速度与一致性 |
| 26 | **TinyFusion** | 对 **Diffusion Transformer** 进行 **层级可学习剪枝**，采用 **可微采样 + 预估 fine‑tuning 参数**，在保留 2.86 FID 的同时 **加速 2×**。 | 大模型加速 | 在 DiT‑XL、MAR、SiT 等多种架构上均有显著收益 |
| 32 | **TPDM** | 引入 **Time Prediction Module (TPM)**，使用强化学习预测每一步噪声水平，实现 **自适应调度**，在 **Stable Diffusion 3 Medium** 上 **50%** 步数下提升美学与人类偏好评分。 | 文本‑到‑图像生成 | 通过人类偏好实验验证调度优势 |
| 33 | **Concept Replacer** | 通过 **Few‑shot Concept Localizer** 精准定位目标概念，随后 **Dual‑Prompt Cross‑Attention (DPCA)** 替换，确保非目标区域不受影响。 | 敏感概念去除/替换 | 在定位精度与无扰动替换上超越已有方法 |
| 36 | **EmojiDiff** | 两阶段 **ID‑irrelevant Data Iteration** + **ID‑enhanced Contrast Alignment** 实现 **细粒度表情控制 + 高保真身份**，兼容多种扩散模型。 | 人像表情生成 | 在表情保真度、身份保持上显著领先 |
| 48 | **NegToMe** | 首次使用 **图像特征** 而非文字进行 **负向对抗引导**，通过 **特征分离 + 负向 token merging** 实现对抗多样性提升、版权保护等。 | 生成式安全/去除 | 在提升输出多样性、版权相似度降低上表现优异 |
| 58 | **HoloDrive** | **2D‑3D 多模态联合生成**，使用 **BEV‑to‑Camera / Camera‑to‑BEV** 转换层，并在 2D 生成器中加入 **深度预测分支**，实现相机图像 + LiDAR 点云同步生成。 | 自动驾驶场景生成 | 在单帧与世界模型评测上显著超越 SOTA |
| 62 | **CPA** (Camera‑Pose‑Aware) | 引入 **Sparse Motion Encoding (SME)** 将相机姿态映射为时空嵌入，配合 **Temporal Attention Injection (TAI)** 注入至 **ST‑DiT**，实现对 **精确轨迹** 的一致建模。 | 文本‑驱动视频（相机运动） | 在长视频一致性与轨迹精度上优于 LDM 系列 |
| 65 | **BadPatch** | 基于 **Diffusion** 的 **物理对抗贴片** 生成框架；使用 **Null‑text Inversion + Incomplete Diffusion Optimization** 生成自然外观且攻击力强的贴片；提供首个 **AdvT‑shirt‑1K** 数据集。 | 物理对抗样本生成 | 攻击成功率接近 SOTA，外观自然度大幅提升 |
| 70 | **Improving Object Detection by Modifying Synthetic Data with XAI** | 利用 **XAI（解释性 AI）显著图** 引导 **3D mesh** 的渲染属性增删，实现对 **红外车辆检测** 数据的精细化合成与改进。 | 红外目标检测 + 合成数据 | 在未见姿态下提升 4.6% mAP，整体提升 1.5% 通过 XAI 调整 |
| 87 | **Adaptive High‑Pass Kernel Prediction** | 通过 **高通核基底 + 线性组合** 预测自适应高通核，补偿卷积网络对高频信息的频谱偏置，提升视频去模糊细节保留。 | 视频去模糊 | 在低预算模型上实现 SOTA，显著提升细节恢复 |
| 92 | **FEVER‑OOD** | 分析 **Free‑Energy** 在 OOD 检测中的 **null‑space 漏洞**，提出 **Lower‑dim 投影** + **最小奇异值正则化**，显著降低 FPR。 | OOD 检测 | 在 ImageNet‑100 上实现 35.83% FPR（SOTA） |
| 97 | **Robust and Transferable Backdoor Attacks Against Deep Image Compression** | 在 **DCT** 域植入多触发器，实现对 **压缩质量、下游任务** 的破坏；提出 **动态损失平衡** 与 **两阶段训练** 增强防御鲁棒性。 | 图像压缩模型后门 | 能在多压缩标准下实现稳定攻击，兼容防御 |
| 99 | **Diffusion + Anisotropic Gaussian Splatting for Inpainting** | 把 **各向异性高斯 splat**（依据局部梯度）嵌入 Diffusion 流程，为缺失区域提供结构指引；在大遮挡情况下保持全局一致性。 | 图像修复 | 超越现有方法，在结构完整性与纹理真实感上取得双赢 |
| 104 | **LamRA** | 将 **生成式大多模态模型** 转为 **检索/重排助理**，采用 **语言预训练 + 多模态指令微调**，支持 **零样本检索** 与 **跨任务迁移**。 | 多模态检索 | 在 10+ 任务上实现 SOTA，兼具查询和排序双重提升 |
| 112 | **IQA‑Adapter** | 将 **图像质量评估（IQA）模型** 的感知特征注入 Diffusion 生成器，实现 **质量条件生成** 与 **可逆降质**；不牺牲多样性。 | 高质量生成控制 | 在多指标上提升至 10% 以上，用户偏好实验验证 |
| 115 | **SceneFactor** | **Factored Latent Diffusion** 将场景分解为 **语义 3D Box** 与 **几何潜空间**，实现 **文本‑驱动整体场景生成** 以及 **基于 Box 的局部编辑**。 | 大规模 3D 场景合成 | 在生成质量、编辑灵活性上领先 SOTA |
| 138 | **NitroFusion** | 单步 Diffusion 通过 **动态多判别器池**（不同噪声层、全局‑局部）实现 **高保真**，并提供 **可调步数**（1‑4 步）
