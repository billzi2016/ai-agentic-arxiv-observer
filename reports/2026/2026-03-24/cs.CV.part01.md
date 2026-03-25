# 2026-03-24 · cs.CV · Part 1/1

> 论文数：143 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑24 **cs.CV** 当日研究动态报告  

> **报告目的**：梳理当天（2026‑03‑24）cs.CV 方向的 143 篇论文，提炼出当前社区的热点方向、代表性工作、创新方法及值得关注的研究趋势。所有阐述均严格依据论文摘要，未进行任何未出现的推断或捏造。  

---

## 1️⃣ 热点方向概览  

| 热点方向 | 论文数量（约） | 主要研究议题 | 关键技术/数据集 |
|----------|----------------|--------------|-----------------|
| **多模态大语言模型（MLLM）评测与能力扩展** | 30+ | 推理宽度、几何感知、视觉‑语言‑动作（VLA）协同、视觉幻觉、隐式视觉token压缩 | *Think 360°*、*GeoTikzBridge*、*MVPBench*、*ForestPrune*、*SMSP*、*VLA‑IAP*、*VLA‑IAP* |
| **卫星遥感 / SAR 变化检测 & 灾害评估** | 5+ | 雪崩、结构损伤、建筑倒塌、道路/标志距离估计 | Sentinel‑1 SAR + Change Detection、Video Restoration Transformer (VRT) + YOLOv11 + CLIPScore、 *Typography‑Based* 距离估计 |
| **3D 场景重建、渲染与几何表示** | 12+ | 3D Gaussian Splatting (3DGS) + 不确定性、全景 360° 重建、查询式稀疏 3D 重建、姿态‑自由高分辨率渲染 | *Predictive Photometric Uncertainty*, *UniQueR*, *Gau‑Occ*, *PFGS360*, *SLARM*, *GO‑Renderer*, *UniQueR* |
| **工业/医疗异常检测与去噪** | 10+ | 多模态几何先验、无监督异常恢复、特征打乱、统一检索、半参数模型易卸载 | *GPAD*, *URA‑Net*, *TFA‑Net*, *FSR*, *SPARKLE*, *UR‑Net*, *Feature‑Shuffling*, *UR‑Net* |
| **视频理解、跨视频/多视频感知** | 8+ | 多视角视频 QA、长时序推理、视觉‑语言视频代理、视觉‑语言‑动作对话 | *MVPBench*, *ViKey*, *EVA*, *ForeSea*, *ViKey*, *ClusterSTM* |
| **生成式模型在特化任务中的定制化** | 10+ | 文本‑图像零‑-shot 个性化、头部交换、全景完备、运动车辆交互、SSD‑to‑CT、医学报告生成 | *Zero‑Shot Personalization*, *GSwap*, *Gimbal360*, *ViBe*, *Ker‑VLJEPA‑3B*, *Mamba‑MRI‑CT* |
| **机器人感知与交互** | 7+ | 视觉‑语言‑动作、主动姿态校正、视觉‑语言‑行为预测、称重/姿态估计 | *PhotoAgent*, *PiCo*, *VLA‑IAP*, *Gaze‑Regularized VLMs*, *VLA‑IAP*, *PoseDriver* |
| **新型数据集与基准** | 10+ | 电子海图、交通标识、光学‑雷达占据预测、全景 360° 数据、黑洞等离子体等 | *ENC‑Bench*, *TS‑1M*, *MVRD‑Bench*, *SIGMA*, *BHCast*, *VoDaSuRe* |

> **总体趋势**：  
> 1️⃣ **MLLM 从感知向推理深度、宽度双向突破**——评测基准（*Think 360°*、*MVPBench*）揭示现有模型在“宽度”搜索（多路径、约束并行）仍显薄弱；对应的提升方案聚焦在可插拔的几何代码生成（*GeoTikzBridge*）或可学习的提示（*ForestPrune*）。  
> 2️⃣ **几何先验在多模态异常检测、三维重建中重新崛起**——从 *GPAD*、*Gau‑Occ* 到 *UniQueR*、*PFGS360*，通过点云/法向、Gaussian 语义锚点或查询‑式稀疏技术把“几何完整性”作为核心约束。  
> 3️⃣ **跨模态对齐与不确定性量化**——针对 3DGS、AVSR、WiFi 动作、视觉‑语言‑动作，论文普遍加入 **不确定性预测**（*Predictive Photometric Uncertainty*、*Mirror‑Consistency Loss*）或 **跨模态对齐**（*SOUPLE*、*VQ‑Jarvis*）。  
> 4️⃣ **数据驱动的自监督/弱监督**——在标注稀缺的医学、航拍、遥感和行业场景中，出现 **自监督特征学习**（*FDIF*、*Formula‑Driven*）和 **伪标签/主动学习**（*Conformal Cross‑Modal AL*、*DDSR*）的系统性探索。  
> 5️⃣ **生成式模型的“结构化控制”**——从 *Know3D*、*GSwap*、*RealMaster* 到 *ViBe*、*InverFill*，强调 **几何/语义引导的生成**（如 Mesh‑Conditioned Diffusion、双向流推断），并尝试 **单步/少步** 高效推理。  

---

## 2️⃣ 代表性工作细分  

以下每个子方向先给出共性概述，再列出最具代表性的 2–4 篇论文，重点呈现 **核心贡献、方法特色、实验设置与主要指标**。  

