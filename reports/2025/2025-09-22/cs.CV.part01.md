# 2025-09-22 · cs.CV · Part 1/1

> 论文数：108 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑22 cs.CV 每日研究动态报告  

> 本报告基于当日 **cs.CV** 类别的 108 篇论文标题与摘要，严格依托原文信息进行归纳与解读。  
> 为方便非专业读者，每个技术点均进行简要科普说明；所有专有名词（模型、数据集、方法）均保持英文原形，不作翻译。  

---

## 1️⃣ 当日热点方向概览  

| 序号 | 主题（关键词） | 涉及论文 (编号) |
|------|----------------|----------------|
| **多目标跟踪 + 深度信息** | Depth‑informed MOT、DETR、QuadTrack、DanceTrack | 1 |
| **交互式 GUI 代理** | 大规模 GUI 数据、统一动作空间 | 2 |
| **3D Gaussian Splatting 及其扩展** | Smoke removal、EmbodiedAI、Neural‑MMGS、4D‑MoDe、4DGCPro、R‑Splatting、ProDyG、Neural‑MMGS、GeoSVR、Neural‑MMGS、Neural‑MMGS | 3、11、61、23、24、65、86 |
| **视觉‑语言模型（VLM）与大模型** | CLIP、SigLIP2、DINOv2/DINOv3、ViTP、SD‑VLM、ChartHal、Chart NOISe、LVLM、LLM‑VLM 组合、Head Attribution | 5、29、47、19、103、32、74、84、77 |
| **医学影像 / 多模态融合** | 脑肿瘤分割、EGJA、PD‑诊断、血管标注、肺栓塞、脑肿瘤 TTA、概念瓶颈 | 25、46、30、56、92、75、26 |
| **领域适应 / 零样本 / 测试时适应** | Universal DA、COLA、TTA、Self‑supervised Continual Pre‑training | 13、34、69 |
| **扩散模型的控制、可解释与安全** | CARINOX、Stable‑Video‑Driven Portraits、OmniInsert、I2VWM、StableGuard、ComposeMe、SmaRT、CARINOX、I2VWM、StableGuard、CARINOX、Mask‑free Video Insertion、StableGuard | 15、18、39、63、81、87 |
| **可解释/解释性分析** | Residual‑Replacement Model、LEAM、Head Attribution、Interpreting ViTs、Layer Embedding Activation Mapping、Attention‑Head attribution、LEAM | 7、14、32、8 |
| **轻量/高效模型** | YOLOv10‑nano、YOLOv5‑v11、CSDformer、Core‑Space LoRA merging、Mamba‑based SISMA、SISMA、SMA、SHE, etc. | 8、21、16、64、44 |
| **传感器融合 / GNSS / Radar‑Camera** | Diff‑GNSS、RCTDistill、Radar‑Camera 3D 检测 | 6、55 |
| **多任务/多模态学习** | MAESTRO、MAJORScore、Chat‑CBM、TS‑P²CL、Dual‑View Alignment, HP‑DVAL | 17、107、26、41、59 |
| **异常检测 / 工业 & 水下** | LWinNN、Underwater YOLO robustness、Industrial Anomaly Detection | 48、28、48 |
| **新基准/数据集** | PlantCLEF (2022‑2025)、VAND 3.0、ChartHall、Chart NOISe、InsertBench、Re‑BO、E‑Bench etc. | 35‑38、36、19、103、39、78 |

> **结论**：本日最活跃的技术交叉点是 **“3D Gaussian Splatting + 多模态（RGB/thermal/LiDAR）融合”** 与 **“视觉‑语言大模型的评估/改进 (尤其是 Hallucination 与跨模态对齐)”**，两者分别推动了 **沉浸式 AR/VR** 与 **通用 AI** 的前沿。  

---

## 2️⃣ 多目标跟踪（MOT）与深度信息的融合  

### 2.1 代表性工作：DepTR‑MOT（论文 1）  

