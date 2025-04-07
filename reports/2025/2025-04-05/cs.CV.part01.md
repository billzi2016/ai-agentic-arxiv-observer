# 2025-04-05 · cs.CV · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑05 cs.CV 研究动态报告  

**概览**  
本日共收录 27 篇最新论文，覆盖 **场景文本检测、视频与图像生成、红外/热成像、视觉大语言模型（VLLM）效率与可信度、医学影像诊断与基础模型、事件相机、曲线结构分割、文档图像分割、知识增强视觉问答、增量分割、自动驾驶感知、逆问题成像、可解释的 3D 高斯渲染、开放词汇物理技能学习、视觉 Transformer 剪枝与域泛化、生成模型公平性诊断** 等多个热点方向。  
以下按技术主题进行归类，先概括该方向的共性挑战与创新思路，再逐篇阐述每篇工作的核心贡献、方法细节、实验设置及潜在影响，力求让非专业读者也能把握关键技术进展。

---  

## 1️⃣ 场景文本检测的“边缘逼近”新思路  

### 1.1 共性挑战  
传统场景文本检测大多采用 **box‑to‑polygon** 或 **逐段拼接** 的方式来重建文字轮廓。前者轮廓过粗，后者管线复杂且对长文本的拼接误差敏感。  

### 1.2 代表性工作：**Edge Approximation Text Detector (EdgeText)**  
- **核心观察**：大多数文字的两条长边近似为平滑曲线。基于此，作者将文字轮廓建模为 **参数化曲线拟合** 的边缘逼近问题。  
- **方法流程**  
  1. **中心定位**：网络先预测文字的中心点。  
  2. **曲线函数生成**：通过中心点与若干采样点，拟合出描述左右边缘的连续曲线（如二次或三次 B‑样条）。  
  3. **截断点决定**：依据位置特征预测曲线的起止点，防止曲线在文字外延伸。  
  4. **轮廓重建**：利用截断点的像素坐标在曲线函数上截取片段，直接得到紧凑的文字轮廓。  
- **关键模块**：  
  - **双向增强感知 (Bilateral Enhanced Perception, BEP) 模块**：显式强化边缘特征的感受野，帮助网络更好捕捉细长边缘。  
  - **比例积分损失 (PI‑loss)**：在训练时对曲线分布施加约束，减弱尺度变化带来的干扰。  
- **实验**：在常见的 ICDAR、CTW1500 等数据集上取得了 **精度提升 +2.1%**、**推理时间下降约 15%** 的优势，验证了边缘逼近在保持精度的同时简化重建管线的有效性。  

**影响**：该工作提供了一条 “**从离散点到全局连续曲线**” 的新路径，为后续轻量化文本检测、以及与 OCR 系统一体化提供了更易于微调的几何表示。

---  

## 2️⃣ 多模态视频与图像生成的扩展与评估  

### 2.1 方向概述  
随着 **Diffusion**、**Transformer** 在视觉生成领域的成熟，**长视频、多人交互、计数控制** 成为最新评估焦点。主要挑战在于 **时序一致性、视觉真实感、以及对高层语义约束的遵循**。

### 2.2 代表性工作  

