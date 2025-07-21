# 2025-07-20 · cs.CV · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑20 cs.CV 当日研究动态报告**  
（共 43 篇最新论文，全部基于标题+摘要信息编写，未作任何推断）

---

## 1. 本日热点方向概览

| 热点方向 | 涉及篇数 | 主要技术趋势 |
|----------|----------|--------------|
| **多模态大语言模型 / 基础模型在视觉任务中的驱动** | 10（1, 7, 8, 14, 27, 28, 31, 41, 42, 43） | - 用 LLM/MLLM 进行 **查询/指令重写**（LeAdQA、Grounding Degradations）<br>- 人类认知启发的 **特征提示**（HICOM、HiCroPL）<br>- 跨模态 **Prompt‑Learning** 与 **多任务辅助**（VideoPlan、HiCroPL）<br>- **零/少样本** 通过基础模型或图检索（Med‑GRIM、Rethinking Pan‑sharpening） |
| **Diffusion / 生成模型的加速与量化** | 5（4, 9, 12, 34, 36） | - 并行梯度蒸馏的 ODE 求解器 **EPD**（Distilling Parallel Gradients）<br>- **结构感知量化**（SegQuant）<br>- 通过 **条件扩散** 生成配套标注（Paired Image Generation）<br>- **训练‑Free** 迁移（OmniVTON）<br>- **姿态对齐 + ID 保持** 的视频扩散（StableAnimator++） |
| **稀疏/低重叠 3D 重建** | 4（5, 21, 26, 30） | - Transformer‑基 **稀疏图像 3D 重建**（DUSt3R/MASt3R/VGGT）<br>- **点云‑图像融合** 的轻量化 3D Gaussian Splatting（Stereo‑GS）<br>- **Decision‑PCR** 判别式注册器提升低重叠配准（Decision PCR）<br>- **FastSmoothSAM** 对 SAM 结果进行 B‑样条细化，提升边缘质量 |
| **医学/生物影像的专用创新** | 7（3, 11, 13, 22, 23, 34, 43） | - **信息互补下采样**（Hybrid Pooling Downsampling）提升分割细节<br>- **物理引导雾传输**（PHATNet）实现域适应去雾<br>- **稀疏深度 + 单图自监督**（Self‑Supervised Depth Completion）<br>- **鲁棒 Cryo‑EM 位姿估计**（3‑D CryoEM Pipeline）<br>- **概率注意力 MIL**（Probabilistic Smooth Attention）<br>- **多标签轻量化视频分类**（Polymorph）<br>- **零‑Shot医学 VQA**（Med‑GRIM） |
| **解释性、可解释性与公平性** | 5（2, 15, 19, 20, 33） | - **光谱提示 + SINK token**（FOCUS）实现 3D 关注图解释<br>- **不确定性‑Gaussian 边界**（Uncertainty‑aware DETR）<br>- **Tri‑modal 3D Grounding** 用 CLIP 统一 2D‑3D 融合（TriCLIP‑3D）<br>- **语义传输对齐**（SCT）提升多标签特征匹配<br>- **伦理‑导向偏差感知**（EBA‑AI）在水下增强中加入 CLIP‑驱动的公平性检测 |
| **大规模基准与数据集构建** | 8（10, 18, 31, 32, 35, 38, 39, 40） | - **金融图表**（FinChart‑Bench）<br>- **远程心率**（BeatFormer）跨数据集无标签训练<br>- **Video‑Thinking Test**（Video‑TT）评估视频 LLM 正确性/鲁棒性<br>- **OpenBreastUS** 神经算子波动方程基准<br>- **Pan‑Tiny / 多数据集全分辨率训练**<br>- **LASED** 大规模 UAV 场景 vPR 数据集 + 可旋转 CNN<br>- **BleedOrigin‑Bench** 与 **BleedOrigin‑Net** 用于内镜出血源定位<br>- **LoopDB** 为 LoopNet 提供的 SLAM 回环检测基准 |
| **轻量化、能效与嵌入式部署** | 6（6, 25, 30, 42, 45? actually 30, 34? but already counted, 41? anyway） | - **VPIP / GenLV** 统一低层视觉任务的大规模模型<br>- **Polymorph** LoRA 适配器按需激活实现能耗 40% 下降<br>- **FastSmoothSAM** 只用 B‑样条后处理保持实时<br>- **Event‑based多图** 结构保持稀疏性并实现 5× 加速<br>- **StableAnimator++** 通过可学习姿态对齐降低后处理成本 |
| **跨模态检索 / 开放集推广** | 3（24, 27, 28） | - **MICU** 用 Fine‑Coarse Masked InfoNCE + Jigsaw 解决开放集跨模态<br>- **HiCroPL** 层级跨模态 Prompt 解决模态孤立<br>- **RvTC** 通过语义提示提升回归任务 |

> **总体趋势**：  
> 1. **LLM/MLLM 作为“通用感知”与** **查询/指令生成器** 正在渗透到 VideoQA、视频恢复、深度恢复、医学 VQA 等多种视觉任务。  
> 2. **加速与量化仍是生成模型的关键瓶颈**，并行梯度蒸馏、结构感知量化、零目标提示等方法显著提升了采样速度或部署可行性。  
> 3. **稀疏、低重叠、低分辨率场景的 3D 重建** 正在从传统 SfM/MVS 向 Transformer、Gaussian Splatting、判别式注册转变。  
> 4. **大规模、任务专属性基准的快速涌现**（金融图表、脑部 Ultrasound、内镜出血、UAV vPR）为模型评估提供了更细粒度的真实性检验。  
> 5. **可解释性、可靠性与公平性** 在高维数据（HSI、医学影像）与生成模型（深度伪造检测、去雾）中得到系统化的技术支撑。  

