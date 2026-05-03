# 2026-04-30 · cs.GR · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑30 cs.GR（计算机图形学）研究动态报告  

> **报告编写原则**  
> - 仅依据摘要中的信息撰写，绝不捏造。  
> - 所有模型、数据集、方法名均保留英文原文。  
> - 采用层次化结构，先概括热点方向，再逐篇展开，并在同类方向内先归纳共性，后点出差异与亮点。  
> - 兼顾科研工作者与非专业读者的理解需求，加入适度科普解释。  

---

## 一、热点方向概览  

| 热点方向 | 代表技术 | 关键创新点 | 典型论文 |
|----------|----------|------------|----------|
| **1️⃣ Diffusion‑驱动的几何/渲染生成** | Diffusion 模型、LoRA 微调、Video‑Diffusion‑Relighting | 将生成式扩散模型从 2D‑图像迁移到 3D 网格、全身人物渲染等更高维任务；通过后处理解耦渲染与几何建模，提升可扩展性与表达力。| SQuadGen、D‑Rex |
| **2️⃣ Gaussian Splatting 与物理驱动合成** | 3D Gaussian Splatting、曲线引导的高斯核、体积燃烧模拟、减法合成 | 以连续的高斯基元代替离散多边形，实现细腻的笔触/火焰表现；结合物理仿真或语义规划，使“效果合成”从手工调参走向自动化。| SandSim、FieryGS |
| **3️⃣ 经典几何算法的鲁棒高效改进** | 线段剪裁、凸凹判定、四边形构造 | 通过将剪裁边界与待裁线段均视为线段，利用四边形的凸凹性直接判断相交，从而避免冗余的交点计算，提升实时性能。| Line Segment Clipping |
| **4️⃣ 多模态/语言模型辅助的物理推理** | 大语言模型（LLM）驱动的材质/物理推断 | 将自然语言理解能力注入图形管线，自动获取材料属性、燃烧参数等，使得在真实场景中添装特效的门槛更低。| FieryGS（内部模块） |

> **科普小结**  
> - **Diffusion 模型**是一类通过逐步噪声去除学习数据分布的生成网络，近年来在图像生成中表现卓越，现正向 3D 建模、光照迁移等更复杂任务拓展。  
> - **Gaussian Splatting**是一种把点云转化为稀疏高斯分布进行体渲染的技术，能够在保持极高细节的同时实现实时渲染。  
> - **LoRA（Low‑Rank Adaptation）**是一种轻量化微调手段，能在保持大模型原有知识的前提下，仅用少量参数适配新任务。  

---

## 二、代表性工作详述  

### 1️⃣ SQuadGen：用 Chart Distance Fields 生成简洁四边形布局  

**研究动机**  
- 3D 扫描、重建或 AI 生成的模型往往只得到三角网格，缺少对后期编辑友好的 **simple quad mesh**（规则四边形网格）。  
- 传统四边形重网格（quad‑remeshing）算法生成的布局往往包含不规则环路，导致艺术家需大量手动清理。  

**核心贡献**  
| 项目 | 内容 |
|------|------|
| **连续表面表示** | 引入 **Chart Distance Fields (CDF)**：在每个局部参数化图表上定义到图表边界的距离场。CDF 将离散的网格连通性映射到连续的标量场，使得神经网络能够对四边形布局进行梯度学习。 |
| **大规模数据集** | 设计 **robust quad‑recovery pipeline**：从公开的 3D 资源库（如 ShapeNet、ModelNet）自动恢复高质量四边形布局，并依据 **loop‑aware simplicity metrics**（环路简洁度）筛选。构建了首个规模化 “simple‑quad” 数据集。 |
| **扩散生成框架** | 基于 **diffusion model**（类似 DDPM）在 CDF 空间进行条件采样，直接生成符合简洁度指标的四边形布局。 |
| **实验表现** | 在多种输入（扫描模型、AI 生成模型、手绘粗体）上，SQuadGen 的布局在 **环路数量、四边形均匀性、艺术家后处理时间** 上显著优于现有方法。 |