### 2.1 多模态大语言模型（MLLM）推理宽度 & 几何代码生成  
- **共性**：大多数 MLLM 仍以 **深度链路（depth‑centric）** 推理为主，缺乏 **宽度搜索**（多分支、约束并行）的能力。研究聚焦在：① 设计更丰富的评测基准；② 引入几何/程序化的中间表示（如 tikz 代码）提升几何感知。  
- **关键工作**  
  1. **Think 360°**（论文 3）  
     - 设计 1200+ 多模态样例，专门评估 *Reasoning Width*。采用 **Tree‑of‑Thought** 评价框架，量化 **宽度** 与 **深度** 双指标。实验覆盖 12 大模型族（30+ MLLM），结果显示在常规 VQA 上表现优异，但在宽度搜索（多约束优化）上仍显不足。  
  2. **GeoTikzBridge**（论文 2）  
     - 构建 **GeoTikz‑Base**（2.5 M 图‑tikz 对）和 **GeoTikz‑Instruct**（指令增强）两套数据。提出 **局部几何转换策略** 与 **迭代数据扩展**；模型在公开的几何代码生成基准上实现 SOTA。模型可直接作为 Plug‑and‑Play 组件提升任意 MLLM 的几何推理。  
  3. **ForestPrune**（论文 36）  
     - 为视频 MLLM 提出 **高比例 token 压缩**（90%）的 **Spatial‑Temporal Forest Modeling**。通过构造语义、空间、时间约束的 token‑forest，计算树深度与节点重要性实现全局最优剪枝。显著保持 95.8% 平均准确率（在 LLaVA‑OneVision 上），并提升推理速度。  
  4. **SMSP**（论文 61）  
     - 针对 **视觉幻觉**（high‑frequency distractors）提出 **Multi‑Scale Perception** 插件。通过抑制高频背景并生成 “更接近人类感知” 的图像，使 Qwen3‑VL‑8B‑Instruct 在 IlluChar 数据集上从 13% 提升至 84% 正确率。  

### 2.2 卫星遥感 / SAR 变化检测 & 结构损伤评估  
- **共性**：利用 **单模态 SAR 双时相** 或 **光学‑SAR 融合** 实现灾害（雪崩、建筑倒塌）快速定位；同时引入 **超分辨率 + VLM** 进行语义化评估。  
- **关键工作**  
  1. **Large‑Scale Avalanche Mapping**（论文 1）  
     - 基于 Sentinel‑1 SAR，使用 **端到端双时相变化检测网络**；在多 Alpine 区域的手工标注库存上实现 **F1=0.8061**（保守）与 **F2=0.8414**（召回导向）；发布多地区标注数据集，为 SAR‑avalanche 标准基准奠定。  
  2. **From Pixels to Semantics**（论文 12）  
     - 三级框架：VRT 超分辨率将 1024×1024 → 4096×4096；YOLOv11 检测建筑；VLM（CLIP‑Score + 多模型投票）对四级破损程度进行语义评估。实验在 xBD 子集（Moore Tornado, Hurricane Matthew）上提升语义解释质量。  
  3. **Typography‑Based Distance Estimation**（论文 13）  
     - 通过车牌字符高度与针孔相机模型实现 **厘米级精准的单目距离估计**。加入 **Kalman 滤波** 与 **多特征融合**（笔画宽度、字符间距、车牌边框），在室内实验中实现 **2.3%** 的字符高度变异系数和 **7.7 cm** 平均误差，且无需 GPU 加速。  

### 2.3 3D 场景重建、渲染与不确定性估计  
- **共性**：**Gaussian Splatting** 成为 “实时高质量 3D 重建” 的主流表征；研究聚焦在 **不确定性估计**、**姿态自由 360°**、**查询式稀疏** 以及 **几何完成**。  
- **关键工作**  
  1. **Predictive Photometric Uncertainty**（论文 16）  
     - 提出 **后验贝叶斯正则化最小二乘**，在任意 3DGS 之上附加 **像素级不确定性通道**（无需改动原模型），在 **主动视角选择**、**姿态无关场景变化检测**、**异常检测** 三大下游任务上均获得 SOTA 提升。  
  2. **UniQueR**（论文 27）  
     - 将重建表述从 “像素‑2.5D 高斯” 转为 **稀疏 3D Query**（3D anchor points），通过跨视图特征的 **统一查询交叉注意力** 推断 occluded 区域，一次前向即可输出完整 3D 结构。实验在 Mip‑NeRF‑360 与 VR‑NeRF 上，使用 **1/10** 的 primitive 数量即可超越同类 Feed‑Forward 方法。  
  3. **Gau‑Occ**（论文 28）  
     - 通过 **LiDAR Completion Diffuser** 与 **Gaussian Anchor Fusion** 将稀疏 LiDAR 与多视图图像紧耦合，实现 **多模态 3D 语义占据**，在自动驾驶数据集上取得 SOTA。  
  4. **PFGS360**（论文 83）  
     - **Pose‑Free** 360° 全景 3DGS，使用 **球面一致性姿态估计** + **深度‑内点‑感知 densification**，在真实 360° 视频上显著超越传统 SfM‑based 方法且无需外部 pose 输入。  

### 2.4 工业 & 医疗异常检测（无监督 / 半监督）  
- **共性**：从 **几何先验**（GPAD、Gau‑Occ）到 **不确定性感知**（URA‑Net）再到 **特征打乱**（FSR），“异常不被重构” 仍是核心难点；新出现的 **统一一拍**（FSR）和 **不确定性‑感知**（URA‑Net）尝试从特征层面破除“相同重建”捷径。  
- **关键工作**  
  1. **GPAD**（论文
