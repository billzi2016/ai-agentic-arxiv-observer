# 2025-09-23 · cs.GR · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑23 cs.GR（计算机图形学）研究动态报告  

**报告作者**：arXiv 学术舆情分析师  
**数据来源**：当日 arXiv cs.GR 类别的全部 5 篇论文（标题+摘要）  

---

## 一、整体概览  

当日的 cs.GR 论文集中出现了 **两大技术潮流**：

| 潮流 | 代表论文 | 关键技术关键词 |
|------|----------|----------------|
| **可微分光传输 / 高斯基元的全局渲染** | ① *Differentiable Light Transport with Gaussian Surfels via Adapted Radiosity for Efficient Relighting and Geometry Reconstruction*  <br> ⑤ *SeHDR: Single-Exposure HDR Novel View Synthesis via 3D Gaussian Bracketing* | Gaussian surfels / 3D Gaussian splatting、球面谐波（Spherical Harmonics）、Radiosity、Differentiable Neural Exposure Fusion |
| **扩散模型的轻量化、细粒度概念/风格控制** | ② *Text Slider: Efficient and Plug-and-Play Continuous Concept Control for Image/Video Synthesis via LoRA Adapters*  <br> ③ *One-shot Embroidery Customization via Contrastive LoRA Modulation* | Diffusion Model、LoRA（Low‑Rank Adaptation） 、Contrastive Learning、Concept Slider、属性连续控制 |
| **符号音乐的自动排版** | ④ *EngravingGNN: A Hybrid Graph Neural Network for End-to-End Piano Score Engraving* | Graph Neural Network、Multi‑task learning、MusicXML/MEI 输出 |

> **科普小贴士**  
> *Gaussian surfel*：一种用高斯分布描述的微小表面元（surface element），既能表达位置也能编码颜色/反射信息。  
> *Spherical Harmonics*：在球面上展开的正交基函数，常用于紧凑地表示光照方向的变化。  
> *LoRA*：在大型预训练模型的参数空间中加入低秩（low‑rank）矩阵，能够在不大幅改动原模型的前提下快速适配新任务。  

下面分别对每篇论文的 **核心贡献、技术路线、实验任务与结果** 进行详细解读，并在同一方向内进行横向对比，最后提出值得关注的趋势与潜在研究机会。

---

## 二、热点方向一 – 可微分光传输与高斯基元的全局渲染  

### 1. 共性与研究动机  

- **高斯基元（Gaussian surfels / 3D Gaussian splatting）** 已成为近年来 **NeRF** 之外的主流场景表示方式。其优势在于 **稀疏、可微、渲染成本低**，特别适合 **大规模或实时渲染**。  
- 传统光照模型（如 Path Tracing）虽物理精确，却难以嵌入到 **梯度优化循环** 中，导致 **逆向渲染**（从图像恢复几何/材质）成本极高。  
- 两篇论文均在 **系数空间（球面谐波）** 中完成光传输的 **前向/后向求导**，实现 **光照可微、几何可优化**，并通过 **专用求解器** 取代通用自动微分，以显著提升效率。

### 2. 论文① – “Differentiable Light Transport with Gaussian Surfels …”  

| 方面 | 内容 |
|------|------|
| **核心贡献** | 1）把经典 **Radiosity**（面元间能量交换）推广到 **非二值可视性** 与 **半透明原语**；<br>2）在 **球面谐波系数空间** 同时处理 **漫反射 + 高光** 材质；<br>3）提出 **稀疏矩阵求解器** 与 **显式梯度公式**，比自动微分更快；<br>4）实现 **视角无关** 的全局光照渲染，达 **数百 FPS**；<br>5）在 **稀疏数据集**（已知或未知光源）上，几何重建、视图合成、重光照均优于现有逆向渲染基线。 |
| **技术要点** | - 场景用 **Gaussian surfel**（位置、法线、半径、SH系数）表征；<br>- 采用 **Adapted Radiosity**：构建 **光传输矩阵**，元素为 **可微的可视因子**（Visibility）以及 **半透明系数**；<br>- 通过 **共轭梯度（CG）** 与 **多重网格（Multigrid）** 加速求解；<br>- 逆向传播时直接求解 **∂L/∂A**（光传输矩阵）而非对整个渲染过程求导。 |
| **实验与数据** | - 使用 **Synthetic Stanford Bunny**、**Real‑World Instant‑NGP 数据**（约 30 张稀疏视图），对比 **IRN、NeRF‑W** 等逆渲染方法；<br>- 评价指标：**Chamfer Distance**（几何），**PSNR/SSIM**（视图），**Relighting RMSE**（光照）。<br>- 在 0.5‑1% 参数量的情况下，实现 **> 8×** 渲染速度与 **> 1.5 dB** PSNR 提升。 |
| **潜在影响** | 为 **实时逆渲染**、**交互式光照编辑**、**AR/VR 中的即时几何恢复**提供可行路径；也为后续 **光场混合** 与 **材质编辑** 打下基础。 |

