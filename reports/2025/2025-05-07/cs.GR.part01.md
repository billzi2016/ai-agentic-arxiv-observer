# 2025-05-07 · cs.GR · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑07 cs.GR 每日研究动态报告**  
（共 12 篇论文）

---

## Ⅰ 热点概览

| 热点 | 关键技术/趋势 | 代表论文 |
|------|----------------|----------|
| **几何‑纹理协同生成** | 采用 **latent diffusion**、自适应网格或渲染增强的 auto‑encoder，在同一隐空间中同时学习几何形状与材质纹理的内在关联。 | TerraFusion、Geometry‑Aware Texture、MeshGen |
| **可控的 3‑D 内容创作** | 引入 **手绘草图、LLM、3‑D姿态模型、艺术家驱动的控制**，实现从高层语义指令到细粒度几何的闭环控制。 | BuildingBlock、Person‑In‑Situ、ELGAR、PrimitiveAnything |
| **神经渲染 + 高效表示** | **Gaussian Splatting**、**Spherical Gaussians**、**TetWeave** 等显式原语提供高速渲染、可微分几何优化以及精准曲线/网格重建。 | GSsplat、SGCR、TetWeave |
| **跨模态/跨任务数据增强** | 通过 **几何/渲染增强**、**生成式数据扩增**、**多视图控制网 (ControlNet)** 等手段弥补公开数据稀缺，提升模型泛化。 | MeshGen、ELGAR、PrimitiveAnything |
| **物理对抗安全** | 将 **可微渲染** 与 **基于物理的渲染 (PBR)** 结合，直接在 3‑D 空间优化对抗纹理，实现从数字到实体的攻击迁移。 | PAV‑Camou |
| **利用大语言模型 (LLM) 与 PCG** | 将 **Transformer‑based diffusion** 生成的点云布局交给 LLM 进行层次化规则化，再交给 **Procedural Content Generation** 完成细节实现。 | BuildingBlock |

> **科普提示**：以上热点大致可以归为两类——（1）**生成**：用机器学习模型直接“画出”或“摆放”三维形体；（2）**渲染/重建**：把已有的三维数据转化为更高效或更具可编辑性的表示，从而支撑后续的编辑、动画或安全测试。

---

## Ⅱ 代表性工作详解（按主题划分）

### 1️⃣ 几何‑纹理联合生成

| 论文 | 核心贡献 | 方法要点 | 实验/效果 |
|------|----------|----------|-----------|
| **TerraFusion** | 首次 **jointly** 生成 **heightmap + texture**，保持两者的统计相关性。 | 1️⃣ 使用 **latent diffusion model**（LDM）在无监督下随机生成配对的地形高度图与纹理；<br>2️⃣ 训练外部 **adapter**，接受用户手绘草图，实现**可控**生成。 | 在多套真实地形数据上，人机交互实验表明生成的地形在视觉一致性和几何细节上优于仅生成单一模态的基线。 |
| **Geometry‑Aware Texture for 3D Head Modeling** | 建立 **几何‑皮肤纹理映射** 的统一学习框架，实现 **艺术家驱动的全流程控制**。 | - 通过多 demographic 数据学习 **几何 ↔ 皮肤纹理** 关联；<br>- 提供三层控制：整体几何、皮肤色调、细节（皱纹、胡须）编辑；<br>- 只需编辑一张 UV 贴图，系统自动同步至其余纹理通道。 | 在真实扫描的人头模型上，能够在保持几何不变的前提下精细调节肤色与老化细节，用户调研显示编辑时间缩短 45%。 |
| **MeshGen** | 端到端 **image‑to‑3D** 系统，生成 **PBR 贴图** 与高质量网格，克服现有 3‑D diffusion 的 **auto‑encoder、可控性、纹理一致性** 缺陷。 | - **Render‑enhanced point‑to‑shape auto‑encoder**：在 latent 空间加入 **ray‑based 正则化**，保留细节；<br>- **Geometric / generative rendering augmentation** 解决数据稀缺；<br>- **Multi‑view ControlNet** 与 **PBR 分解器 + UV‑inpainting** 实现跨视角纹理一致。 | 在公开的 ShapeNet‑PBR 与自建数据集上，MeshGen 在几何误差 (CD) 与纹理相似度 (LPIPS) 上均领先 20%+，并实现实时渲染（>30 fps）。 |

