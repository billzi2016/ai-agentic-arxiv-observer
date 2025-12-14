# 2025-12-11 · cs.GR · Part 1/1

> 论文数：2 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑11 cs.GR 每日研究动态报告  

**总览**：本日仅收录了两篇聚焦 **Gaussian Splatting**（高斯点云渲染）的论文。两篇工作在同一底层技术上提出了截然不同的创新路径：一篇侧重 **物理驱动的动态场景渲染**，另一篇则聚焦 **可编辑的可变形网格与属性映射**。它们共同体现了当前图形学研究的两大热点——“让渲染结果更贴合真实物理规律” 与 “让渲染资产更易编辑、复用”。以下从热点方向、核心贡献、技术细节、实验验证、潜在应用以及未来趋势四个层面展开阐述，力求让非专业读者也能把握本日研究的实质意义。

---

## 一、热点方向概览  

| 热点 | 研究动机 | 代表技术/关键词 |
|------|----------|----------------|
| **物理感知的动态渲染** | 动态场景（人物、流体、弹性体等）在视觉效果上需要遵守能量守恒、运动连续性等基本物理规律，否则会出现“漂浮”“抖动”等不自然现象。 | Hamiltonian Neural Networks、symplectic integration、能量守恒、Boltzmann equilibrium |
| **可编辑的高斯点渲染** | 传统 Gaussian Splatting 只在点层面进行优化，难以实现拓扑一致、跨对象编辑以及高质量纹理/位移图输出。 | Deformable template mesh、gradient diffusion、2D/3D alternating rendering、mesh‑reconstruction、属性映射（diffuse/normal/displacement） |

两篇论文均围绕 **Gaussian Splatting**（即用一组高斯核在三维空间投影并累加得到图像的渲染技术）展开，体现了该技术正从“快速逼真渲染”向 “可控、可编辑且符合物理规律” 迈进的趋势。

---

## 二、代表性工作概述  

| 编号 | 论文标题 | 关键创新点（简要） |
|------|----------|-------------------|
| **[1]** | **Neural Hamiltonian Deformation Fields for Dynamic Scene Rendering**（NeHaD） | 将 **Hamiltonian mechanics** 引入高斯点的形变场学习，用 **Hamiltonian Neural Network** 捕捉能量守恒的运动；提出 **Boltzmann equilibrium decomposition** 动态划分静/动高斯；加入 **二阶 symplectic integration** 与局部刚性正则化提升真实感；实现 **scale‑aware mip‑mapping** 与 **progressive optimization** 的流式渲染。 |
| **[2]** | **DeMapGS: Simultaneous Mesh Deformation and Surface Attribute Mapping via Gaussian Splatting** | 通过 **可变形模板网格** 将高斯点绑定在拓扑一致的表面上，实现 **mesh deformation + 2D Gaussian splats** 的统一优化；引入 **gradient diffusion** 将监督信息在表面上传播；采用 **交替 2D/3D 渲染** 解决凹陷区域渲染困难；能够直接导出 **diffuse / normal / displacement** 高精度贴图，实现高保真网格重建与后续编辑。 |

两篇工作均在 **Gaussian Splatting** 基础上实现了 **“从点到体/表”的更高层次抽象**，但侧重点截然不同：NeHaD 强调 **动力学真实性**，DeMapGS 强调 **几何一致性和属性可编辑性**。

---

## 三、深入技术解析  

### 1. Neural Hamiltonian Deformation Fields (NeHaD)

#### 1.1 背景与痛点  
- 传统的 **MLP‑based deformation field**（如 Instant‑NGP、Dynamic‑NeRF）在预测每个高斯点的位移时往往不受物理约束，导致运动出现能量泄漏或不连贯的“抖动”。  
- 动态场景渲染需要兼顾 **渲染质量** 与 **实时或流式** 的算力限制。

#### 1.2 方法核心  
1. **Hamiltonian Neural Network (HNN)**  
   - 将每个高斯点的空间位置 **\(q\)** 与动量 **\(p\)** 视为相空间坐标，网络输出哈密顿量 **\(H(q,p)\)**，再通过 **\(\dot q = \partial H / \partial p\)、\(\dot p = -\partial H / \partial q\)** 计算演化。  
   - 这种结构天然保证 **能量守恒**（在无外力情形下），避免 MLP 直接预测位移时的偏置。

2. **Boltzmann Equilibrium Decomposition**  
   - 依据每个高斯点的 **相空间能量状态**（高能→动，低能→静），使用 **soft‑partition** 将点划分为 **static Gaussians** 与 **dynamic Gaussians**。  
   - 该机制在渲染时可以自适应切换 **不同的渲染策略**（如对静态点使用更高效的 mip‑mapping），提升整体效率。