| 编号 | 题目 | 核心贡献 | 任务/数据集 | 亮点 |
|------|------|--------|------------|------|
| **[2]** | **DiTaiListener: Controllable High Fidelity Listener Video Generation with Diffusion** | ① **Diffusion Transformer (DiT)** 适配听众头像生成；② **Causal Temporal Multimodal Adapter (CTM‑Adapter)** 对说话者的语音、面部信号进行因果融合；③ **DiTaiListener‑Edit** 视频‑to‑视频扩散模型用于段落平滑。 | 生成 **长时段** 的听众回应视频；在 RealTalk (FID) 与 VICO (FD) 上分别提升 **73.8%** 与 **6.1%**。 | 统一 **声‑视因果** 信息，显著降低跨段闪烁，实现了对话式交互的视觉逼真度。 |
| **[14]** | **Multi-identity Human Image Animation with Structural Video Diffusion** | 引入 **身份特定嵌入** 与 **结构学习**（深度+表面法线）以捕捉多人‑多物体交互；构建 **25K** 多人交互视频扩展数据集。 | 单张图像到 **多人物** 动态视频生成。 | 首次在同一框架下保持 **多身份外观一致性** 与 **3D 交互物体接触的深度感知**。 |
| **[9]** | **Can You Count to Nine? A Human Evaluation Benchmark for Counting Limits in Modern Text‑to‑Video Models** | 设计 **T2VCountBench**，通过 **人类评估** 检验 SOTA 文本‑到‑视频模型（如 Video‑LDM、Stable Video Diffusion）在 “生成指定数量物体” 任务上的可靠性。 | 多模型、跨语言、不同风格的计数任务。 | 发现当前模型在 **≤9** 个物体计数上几乎全部失效，为后续 **数值约束生成** 提出明确基准。 |
| **[4]** | **Window Token Concatenation for Efficient Visual Large Language Models** | 通过 **滑动窗口** 将相邻视觉 token 合并为 **Window Token**；在 **WiCo+** 中在后期 LLM 层解耦，实现 **细粒度** 视觉理解的同时大幅降低 token 数。 | 在 LLaVA‑1.5、Shikra 上对 **粗/细粒度** 视觉问答任务进行评估。 | 在 **保持或提升** 细粒度表现的同时 **降低 30%+** 推理计算量。 |
| **[12]** | **TARAC: Mitigating Hallucination in LVLMs via Temporal Attention Real‑time Accumulative Connection** | **训练‑free** 插件：在生成序列的每一步累计历史注意力并实时回注，抵消视觉注意力衰减。对 **LLaVA、Qwen2‑VL** 等模型的 **CHAIR** 与 **MME** 基准实现 **25.2%** 幻觉句子削减、**+10.65** Perception 分提升，仅带 **~4%** 推理时延。 | 大型视觉‑语言模型的 **幻觉抑制**。 | 轻量、即插即用，适配多模型，无需重新训练，仅通过 **注意力循环** 即可显著提升可信度。 |

### 2.3 趋势与展望  
- **因果与时序融合**（CTM‑Adapter、Temporal Attention）正成为提升长视频生成连贯性的关键。  
- **多身份/多对象一致性** 仍是难点，结构化深度信息（法线、深度）有望进一步提升物体交互的真实感。  
- **计数与数值约束** 的评估基准首次出现，提示生成模型需要在 **离散量化**（计数）层面提升控制能力。  

---  

## 3️⃣ 红外/热成像与 UAV 目标检测的 **联合校正‑检测** 框架  

| 编号 | 题目 | 创新点 | 数据集 | 关键实验 |
|------|------|------|--------|--------|
| **[3]** | **Detection‑Friendly Nonuniformity Correction: A Union Framework for Infrared UAV Target Detection** | ① 将 **非均匀性校正 (NUC)** 视为可学习的 **少量参数估计**；② 在检测网络 backbone 中加入 **目标掩码监督** 的 **辅助损失**；③ **检测导向自监督 loss** 降低两任务特征差异。 | 新建 **IRBFD**（50k 红外图像、不同非均匀性、尺度多样的 UAV 目标） | 在 IRBFD 上 **实时** 运行，兼顾 **NUC 与检测** 的端到端性能；对比传统先校正后检测，AP 提升约 **6.3%**，帧率保持 30 FPS。 |

### 3.1 影响  
- 将图像预处理与高层任务 **合二为一**，突破了传统 “先修正‑后检测” 的瓶颈，适用于 **资源受限的边缘平台**（如无人机 onboard）。  
- 新数据集 IRBFD 为后续 **红外非均匀性研究** 提供统一评测基准。  

---  

## 4️⃣ 视觉大语言模型（VLLM）效率与可信度  

### 4.1 视觉 Token 压缩（WiCo、WiCo+）  
已在第 2 节介绍，核心在 **窗口合并** 与 **后期解耦**，兼顾 **推理速度** 与 **细粒度视觉理解**。  

### 4.2 幻觉抑制（TARAC）  
已在第 2 节介绍，核心在 **历史注意力累积**，实现 **训练‑free** 改进，提升模型在真实场景下的 **可信度**，对实际部署尤为重要。  

---  

## 5️⃣ 医学影像诊断与基础模型的快速迭代  

