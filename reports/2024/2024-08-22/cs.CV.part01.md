# 2024-08-22 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑08‑22  cs.CV 论文每日研究动态报告**  
（共 67 篇论文，全文基于摘要信息撰写，未加入任何推断或未在摘要中出现的内容）

---

## Ⅰ. 本日研究全景概览

| 方向 | 关注度最高的关键词 | 代表性论文（篇号） |
|------|-------------------|-------------------|
| 合成/物理仿真数据 | HDR 渲染、单光子 Lidar、体渲染、光散射、Mamba AR 生成 | 1、12、19、15 |
| 多模态视觉‑语言模型 | LVLM、跨模态对齐、因果推断、视觉奖励模型、Prompt‑Distillation | 7、9、20、21、57 |
| 鲁棒性与安全攻击 | 对抗样本、后门、特征库攻击、视频/图像篡改 | 5、21、60、22 |
| 点云/3D 感知 | 采样鲁棒、配准、跨域适应、无监督障碍检测、LiDAR 域迁移 | 2、29、24、59 |
| 人体姿态/行为分析 | 步态识别、跌倒检测、手部遮挡虚拟试衣、人体关键点建模 | 8、13、25、52、51 |
| 数据集与基准构建 | 多光谱/高光谱、Camouflaged‑Object‑Segmentation、多视觉传感、医学出血、写字标注 | 4、14、9、43、47 |
| 高效模型、可解释与压缩 | Plug‑and‑Play、Mamba、SAM 系列、CODE ODE、过滤器剪枝 | 6、15、33、34、66 |
| 医疗视觉·报告生成 | 放射学报告、低剂量 CT 超分辨率、骨科影像标签 | 10、64、63 |
| 其他创新应用 | 3D 树形结构、电影级影片生成、无人机视频恢复、停车位全景感知 | 38、56、37、52 |

> **总体趋势**：① **物理仿真数据**被大量用于提升感知系统在极端光照、低光子计数等稀缺场景的鲁棒性；② **多模态大模型**正从单一图像‑文本对齐向**多感知传感（热、深度、X‑射线）**扩展，并引入因果推断等理论以抑制数据偏差；③ **安全与鲁棒**仍是热点，针对**视频、面部识别、追踪**的黑盒/白盒攻击层出不穷；④ **点云与三维感知**从采样、配准到跨域迁移的完整链路正在形成统一框架；⑤ **高效算法**（如 Mamba、Plug‑and‑Play、SAM‑SP）在不牺牲质量的前提下实现 **显著加速**，为边缘设备和实时系统提供了可行路径。

---

## Ⅱ. 关键方向深度解析与代表性工作

### 1. 合成/物理仿真数据与高质量渲染
| 论文编号 | 题目 | 核心贡献 | 方法亮点 | 场景/数据 |
|----------|------|----------|----------|-----------|
| **1** | **ISETHDR: A Physics‑based Synthetic Radiance Dataset for High Dynamic Range Driving Scenes** | a) 首个带实例分割与深度标注的 **HDR 光谱辐射** 合成数据集；b) 完整端到端 **物理渲染 → 传感器数字孪生** 仿真框架并完成验证；c) 对比两种单曝光 HDR 传感器的性能。 | 基于光学与传感器模型的 **全流程仿真**，公开数据集与源码。 | 用于自动驾驶的白天隧道、夜间等极端动态范围场景。 |
| **12** | **Transientangelo: Few-Viewpoint Surface Reconstruction Using Single‑Photon Lidar** | 利用 **单光子 Lidar 原始时间直方图（transient）**，在 10 photon/pixel 级别实现少视角三维重建。 | 1）原始 **photon count histogram** 直接参与神经表面优化；2）新正则化策略提升对光子噪声的鲁棒性。 | 少视角、低光子数的测距场景；展示了模拟与实测数据的优势。 |
| **19** | **Subsurface Scattering for 3D Gaussian Splatting** | 将 **体散射光传输** 与 **3D Gaussian Splatting** 相结合，实现交互式材质编辑、光照重渲染。 | 1）显式 3D Gaussian + 可变 BRDF 表面；2）隐式体散射场 + 学习光照场；3）基于可微分光线追踪的联合优化。 | 适用于光散射材料（皮肤、蜡等）的新视角合成与材质编辑。 |
| **15** | **Scalable Autoregressive Image Generation with Mamba** | 首次将 **Mamba（状态空间模型）** 直接用于 **自回归图像生成**，替代 Transformer。 | 采用 **next‑token 预测**，保持 Mamba 的线性时间复杂度；提供 148M–1.3B 规模模型，ImageNet‑256 FID 2.21，约 **2–10×** 推理加速。 | 生成质量逼近 diffusion，推理速度满足实时需求。 |
| **54** | **xGen‑VideoSyn‑1: High‑fidelity Text‑to‑Video Synthesis with Compressed Representations** | 采用 **VidVAE** 大幅压缩时空特征，结合 **DiT**（Diffusion Transformer）实现 14 秒 720p 视频生成。 | 1）空间‑时间压缩的 **latent diffusion** 结构；2）**divide‑and‑merge** 保持时序一致性；3）13M 对齐的高质量视频‑文本对。 | 对标 OpenAI Sora 等大模型，展示了 **高效长序列视频合成** 的可行路径。 |
| **6** | **A Unified Plug‑and‑Play Algorithm with Projected Landweber Operator for Split Convex Feasibility Problems** | 将 **PnP** 与 **投影 Landweber** 结合，提供 **自适应步长** 与 **非高斯噪声** 保障的理论收敛。 | 在图像去模糊、超分辨、压缩感知 MRI 上超越 RED、RED‑PRO。 | 逆向成像任务的通用加速框架。 |
| **64** | **3D Photon Counting CT Image Super‑Resolution Using Conditional Diffusion Model** | 使用 **Conditional DDPM**（2D/3D）提升 **光子计数 CT** 分辨率。 | 1）CatSim 生成低分辨率对；2）将 3D 任务拆解为 **3D→2D** 多方向 DDPM；3）联合 2D 逆向过程实现 3D 超分。 | 适用于高维医学影像的快速 SR。 |

