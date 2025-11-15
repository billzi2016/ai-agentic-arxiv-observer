# 2025-11-13 · cs.CV · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑13 计算机视觉（cs.CV）每日研究动态报告**  
*共 105 篇论文（第 1/1 部分）*  

---

## 1️⃣ 今日整体概览  

| 主题类别 | 论文数量 | 主要技术趋势 |
|----------|--------|--------------|
| 3D 神经渲染 / Gaussian Splatting | 4 | 以 **3D Gaussian Splatting (3DGS)** 为核心的自由视点渲染、透明表面重建与人‑场交互。 |
| 对抗鲁棒性与后门防御 | 5 | **Patch‑防御**（CertMask）、**人物 ReID** 防御、**多目标后门**（MTAttack）以及 **物理可实现后门**（MOBA）。 |
| 大规模视觉‑语言模型 (LVLM / VLM) | 12 | 长距离注意力衰减、提示‑自由分割、视觉‑语言协同推理、Token‑裁剪、幻觉抑制等。 |
| 点云 / 3D 场景理解 | 9 | 语义场景补全、轻量化点云压缩、实例分割、光照分解、结构感知压缩。 |
| 多模态融合（RGB‑D、RGB‑IR、LiDAR‑Camera） | 7 | 深度指引自适应查询、频域融合、双导向特征融合、跨模态检测等。 |
| 医学影像（诊断、报告、质量评估） | 7 | 医学图像标题生成、图像质量评估、舌像诊断、医学动作评估、低剂量 CT 去噪等。 |
| 文档/表格/视觉语言理解 | 5 | 大规模双语文档基准（MosaicDoc）、OCR 体系（MonkeyOCR）、文档结构理解、视觉‑语言交互评测。 |
| 零/少样本异常检测 & 质量评估 | 5 | Anomagic、MuSc‑V2、Magnitude‑Aware CLIP、MIRNet、CABIN 等。 |
| 模型压缩与高效推理 | 6 | Layer‑Wise MPQ（LampQ）、层次补偿压缩（HCC‑3D）、视觉‑语言 Token‑裁剪（GridPrune、SPOT、AdaptViG）。 |
| 新基准、数据集 & 工具链 | 7 | MosaicDoc、AnomVerse、Prithvi‑EO‑2.0（岸线）、COLO‑WORKFLOW、GrounDiff、STGIN、Voice‑Vision 等。 |
| 机器人/嵌入式推理 & 多模态交互 | 6 | AffordBot、VISTA、SemanticVLA、SAM‑DAQ、MSGNav、PROPA、RL‑CoMM。 |
| 其余（图像生成多样性评估、光谱‑深伪造检测、物理‑可解释恢复等） | 15 | 详细列于后述章节。  

> **核心趋势**  
1. **3DGS 正式进入交互渲染**：从纯粹的 novel‑view 合成，扩展到人与场景的几何一致动画（AHA、TSPE‑GS、Depth‑Consistent 3DGS、AHA、StM）。  
2. **LVLM 仍是热点**：从**长距离依赖衰减**（Remember Me）、**视觉幻觉抑制**（RUDDER）、**Prompt‑Free 多模态分割**（SAM‑DAQ）到**Token‑裁剪**（GridPrune、SPOT）以及**跨模态推理提升**（PROPA、RL‑CoMM）。  
3. **对抗安全**：从 **理论可证的 patch 防御**（CertMask）到 **多目标后门**（MTAttack）与 **物理可实现的 LiDAR 后门**（MOBA），表明安全与可信度已进入深度感知的主流议题。  
4. **轻量化点云/3D 场景**：**RWKV‑PCSSC**、**HCC‑3D**、**IPCD** 与 **DBGroup** 等方法通过 **稀疏图/高效解码 + 轻量模块** 显著降低参数/内存，兼顾性能。  
5. **跨模态融合的频域/深度引导**：**FreDFT**（频域 transformer）、**SAM‑DAQ**（深度‑引导 query）等展示，说明 **频域信息** 与 **深度指导** 正在成为提升多模态检测的关键手段。  
6. **大规模基准化**：MosaicDoc、AnomVerse、COLO‑WORKFLOW、Prithvi‑EO‑2.0、STEL‑LAR、GrounDiff 等，为评估 **跨语言、跨模态、跨场景** 的模型提供了统一检验平台。  

