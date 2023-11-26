# 2023-11-25 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑25 计算机视觉（cs.CV）研究动态报告  
**来源：arXiv（共 43 篇论文）**  

---

## 1. 本日热点方向概览  

| 方向 | 关键技术/思路 | 涉及篇目（序号） |
|------|--------------|-------------------|
| **3D 点云与异常检测 / 点云预训练** | 3D‑异常合成、Self‑supervised mask‑reconstruction、Diffusion‑guided点云生成 | 1、15 |
| **扩散模型（Diffusion）在图像/视频/跨模态的全链路应用** | 残差噪声引入、编辑噪声、风格噪声、目标引导、跨模态注意力、零样式迁移 | 3、9、12、14、26、35、39 |
| **持续学习（Continual / Unsupervised Continual）** | 类别级梯度投影、码本量化、显式/隐式记忆、重放机制、对比学习 | 5、7、8、31 |
| **大模型评估、适配与多模态视频理解** | 自动化视频问答基准、跨模态适配网络、统一指令式生成、2D Prompt 学习 | 6、28、41、22 |
| **医学影像分析与配准** | 自监督解剖嵌入、全局/局部特征蒸馏、混合特征、统一解剖嵌入、全切片分割 | 13、19、33、16、20、34 |
| **视频轨迹预测与多模态行为预测** | 目标‑导向 diffusion、树形采样、跨模态对齐 | 10、17 |
| **弱监督/自监督与噪声引导的任务** | 多尺度音视频对齐、弱监督音视频分割、对比学习去偏差 | 29、18、24 |
| **可解释性、偏差与公平性** | 子空间扰动 + 遮挡、利用 diffusion 生成公平评估数据集 | 23、32 |
| **数据合成与标注自动化** | 3D 异常合成、自动合成 CPR、SSBD+、NCL‑SM、低延迟微CT 预览 | 1、42、27、34、25 |
| **新型网络结构与调优策略** | 视觉 Adapter、坐标感知调制、基于图的对比学习、平衡损失 | 21、20、4、11、15、44 (无) |

> **整体趋势**：  
> 1. **Diffusion 在几乎所有视觉子任务中成为“统一生成/编辑/推理引擎”。** 不仅用于传统图像恢复，还被用于风格迁移、字幕编辑、轨迹预测、视频生成，甚至在医学配准中提供语义嵌入。  
> 2. **自监督/无监督的预训练规模化**（点云、医学图像、跨模态）正逐步抹平数据标注瓶颈。  
> 3. **持续学习的粒度细化**：从任务层面下沉到“每类”梯度投影或码本多样性，引入显式记忆池或图结构，对抗遗忘的性能提升显著。  
> 4. **大模型评估体系化**：AutoEval‑Video、Mug‑STAN、GPT4Video 等针对 **开放式、跨时空、跨模态** 能力提供自动化评估/零样本适配基准。  
> 5. **公平性与可解释性被赋予生成式手段**：利用 diffusion 生成受控噪声或对抗遮挡，构建更可靠的偏差度量与解释工具。  

下面对每一篇论文进行 **核心贡献、方法要点、实验场景** 的逐条说明，随后在每个大方向中进行共性总结与亮点对比。

---

## 2. 代表性工作细分

### 2.1 3D 点云异常检测 & 点云预训练  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 数据集 & 实验 |
|------|------|----------|----------|---------------|
| **1** | *Towards Scalable 3D Anomaly Detection and Localization…* | ① 发布 **Anomaly‑ShapeNet**（1600 条点云，40 类）用于大规模 3D 异常合成；② 提出 **Iterative Mask Reconstruction Network (IMRNet)**，自监督掩码重建 + geometry‑aware down‑sampling；③ 在 Anomaly‑ShapeNet 上 I‑AUC 66.1%，Real3D‑AD 上 72.5%。 | - 通过几何感知采样保留潜在异常局部；- 多轮掩码‑重建迭代实现异常定位；- 只依赖自监督，无需真实异常标注。 | Anomaly‑ShapeNet（新建）+ Real3D‑AD（真实工业） |
| **15** | *Point Cloud Pre‑training with Diffusion Models* | 首次将 **Diffusion** 用于点云 **条件生成** 作为预训练任务；在 S3DIS、ScanObjectNN 等下游任务上分别提升 2.4%（分类）和 70.0% mIoU（分割）。 | - 条件点‑to‑point 生成器接受 backbone 的特征作为条件；- **Recurrent Uniform Sampling** 使模型在不同噪声水平下均衡学习；- 可直接迁移到任意点云 backbone。 | S3DIS、ScanObjectNN、ModelNet40 等 |