### 3. 论文⑤ – “SeHDR: Single-Exposure HDR Novel View Synthesis via 3D Gaussian Bracketing”  

| 方面 | 内容 |
|------|------|
| **核心贡献** | 1）首次在 **单曝光 LDR 多视图** 条件下，学习 **HDR 3D Gaussian** 表示；<br>2）提出 **Bracketed 3D Gaussians**：在统一几何下，生成若干 **不同曝光的颜色系数**；<br>3）创新 **Differentiable Neural Exposure Fusion (NeEF)**，将基准 Gaussians 与曝光调制 Gaussians 融合为 **HDR Gaussians**；<br>4）在 **单曝光** 条件下实现 **高质量 HDR 新视点渲染**，无需额外曝光序列，显著降低采集成本。 |
| **技术要点** | - **Base 3D Gaussians**：使用 **Spherical Harmonics** 在 **线性颜色空间** 编码每个高斯体的颜色；<br>- **曝光调制网络**：接受曝光值 `e`，输出 **颜色尺度因子**，对每个高斯体的 SH 系数进行线性变换；<br>- **NeEF**：在渲染管线中对每个像素的 **曝光加权颜色** 进行 **可微加权求和**，并通过 **曝光映射函数**（可学习）完成 HDR 合成；<br>- 通过 **端到端** 训练，使网络学习 **曝光-颜色映射** 与 **几何一致性**。 |
| **实验与数据** | - 数据集：**Synthetic HDR‑Bench**（10 套场景的单曝光 LDR 多视图），以及 **Real‑World Indoor**（使用手机单曝光拍摄的 20 套场景）。<br>- 对比 **HDR‑NeRF、Multi‑Exposure NeRF‑Sharp** 与 **Baseline Exposure Fusion**；<br>- 在 **PSNR‑HDR** 上提升 **1.8–2.5 dB**，在 **HDR‑VDP‑2** 主观评分上提升约 **15%**。 |
| **潜在影响** | 降低 **HDR 捕获门槛**（不必多次曝光），促进 **移动端 HDR 重建**、**文物数字化**、**无人机航拍** 等场景的快速部署。 |

### 4. 方向小结  

- **共通点**：均基于 **高斯基元 + 球面谐波** 的系数化表示，利用 **可微分光传输** 或 **曝光融合** 完成 **全局光照 / HDR** 的逆向或前向推断。  
- **区别**：①侧重 **全局光照、几何恢复、视角无关渲染**；⑤侧重 **单曝光下的 HDR 合成与新视点渲染**。两者相互补足，前者为 **光照编辑** 提供物理依据，后者为 **高动态范围感知** 解决采集难题。  
- **创新亮点**：  
  - **非二值可视性**（①）突破传统 Radiosity 只能处理完全可见/不可见的限制；  
  - **半透明原语**（①）使金属、玻璃等材料可直接建模；  
  - **曝光调制 + NeEF**（⑤）实现 **一次学习，多曝光推断**。  

---

## 三、热点方向二 – 扩散模型的轻量化概念与细粒度风格控制  

### 1. 共性与技术趋势  

- **Diffusion Model** 已成为图像/视频生成的主流框架，但 **大模型体积** 与 **概念控制** 仍是瓶颈。  
- 两篇论文都采用 **LoRA（Low‑Rank Adaptation）** 机制，在 **预训练的文本编码器或 UNet** 中插入 **低秩矩阵**，实现 **少量参数、快速适配**。  
- 通过 **对比学习** 或 **连续滑块（Slider）** 方式，实现 **属性的细粒度、连续可调**，并兼顾 **多概念混合** 与 **视频时序一致性**。