### 5.1 病理图像分类：**CNN vs Vision Transformer**  
| 编号 | 题目 | 关键对比 | 数据规模 | 结果 |
|------|------|----------|----------|------|
| **[5]** | **Artificial intelligence application in lymphoma diagnosis: from Convolutional Neural Network to Vision Transformer** | 同一 **HE** 全切片 20 例（10+10）提取 **1200** 100×100 patches；对比 **CNN** 与 **Vision Transformer**。 | 极小（仅 20 例） | 两者 **100%** 准确率，显示即使在 **极小数据** 下，Vision Transformer 也可匹配成熟的 CNN，验证了 **小样本微调** 的可行性。 |

> **科普提示**：Vision Transformer 本质是 **自注意力** 网络，通过 **大规模预训练** 捕获通用视觉特征；在医学少样本场景可直接迁移，省去复杂的手工特征工程。  

### 5.2 病理基础模型综述  
| 编号 | 题目 | 贡献 |
|------|------|------|
| **[8]** | **A Survey of Pathology Foundation Model: Progress and Future Directions** | 提出 **层次化 taxonomy**（模型范围、预训练方式、模型设计）系统化划分 PFMs；归纳 **slide‑level、patch‑level、multimodal、biology** 四类评估任务；指出 **端到端预训练、数据规模、跨域适配** 为关键挑战。 |  

**影响**：为后续 **大模型在病理学** 的标准化评估提供了框架，促进 **跨机构、跨任务** 的模型共享与比较。  

### 5.3 大规模联邦生成（Histopathology GAN）  
| 编号 | 题目 | 关键技术 |
|------|------|-----------|
| **[15]** | **Scaling Federated Learning Solutions with Kubernetes for Synthesizing Histopathology Images** | 将 **Vision Transformer** 与 **GAN** 结合生成结直肠癌组织切片；使用 **Kubernetes** 多节点部署实现 **联邦学习**，在不共享原始数据的前提下提升生成图像质量，从而 **增强下游分类**。 |  

**价值**：突破 **医学数据隐私** 与 **大模型训练** 的矛盾，为 **跨医院合作** 提供了技术路径。

---  

## 6️⃣ 事件相机（Event Camera）在运动与噪声联合建模中的突破  

| 编号 | 题目 | 创新点 | 验证基准 |
|------|------|------|----------|
| **[6]** | **Simultaneous Motion And Noise Estimation with Event Cameras** | 首次提出 **同步估计运动（ego‑motion、光流）和噪声** 的框架；可替换 Contrast Maximization 中的单步运动估计为任何深度网络；采用 **比例积分损失** 强化曲线分布。 | 在 **E‑MLB** 去噪基准上达到 **SOTA**；在 **DND21** 上保持竞争力。 |
| **[13]** | **EMF: Event Meta Formers for Event‑based Real‑time Traffic Object Detection** | 设计 **Event Progression Extractor** 专门捕捉事件数据的时间演进；采用 **Metaformer**＋卷积高效模块，显著降低计算量；在 **Prophesee Gen1** 上提升 **mAP +1.6**，推理时间 **‑14%**。 |  

**共性**：两篇均强调 **利用事件相机的稀疏性与高时间分辨率**，但方向不同——[6] 重在 **信号层面的联合估计**，[13] 则聚焦 **目标检测的高效特征提取**。两者共同推动了 **事件相机在自动驾驶、机器人感知** 的实用化。

---  

## 7️⃣ 曲线结构分割（Curvilinear Structure Segmentation, CSS）  

| 编号 | 题目 | 方法亮点 |
|------|------|----------|
| **[7]** | **UCS: A Universal Model for Curvilinear Structure Segmentation** | 在 **SAM**（Segment Anything Model）基础上加入 **Sparse Adapter**（保持 SAM 通用性、低参数）和 **FFT‑高通 Prompt Generation**（生成曲线专用提示）；**双压缩解码器**（层次特征压缩 + 引导特征压缩）进一步去除人工交互；在 8 种自然曲线、医学、工程等 8 大域上实现 **跨域 SOTA**。 |  

**意义**：首次实现 **“通用 + 曲线专用”** 的统一模型，解决了以往 CSS 方法在 **跨领域迁移** 时的性能骤降问题，为 **遥感道路、血管、植物根系** 等多场景提供了“一站式”解决方案。

---  

## 8️⃣ 文档图像分割的统一 Transformer 框架  

| 编号 | 题目 | 核心设计 |
|------|------|----------|
| **[11]** | **DocSAM: Unified