**共性与差异**  
*共性*：两篇均采用 **自监督 / 生成式** 任务弥补标注匮乏，均通过 **噪声恢复**（mask 重建或 Diffusion）迫使网络学习几何细粒度特征。  
*差异*：IMRNet 侧重 **异常定位**（掩码‑重建后对比），而 PointDif 侧重 **通用特征提取**（点云‑to‑点云条件生成），前者在 **工业检测** 场景，后者在 **通用下游**（分类/分割/检测）均有收益。  

**值得关注的趋势**：  
- 将 **synthetic anomaly synthesis** 与 **self‑supervised mask reconstruction** 结合，可极大降低 3D 缺陷检测的标注成本。  
- Diffusion 预训练已从 2D 图像迁移到 3D 点云，未来有望成为点云大模型的标准前置任务。  

---

### 2.2 扩散模型的多模态与编辑应用  

| 编号 | 题目 | 关键创新 | 实验表现 |
|------|------|----------|----------|
| **3** | *Resfusion* | 在 **DDPM** 前向过程加入 **残差噪声 (resnoise)**，直接从 **噪声‑退化图像** 开始逆向生成，显著降低采样步数（5 步） | ISTD / LOL / Raindrop 数据集均达到竞争水平 |
| **9** | *DECap* | 将 **显式字幕编辑** 重构为 **diffusion 去噪**，创新 **edit‑based noising** 与 **一步式 edit/词生成**，提升跨域泛化 | 在多领域 Caption Editing 基准上显著优于前沿 | 
| **12** | *FreePIH* | **Training‑free** PIH：利用 **Diffusion 逆过程的最后几步** 作为 **风格插值器**，并用 **多尺度特征** 保持内容一致性 | 在 COCO / LAION‑5B 上超越全监督基线 |
| **26** | *InstaStyle* | 发现 **stylized 图像的逆向噪声** 本身携带风格信息；通过 **DDIM inversion** 抽取 “style noise”，并用 **可学习的 style token** 对文本进行调优 | 对单张参考图像即可生成高保真风格图 |
| **35** | *Stable Video Diffusion* | 系统化 **三阶段** 训练（Text‑to‑Image → Video Pre‑train → High‑quality Finetune），并提出 **大规模视频数据筛选/字幕生成** 流程；实现 **高分辨率、实时** 文本到视频生成 | 与封闭商业系统相当，且提供强动感表征支持下游任务 |
| **39** | *$Z^{*}$ (Z‑STAR)* | 用 **双路径 diffusion** 分别编码内容/风格；提出 **Cross‑Attention Rearrangement** 解决内容被风格覆盖的失真 | 零样式迁移效果显著，保持内容结构 |
| **10** | *GDTS* | **Goal‑guided diffusion** + **Tree‑sampling**：先估计终点 (goal) 再进行 **两阶段树形采样**，实现 **多模态行人轨迹** 预测的实时推断（≈ 实时） | 在公开轨迹数据集 (ETH, UCY) 达到 SOTA 级别 |
| **14** | *OpenNet* | 在 **Open‑world 目标检测** 中加入 **Balanced Loss**（改进 CE）和 **gradient reshaping** 的 **inductive layer**，实现 **少样本增量学习** 与 **未知类识别** | CODA 数据集上显著优于 Existing 方法 |

