# 2026-05-12 · cs.CV · Part 1/1

> 论文数：166 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑12 计算机视觉（cs.CV）当日研究动态报告**  
（共 166 篇论文，基于标题 & 摘要撰写，严格保留所有专有名词、模型/数据集名称）

---

## Ⅰ. 关键热点方向概览

| 序号 | 方向 | 论文数量 | 主要研究问题 |
|------|------|----------|---------------|
| 1 | **Transformer/ViT‑驱动的 3D 重建与渲染** | 9 | 稀疏视角下的几何恢复、加速推理、低位宽部署、动态场景流式传输 |
| 2 | **Gaussian Splatting 与其衍生技术** | 13 | 稀疏视图补全、带宽自适应流式、卷积‑Splat 合成、稀疏 Dropout 稳定化、层次式压缩 |
| 3 | **多模态大模型（MLLM / VLM）在推理、生成、对齐上的创新** | 31 | 端到端演示生成、视觉‑语言‑动作（VLA）自适应、视觉‑语言推理去幻觉、语言‑驱动的图像恢复、跨模态记忆、视觉‑语言交互等 |
| 4 | **视觉‑语言模型对空间/几何推理的强化** | 12 | 空间推理数据合成（SpatialForge）、3D‑功能可供性记忆（AFFORDMEM）、视角‑条件空间推理（Spatial‑Forge）等 |
| 5 | **噪声标签学习与决策边界恢复** | 2 | 基于 Hamiltonian 动力学的主动边界恢复（HamBR） |
| 6 | **轨迹 / 运动预测（行为、手部、人体）** | 9 | 多体协同轨迹（JACoP、Encore、PoseBridge、World‑Action 交互模型、ScaleMoGen、Dynamic Human‑Object Interaction） |
| 7 | **视觉‑语言模型的鲁棒性、偏差校正与安全** | 8 | 位置偏置去除（Logit‑Attention Divergence）、视觉注意力结构判别幻觉（LaSCD）、视觉‑语言模型对抗检测（Mimetic Detector） |
| 8 **医学影像与专用视觉任务** | 10 | 糖尿病视网膜病变分类、4K 视频去雾、医学图像解析、肺部 CT 金属伪影抑制、心脏点追踪等 |
| 9 **高效推理（Token‑Merging、稀疏注意、压缩）** | 7 | DORA、LDDR、TCP‑SSM、OTT‑Vid、DORA、DORA、Sparse‑LLM 等 |
| 10 **生成模型（Diffusion / Flow‑Matching）在图像/视频恢复、HDR、图像层分解等** | 11 | Zero‑reference 照明退化恢复（ZeroIDIR）、单帧 HDR（Single‑Shot HDR Recovery）、Diffusion‑guided 颜色/结构控制（EPIC、STRIDE、RealDiffusion） |
| 11 **跨域/跨视角感知、地理/遥感、自动驾驶** | 9 | XWOD（极端天气目标检测）、CVGL（跨视角定位）、UAV‑Traffic 校准等 |
| 12 **基础模型体系结构创新（State‑Space、Mixture‑of‑Experts、Hybrid）** | 6 | TCP‑SSM、Radar‑Modulated SSM、M4‑SAM、Elastic Attention Cores、Elastic Cores、Mamba‑Panoptic |
| 13 **数据/标注效率（合成、伪标签、稀疏标注）** | 8 | Synthetic Fog（Clear2Fog）、Few‑Shot 合成数据（Few‑Shot Synthetic Data Generation）、PD‑4DGS（可带宽自适应 4D GS） |
| 14 **理论/方法论（噪声建模、优化、离线‑在线混合）** | 7 | ProxiMAP（PnP MAP改进）、OptDiff（Diffusion 反向优化）等 |

> **总体趋势**：  
> - **3D 重建 ⇢ Gaussian Splatting** 成为主流，聚焦于**稀疏视角、实时渲染、流式传输**；  
> - **多模态大模型** 进入“**端到端生成与交互**”阶段，研究重点转向**推理安全、视觉‑语言一致性、记忆机制**；  
> - **低位宽/FP8 量化、Sparse‑Linear‑Attention、Token‑Merging** 等硬件友好加速技术快速成熟；  
> - **噪声标签学习** 与 **主动决策边界恢复** 仍是提升大规模弱标注分类可靠性的关键；  
> - **跨域/跨视角**（天气、遥感、无人机）数据集与基准持续扩展，推动鲁棒感知的实际落地。

---

## Ⅱ. 代表性工作详细解读

### 1️⃣ Lite3R：Transformer‑Based 3D 重建的模型‑无关加速框架  

- **核心技术**：  
  - 用 **Sparse Linear Attention** 替代全局多视图注意，保持关键几何交互的同时显著降低 $O(N^2)$ 计算。  
  - **FP8‑aware QAT**（量化感知训练）结合 **Partial Attention Distillation**，只冻结大多数预训练参数，仅微调轻量线性投影层，实现低位宽部署。  
