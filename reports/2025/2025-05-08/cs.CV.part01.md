# 2025-05-08 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑08 计算机视觉（cs.CV）每日研究动态报告**  
*共 86 篇论文（第 1 部分）*  

---

## 1. 整体概览  

本日的 cs.CV 论文呈现出 **四大热点**：

| 热点 | 关键技术/概念 | 代表性工作 (篇号) |
|------|--------------|-------------------|
| **① 基础模型高效化与不确定性** | 混合‑精度后训练量化（PTQ）、自适应位宽分配、模型不确定性度量、扩散模型量化综述 | 1、3、28、42 |
| **② 多模态推理 & 大语言模型（LLM）** | 多模态大模型统一推理、空间/场景推理、视觉‑语言模型微调、可解释/可信交互 | 10、7、17、44、47 |
| **③ 医学影像的语义分离与合成** | 器官级 token 化、病理感知合成、跨模态伪标签、精细配准 | 5、16、12、13、22、24 |
| **④ 弱监督/零样本分割与 3D 场景感知** | 零样本语义分割、稀疏点/网格提示、3D 视觉定位、跨模态对齐 | 6、9、18、20、21、45、56、71 |

这些方向相互交叉：例如 **混合‑精度量化** 为 **大模型（如 SAM、Diffusion）** 的移动端部署提供可能；**多模态推理** 与 **医学语义分离** 共同推动 **跨模态大模型在临床** 场景的落地；而 **弱监督/零样本技术** 为 **资源受限的嵌入式/机器人系统**（如无人机、卫星、自动驾驶）提供了低标注成本的解决方案。

下面对每个热点进行 **详细拆解**，并依次**概括每篇论文的核心贡献、方法特点、实验任务与结果**，帮助非专业读者快速把握技术要点。

---

## 2. 热点① 基础模型高效化与不确定性  

### 2.1 代表性工作  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 | 关键结果 |
|------|------|----------|----------|-----------|----------|
| **1** | **Mix‑QSAM: Mixed‑Precision Quantization of the Segment Anything Model** | 首个面向 SAM 的 **混合‑精度后训练量化（PTQ）** 框架。 | - 层‑级重要性得分基于 KL 散度<br>- 跨层协同度量基于因果互信息，保持相邻层位宽相近<br>- 将位宽分配问题建模为 **整数二次规划 (IQP)** | 实例分割 & 目标检测（COCO、ADE20K 等） | 在 6‑bit/4‑bit 混合精度下，比传统 PTQ 提升 **20% AP**，同时保持计算效率 |
| **3** | **Learning from Loss Landscape: Generalizable Mixed‑Precision Quantization via Adaptive Sharpness‑Aware Gradient Aligning** | 提出 **在小数据集上搜索 MPQ 策略并直接迁移到大规模任务** 的方法，显著降低细粒度搜索成本。 | - Sharpness‑Aware Minimization (SAM) 用于提升策略泛化<br>- 隐式梯度方向对齐缓解多目标冲突<br>- 动态扰动半径加速收敛 | 在 CIFAR‑10 上搜索位宽，在 ImageNet 上直接 finetune | 同等精度下推理速度提升 **150%**，搜索成本仅为 ImageNet 的 **0.5%** |
| **28** | **UncertainSAM: Fast and Efficient Uncertainty Quantification of the Segment Anything Model** | 为 SAM 设计 **后置不确定性量化（UQ）** 方法 **USAM**，兼顾 **Aleatoric、Epistemic、Task** 三类不确定性。 | - 基于 **贝叶斯熵** 的理论推导<br>- 轻量化后置网络，无需改动 SAM 主干<br>- 可输出不确定性掩码用于提示、半监督等 | 多数据集评测（SA‑V、MOSE、ADE20K、DAVIS、COCO） | 在所有基准上 **预测可信度提升 10‑15%**，推理仅增 0.3 ms |
| **42** | **Diffusion Model Quantization: A Review** | 首次系统化 **扩散模型量化** 研究，全景梳理 **U‑Net** 与 **Diffusion Transformer (DiT)** 两大架构的量化难点与最新方案。 | - 归纳 3 类量化技术（统一量化、层级量化、混合量化）<br>- 对比 **误差传播** 与 **采样轨迹** 两种评估视角<br>- 给出 **开源基准** 与未来方向 | 综合量化基准（ImageNet、LSUN、COCO 等） | 报告显示 **4‑bit 量化后 PSNR 仍在 30 dB 以上**，可支撑边缘部署 |