- **核心贡献**：在传统 **Tracking‑By‑Detection**（TBD）框架中，仅使用 2D 边框和运动模型的方式在机器人环境的密集遮挡情形下容易失效。DepTR‑MOT 通过 **实例级深度标签监督** 与 **稠密深度图蒸馏**，在 **DETR** 检测器上直接输出 **实例级深度**，实现 **深度感知的轨迹细化**。  
- **技术亮点**  
  1. **Foundation‑model‑based soft depth supervision**：利用大模型（如 CLIP）生成软深度标签，对检测头的深度分支进行细化。  
  2. **Dense depth map distillation**：把全局稠密深度信息蒸馏到实例特征，保证全局深度一致性。  
- **实验**：在机器人专用 MOT 数据集 **QuadTrack**（HOTA = 27.59）以及公开的 **DanceTrack**（HOTA = 44.47）上取得显著提升；尤其在 **遮挡** 与 **近距离交互** 场景表现突出。  
- **意义**：展示了在缺少标注深度的 MOT 数据集上，**无需额外计算开销** 即可利用深度信息提升鲁棒性，为机器人感知提供了新思路。  

### 2.2 关联工作与趋势  

| 方法 | 侧重点 | 数据集 | 评价 |
|------|-------|--------|------|
| **UIPro**（2） | 大规模 GUI 交互，统一动作空间 | 20.6 M GUI 任务 | 展示了 **跨平台、多任务** 的通用 GUI 代理能力。 |
| **Diff‑GNSS**（6） | 基于 **条件扩散** 的伪距误差估计 | 实际城市 GNSS 数据 | 通过 **Mamba** 进行粗估，再用扩散细化，首个将扩散模型用于导航误差。 |
| **Depth‑from‑Defocus**（9） | 通过 **Diffusion posterior** 进行深度估计 | RGB+thermal 相机 | 解决了 **单帧 DFD** 中的先验不足问题，兼容不同相机配置。 |
| **CSDformer**（16） | **全 Spike‑Driven Transformer** 转换方法 | ImageNet / CIFAR‑10/100 | 通过 **NReLU** 替代 Softmax、时间分解实现 **7‑step** 超低延迟，训练成本下降 75%。 |

> **趋势**：**多模态信息（深度、热成像、伪距） + 大模型/扩散** 正逐步渗透至传统的 2D‑only 任务，形成 **“深度+概率推断”** 的新范式。

---

## 3️⃣ GUI 与交互式智能体  

### 3️⃣ UIPro（论文 2）  

- **目标**：构建能够 **感知并操作** 各类图形用户界面的 **通用代理**。  
- **创新点**  
  1. **20.6 M** 多平台、多任务 GUI 数据集，用于 **预训练**（提升 GUI 理解能力）。  
  2. **统一动作空间**：抽象出跨平台的 **统一操作集合**，解决了 **动作空间异构** 的难题。  
- **实验**：在多个公开 GUI 任务基准（包括多平台）上显著优于已有方法，证明 **大规模预训练 + 统一动作** 是提升交互能力的关键。  
- **应用**：可用于 **自动化软件测试、远程桌面机器人、无障碍辅助** 等场景。  

### 相关工作  

- **UIPro** 与 **Diff‑GNSS**、**DepTR‑MOT** 一样，体现了 **大规模预训练 + 任务特定微调** 的趋势，表明 **foundation model** 已开始渗透到光学感知之外的 **交互式推理**。  

---

## 4️⃣ 3D 重建、体积视频与 Gaussian Splatting 系列  

### 4.1 SmokeSeer（论文 3）  

- **任务**：从 **多视角视频** 中 **去除烟雾** 并完成 **3D 场景重建**。  
- **关键技术**  
  1. **热成像 + RGB** 双模态，利用热图像散射更弱的特性“透视”烟雾。  
  2. 基于 **3D Gaussian Splatting** 将两种模态信息融合，分离 **烟雾** 与 **非烟雾** 成分。  
- **成果**：在 **合成** 与 **真实**（RGB+热）烟雾数据集上，对 **不同密度、时变烟雾** 均能有效去除并恢复精细 Geometry。  