3. **Physics‑informed Constraints**  
   - **二阶 symplectic integration**：在离散时间步中使用 **Leapfrog/Verlet** 方案，确保数值积分同样保持相空间体积不变。  
   - **Local rigidity regularization**：在局部邻域内强制形变满足刚体或弹性体的约束，抑制不合理的拉伸或压缩。

4. **Streaming & Scale‑aware Mipmapping**  
   - 为了适配 **大规模场景** 与 **实时网络传输**，NeHaD 采用 **scale‑aware mip‑mapping**：在不同视距下自动选择合适的高斯尺度，并通过 **progressive optimization** （先粗后细）实现逐步细化。

#### 1.3 实验与验证  
- 在 **Dynamic‑NeRF‑Bench** 与自构的 **real‑world capture** 数据集上，NeHaD 在 **PSNR / SSIM** 上提升约 **0.8‑1.2 dB**，并在 **运动连贯度指标（Motion Consistency Score）** 上显著优于基线（提升 30% 以上）。  
- 通过 **ablation study** 验证：去除 Hamiltonian 结构或 Boltzmann 分解均导致能量泄漏、运动抖动显著上升。  
- 渲染速度约为 **30 fps**（1080p），在保证物理真实性的同时保持了实时或准实时的性能。

#### 1.4 应用场景  
- **实时虚拟直播**（主播动作捕捉后即时渲染），**AR/VR 动态场景**（如交互式室内布局），以及 **电影特效** 中对高速运动的物理可信重现。

---

### 2. DeMapGS：Mesh Deformation + Surface Attribute Mapping

#### 2.1 背景与痛点  
- 传统 Gaussian Splatting 将每个点视为独立的 **2D Gaussian**，缺乏全局拓扑信息，导致 **编辑、跨对象操作** 困难。  
- 在需要导出 **高质量纹理/法线/位移图**（游戏资产、数字孪生）的场景下，仅保留点云信息不足以满足后期流水线需求。

#### 2.2 方法核心  
1. **可变形模板网格（Deformable Template Mesh）**  
   - 预先构建一个 **拓扑一致的低多边形网格**，将每个高斯点 **锚定**（anchor）在网格的 **面或顶点** 上。  
   - 网格提供全局几何约束，使得点的移动受限于 **可控的形变**（如线性 blend shape、骨骼驱动）。

2. **统一的 3D → 2D → 3D 渲染回路**  
   - **交替渲染**：先在 3D 空间渲染网格得到 **粗糙遮挡**，再在 2D 屏幕上渲染 **Gaussian splats** 进行细节补足。此策略解决了 **凹陷区域**（传统 splatting 难捕捉的自遮挡）的问题。

3. **Gradient Diffusion Strategy**  
   - 通过在网格上构建 **Laplacian‑type diffusion**，将来自图像重建的梯度信息在相邻面之间平滑传播，从而提升 **稀疏点区域** 的优化稳定性。

4. **属性映射输出**  
   - 在优化过程中同步学习 **diffuse、normal、displacement** 三类 2D Gaussian 参数。完成渲染后，可直接 **投影回网格**，生成对应的 **纹理贴图** 与 **位移贴图**，实现 **从点渲染到可编辑网格资产** 的闭环。

#### 2.3 实验与验证  
- 在 **Synthetic‑Deformation** 数据集（包括人脸表情、动物皮肤、机械部件）以及 **real‑world captures**（手持摄像机 360° 扫描）上，DeMapGS 在 **mesh reconstruction Chamfer distance** 上比最新的 **NeuS、SurfNet** 等方法降低约 **15%**。  
- 在 **纹理/法线/位移** 的 PSNR 上均超过 **30 dB**，表现出与原始 Gaussian Splatting 相当的视觉质量。  
- 通过 **cross‑object manipulation** 示例（将一只动物的姿势迁移到另一只），展示了 **共享参数化表面** 带来的编辑灵活性。

#### 2.4 应用场景  
- **游戏资产流水线**：从多视角采集直接生成可编辑的 **mesh + PBR 纹理**。  
- **数字孪生/工业检测**：对已有 CAD 模型进行快速外观捕获，生成逼真的 **位移贴图** 用于应力分析。  
- **影视后期**：对演员捕捉的面部表情生成 **可编辑的网格**，方便后期动画师进行微调。

---

## 四、共性与差异对比  