- **实验**：在 **VGGT** 与 **DA3‑Large** 两大 backbone 上，针对 **BlendedMVS** 与 **DTU64**，实现 **1.7‑2.0×** 延迟提升、**1.9‑2.4×** 内存压缩，重建质量基本不变。  
- **意义**：提供了 **算法‑系统协同** 的路径，为大规模 Transformer 3D 重建在移动端、嵌入式平台的落地奠定基石。

---

### 2️⃣ VidSplat：利用视频扩散先验驱动稀疏视角 Splatting  

- **难点**：少视角下的 3D 重建常出现 **未观测/遮挡区域缺失**。  
- **方案**：  
  1. **训练‑免费** 的 **stage‑wise denoising**，在每一步引导扩散方向朝向已渲染的 RGB 与 mask，确保生成的视图与底层几何一致。  
  2. **迭代采样相机轨迹**，在未观测区域合成新视图并以 **置信度加权** 的方式更新 Splatting 参数。  
- **表现**：单张图像或极少视角即可重建完整场景，显著优于传统 3DGS 在稀疏视图下的退化表现。  

---

### 3️⃣ PresentAgent‑2：面向查询‑驱动的全流程演示视频生成  

- **任务**：从开放式用户查询 → **研究检索 → 多模态资源聚合 → 脚本生成 → 视频合成**，涵盖 **单演讲、讨论、交互** 三种模式。  
- **创新**：  
  - **多模态检索**：自动抓取文本、图像、GIF、视频并进行 **演示友好** 过滤。  
  - **模式化脚本**：针对每种演示模式生成专属语言结构（如提问‑回答、互动 Q&A）。  
- **评估**：构建 **多模态演示基准**，分别评测 **内容质量、媒体关联度、动态媒体使用、对话自然度、交互基于证据的正确性**。  
- **影响**：首次系统化地把 **演示生成** 扩展到 **端到端视频**，为教育、企业培训等场景提供自动化解决方案。

---

### 4️⃣ 3D‑Belief：把“世界建模”重新定义为 3D 信念推断  

- **核心理念**：传统生成模型只关注“可视化的再现”，而 **Embodied Agents** 更需要 **对未观测空间的 belief**。  
- **关键能力**：  
  - **Scene Memory**（空间一致记忆）  
  - **Multi‑hypothesis belief sampling**（多假设采样）  
  - **Sequential belief updating**（随观测迭代更新）  
  - **Semantically guided unseen‑region prediction**（语义引导的未观测区域预测）  
- **实现**：基于 **3D‑Belief** 框架，直接在 3D 空间中生成 **可操作的 belief volume**，并在 **2D** 和 **3D** 想象质量以及 **导航任务** 中超越 SOTA。  

---

### 5️⃣ Dynamic Full‑body Motion Agent with Object Interaction  

- **问题**：现有 HOI 数据集大多只包含 **静态交互**，导致模型难以生成 **跑步携带桌子** 等长时序、动态交互。  
- **方法**：  
  1. **Planning Stage**：使用 **Human Motion Diffusion Model** 为 HOI 数据注入动态先验，生成对象轨迹。  
  2. **Execution Stage**：**Composer Network** 融合专门的 **动态人体** 与 **静态 HOI** 预训练控制器，实现时空级的动作拼接。  
- **优势**：保持 **高成功率**（相较于 InsActor、CLoSD）且 **训练代价显著降低**。  

---

### 6️⃣ HamBR：基于 Hamiltonian 动力学的主动决策边界恢复  

- **背景**：噪声标签导致 **决策边界塌陷**，使模型难以区分硬样本与噪声样本。  
- **贡献**：  
  - 引入 **Spherical Hamiltonian Monte Carlo** 在特征空间中主动探测 **模糊区域**，合成高质量 **虚假离群点**。  
  - 通过 **能量屏障** 强制真实样本向类中心聚拢，恢复 **锐利的决策边界**。  
- **实验**：在 CIFAR‑10/100、真实噪声基准上实现 SOTA，且显著提升 **OOD 检测** 与 **收敛效率**。  

---

### 7️⃣ JACoP：多体轨迹预测的 **Joint Alignment** 框架  

- **难点**：单体轨迹精准度已高，但在 **多体交互** 时常出现 **碰撞/违规**。  
- **技术**：  
  - **Anchor‑Based Agent‑Centric Profiler** 预筛选符合基本安全约束的轨迹。  
  - **MRF‑based Aligner** 将 **空间成本** 与 **社交成本** 形式化为 MRF 能量，进行 **联合采样**。  
- **结果**：在保持竞争精度的同时，大幅降低 **社交冲突** 与 **环境违规**。  