**共性与趋势**  
- **从像素到传感器层面的全链路仿真**（ISETHDR）正成为评估感知算法的黄金标准。  
- **原始传感器信号（photon histogram、光谱辐射）** 被直接用于神经网络优化，显著提升数据稀缺场景的重建质量（Transientangelo、Subsurface Scattering）。  
- **高效时空压缩**（Mamba、VidVAE、Conditional DDPM）是释放大模型生成潜能的关键技术，已在 **图像、视频、3D CT** 等多模态上验证。  
- **可微分物理渲染** 与 **Plug‑and‑Play** 正在向 **端到端学习** 迁移，为后续 **真实感渲染 + 任务感知** 奠定基础。

---

### 2. 多模态视觉‑语言模型（LVLM）与跨感知对齐

| 论文编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 |
|----------|------|----------|----------|-----------|
| **7** | **RoVRM: A Robust Visual Reward Model Optimized via Auxiliary Textual Preference Data** | 通过 **三阶段渐进训练 + 最优传输采样**，在视觉奖励模型（VRM）中缓解 **视觉偏好数据稀缺**。 | 利用 **auxiliary textual preference**，在 LLaVA‑1.5‑7B/13B 上提升对齐效果。 | 超越传统 VRM 与直接排序方法。 |
| **8** | **ZipGait: Bridging Skeleton and Silhouette with Diffusion Model for Advancing Gait Recognition** | 首次使用 **Diffusion‑based 3D body shape重建** 将 **骨架→密集轮廓** 跨模态桥接。 | 1）DiffGait 扩散模型 + 四项 gait‑specific 调整；2）**Perception Gait Integration (PGI)** 两阶段特征融合。 | 在四大 gait 基准实现显著跨域/内部提升。 |
| **9** | **SPARK: Multi‑Vision Sensor Perception and Reasoning Benchmark for Large‑scale Vision‑Language Models** | 建立 **6,248 条多传感（RGB、热、深度、X‑ray）问答** 基准，评估 LVLM 对 **物理传感器信息** 的理解。 | 通过 **结构因果模型** 检测 **传感器认知缺口**；对十大 LVLM 进行系统评估。 | 结果显示大多数模型在 **多视觉感知推理** 上仍显不足。 |
| **20** | **Towards Deconfounded Image‑Text Matching with Causal Inference** | 引入 **结构因果模型（SCM）** 与 **Backdoor Adjustment**，消除 **数据集偏见** 与 **外部知识偏差**。 | 将 **模态内部/跨模态混淆因子** 编码进特征编码阶段，实现因果匹配。 | 在 Flickr30K、MS‑COCO 上显著提升泛化。 |
| **21** | **MakeupAttack: Feature Space Black‑box Backdoor Attack on Face Recognition via Makeup Transfer** | 通过 **化妆风格迁移** 生成极隐蔽的 **特征空间后门**，仅需 **黑盒查询**。 | 迭代学习细腻化妆触发特征 + **自适应触发器多样化**，规避现有防御。 | 在两大人脸数据集上对多模型实现高成功率。 |
| **57** | **Building and better understanding vision‑language models: insights and future directions** | 作为 **LVLM 构建教程**，推出 **Idefics3‑8B**、**Docmatix** 大规模文档数据集（规模 240× 现有）。 | 详述数据、架构、训练全流程，并公开代码、数据。 | 为 LVLM 社区提供 **可复制的基准**。 |
| **48** | **Show‑o: One Single Transformer to Unify Multimodal Understanding and Generation** | 统一 **自回归 + 离散扩散** 两大生成范式，实现 **跨模态理解 + 生成** 的单模型。 | 支持 VQA、文本‑图像生成、引导修复、混合模态生成等 10+ 任务。 | 在多任务基准上与专用模型持平或领先。 |
| **65** | **FIDAVL: Fake Image Detection and Attribution using Vision‑Language Model** | 将 **VLM** 与 **软提示（soft prompt）** 结合，实现 **伪造图像检测 + 源模型归因** 零样本学习。 | 通过 **多任务** 统一框架，F1≈95%（检测），归因 F1≈92%。 | 覆盖多种现有生成模型的假图像。 |
| **23** | **DehazeMatic** | 通过 **CLIP‑增强双路聚合器** 同时捕获 **短程局部** 与 **长程全局** 依赖，生成 **细粒度雾密度图 + 语义图** 引导去雾。 | 依据 **雾浓度 + 语义** 双因子动态调节融合权重。 | 在多数据集上领先于 SOTA。 |
| **44** | **Epsilon: Exploring Comprehensive Visual‑Semantic Projection for Multi‑Label Zero‑Shot Learning** | 设计 **全局‑局部双路投影**，利用 **