### 2.2 关联与趋势  

1. **从单一位宽 → 混合‑精度**：Mix‑QSAM 与 Learning‑from‑Loss‑Landscape 共同证明 **层级位宽自适应** 能显著削减模型体积、功耗，同时保持或提升精度。  
2. **不确定性与量化同框**：UncertainSAM 把 **不确定性评估** 与 **模型压缩** 融合，为后续 **可信部署**（如医学、自动驾驶）提供评估手段。  
3. **量化研究向生成模型延伸**：Diffusion Model Quantization 综述显示，**扩散模型** 的量化已从视觉分类扩展到 **文本‑图像生成**、**超分辨率** 等任务，标志着生成 AI 正在进入资源受限设备（手机、边缘服务器）。  

> **科普说明**：  
- **PTQ** 是在模型已训练完毕后直接“压缩”权重的技术，不需要重新训练大规模数据，类似把高分辨率图片压缩成 JPEG，画质略损但文件大幅变小。  
- **混合‑精度** 意味着不同层使用不同的“位宽”（4‑bit、6‑bit…），像是为重要的细节层保留更高的颜色深度，而次要层采用更低的颜色深度，从而在整体文件大小与视觉质量之间取得最佳平衡。

---

## 3. 热点② 多模态推理 & 大语言模型（LLM）  

### 3.1 代表性工作  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评测 | 主要结论 |
|------|------|----------|----------|-----------|----------|
| **10** | **Perception, Reason, Think, and Plan: A Survey on Large Multimodal Reasoning Models** | 系统回顾 **LMRM**（Large Multimodal Reasoning Models）发展路径：从模块化感知 → 统一语言‑中心 推理 → 原生多模态大模型（N‑LMRMs）。 | - 提出 **四阶段路线图**（感知、对齐、统一推理、规划）<br>- 分析 **MCoT**、**多模态 RL** 等最新技术 | 综合文献、OpenAI O3/O4‑mini 实验 | 指出 **“agentic”** 推理（自我计划）是下一代模型的关键瓶颈 |
| **7** | **SpatialPrompting: Keyframe‑driven Zero‑Shot Spatial Reasoning with Off‑the‑Shelf Multimodal LLMs** | 用 **关键帧+相机位姿** 做提示，让 **通用多模态 LLM** 能在 **3D 空间推理** 中实现 **zero‑shot**。 | - 根据视图相似度、Mahalanobis 距离等挑选信息丰富的关键帧<br>- 将关键帧+位姿拼装成文本提示送入 LLM | 在 ScanQA、SQA3D 两大基准上 **state‑of‑the‑art** 零样本表现 | 证明 **无需 3D‑专用微调**，仅靠视觉‑语言模型即可完成复杂空间问答 |
| **17** | **CAG‑VLM: Fine‑Tuning of a Large‑Scale Model to Recognize Angiographic Images** | 第一次把 **开源视觉语言模型（VLM）** 通过 **LoRA** 微调用于 **冠脉血管造影（CAG）** 报告生成。 | - 双语（中/英）数据集 14 k 帧 + 报告对齐<br>- 采用 **ConvNeXt‑Base** 提取帧特征，随后 LoRA 调整 **PaliGemma2 / Gemma‑3 / ConceptCLIP** | 在 3 大公开数据集（FAF、Celeb‑DF、DFDC）上进行对比 | **Gemma‑3‑LoRA** 获得 **7%** 以上的跨数据集检测提升，医生评分最高 |
| **44** | **PADriver: Towards Personalized Autonomous Driving** | 将 **多模态大语言模型 (MLLM)** 与实时感知结合，实现 **个性化驾驶风格** 决策闭环。 | - 输入连续视频帧 + 用户文本偏好<br>- 通过 **危险等级估计 → 行动决策** 双层结构<br>- 构建 **PAD‑Highway** 基准（250 h、规则标注） | 在模拟环境中超越 SOTA 多项指标，展示 **多模态指令驱动的个性化交互** | 为 **“人‑车交互”** 的可解释性与安全性提供新思路 |
| **47** | **Mapping User Trust in Vision Language Models: Research Landscape, Challenges, and Prospects** | 首次从 **跨学科视角**（认知科学、交互设计）梳理 **VLM 可信度** 研究脉络。 | - 多维度 taxonomy：认知能力、协作模式、代理行为<br>- 结合用户工作坊访谈，提炼 **信任需求** | 综述 200+ 相关文献 | 为后续 **可解释/安全 VLM** 评估提供理论框架 |