---

### 8️⃣ PD‑4DGS：面向带宽自适应的 **4D Gaussian Splatting** 进阶  

- **问题**：4DGS 生成的单一比特流需完整下载后才能渲染，导致 **移动端长时间黑屏**。  
- **方案**：  
  - **Hierarchical Deformation Decomposition (HDD)** 将 **静态 scaffold**、**全局变形**、**局部细化** 三层分离，可独立传输。  
  - 采用 **Gaussian‑entropy R‑D loss** 与 **Temporal Mask Consistency** 正则化，压缩基座层并抑制低码率闪烁。  
- **成效**：在 **Dycheck iPhone** 基准上 **>60%** 码率削减，首帧延迟从 **73–930 s** 降至 **≈1.7 s**（2 Mbps），实现真正的 **渐进式流式**。  

---

### 9️⃣ ZeroIDIR：**Zero‑Reference** 的照明退化图像恢复  

- **两阶段设计**：  
  1. **自适应 Gamma 校正**：空间‑可变曝光校正，配合 **Histogram‑guided illumination loss** 将校正后分布拉向自然光分布。  
  2. **Perturbed Consistency Diffusion**：把校正后图像视为 **噪声状态**，使用 **perturbed diffusion consistency loss** 保持生成轨迹与扰动状态的一致性。  
- **特点**：仅在 **低质量** 灯光退化图像上训练，无需配对干净图；在公开基准上接近监督方法，且对场景更具通用性。  

---

### 10️⃣ 3D‑CORE 与 **3D‑Belief**  

- **3D‑CORE**：作者为 **3D‑Belief** 设计的 **3D 想象基准**，包括 **Scene Memory**（2D 记忆）与 **3D 未观测想象**（对象/场景层面）。  
- **意义**：为 **embodied belief inference** 提供客观评测手段，推动此类模型从“视觉渲染”向“世界认知”转变。  

---

### 11️⃣ **Medical Image Parsing**（Beyond Masks）  

- **观点**：现有医学影像研究停留在 **像素级mask**，而临床报告包含 **实体‑属性‑关系** 的结构化信息。  
- **提出**：**Medical Image Parsing**——输出 **实体、属性、关系** 三元组，要求 **① 正确识别、② 可重建、③ 可预测**。  
- **审查**：对 11 个主流系统的审计发现，仅 **实体** 被较好解决，**属性、关系** 仍几乎为空。  
- **路线**：呼吁 **新训练信号** 与 **结构化输出** 的共同设计。  

---

### 12️⃣ **Instruct‑ICL**：指令驱动的灾后损毁评估  

- **任务**：在 **灾后视觉问答（VQA）** 中，以 **Chain‑of‑Thought**（CoT）方式提升 **多模态大语言模型** 的鲁棒性。  
- **方法**：  
  - 第一个 MLLM 生成 **任务指令**（CoT），第二个 MLLM 在回答阶段 **显式使用** 这些指令（可变程度的 **In‑Context Learning**）。  
- **实验**：在 **FloodNet** 数据集上，所有指令‑驱动方案均超越 **零样本** 基线，显示出 **结构化推理** 对灾后快速评估的价值。  

---

### 13️⃣ **Mixture of Frequency Experts (MoFE)** + MLLM‑Guided 图像恢复  

- **目标**：统一处理 **复合退化**（如噪声+模糊+压缩）并在 **频域** 上实现自适应专家选择。  
- **关键**：  
  - **MLLM‑derived features** 通过 **MGFB** 注入编码器‑解码器，产生 **退化感知表征**。  
  - **MoFE** 根据 **MLLM 带来的上下文线索** 动态加权不同 **频率专家**。  
  - **MLLM‑guided router** 通过 **relational alignment loss** 确保路由模式与退化嵌入空间的一致性。  
- **结果**：在 **CDD11** 等多退化基准上提升 **1.35 dB**，创下新 SOTA。  

---

### 14️⃣ **SpatialForge**：从 2D 网络图片大规模合成 3D 空间推理监督  

- **动机**：大规模 **VLM** 在 **深度排序、坐标定位** 上仍欠缺，现有空间监督受限于 **几千** 场景。  
- **管线**：  
  1. 将 **in‑the‑wild 2D 图像** 自动化生成 **depth / layout / viewpoint** 三类空间 QA 对。  
  2. 自动质量检验，构建 **SpatialForge‑10M**（10 M 对）数据集。  
- **实验**：在多个空间推理基准上，大幅提升 VLM 的 **深度排序、坐标定位** 能力，证明 **2D 规模 → 3D 推理** 的可行性。  

---

### 15️⃣ **Encore**：轨迹预测的“排练‑Encore”理念  

- **灵感**：心理学中的 **prefactual thoughts**（事前设想）与戏