---

## 2️⃣ 主题深度拆解

下面按照上述七大研究方向展开，**先给出共性总结**，随后**逐篇列出核心贡献、方法亮点、实验对象与应用场景**。报告的每一小节都兼顾技术细节与科普解释，帮助非专业读者快速把握要点。

---

### 2.1 3D 神经渲染与 Gaussian Splatting 系列  
**共性**：3D Gaussian Splatting（3DGS）是最近出现的 **基于高斯体的可微渲染表示**，能够在保持渲染速度的同时提供接近光线追踪的细节。2025 年的工作把 3DGS 从“单纯的 novel‑view 合成”延伸到 **人‑场交互、半透明表面、深度一致性、多视图约束**等更复杂的真实世界任务。

| 编号 | 论文标题 | 关键技术/创新 | 主要实验 / 数据集 | 应用场景 |
|------|----------|----------------|-------------------|----------|
| **1** | **AHA! Animating Human Avatars in Diverse Scenes with Gaussian Splatting** | - 首次把 **3DGS** 作为动画的底层几何表示 <br>- **Gaussian‑aligned motion module**（仅依据不透明度与投影高斯引导运动合成）<br>- **Human‑scene Gaussian refinement**：优化接触与导航的物理一致性 | 采用 **ScanNet++**、**SuperSplat** 场景库，稀疏／密集多视图捕获的人体 | 单目视频中自由视角的人体动画、虚拟‑增强现实 (VR/AR) |
| **16** | **TSPE‑GS: Probabilistic Depth Extraction for Semi‑Transparent Surface Reconstruction via 3D Gaussian Splatting** | - 通过 **全局透明度分布（Multi‑modal opacity）** 替代单峰假设 <br>- 采用 **Truncated Signed Distance Fusion** 逐层恢复内部/外部表面 | 半透明数据集 (玻璃、液体) + 公开不透明数据集 | 半透明物体建模（玻璃、液体）及 AR/VR 场景重建 |
| **64** | **Depth‑Consistent 3D Gaussian Splatting via Physical Defocus Modeling and Multi‑View Geometric Supervision** | - 引入 **深度‑of‑field 物理模型** 产生虚化图像并用 **Depth‑of‑field loss** 约束 <br>- **LoFTR** 半稠密匹配 + 最小二乘深度一致化 | Waymo Open Dataset、公开大规模街景 | 城市级别大范围三维重建，适用于自动驾驶仿真 |
| **84** | **Dynamic Avatar‑Scene Rendering from Human‑centric Context**（StM） | - **Separate‑then‑Map**：先独立建模人和场景，后用 **共享高斯变换** 对齐 <br>- 避免两侧模型的巨量配对计算 | 单目视频数据集（Human3.6M、THU‑VR） | 交互式数字人渲染、影视特效的快速预览 |
| **78** (补) | **Physically Interpretable Multi‑Degradation Image Restoration via Deep Unfolding**（虽然聚焦 2D 恢复，但使用 **深度‑可解释卷积** 结合 3DGS 思路） | - 通过 **二阶半光滑牛顿** 迭代映射到网络层 <br>- **Explainable Convolution** 对不同退化共享物理解释 | 多退化数据 (雨+噪声+雾) | 多模态图像恢复、卫星/无人机图像预处理 |
| **94** (补) | **Fast Data Attribution for Text‑to‑Image Models**（虽不是 3DGS，但同样关注 **高效可解释检索**） | - Distill 传统慢速“unlearning”到 **特征空间检索** <br>- 2 500×‑4 00 000× 加速 | Stable Diffusion、LAION 规模模型 | 版权追溯、模型安全审计 |

