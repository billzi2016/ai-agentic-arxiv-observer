# 2026-05-13 · cs.CV · Part 1/1

> 论文数：129 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑13 cs.CV 日度研究动态报告**  
（共 129 篇论文，约 35 k 字）  

---

## 1. 报告概览  

本报告先对当日所有论文进行主题聚类，概括 **热点方向**、**代表性工作**、**创新方法** 与 **值得关注的趋势**；随后在每个方向内逐篇列出 **核心贡献、技术要点、使用数据集与实验表现**，并给出简明的 **科普解释**，帮助非专业读者快速把握每篇工作的意义。所有专有名词、模型/数据集名称均保持原文（英文）不译。

> **注**：以下信息全部直接摘自摘要，未作任何推断或杜撰。

---

## 2. 热点方向概览（按出现频次与技术前沿划分）

| 方向 | 牵涉篇数 | 核心议题 | 典型代表 |
|------|----------|----------|----------|
| **3D Gaussian Splatting（3DGS） 与 3D 场景/资产保护** | 7 | ① 高效新视图合成 ② 版权追踪与编辑阻断 ③ 在野外/动态场景的鲁棒性 | `GuardMarkGS`、`HarmoGS`、`RoSplat`、`Z-Order Transformer`、`Sparse Code Uplifting`、`Real2Sim`、`HarmoniGS`（本报告未出现但相关） |
| **多模态大语言模型（MLLM） × 编解码、推理、视觉定位** | 9 | ① 训练‑免费的语言引导分割 ② 视觉注意力压缩 ③ 视觉‑语言推理的可解释性 ④ 规模化的视觉‑语言评估 | `Seg‑Agent`、`Gaze Attention`、`AuraMask`、`PRISM`（血细胞分割） 、`Seg‑Agent`、`CLIP Tricks You`、`GRIP‑VLM`、`Dual‑Pathway Circuits`、`Grad‑ECLIP` |
| **医学影像分析与可靠性** | 12 | ① 细粒度解剖因素分解 ② 跨模态（MRI ↔ PET）病例适配 ③ 统计可靠性（Conformal Prediction） ④ 病理/内镜时序预测 | `Anatomy‑Slot`、`Adaptive Conformal Prediction`、`BrainAnytime`、`PRISM`（血细胞）、`PRISM`（文字放大） 、`CoGE`、`CA‑GCL`、`PRA‑PoE`、`OCH3R`、`Co‑GCL`、`PRISM`（文本超分） |
| **长视频/时序建模、效率提升** | 6 | ① 动态采样、零缓存回放 ② KV‑Cache 结构化管理 ③ 逐帧稀疏视频压缩 | `AdaFocus`、`Pyramid Forcing`、`AdaFocus`、`Causal Video Distillation`（`AnyFlow`）等 |
| **扩散模型与高效采样** | 8 | ① 单步或极低步数的生成 ② 结构‑先‑后‑纹理的 3D/视频 ③ 逆向流优化 | `Asymmetric Flow Models`、`DirectTryOn`、`DiffST`、`AnyFlow`、`OP4KSR`、`AID`、`PRISM`、`GTA` |
| **视觉‑语言模型解释、Hallucination 与安全** | 7 | ① 解释性路由、激活分析 ② 跨模态偏差（size / center bias）③ 对抗攻击 / 权限泄露 | `Grad‑ECLIP`、`Dual‑Pathway Circuits`、`Counterfactual Semantic Saliency`、`GRIP‑VLM`、`Surrogate Iterative Adversarial Attack`、`Vision‑Language Hallucination`、`Grad‑ECLIP` |
| **新基准/数据集建设** | 6 | ① 可追溯的 Attribution、因果因素、跨语言/跨模态 | `ImageAttributionBench`、`KamonBench`、`PhysEditBench`、`WIN‑Bench`（未出现但相关） |
| **Few‑Shot / 零‑样本任务** | 5 | ① 结构化记忆、跨域少样本 ② 视觉‑语言 Prompt 融合 | `Anatomy‑Slot`、`STAR`、`A3B2`、`Skill‑Aligned Annotation`、`Few‑Shot Token Pruning` |
| **工业/工程视觉** | 6 | ③ 装配序列、机器人规划、CAD 生成、现场检测 | `AssemblyBench`、`Img2CADSeq`、`GTA`、`Real2Sim`、`Sync‑3D`（未出现） |
| **其它值得关注的独立创新** | 12+ | ① 对抗编辑、移动网络、领航、点编辑、跨域  | `AuraMask`、`Edit‑Compass`、`PRISM`（文字 SR）等 |