### 4.2 EmbodiedSplat（论文 11）  

- **目标**：利用 **移动设备（iPhone）** 捕获的场景，生成 **3D Gaussian Splatting** 重新建模，以实现 **Sim‑to‑Real** 政策微调。  
- **流程**：  
  - 使用 **GS** 重建高保真 Mesh（无需昂贵硬件） → 将 Mesh 导入 **Habitat‑Sim** → 在该环境中微调政策。  
- **实验**：在 **Image Navigation** 任务上，微调后成功率提升 **20% – 40%**，且 **simulation‑real correlation** 达 **0.87‑0.97**。  

### 4.3 Neural‑MMGS（论文 61）  

- **贡献**：把 **LiDAR** 与 **语义** 信息 **紧凑嵌入** 到每个 Gaussian 的 **learnable embedding** 中，避免传统做法的 **多参数冗余**。  
- **效果**：在 **Oxford Spires**、**KITTI‑360** 上实现更低存储且保留细节的多模态大规模重建。  

### 4.4 4D‑MoDe（论文 23） & 4DGCPro（论文 24）  

- **共同点**：针对 **动态体积视频** 的 **压缩与可编辑**，采用 **Motion‑Decoupled 4D Gaussian** 表示。  
- **4D‑MoDe**：  
  - **层次化** 分离 **静态背景** 与 **动态前景**，利用 **look‑ahead motion decomposition** 降低时间冗余。  
  - 引入 **dynamic Gaussian compensation** 与 **adaptive keyframe** 插入，显著降低码率（如 **11.4 KB/frame**）。  
- **4DGCPro**：  
  - **层次化** 4D Gaussian + **Motion‑aware adaptive grouping**，实现 **单比特流** 兼容 **渐进式（progressive）** 传输，支持 **移动端实时解码**。  

### 4.5 其他拓展  

| 编号 | 论文标题 | 关键技术 | 主要数据集/实验 | 价值 |
|------|----------|----------|----------------|------|
| 65 | **R‑Splatting** | 结合 **Underwater Image Restoration (UIR)** 与 **3DGS**，引入 **Uncertainty‑Aware Opacity Optimization** | Seathru‑NeRF、BlueCoral3D | 改善水下 3D 重建的光照/透明度一致性 |
| 86 | **GeoSVR** | 稀疏体素 + **Depth‑Uncertainty** 约束，生成高保真 **Surface** | 多种室内外场景 | 在几何精度上超过传统 **Gaussian** 方法 |
| 72 | **ProDyG** | 双流 **GS** + **SLAM**，在线分离 **静态/动态** 部分 | 无公开数据集（自建） | 为 **实时动态 SLAM** 提供高质量渲染与定位 |
| 43 | **Evict3R** | **训练‑free token eviction**，解决 **Streaming Visual Transformers** 的 KV‑memory 爆炸 | 7‑Scenes、Sintel、KITTI 等 | 大幅降低显存占用，几乎不牺牲精度 |

**整体趋势**：  
- **Gaussian Splatting** 已从 **静态渲染** 向 **多模态、编辑、流媒体、实时 SLAM** 迁移。  
- **压缩率 & 可编辑性**（Motion‑Decoupled、层次化、稀疏体素）成为当前研究热点。  

---

## 5️⃣ 视觉‑语言模型（VLM）与跨模态大模型的进展  

### 5.1 大模型评估与激活函数改进（论文 5）  

- 对 **CLIP、SigLIP2、DINOv2/DINOv3、Perception、ResNet** 五大 **pre‑trained backbone** 在 **No‑Reference Image Quality Assessment (NR‑IQA)** 上进行统一微调（仅 MLP 头）。  
- **发现**：  
  1. **SigLIP2** 在多数 IQA 基准上领先。  
  2. **Sigmoid** 激活优于 **ReLU / GELU**，尤其在 **跨域** 泛化时更稳健。  
- 提出 **Learnable Activation Selection**（每通道自适应选择非线性），在 **CLIVE、KADID10K、AG