**为什么重要**：  
- **几何一致性**：高斯体天然提供 **稠密且可微的密度场**，在渲染时自然兼容光照、遮挡等几何约束。  
- **实时性**：相较于体素/网格，3DGS 的渲染成本为 **O(N)**（N 为高斯数量），实现毫秒级渲染。  
- **跨模态**：通过深度或视差约束（论文 64）或透明度分布（论文 16），可直接结合 **多目/单目深度预测**，为 **AR、自动驾驶、数字孪生** 提供统一的建模框架。

---

### 2.2 对抗鲁棒性、后门防御与安全性  

| 编号 | 论文标题 | 核心防御/攻击概念 | 关键技术细节 | 实验 / 数据 | 影响 |
|------|----------|----------------|--------------|------------|------|
| **2** | **CertMask: Certifiable Defense Against Adversarial Patches via Theoretically Optimal Mask Coverage** | **可证明的 patch 防御** | - 只需 **O(n)** 次推理（单轮遮罩）<br>- 使用 **覆盖理论** 产生二进制 mask 集，确保每个可能 patch 被覆盖 ≥k 次 | ImageNet、ImageNette、CIFAR‑10 | Certified robust accuracy ↑13.4%，计算成本下降 1‑2 阶 |
| **14** | **Debiased Dual‑Invariant Defense for Adversarially Robust Person Re‑Identification** | **ReID 特化防御** | - **Diffusion‑based data re‑sampling** 平衡身份分布<br>- **双对抗自‑元学习**（far‑negative extension）<br>- 同时提升 **ID‑generalization** 与 **attack‑generalization** | Market‑1501、CUHK‑03、DukeMTMC‑ReID | 超越现有防御 5‑10% mAP |
| **40** | **MTAttack: Multi‑Target Backdoor Attacks against Large Vision‑Language Models** | **多目标后门**（一个模型同时携带多组触发‑‑目标映射） | - **Proxy Space Partitioning** + **Trigger Prototype Anchoring** 双约束，确保每个 trigger 对应独立 latent class 并保持可分离 | LLaVA、InstructBLIP、MiniGPT‑4 等 LVLM 基准 | Demonstrates LVLM 极易被 **多目标后门** 利用，提示安全审计新方向 |
| **22** | **MOBA: A Material‑Oriented Backdoor Attack against LiDAR‑based 3D Object Detection Systems** | **物理可实现的 LiDAR 后门** | - 选取 **TiO₂** 高反射材料作为触发器<br>- **Oren‑Nayar BRDF** 角度无关模型 + **距离感知缩放** 生成与真实激光反射一致的数字信号 | nuScenes、Waymo、KITTI | 真实世界攻击成功率 93.5%，远超数字‑only后门 |
| **41** | **RobIA: Robust Instance‑aware Continual Test‑time Adaptation for Deep Stereo** | **持续 TTA** 对 **双目深度** 的鲁棒提升 | - **Mixture‑of‑Experts (AttEx‑MoE)** 动态路由 <br>- **Robust AdaptBN Teacher** 提供稀疏手工标签的伪监督 | KITTI‑2015、SceneFlow、ETH3D | 在持续 domain shift 场景下误差下降 30%+ |
| **57** (补) | **H3Former: Hypergraph‑based Semantic‑Aware Aggregation**（虽聚焦 FGVC，但使用 **hyperbolic 对比损失** 以提升对细粒度类别的鲁棒性）| - **Hypergraph convolution** 捕捉高阶语义 <br>- **HHCL** 强化跨类距离 | CUB‑200、iNat‑2019、Stanford Cars | 细粒度分类鲁棒性提升 2‑4% |
| **70** | **Fragile by Design: On the Limits of Adversarial Defenses in Personalized Generation** | **DreamBooth 防御脆弱性** | - **Anti‑DreamBooth** 对抗噪声极易被 **非学习滤波器** 去除 <br>- 引入 **AntiDB_Purify** 评估框架 | DreamBooth 公开模型，图片数据集 | 警示：现有防御多为