**技术亮点解释**  
- **CDF 对离散网格的平滑化**：传统上，网格的拓扑（哪两个顶点相连）是离散的，神经网络难以直接学习。CDF 把每条局部坐标曲线映射为一个实值函数，网络只需要预测这些连续值，再通过阈值化恢复四边形。  
- **Loop‑aware 简洁度**：引入四边形环路的 **长度** 与 **数量** 组合指标，确保生成的布局既不产生过多细碎环，也不会出现大块不规则网格。  

---

### 2️⃣ SandSim：曲线引导的 Gaussian Splatting 用于沙画过程重建  

**研究动机**  
- **沙画**是一种“过程艺术”，画面是随颗粒堆积逐步出现的。仅有单幅图像时，要逆向推断出每一步的笔触与光照衰减极具挑战。  
- 现有 **stroke‑based optimization** 与 **diffusion‑based video synthesis** 往往忽略笔触的连续几何结构，导致生成的过程缺乏时间连贯性。  

**核心贡献**  
| 项目 | 内容 |
|------|------|
| **曲线引导的高斯表示** | 将每根笔触建模为 **anisotropic Gaussian primitives** 沿连续曲线轨迹排布。Gaussian 核的 **软边缘** 能自然表现沙粒的模糊轮廓。 |
| **减法合成 (subtractive compositing)** | 采用 **light attenuation** 模型：每次“撒沙”后对已有像素进行光强扣除，模拟真实沙子堆叠导致的阴影加深。 |
| **语义驱动的绘制顺序规划** | 引入 **semantic‑guided planning module**：先对输入图像进行语义分割，确定场景层次（前景‑背景、颜色块），再推断笔触的绘制顺序，使重建过程符合直观的艺术流程。 |
| **与物理沙子模拟的耦合** | 通过可插拔的 **physics‑based simulator**，用户可以在重建后继续交互式编辑（如改变风向、加减沙子），验证模型的可逆性。 |
| **实验结果** | 与最新的 stroke‑optimization 与 diffusion‑video 方法比较，SandSim 在 **temporal coherence**、**perceptual fidelity**（用户主观评分）以及 **绘制顺序合理性** 上均取得显著提升。 |

**技术亮点解释**  
- **Gaussian Splatting** 本质是把离散笔触离散化为一系列高斯分布，具有可微分特性，便于在优化过程中同时求解几何（曲线）与外观（颜色、透明度）。  
- **减法合成** 与光的 **Beer‑Lambert law** 类似：光强随介质厚度指数衰减，此处用来逼真再现沙子覆盖后的亮度下降。  

---

### 3️⃣ Line Segment Clipping using Quadrilateral Concavity and Convexity  

**研究动机**  
- 经典的 **Cohen‑Sutherland、Liang‑Barsi​ky、Nicholl‑Lee‑Nicholl** 等裁剪算法在处理**虚假交点**（即在实际不相交的情况下仍产生交点）时需多次除法运算，导致实时渲染管线中的性能瓶颈。  

**核心贡献**  
| 项目 | 内容 |
|------|------|
| **四边形构造** | 将裁剪窗口的两端点与待裁剪线段的两端点组合成 **Quadrilateral**。 |
| **凸凹性判定** | 若该四边形为 **concave**，则可直接判定线段完全在裁剪窗口外，不必进一步交点计算；若为 **convex**，则必然相交，随后只需一次交点求解。 |
| **“test & intersect”** 逻辑** | 先通过几何凸凹性进行快速筛选（test），再在必要时执行一次交点计算（intersect），省去不必要的除法和分支。 |
| **性能验证** | 在随机生成的大量线段集合上，实验表明相较于 Nicholl‑Lee‑Nicholl、Liang‑Barsi​ky、Cohen‑Sutherland 和 Skala 算法，**执行时间**平均降低 15%–30%。 |

**技术亮点解释**  
- **凸凹性快速判定** 只需检查四条边的叉积符号，无需除法，适合 SIMD / GPU 向量化实现。  
- 该方法的 **统一性**（同一函数可处理任意位置的线段）简化了图形库的接口设计。  

---

### 4️⃣ D‑Rex：Diffusion Rendering for Relightable Expressive Avatars  

**研究动机**  
- 现有 **可重光（relightable）全身头像** 依赖 **显式的 3D intrinsic decomposition**（分解出 albedo、normal、roughness 等），并用 **analytic reflectance models** 进行光照推算。  
- 这种紧耦合导致两大问题：① **几何注册困难**（需要高精度扫描）；② **表情/动作的光照表现受限**（难以同时保持面部细节与全身光照一致）。  