**共性**  
- **把噪声视为信息载体**：Resfusion 用残差噪声、FreePIH 用逆过程尾噪、InstaStyle 用风格噪声、DECap 用编辑噪声，均把原本的“噪声”转化为 **可控的语义/风格信号**。  
- **减少采样步数或一次性预测**：Resfusion、DECap、GDTS 均通过 **结构化采样策略**（残差、树形、一步式）实现 **5‑10 步** 的高效推断，突破传统 DDPM 上千步的瓶颈。  
- **跨模态融合**：Mug‑STAN（后文）与 GDTS、Stable Video Diffusion 均强调 **空间‑时间或文本‑视觉的对齐**，说明 diffusion 已成为跨模态统一建模的核心工具。

**亮点对比**  
- **Resfusion** 与 **FreePIH** 关注“**从低质量到高质量**”的逆向过程，前者用于 **图像修复**，后者用于 **风格和内容的同步**。  
- **DECap** 与 **Z‑STAR** 均针对 **文字层面的编辑**，但 DECap 将 **edit 操作显式化**（KEEP/DELETE），Z‑STAR 则在 **attention 级别** 重排，实现更细粒度的内容保留。  
- **GDTS** 通过 **目标驱动** 的 Goal‑Guided Diffusion 在 **时序预测** 上取得实用速度，展示 diffusion 在**非图像**生成任务（轨迹）可行性。  

**趋势**：  
1. **Diffusion 作为可解释编辑/风格隐空间的桥梁**，未来可能统一图像、视频、文本的编辑框架。  
2. **高效采样技术（残差、树形、一次性预测）** 正在快速成熟，为真实时延业务（自动驾驶、AR）提供可用性。  

---

### 2.3 持续学习（Continual / Unsupervised Continual）  

| 编号 | 题目 | 创新点 | 实验对象 |
|------|------|--------|----------|
| **5** | *Class Gradient Projection For Continual Learning* | 将 **梯度子空间** 从 **任务层** 细化到 **类别层**；提出 **Base Refining (BR)** 合并相似类；加入 **对比学习** 处理未知任务 | CIFAR‑100（+2.0%） |
| **7** | *Continual Referring Expression Comprehension via Dual Modular Memorization* | 首次提出 **CREC** 场景；设计 **Dual Modular Memorization (DMM)**：Implicit‑Memory（参数正则）+ Explicit‑Memory（样本池） | RefCOCO / RefCOCO+ / RefCOCOg（拆分为序列任务） |
| **8** | *CUCL: Codebook for Unsupervised Continual Learning* | 引入 **Product Quantization + Cross‑Quantized Contrastive Loss** 增强特征多样性；基于码本的 **Rehearsal** 机制 | CIFAR‑100 / TinyImageNet / MiniImageNet（无标签） |
| **31** | *Unbalancedness in Neural Monge Maps Improves Unpaired Domain Translation* | 将 **Unbalanced OT** 融入 **Neural Monge Map** 估计，提升图像跨域翻译鲁棒性；在 **OT‑FM** 与 **UOT‑FM** 对比实验 | 多任务图像翻译（单细胞、生物医学等） |

**共性**  
- **记忆机制**（显式缓冲、码本、梯度基类）是解决 **灾难性遗忘** 的核心手段。  
- **细粒度（类）或分布（Unbalanced OT）** 的建模提升了 **跨任务兼容性**。  

**亮点**  
- **CGP** 把投影约束下沉到每类梯度子空间，显著降低类间干扰；相比传统任务投影，更符合真实多类别流式学习场景。  
- **CUCL** 通过 **量化多样性** 直接在 **无标签** 环境下提升特征辨别度，打开 **无监督持续学习** 的新局面。  
- **DMM** 为语言指令（REC）添加 **双记忆**，在 **自然语言 + 视觉** 流式学习中表现突出，提示记忆模块在多模态 CL 中同样关键。  

**趋势**：  
- **从任务→类→样本级别的递进细化** 正成为 CL 研究的主流；  
- **无监督或弱监督的码本/量化技术** 为 **标注稀缺** 场景提供了实用路径。  

---

### 2.4 大模型评估、适配与多模态视频理解  

| 编号 | 题目 | 贡献概述 | 关键技术 |
|------|------|----------|----------|
| **6** | *AutoEval‑Video* | 构建 **9 维能力 + 40 主题** 的开放式 Video QA 基准；采用 **LLM‑驱动的实例级评价规则**（GPT‑4）实现 **≈97% 自动评估准确