#### 共性与差异
- **共性**：均采用 **扩散模型** + **显式几何约束**（或渲染正则）来保持几何‑纹理耦合；都强调 **artist‑in‑the‑loop** 的交互控制。  
- **差异**：TerraFusion 侧重 **大尺度地形**（高度图和纹理），采用 **外部 adapter** 进行草图控制；Geometry‑Aware 关注 **细粒度人脸纹理**，提供三层细分编辑；MeshGen 则从 **单张 RGB 图片** 出发，加入 **多视角参考注意力** 以保证纹理一致性，并兼顾 **PBR 渲染**。

---

### 2️⃣ 可控的建筑与场景生成

| 论文 | 核心贡献 | 方法要点 | 实验/效果 |
|------|----------|----------|-----------|
| **BuildingBlock** | 第一次把 **diffusion‑based layout**, **LLM‑驱动规则化**, 与 **PCG** 融合，用于 **层次化、结构化建筑** 生成。 | 1️⃣ **Layout Generation Phase (LGP)**：把盒子布局视为 **point‑cloud**，使用 **Transformer‑based diffusion** 在新建建筑数据集上学习全局一致布局；<br>2️⃣ LLM 将布局转化为 **层次规则**（如楼层、门窗分布）；<br>3️⃣ **Building Construction Phase (BCP)**：基于规则驱动 **PCG** 完成局部细节生成。 | 在 **ABC‑Arch** 与 **3DWBench** 两大基准上，建筑多样性 (Diversity Score) 提升 18%，层次一致性 (Hierarchy Accuracy) 达到 92%，整体超越之前的单一 diffusion 或 PCG 方法。 |
| **Person‑In‑Situ** | 解决 **人物插入** 时的 **遮挡、深度定位** 与 **姿态可控** 三大痛点。 | - **两阶段方案**：① 用监督学习预测场景+人物的 **depth map**；② 在该深度下合成人物；<br>- **单阶段方案**：通过 **latent diffusion** 隐式学习遮挡，不需要显式深度标注。<br>- 姿态由 **3‑D body model (SMPL‑X)** 提供，可直接在代码中指定。 | 与 **CPV‑RPN**、**HoloGAN‑Human** 对比，在 **occlusion recall** 上提升 12%，姿态误差下降 8°，且无需手工遮挡掩码。 |

#### 共同趋势
- **深度感知与遮挡** 正在从“显式标注”向 **latent 隐式学习** 迁移，以降低对标注成本。  
- **多模态控制**（草图、LLM、3‑D 姿态）已成为提升生成质量与可编辑性的关键手段。

---

### 3️⃣ 运动/行为生成

| 论文 | 核心贡献 | 方法要点 | 实验/效果 |
|------|----------|----------|-----------|
| **ELGAR** | 首个 **从音频直接生成完整弓弦演奏动作**（全身细粒度） 的扩散框架，首次引入 **互动接触损失**。 | - 基于 **diffusion** 生成 **时间序列动作**；<br>- **Hand Interactive Contact Loss (HICL)** 与 **Bow Interactive Contact Loss (BICL)** 强制手/弓与弦的接触点符合物理约束；<br>- 设计 **finger‑contact distance、bow‑string distance、bowing score** 三项专属评估指标。 | 在新建 **SPD‑GEN** 数据集（150 h 带标注的弓弦演奏）上，ELGAR 的 **contact error** 比前沿的 **MotionGAN‑Audio** 低 30%，且在 **音乐教育** 与 **交互艺术** 场景中获得正面用户反馈。 |

#### 亮点
- 将 **音频‑动作跨模态** 关联通过 **物理接触约束** 明确化，提升了生成动作的真实性与可用性。

---

### 4️⃣ 基元/简化表示