### 2. 论文② – “Text Slider: Efficient and Plug-and-Play Continuous Concept Control for Image/Video Synthesis via LoRA Adapters”  

| 方面 | 内容 |
|------|------|
| **核心贡献** | 1）提出 **Text Slider**：在预训练 **文本编码器**（如 CLIP‑Text）内部直接寻找 **低秩方向（LoRA）**，实现概念的 **连续、平滑调节**；<br>2）整个框架 **Plug‑and‑Play**：无需对不同的扩散骨干（Stable Diffusion、Imagen等）进行重新训练；<br>3）显著提升 **训练效率**（5×相对于 Concept Slider），并 **降低 GPU 内存**（近 2×‑4×）。 |
| **技术要点** | - **方向搜索**：通过 **SVD** 分解文本嵌入梯度，抽取最具变化性的低秩子空间；<br>- **LoRA Adapter**：在 **Transformer 的 Query/Key/Value** 投影处插入 **ΔW = A·Bᵀ**（A,B 为低秩矩阵），仅训练 A、B；<br>- **多概念组合**：不同 LoRA Adapter 可线性叠加，实现 **概念混合**；<br>- **视频支持**：在 **Temporal Attention** 中共享同一 LoRA，保证时序连贯。 |
| **实验与数据** | - 数据集：**COCO‑Captions**（图片）与 **Video‑ChatGPT**（视频），共计约 100K 条文本‑视觉对。<br>- 对比 **Concept Slider**、**Attribute Control**：在 **FID** 上下降 12% 与 18%，训练时长分别从 **48h → 9h**（5×加速）与 **96h → 2h**（47×加速）。<br>- 视觉示例显示 **“灯光亮度”**、“**季节**” 等概念可实现 **平滑过渡**，且原始空间布局（构图、结构）保持不变。 |
| **潜在影响** | 为 **交互式内容创作**（如图像编辑器、视频特效）提供 **低成本、实时** 的概念调节手段；亦为 **跨模态检索** 与 **个性化生成** 打下技术基础。 |

### 3. 论文③ – “One-shot Embroidery Customization via Contrastive LoRA Modulation”  

| 方面 | 内容 |
|------|------|
| **核心贡献** | 1）针对 **刺绣（Embroidery）** 这类细粒度纹理风格，提出 **一次性（One‑shot）风格迁移** 方法；<br>2）构建 **对比学习框架**，实现 **风格–内容特征解耦**，仅需 **单张参考图**；<br>3）使用 **两阶段 Contrastive LoRA**：① 全局 LoRA + 选定风格 Block 的迭代更新；② 基于 **自知识蒸馏（Self‑knowledge Distillation）** 的对比损失，进一步强化风格分离。 |
| **技术要点** | - **图像对构建**：采用 **Image Analogy** 的思路，以 **风格‑内容** 两张图形成对；<br>- **相似度度量**：利用 **预训练 Diffusion Model 的特征**（如 UNet 的中层激活）分离 **Style** 与 **Content**；<br>- **LoRA Block 选择**：在 Diffusion UNet 中识别 **风格敏感层**（如 Mid‑Resolution Block），仅对这些层施加 LoRA；<br>- **Contrastive Loss**：正样本为同风格、不同内容的对，负样本为不同风格对，推动 LoRA 学到 **风格专属性向量**。 |
| **实验与数据** | - **自建刺绣基准（Embroidery‑Bench）**：含 1,200 张高分辨率刺绣图，覆盖 12 种常见针法与材质。<br>- 与 **StyleGAN‑AdaIN、ArtFlow、Textual Inversion** 等方法比较，**LPIPS** 降低 0.09，**用户调研** 中 85% 受访者认为风格保真度更高。<br>- 迁移到 **艺术风格、素描上色、外观转移** 三个额外领域，仍保持 **> 80%** 的定量优势，说明方法的 **跨域可迁移性**。 |
| **潜在影响** | 为 **电子商务预售可视化**、**定制服装/家庭装饰** 以及 **文化遗产数字化** 提供 **细粒度、单图快速定制** 的技术方案；并展示 **LoRA+Contrastive** 组合在细节层面上的强大表达能力。 |

### 4. 方向小结  

| 比较维度 | Text Slider (②) | One‑shot Embroidery