### 3.2 关联与趋势  

| 趋势 | 说明 |
|------|------|
| **大模型的“即插即用”**：SpatialPrompting 与 PADriver 均展示 **不需要专属微调**，只要合适的 **提示工程**（prompt engineering）即可让通用多模态 LLM 完成 3D 推理或个性化决策。 |
| **医用视觉‑语言模型的快速落地**：CAG‑VLM 证明 **少量标注 + LoRA** 已足以让开源 VLM 达到临床辅助水平，推动 **AI‑辅助诊断** 的低成本部署。 |
| **从“感知‑推理”向“感知‑计划‑执行”**：Survey（10）明确提出 **规划（Planning）** 为新一代 LMRM 的关键能力，后续会有更多模型尝试在安全关键场景（如无人驾驶）中 **自我规划**。 |
| **可信度研究上升**：Mapping User Trust（47）指出 **用户信任** 成为 VLM 发展瓶颈，未来可能出现 **评估基准**（如信任分层、可解释度）和 **安全微调技术**（防止语言偏好主导）。 |

> **科普说明**：  
- **提示工程（Prompt Engineering）** 就像给 AI 发指令的“语言”。通过精心设计的文字 + 视觉信息，模型能够自动理解任务而无需额外训练。  
- **LoRA（Low‑Rank Adaptation）** 相当于在已训练好的大模型上“贴上一层薄膜”，只更新少量参数即可适配新任务，成本和风险都极低。

---

## 4. 热点③ 医学影像的语义分离与合成  

### 4.1 代表性工作  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 | 关键结果 |
|------|------|----------|----------|-----------|----------|
| **5** | **OWT: A Foundational Organ‑Wise Tokenization Framework for Medical Imaging** | 首创 **器官级 Token 化**，把一张 CT/MRI 拆成 **可解释的 token 组**（每组对应一个解剖结构）。 | - Token Group‑based Reconstruction (TGR) 训练范式<br>- 通过 **分组解码** 保证每个 token 只携带对应器官信息 | CT、MRI 多任务（重建、分割、肿瘤定位） | 在标准重建/分割基准上领先 **2‑4%**, 同时实现 **器官级检索、生成** 零额外训练 |
| **16** | **ViCTr: Vital Consistency Transfer for Pathology‑Aware Image Synthesis** | 两阶段 **路径学感知合成** 框架，实现 **肝硬化 MRI** 的高保真合成并可调节病变严重度。 | - 采用 **Rectified Flow + Tweedie‑corrected Diffusion**（1‑step采样）<br>- 通过 **EWC+LoRA** 保持解剖结构不变<br>- 疾病严重度由 **低秩适配** 控制 | BTCV、AMOS、Cirrh‑MRI600+ 数据 | MFID 下降 **