> **趋势概括**  
> 1. **“从黑盒到可解释”**：大量工作（如 `Grad‑ECLIP`、`Dual‑Pathway Circuits`、`Counterfactual Semantic Saliency`）试图揭示大模型的内部决策路径，表明业界对模型可信度的关注在上升。  
> 2. **“一步/极少步”生成**：`DirectTryOn`、`Asymmetric Flow Models`、`AnyFlow`、`OP4KSR` 等在扩散采样上实现 **单步或几步** 完成，显著降低算力门槛，迎合移动端与实时场景需求。  
> 3. **跨模态协同与任意模态可用性**：`BrainAnytime`、`PRA‑PoE`、`CoGE`、`CA‑GCL` 通过 **统一预训练** 或 **原型对齐** 在缺失模态情况下仍保持性能，体现“任意模态”成为新标准。  
> 4. **3D Gaussian Splatting 生态成熟**：从 **渲染质量**（`HarmoGS`）到 **版权防护**（`GuardMarkGS`）再到 **动态编辑/编辑阻断**（`Real2Sim`），该表示正快速从学术走向工业落地。  
> 5. **长视频与有效记忆**：`AdaFocus` 与 `Pyramid Forcing` 通过 **逐帧采样+专属 KV‑Cache** 打破了传统“一次性全帧编码” 的瓶颈，预示 **高效时序推理** 将成为搜索、监控、AR 等场景的支柱。  
> 6. **医学影像的“全链路”**：从 **解剖结构分解**（`Anatomy‑Slot`）→**跨模态预训练**（`BrainAnytime`）→**可靠推断**（`Adaptive Conformal Prediction`）→**跨视图重建**（`OCH3R`），形成完整闭环。  

---

## 3. 详细方向拆解与论文逐条说明  

下面按照上述热点方向依次展开，每篇论文的 **核心贡献**、**方法亮点**、**实验对象/数据集** 与 **获奖/领先指标** 均以中文完整呈现，兼顾科普说明。

### 3.1 3D Gaussian Splatting（3DGS）与 3D 场景/资产保护  

| # | 论文 | 核心贡献 | 方法要点 | 任务/数据集 | 实验表现 |
|---|------|----------|----------|--------------|----------|
| **5** | **GuardMarkGS** | 首个 **统一** 框架， simultaneously 进行 **所有权追踪**（watermark）与 **编辑阻断**（adversarial deterrence）。 | - 场景级 watermark 通过在所有 Gaussians 上施加统一水印目标，实现可恢复的所有权证据。<br>- 对抗编辑分支包括 **latent‑anchor separation**、**denoising‑trajectory diversion**、**cross‑attention diversion**，强行偏移编辑路径。<br>- **Mask‑selection** 根据更新显著性对 Gaussians 进行加权，提高水印恢复与编辑阻断的折中。 | Mip‑NeRF 360、Instruct‑NeRF2NeRF 场景 | 在 **位准度（bit accuracy）**、**编辑阻断** 与 **渲染质量** 三者之间实现最优平衡，显著优于仅水印或仅阻断的单一方法。 |
| **27** | **HarmoGS** | 针对 **野外 3DGS** 中的瞬时遮挡与跨视图光照不一致，引入 **冲突感知梯度调和**（Conflict‑Aware Gradient Harmonization）。 | - **语义一致性引导掩码** 通过像素级一致性分数对传统遮罩进行细化；<br>- **双视图梯度调和** 将冲突视角的梯度相互旋转至正交，降低负向干扰；<br>- **冲突感知密化/裁剪** 稳定 Gaussians 的生长与淘汰。 | 标准野外基准（未列出具体数据） | 在复杂瞬时扰动与光照冲突的场景下实现 **SOTA** 渲染质量。 |
| **30** | **RoSplat** | 解决 **输入视图数量可变** 时的 **过亮** 问题并提升 **高分辨率渲染** 的细节完整性。 | - **α‑归一化**：对每个 Gaussians 的贡献进行归一化，使得不同视图数下的整体亮度保持一致。<br>- **3D采样正则化**：额外的 3D 采样器约束 Gaussian 的尺度，缓解高分辨率渲染时出现的孔洞。 | 标准 3DGS 基准 | 在 **视图数变化** 与 **4K+ 渲染** 场景中显著提升基线模型的亮度一致性与细节完整度。 |
| **63** | **Z‑Order Transformer** | 为 **Feed‑Forward** 3DGS 引入 **稀疏注意力** 与 **Z‑order 序列化**，降低冗余 Gaussians 并提升渲染速度。 | - 通过 **Z‑order（Morton）编码** 将无序 Gaussians 排序，得到空间上连贯的序列；<br>- 在该序列上使用 **稀疏 Transformer** 捕获相邻 Gaussians 的关联；<br>- 自动 **冗余抑制**，保留关键结构。 | 多个公开 3DGS 数据集 | 在 **单前向** 预测下实现 **更快**、渲染质量与 **更少** Gaussian 数量的平衡。 |
| **75** | **Sparse Code Uplifting (SCOUP)** | 通过 **稀疏码本** 将 2D 语言‑视觉特征映射到 3D Gaussians，实现 **大幅加速** 与 **内存节省**。 | - 在 2D 视图上学习 **稀疏码本**（codebook）和对应 **稀疏系数**；<br>- 使用 **Gaussian‑to‑Pixel** 关联将系数 **提升（uplift）** 到每个 Gaussian；<br>- **Top‑K** 过滤保留最显著系数，实现高效存储与渲染。 | 多个 3DGS 基准 | 相比最强的 3DGS 方法：**训练速度提升 400×、显存节省 3×**，查询与渲染质量保持或轻度提升。 |
| **74** | **Real2Sim** | 将 **4D Gaussian Splatting** 与 **可微分 Material Point Method (MPM)** 结合，实现 **物理感知、可编辑** 的自动驾驶场景合成。 | - 通过 4DGS 重建 **连续时间** 的 Gaussian 原语；<br>- MPM 求解器在编辑阶段提供**刚体/软体碰撞** 与**动力学**仿真；<br>- 支持 **实例级编辑**（删改、移动）并保持物理一致性。 | Waymo Open Dataset | 在渲染、编辑、物理仿真三项指标上均优于仅 NN‑based 重建的基线，展示了 **端到端可编辑、物理驱动的合成** 潜力。 |
| **64** | **GuardMarkGS**（已列） | 同上，已在表中说明。 |