**核心贡献**  
| 项目 | 内容 |
|------|------|
| **光照解耦** | 将 **relighting** 视为 **image‑space后处理**：从 **flat‑lit、albedo‑like** 渲染（即白光下的纯色渲染）到目标 HDR 光照的 **learned translation**。 |
| **基于视频扩散模型** | 采用 **pre‑trained video diffusion relighting model**（在大规模视频光照数据上预训练），并使用 **LoRA**（Low‑Rank Adaptation）在 **light‑stage** 捕获的配对平光／光照帧上微调。 |
| **兼容任意白光头像系统** | 只需在现有的 **expressive full‑body avatar framework**（如 neural‑body、vposer 等）上渲染白光图像，无需改动模型，即可接入 D‑Rex。 |
| **实验表现** | 在多视角、长时序的真实捕捉数据上，D‑Rex 能保持 **temporal consistency**、**view consistency**，并在 **facial detail preservation**、**lighting realism** 两项指标上 surpass 传统基于物理渲染的可重光基线。 |

**技术亮点解释**  
- **LoRA 微调** 只改变模型的少量低秩矩阵，能够在保持原始视频扩散模型强大光照生成能力的同时，快速适配特定人物的光照特性。  
- **Flat‑lit 驱动帧** 可视为“一张没有阴影、仅含颜色信息的皮肤图”，极大简化了后端 avatar 网络的训练目标，使得光照迁移完全在 **2D‑Image** 层面完成。  

---

### 5️⃣ FieryGS：In‑the‑Wild Fire Synthesis with Physics‑Integrated Gaussian Splatting  

**研究动机**  
- 传统 **CFD（Computational Fluid Dynamics）** 与图形渲染管线能够生成逼真的火焰，但需要 **手工搭建几何、调参**，难以直接在真实拍摄的 3D 场景（如 3DGS 重建场景）上添置火灾特效。  
- 近期 **3D Gaussian Splatting (3DGS)** 在**真实场景高保真重建**方面取得突破，却缺少物理燃烧的根基。  

**核心贡献**  
| 项目 | 内容 |
|------|------|
| **多模态 LLM‑驱动的材质推理** | 通过 **large‑language‑model (LLM)** 对场景文本描述或材质标签进行推理，自动获取 **combustible material properties**（燃点、热释放率等），实现 **semantic‑to‑physics** 的桥接。 |
| **高效体积燃烧模拟** | 开发 **efficient volumetric combustion simulation**，在 3DGS 的稀疏体素空间内实时求解 **燃料‑氧气反应方程**，得到燃烧体积密度、温度场等。 |
| **统一渲染器** | 将 **fire rendering** 与 3DGS 的 **radiance‑splatting** 融合，统一处理 **flame、smoke、surface carbonization** 三大视觉要素，保证视觉一致性。 |
| **细粒度可控参数** | 用户可通过界面调节 **fire intensity、airflow direction、ignition location** 等物理参数，系统自动在燃烧模拟与渲染中保持一致。 |
| **实验评估** | 在室内外多场景（如厨房、森林、城市街道）进行对比，FieryGS 在 **visual realism**、**physical fidelity**（温度分布、燃料消耗曲线）以及 **parameter controllability** 上均优于传统 CFD+渲染、以及仅基于 3DGS 的无物理约束方法。 |

**技术亮点解释**  
- **LLM + 物理**：利用语言模型对场景描述的理解，自动生成对应的燃烧物理参数，大幅降低了专业知识的进入门槛。  
- **体积燃烧在 3DGS 中的实现**：把 3DGS 的高斯核视作 **体素的软占据函数**，在此基础上对每个核分配燃烧状态（未燃、燃烧、残炭），从而实现 **粒子级别的火焰演化**。  

---

## 三、同类方向深度对比  

### （1）Diffusion‑驱动的几何/渲染生成  
| 维度 | SQuadGen | D‑Rex |
|------|----------|-------|
| **目标任务** | 生成 **simple quad layout**（网格拓扑） | **Relightable full‑body avatar**（图像光照迁移） |
| **输入形式** | 3D 形状（点云、三角网） | Flat‑lit 渲染帧
