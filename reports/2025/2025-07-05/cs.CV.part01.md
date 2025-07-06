# 2025-07-05 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑05 cs.CV 研究动态报告（共 39 篇）**  
*编制：arXiv 学术舆情分析师*  

---

## Ⅰ 热点主题概览

| 主题 | 关键技术/模型 | 代表性论文（编号） | 研究意义 |
|------|----------------|-------------------|----------|
| 可解释/可控的 **扩散模型** | B‑cos 网络、Prompt‑driven 控制、保护扰动评估 | 1、12、14、31、35、36、37 | 让生成过程透明、降低滥用风险、提升编辑精度、实现单视图永续动态场景 |
| **3D 场景建模与渲染** | Gaussian Splatting、Diffusion‑based 逆渲染、雷达场流估计、低光场景渲染 | 2、3、9、11、13、32 | 面向自动驾驶、远程雾天、室内逆渲染，兼顾高保真与实时性 |
| **跨模态视觉‑语言生成** | 大语言模型（LLM）对齐、Optimal‑Transport、Prompt‑based 结构引导 | 7、14、21、34、39 | 从医学影像到演示视频，提升文本‑图像/视频的语义一致性与可解释性 |
| **自动驾驶感知与行为预测** | 多视角 BEV 分割、雷达‑视觉‑惯性融合、动作预测的持续学习、意图预测 | 10、15、17、18、23、24、33、34 | 从感知、OO​D 检测到轨迹生成、驾驶员状态评估，实现更安全的端到端系统 |
| **医学影像与组织分割** | 颜色‑结构双学生、合成乳腺影像、放射报告生成 | 8、22、7 | 解决标注稀缺、提升诊断报告的临床有效性 |
| **异常检测、鲁棒性与安全** | 3D 重建异常检测、扩散模型防护、跨域误信息检测 | 5、12、15、27 | 在工业、安防、社交媒体等场景中提升异常发现的可信度 |
| **持续学习 / 领域泛化** | Kolmogorov‑Arnold 网络（KAN）、先验补偿、跨模态一致性学习 | 20、26、27、28、25 | 让模型在新任务/新域出现时不忘旧知识，降低数据收集成本 |
| **新数据集与评测基准** | LEHA‑CVQAD、T‑SYNTH、VICI、Habitat‑Ground‑Imagery、PresentEval | 16、22、29、19、21 | 为压缩视频质量、医学、跨视角定位、生态监测等提供大规模标注资源 |

> **综合观点**：本日的论文集中，**可解释的扩散生成**、**高效的 3D 场景建模**以及**跨模态视觉‑语言协同**是最活跃的研究方向；与此同时，**持续学习**与**领域泛化**的技术被广泛用于提升模型在实际部署中的鲁棒性。

---

## Ⅱ 详细技术解读

### 1. 可解释、可控与安全的扩散模型

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **1** | *Interpretable Diffusion Models with B‑cos Networks* | 在文本‑图像扩散模型中植入 **B‑cos 模块**，实现 **像素级解释**：每个提示词对应的受影响像素区域可视化。 | 通过 B‑cos 的线性可分结构，使得梯度传播可直接映射到像素空间，实现“prompt‑image 对齐”解释。 | 在常用 Text‑to‑Image 基准上保持高图像质量的同时，提供解释热图。 |
| **12** | *Evaluating Adversarial Protections for Diffusion Personalization* | 系统评测 **8 种基于扰动的保护方法**（AdvDM、ASPL、FSGM、MetaCloak、Mist、PhotoGuard、SDS、SimAC），覆盖人像与艺术作品两大域。 | 对不同扰动预算下的 **视觉不可感知性** 与 **防护效能** 进行量化比较，提供选型指南。 | 实验在两类数据集上完成，代码已开源。 |
| **14** | *Flux‑Sculptor: Text‑Driven Rich‑Attribute Portrait Editing* | 引入 **Prompt‑Aligned Spatial Locator (PASL)** 与 **Structure‑to‑Detail Edit Control (S2D‑EC)**，在保持原始面部信息的前提下实现细粒度属性编辑。 | 通过 **空间流控制**（spatial flow）在潜空间中定位编辑区域，融合局部掩码与全局注意力。 | 在多个公开人像编辑基准上超越现有方法，保持更高的身份保真度。 |
| **31** | *PromptSR: Cascade Prompting for Lightweight Image Super‑Resolution* | 用 **Cascade Prompting Block (CPB)** 将 **全局锚点提示** 与 **局部提示** 级联，实现大感受野却计算量低的轻量化 SR。 | 通过 **跨尺度注意力** 生成低维锚点提示（AP），并在局部层利用这些全局信息进行细节恢复。 | 在轻量级 SR 任务上取得 **SOTA** 性能，特别在移动端推理时优势显著。 |
| **35** | *Unlocking Compositional Control: Self‑Supervision for LVLM‑Based Image Generation* | 两阶段自监督：① **多粒度视觉‑语言对齐** 让 LVLM 自动生成层级标题；② **内部组合规划 (ICP)** 通过子‑prompt 引导生成过程。 | **Semantic Consistency Loss** 约束生成图像与层级描述一致，避免依赖大规模标注数据。 | 在 Gemini‑2.0‑Flash、InternVL3‑78B 等细粒度基准上显著优于 Stable Diffusion XL、ControlNet‑XL 等。 |
| **36** | *LVLM‑Composer's Explicit Planning for Image Generation* | 10 B 参数 LVLM，配备 **层级语义规划模块** 与 **细粒度特征对齐机制**，实现复杂场景的结构化生成。 | 多阶段训练：① **层级语义‑视觉对齐预训练**，② **组合规划强化学习 + 自校正**。 | 在 LongBench‑T2I 上显著提升对象、构图、姿态准确率；人类评测亦证实生成质量更高。 |
| **37** | *Voyaging into Perpetual Dynamic Scenes from a Single View* | 将 **单视图视频** 转为 **动态点云**，再利用 **光线信息**（射线‑点云距离）进行 2D‑3D 一体的 **动态场景外延**（outpainting）。 | 通过 **点云‑渲染‑更新‑循环** 生成永续视角的动态视频，并支持 **文本提示** 控制内容。 | 实验表明在飞行相机路径下实现运动一致的永续场景生成。 |