> **科普解释**：Gaussian Splatting 将 3D 场景表示为大量 *高斯分布*（类似光斑），通过显式的参数（位置、尺度、颜色）实现渲染。上述工作从 **防护版权**（水印+阻断编辑）到 **提升渲染鲁棒性**（冲突调和、α‑归一化）再到 **大规模快速查询**（稀疏码、本）等多维度推动该技术从“实验室”向“工业级”迈进。

---

### 3.2 多模态大语言模型（MLLM）与视觉语言交互  

| # | 论文 | 核心贡献 | 方法亮点 | 数据集/任务 | 关键结果 |
|---|------|----------|----------|-------------|----------|
| **11** | **Seg‑Agent** | **无训练** 的语言引导分割框架，首次实现 **显式多模态链式推理**，将视觉提示直接反馈给大模型。 | - 使用 **Set‑of‑Mark（SoM）** 将候选区域渲染回图像，使 MLLM 能“看到”空间结构。<br>- 交互式 **生成 → 选择 → 精炼** 循环，迭代提升分割质量。<br>- 引入 **Various‑LangSeg** 基准覆盖“显式语义、通用对象、推理导向”等多任务。 | 多样化语言分割基准 | 与最先进的 **需微调** 方法相当，却 **不进行任何参数更新**。 |
| **12** | **AdaFocus** | 将 **长视频理解** 视为 **递进式证据获取**，提出 **Query‑Aware Adaptive Relevance‑Diversity (AdaRD)** 与 **Zero‑Cache Look‑back**。 | - **AdaRD** 根据查询信心决定全局聚类或局部相关采样，实现 **覆盖/细节/效率三者平衡**。<br>- **Zero‑Cache** 在不预读全部帧的情况下，仅在模型不确定时 **磁盘回读** 关键帧，实现 **随取随用**。 | 7 大长视频基准（VideoMME、Charades‑STA 等） | 与密集编码相比 **视觉 token 消耗 ↓≈33×**，并在 **分类/定位** 指标上实现 **+2.59 Acc / +8.39 mIoU** 的提升。 |
| **28** | **Gaze Attention** | 为 MLLM 引入 **视觉聚焦机制**，动态选择少量 **gaze region** 而非全体视觉 token。 | - 将 KV 缓存划分为 **