---

## 2. 代表性工作细分

### 2.1 视频问答与时序推理  
**LeAdQA**（[1]）  
- **核心贡献**：利用大语言模型（LLM）对 *question‑option* 对进行因果消歧与时间聚焦的 **查询重写**，随后驱动 **细粒度时间定位**（temporal grounding）并通过 **自适应融合** 将视觉证据送入多模态 LLM（MLLM）生成答案。  
- **创新点**：① 先用 LLM 解决“因果模糊”→更精准的时间检索；② 只检索关键片段，避免全帧噪声；③ 计算效率保持在可接受范围。  
- **实验**：在 NExT‑QA、IntentQA、NExT‑GQA 上均取得 SOTA，尤其在需要复杂因果推理的子任务中提升显著。  

**Video‑Thinking Test（Video‑TT）**（[31]）  
- **核心贡献**：构建 1k 条 YouTube Shorts、每条 1 条开放式问答 + 4 条对抗问答，专门评估 **视频大语言模型的正确性与鲁棒性**。  
- **发现**：当前 Video‑LLM 与人类在整体正确率上差距显著，特别是对抗性自然语言问题的鲁棒性不足。  

### 2.2 多模态生成模型加速与量化  

| 方法 | 关键技术 | 主要实验 |
|------|----------|----------|
| **EPD (Ensemble Parallel Direction) ODE Solver**（[4]） | 多并行梯度评估 + 小规模可学习参数蒸馏；兼容现有 ODE 采样器 | CIFAR‑10 FID 4.47、FFHQ 7.97、ImageNet 8.17、LSUN‑Bedroom 8.26（5 NFE） |
| **SegQuant**（[9]） | **SegLinear**（图结构感知量化）+ **DualScale**（保持极性激活） | 适用于 Transformer 与非‑Transformer Diffusion，兼容主流部署工具 |
| **Paired Image Generation (PIG)**（[12]） | 为 **条件扩散模型** 训练额外 **diffusion guider**，实现 **图像‑掩码配对生成**（不需要外部条件） | 在 DBT 数据上提升分割模型的标注不足问题，生成的配对数据显著提升下游分割 mIoU |
| **OmniVTON**（[34]） | **训练‑Free** 通过 DDIM 逆向推理捕获结构、**服装先验生成** 与 **连续边界缝合** 实现跨域 VTON | 在多人物、多服装场景下达到 SOTA，无需任何训练数据 |
| **StableAnimator++**（[36]） | **可学习姿态对齐层**（SVD 引导） + **分布‑aware ID Adapter** + **HJB‑based face 优化** | 在人物动画基准上显著提升身份一致性与姿态匹配度 |

### 2.3 稀疏/低重叠 3D 重建  

| 论文 | 任务 | 方法亮点 |
|------|------|-----------|
| **DUSt3R / MASt3R / VGGT 评估**（[5]） | 稀疏航拍影像的 **姿态估计 + 稠密点云** | 采用 Transformer‑基 **稀疏立体**，在 <10 张低分辨率影像上相较 COLMAP 完整度提升 +50%；VGGT 在计算效率与相机姿态可靠性上领先。 |
| **Stereo‑GS**（[21]） | **3D Gaussian Splatting** 的 **姿态‑无关** 重建 | 通过**立体特征提取 + 全局注意力** 产生点‑高斯映射，显著降低对相机参数的依赖，提升鲁棒性。 |
| **Decision PCR**（[26]） | **低重叠点云注册的判别任务** | 构建基于 3DMatch 的数据集，训练 **深度分类器** 替代传统最大内点计数，配合 GeoTransformer 使召回率升至 86.97%。 |
| **FastSmoothSAM**（[30]） | SAM 输出的 **边缘平滑**（不直接 3D 重建，但属于对分割/重建结果的后处理） | 两轮 **B‑样条曲线拟合**，在保持实时性的同时提升边缘几何准确度。 |

### 2.4 统一低层视觉建模  

**VPIP / GenLV**（[6]）  
- **视觉任务 Prompt**：使用 **输入‑目标图像对作为视觉 Prompt**，通过 **Prompt Encoder + Interaction Module** 引导 backbone 完成 **恢复、增强、风格化、特征提取** 等 100+ 子任务。  
- **可扩展性**：在模型容量与任务数双向扩张实验中发现，**任务数的提升显著增强了对少数据任务的迁移**（few‑shot/zero‑shot）。  
- **结果**：在多任务基准上表现接近或超过专用模型，展示了统一低层视觉模型的可行性。

### 2.5 深度伪造检测（多面孔）  

**HICOM**（[7]）  
- 基于 **人类认知实验** 提炼四大判断线索：**场景‑运动一致性、面部外观兼容性、视线对齐、面‑体一致性**。  
- 将这些线索注入 **多模态检测框架**，并使用 **LLM 生成可解释性文本**。  
- 在多面孔深伪数据集上 **整体准确率提升 3.3%（内部）/5.8%（跨数据集）**，且解释性显著增强。

### 2.6 机器人动作帧预测  

**Light Future**（[8]）  
- 首次将 **InstructPix2Pix** 拓展至 **多模态未来帧预测**：输入单帧图像 + 文本指令，预测 10 s（100 帧）后机器人视角。  
- 与传统视频预测模型只需多帧输入不同，**只需单帧+指令即可**，实现显著的 **计算和显存节省**。  
- 在 **RoboTWin** 数据集上 SSIM/PSNR 均优于已有基线。

###