**科普解释**  
扩散模型本质上是“从噪声逐步去噪”生成图像的过程。传统模型只能给出整体效果，却难以说明“这句话让哪块像素变化”。B‑cos、PASL 等方法把每个文字 token 与像素对应起来；而 PromptSR、Flux‑Sculptor 则用“提示”让模型在保持全局一致的同时专注于局部细节。安全方向（第 12 篇）则通过加入不可感知的噪声，防止模型被恶意“记住”私人照片。

---

### 2. 高效 3D 场景建模与渲染

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **2** | *ArmGS: Composite Gaussian Appearance Refinement for Modeling Dynamic Urban Environments* | 首次提出 **多粒度外观细化** 的 **复合 Gaussian Splatting**，在 **局部‑全局‑动态‑演员** 四层次上同步优化。 | 通过变换参数的层级优化，捕捉帧间与视角间的细微外观变化，提升真实感与渲染速度。 | 在 Waymo、KITTI、NOTR、VKITTI2 四大自动驾驶数据集上显著领先 SOTA。 |
| **3** | *Hierarchical Semantic‑Visual Fusion of Visible and Near‑infrared Images for Long‑range Haze Removal* | 引入 **HSVF** 框架，分别构建 **语义流**（捕捉跨模态一致的高层语义）和 **视觉流**（利用近红外恢复结构）。 | **层次语义‑视觉融合** 通过共享语义先验指导可见光去雾，同时用近红外补充细节。 | 在自行构建的 **像素对齐可见‑红外雾数据集** 上实现显著的对比优势。 |
| **9** | *DNF‑Intrinsic: Deterministic Noise‑Free Diffusion for Indoor Inverse Rendering* | 将 **噪声 → 内在属性** 的 Diffusion 逆渲染改为 **直接从图像输入**，使用 **flow matching** 预测确定性属性。 | 引入 **生成式渲染器** 约束预测的 **光照、材质** 与原图物理一致。 | 在合成与真实室内数据上均超过现有逆渲染方法。 |
| **11** | *VISC: mmWave Radar Scene Flow Estimation using Pervasive Visual‑Inertial Supervision* | 用 **视觉‑惯性 (VI) 传感器** 替代昂贵的 LiDAR 进行 **雷达场流** 监督，提出 **漂移‑自由刚体变换估计** 与 **光‑雷达协同监督提取**。 | 将 **运动学模型** 与 **网络学习** 融合，实现对静态点的漂移校正，对动态点的双重约束。 | 在烟雾环境等困难场景中优于 LiDAR‑监督的 SOTA。 |
| **13** | *Robust Low‑light Scene Restoration via Illumination Transition* (RoSe) | 把 **低光 → 正常光** 的视点合成视为 **3D 空间的光照转移** 估计，利用 **低秩约束** 抑制噪声。 | 双分支网络 + 低秩去噪模块，避免显式 2D 噪声建模，保证多视图一致性。 | 在标准多视图低光基准上显著提升渲染质量与视角一致性。 |
| **32** | *Towards Accurate and Efficient 3D Object Detection for Autonomous Driving: A Mixture of Experts Computing System on Edge* (EMC2) | **边缘‑MoE** 框架，动态路由 **LiDAR‑Camera 融合特征** 到专门的专家网络，根据对象可见度与距离切换。 | 硬件‑软件协同优化（资源利用、图计算简化），实现 **实时**、**高精度** 检测。 | 在 KITTI、nuScenes 上分别提升 3.58% mAP 并实现 159% 推理加速（Jetson）。 |

**科普解释**  
传统的 3D 场景重建往往依赖 **稠密点云或多视图**，计算量大且渲染慢。**Gaussian Splatting** 把场景看成一堆高斯体，用显式的 **appearance refinement**（外观细化）在不同尺度上对齐，实现 **实时渲染**。在逆渲染（从图片回推光照/材质）中，直接用图像而非噪声，可避免噪声破坏结构信息。雷达场流的创新在于 **利用车上已有的视觉‑惯性传感器**，降低硬件成本，同时通过 **漂移‑自由估计** 保证精度。

---

### 3. 跨模态视觉‑语言生成与理解

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **7** | *Bridging Vision and Language: Optimal Transport‑Driven Radiology Report Generation via LLMs* (OTDRG) | 用 **Optimal Transport (OT)** 将 X‑ray 图像特征与报告中的疾病标签对齐，再对 LLM 进行 **跨模态微调**。 | **Alignment & Fine‑Tuning** 通过最小化图像‑标签 OT 距离，实现临床‑语言一致性；附加 **疾病预测模块** 在推理时提供标签提示。 | 在 MIMIC‑CXR、IU X‑Ray 上刷新 NLG 与临床效能（CE）两项指标的 SOTA。 |
| **14** | *Flux‑Sculptor*（已在第 1 节列出） | 精准的 **文本‑驱动人像编辑**，兼顾局部细节与全局结构。 |
| **21** | *PresentAgent: Multimodal Agent for Presentation Video Generation* | 将 **长文档 → 口播演示视频** 全链路自动化：文档切分 → 幻灯片渲染 → LLM 生成讲解文本 → TTS 合成 → 视频拼接。 | 设计 **PresentEval**：使用视觉‑语言模型