| 对比维度 | NeHaD | DeMapGS |
|----------|-------|----------|
| **核心目标** | 真实的 **动态运动**（能量守恒、物理一致） | **几何一致、属性可编辑**（网格 + 纹理） |
| **物理约束** | Hamiltonian mechanics + symplectic integration + rigidity regularization | 主要通过网格拓扑约束，未显式引入物理定律 |
| **高斯点组织方式** | 独立的 **动态 Gaussian splats**，依据能量自适应划分静/动 | **锚定到可变形网格** 的 **2D Gaussian splats**，实现统一的 3D‑2D‑3D 循环 |
| **重点创新** | 将 **Hamiltonian Neural Networks** 与 **Boltzmann equilibrium decomposition** 融入渲染管线 | 引入 **gradient diffusion** 与 **交替 2D/3D 渲染**，实现高质量 **属性映射** |
| **流式渲染能力** | 通过 **scale‑aware mip‑mapping** 与 **progressive optimization** 实现 | 未专门针对流式；侧重一次性高保真重建 |
| **实验重点** | 动态一致性、能量保持、实时渲染速度 | 重建精度、纹理/法线/位移质量、编辑案例 |
| **潜在局限** | 对大规模 **刚体/弹性体** 之外的复杂流体、碎片等仍需进一步验证 | 对极端拓扑变化（如破裂、生成/消失）的适应性有限 |

**共性**：两篇均把 **Gaussian Splatting** 视作可微分的基底，利用 **神经网络** 对其进行端到端优化；都在“点”层面之外，引入了 **全局结构（Hamiltonian、Mesh）** 以克服传统点云渲染的局限。

---

## 五、值得关注的趋势与展望  

1. **物理先验深入渲染管线**  
   - NeHaD 示范了 **Hamiltonian mechanics** 可兼容高斯点渲染。未来可能出现 **Lagrangian 、Navier‑Stokes** 等更丰富的物理模型，以实现流体、烟雾等更复杂的动态场景。

2. **可编辑的高斯渲染资产**  
   - DeMapGS 将 **点渲染 → 可编辑网格** 的转换闭环化，预示着未来的 **“点‑网‑纹理” 三位一体工作流**。后续可能加入 **基于骨骼的动画**、**参数化材质编辑**，形成完整的 **3D 内容创作平台**。

3. **流式/渐进式优化的通用框架**  
   - NeHaD 的 **scale‑aware mip‑mapping** 与 **progressive optimization** 为 **大规模实时渲染**（如云游戏、AR 眼镜）提供了思路。将此类技术与 DeMapGS 的编辑友好性结合，可能出现 **实时编辑且随时渲染的交互式系统**。

4. **统一的能量-拓扑混合约束**  
   - 当前两篇工作分别在 “能量” 与 “拓扑” 两端做了探索。未来的 **Hybrid‑Hamiltonian‑Mesh** 模型或许会把 **能量守恒约束** 融入 **可变形网格** 的优化中，兼顾 **运动真实性** 与 **几何可编辑性**。

5. **数据集与评测标准的演进**  
   - 为了公平对比，社区需要构建 **包含能量守恒标签、属性映射质量、编辑交互指标** 的综合基准。现有的 **Dynamic‑NeRF‑Bench** 与 **Mesh‑Reconstruction‑Set** 将逐步合并，形成多维度的评测平台。

---

## 六、科普小结（面向非专业读者）

- **Gaussian Splatting** 可以想象成在空间里撒上一堆柔软的“灯泡”（高斯核），每个灯泡发光并相互叠加，最终产生一幅图像。  
- **NeHaD** 把每个灯泡的移动规则交给了“物理老师”——哈密顿力学，让它们像弹簧或刚体一样运动，保证能量不凭空消失，从而渲染出更自然的跑动、摇摆等动态场景。  
- **DeMapGS** 则把这些灯泡“绑在”一张可塑的网（可变形的三维网格）上，这张网可以随意拉伸、扭曲，同时灯泡还能携带颜色、法线（表面细节）和位移信息。结果是：我们既能得到画面，又得到一张完整的 3D 模型，后者可以直接交给游戏或电影制作团队修改、贴图。  

两篇论文体现了“**让渲染更真实**（NeHaD）”和“**让渲染更可操作**（DeMapGS）”的双向需求，预示着未来的虚拟世界将既**物理可信**也**内容可编辑**。  

---  

**结语**：本日的两篇论文分别从“**运动的物理法则**”和“**形状的编辑友好**”两条路线，对 Gaussian Splatting 进行了深度拓展。它们共同标志着图形学正从“怎样渲染”迈向“**怎样让渲染结果更符合真实、而且更容易被人类创作工具所利用**”。关注这些技术的后续发展，有助于把握 **实时交互、虚拟制作、数字孪生** 等前沿应用的技术脉动。祝您在科研与应用中获得灵感！