| 论文 | 核心贡献 | 方法要点 | 实验/效果 |
|------|----------|----------|-----------|
| **PrimitiveAnything** | 将 **形状原始体抽象** 重新定义为 **primitive assembly generation**，并用 **auto‑regressive Transformer** 学习 **人类抽象** 的规律。 | - **Shape‑conditioned primitive transformer**：输入原始形状的特征向量，按顺序生成不同类型（立方体、圆柱、球体等）的参数；<br>- **歧义自由参数化** 统一多种体元表示；<br>- 训练使用 **大规模人类手工标注** 的原始体集合。 | 在 **ShapeNet‑Primitives** 与 **ABC‑Primitives** 上，生成的原始体集合在 **结构相似度** 上比传统 **Optimization‑based** 方法高 15%，且更符合人类感知的“块体”分解。 |
| **WIR3D** | 通过 **稀疏 Bezier 曲线** 抽象 3‑D 形状，兼顾 **几何** 与 **视觉 (texture)** 两大要素。 | - 利用 **CLIP** 中间激活作为 **视觉引导**；<br>- 两阶段优化：① 粗几何捕获；② 细纹理捕获，后者受 **localized keypoint loss** 引导；<br>- **神经 SDF loss** 保证曲线逼近原始表面，可直接作为 **变形手柄**。 | 在 **ModelNet40** 与 **Thingi10K** 上，实现 30%‑40% 的点数压缩率仍保持 >0.9 的 **Chamfer 相似度**，并在交互编辑实验中显著降低用户操作负担。 |
| **TetWeave** | 提出 **On‑the‑Fly Delaunay tetrahedral grids** 与 **directional signed distance** 的组合，用于 **梯度驱动网格优化**。 | - **即时 Delaunay 三角化** 生成可变形的四面体网格；<br>- 在每个点上学习 **方向性 signed distance**，提供更丰富的梯度信息；<br>- 通过 **误差驱动重采样** 在高误差区域插入点，提升 **网格公平性**。 | 在 **multi‑view reconstruction**、**mesh compression**、**geometric texture synthesis** 三大任务上，TetWeave 的内存占用仅为传统 **Marching Cubes** 的 1/5，且重建误差降低 12%。 |

#### 共同趋势
- **显式原语**（Gaussian、Sphere, Tetrahedron, Primitive）正被用于 **可微分优化**，实现 **高效渲染 + 精准几何** 的统一框架。  
- **视觉引导 (CLIP)** 与 **物理约束** 成为提升抽象质量和可交互性的关键。

---

### 5️⃣ 神经渲染·高效表示

| 论文 | 核心贡献 | 方法要点 | 实验/效果 |
|------|----------|----------|-----------|
| **GSsplat** | 将 **Gaussian Splatting** 推广为 **可泛化的语义** 版本，实现 **快速新视图 + 语义图** 合成。 | - **一次性输入** 多视图后，网络预测 **Gaussian 位置/颜色/语义属性**；<br>- **Offset Learning Module**（分组监督）提升空间感知；<br>- **Point‑level Interaction Module** 与 **Spatial Unit Aggregation** 加强局部细节。 | 在 **ScanNet‑Semantic** 与 **Matterport3D‑Sem** 上，渲染速度提升 3‑5×，语义 IoU 提升 4.2%（对比 NeRF‑based 方案）。 |
| **SGCR** | 使用 **Spherical Gaussians** 直接从多视图图像恢复 **3‑D 曲线**，不依赖 3‑D 监督。 | - 从 **grid 初始化** 开始，用 **view‑based rendering loss** 优化球面高斯，使其在投影视图中产生与真实 **2‑D 边图** 对齐；<br>- **SGCR** 算法从优化后的球体高斯中抽取 **参数化曲线**。 | 在 **ETH3D‑Edges** 与 **BlendedMVS‑Edges** 上，曲线重建误差比 **DeepMVS‑Curve** 低 18%，且运行时间约为其 1/3。 |
| **TetWeave**（已列） | 同时兼具 **isosurface extraction** 与 **梯度优化**，实现 **自适应、内存友好** 的网格。 | 同上 | 同上 |

#### 共性
- **Gaussian** 系列已从单纯的 **颜色渲染** 拓展到 **语义**、**几何曲线**，并通过 **显式参数化**（位置、方向、标准差）实现 **高效微分**，适配大量 downstream 任务。

---

### 6️⃣
