# 2019-04-28 · cs.CV · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑04‑28 cs.CV 当日研究动态报告**  
（共计 19 篇论文，全文基于标题与摘要，未进行任何推断或虚构）

---

## Ⅰ 热点方向概览

| 方向 | 代表性议题 | 关键技术或模型 | 主要应用 |
|------|-----------|----------------|----------|
| **图像/视频恢复与增强** | 去雾、去模糊、去噪、医学图像压缩 | Dark‑Channel、Filter‑Adaptive Convolution (FAC)、卷积递归网络 (RNN‑Conv)、Cauchy Loss、权重图、感知损失 | 摄像头成像、医学影像、实时视频流 |
| **视频高层语义抽取** | 视频摘要、未来占用预测、智能售货机目标检测 | 分层 RNN (H‑RNN)、PredNet、生成对抗网络 (GAN) + 强化学习 (RL‑GAN‑Net) | 视频检索、自动驾驶、智能零售 |
| **3D 点云/动态点云处理** | 去噪、形状补全、无监督特征学习 | 时空图学习、Spatio‑Temporal Graph, Neural Textures, ContrastNet/ClusterNet, RL‑GAN‑Net | AR/VR、机器人导航、数字孪生 |
| **跨模态迁移与域自适应** | RGB‑D 场景识别、Domain‑Agnostic Learning | Translate‑to‑Recognize Network (TRecgNet)、Deep Adversarial Disentangled Auto‑Encoder (DADA) | 机器人感知、跨设备部署 |
| **模型压缩、轻量化** | 过滤器剪枝、全局排序、在线哈希 | LeGR、Hadamard Codebook Online Hashing (HCOH) | 移动端推理、嵌入式 AI |
| **弱监督/无标注学习** | 乳腺 X‑光弱标注、仅噪声图像去噪、无监督点云特征学习 | 双分支网络、仅噪声流形学习、对比‑聚类图卷积网络 | 医学诊断、数据稀缺场景 |
| **新型渲染与合成** | Deferred Neural Rendering、神经纹理 | Neural Textures、Deferred Renderer | 虚拟制作、实时再渲染、面部再现 |
| **多媒体检索与相似度度量** | 基于视野的轨迹相似度、地理标记视频 | 最大公共视野 (Largest Common View) 计算 | 轨迹聚类、兴趣点发现 |

上述方向相互交叉：**图像恢复** 中的卷积‑递归网络同样出现在医学图像压缩；**时空图学习** 与 **视频预测** 共享对时序信息建模的需求；**跨模态迁移** 与 **弱监督学习** 均围绕“少标签、更多未标注数据”展开。

---

## Ⅱ 代表性工作细分

### 1. 图像/视频恢复与增强

| 论文 | 核心贡献 | 方法特点 | 实验/数据 |
|------|----------|----------|------------|
| **Weighted Dark Channel Dehazing** | 将 Dark Channel 的“暗像素” 与 “局部常量假设” 解耦，提出基于 **weight map** 的可调权重，显著提升去雾质量并兼顾速度。 | 通过权重图抑制深度不连续导致的错误假设；对初始 transmission 估计高度鲁棒；可利用更好的暗像素定位继续提升。 | 对比传统 Dark Channel 方法，定性·定量均有显著提升。 |
| **Spatio‑Temporal Filter Adaptive Network (STFAN) for Video Deblurring** | 在同一网络内完成 **对齐+去模糊**，引入 **Filter Adaptive Convolution (FAC)** 层，动态生成空间自适应卷积核。 | 输入包括前帧的模糊与去模糊结果，利用 FAC 对特征进行时空对齐；随后通过融合层重建清晰帧。 | 在公开去模糊基准和真实视频上，表现领先，且模型体积更小、推理更快。 |
| **X‑Ray Image Compression Using Convolutional Recurrent Neural Networks** | 首次在医学 X‑ray 上使用 **卷积递归网络 (RNN‑Conv)** 实现 **可变压缩率**，并仅需一次训练即可适配不同尺寸。 | 多层池化学习上下文特征；在部署阶段调节压缩率。 | 在 NIH ChestX‑ray8 上对比 JPEG‑2000 与 RNN‑based 基线，取得更高 SSIM 与 PSNR。 |
| **Robust Subspace Clustering by Cauchy Loss Function** | 为子空间聚类引入 **Cauchy Loss**，上界的 influence function 能抑制大噪声样本的影响，理论上证明了 **grouping effect**。 | 直接在相似矩阵学习阶段加入 CLF，对噪声鲁棒；与 Spectral‑Clustering 系列方法区别在于对噪声显式建模。 | 在 5 个真实数据集上超越多种传统聚类基线。 |
| **An approach to image denoising using manifold approximation without clean images** | 仅利用 **噪声图像** 通过 **流形逼近** 学习去噪；加入感知损失与迭代细化以保持细节。 | 不依赖任何 clean 数据，适用于医学等难获取干净标注的场景。 | 实验显示在无干净图像的训练条件下，仍能取得可观的去噪效果。 |
| **Improving Image‑Based Localization with Deep Learning: The Impact of the Loss Function** | 对 **PoseNet** 的损失函数做耦合式改进（位置‑旋转联合误差项），显著降低中位定位误差。 | 在 PoseNet 基础上加入 位置‑旋转耦合项，实验验证对室内场景尤其有效。 | 在公开室内数据集上，位置误差下降 26.7%，旋转误差下降 24%。 |

**共性**：这些工作均聚焦于 **如何在保持或提升恢复质量的同时降低模型复杂度或对输入先验的依赖**。**差异**体现在：  
- 去雾侧重 **先验权重调节**；  
- 去模糊侧重 **时空对齐的卷积自适应**；  
- 医学压缩侧重 **递归特征聚合与可变率**；  
- 子空间聚类侧重 **鲁棒损失函数**；  
- 去噪侧重 **无干净数据的流形学习**；  
- 定位侧重 **损失函数的几何耦合**。

### 2. 视频高级语义抽取

| 论文 | 核心贡献 | 方法特点 | 数据/实验 |
|------|----------|----------|-----------|
| **Hierarchical Recurrent Neural Network for Video Summarization (H‑RNN)** | 通过 **两层 RNN**（短子段编码 + 子段重要性判别）解决长视频摘要的时间依赖瓶颈。 | 子段层级化处理降低计算量；利用子段末状态预测关键子段置信度。 | 在 **Combined** 与 **VTW** 两大摘要数据集上均超越当时最优。 |
| **Dynamic Environment Prediction in Urban Scenes using Recurrent Representation Learning** | 用 **PredNet (Conv‑LSTM)** 对 **occupancy grid** 序列进行未来占用预测，提升自动驾驶的前瞻性规划。 | 将网格序列视作时序图像，直接学习运动模型；对 KITTI 数据集表现优于基线。 | 在 KITTI 上实现更高的预测准确率和更长的预测时段。 |
| **Synthetic Data Generation and Adaption for Object Detection in Smart Vending Machines** | 为 **智能售货机** 场景提供 **带畸变的宽视角** 合成图像，并通过 **生成式网络** 调整域差距。 | 虚拟场景中模拟杂乱堆叠 + 镜头畸变 → 生成多样化数据；后处理 GAN 使其更贴近真实分布。 | 在真实少量标注数据上显著提升检测精度，且在新环境下具备良好迁移性。 |

**共性**：均围绕 **时间序列或跨域差距** 进行建模，利用 **层次结构** 或 **生成式适配** 降低对大量标注数据的需求。  
**区别**：H‑RNN 关注 **摘要**（抽取关键子段），PredNet 关注 **未来占用格网的预测**（连续姿态推演），而 vending‑machine 工作则在 **数据层面** 通过 **synthetic‑to‑real** 桥接解决标注稀缺。

### 3. 3D 点云与时空图学习

| 论文 | 核心贡献 | 方法特点 | 数据/实验 |
|------|----------|----------|-----------|
| **3D Dynamic Point Cloud Denoising via Spatial‑Temporal Graph Learning** | 对 **动态点云**（帧间点数不一致）构建 **时空图**，在 **Mahalanobis 度量学习** 框架下联合优化点云与图结构。 | 通过分解正定矩阵 M = RᵀR 并使用近端梯度求解，提高优化可行性；采用交替迭代实现点云‑图联合更新。 | 与最先进的 **静态点云去噪** 方法相比，在动态序列上误差明显降低。 |
| **RL‑GAN‑Net: A Reinforcement Learning Agent Controlled GAN Network for Real‑Time Point Cloud Shape Completion** | 首次让 **RL 代理** 控制 **GAN** 进行点云形状补全，实现 **实时**（无需迭代优化）完成大缺失区域。 | ① 将点云映射到低维 **latent space**；② RL 代理在噪声空间中搜索最优输入，以匹配已有缺失点云；③ GAN 在 latent space 上生成完整形状。 | 实验显示对大缺失区域的补全质量高，而且可用于提升缺失点云的分类精度。 |
| **Unsupervised Feature Learning for Point Cloud by Contrasting and Clustering With Graph Convolutional Neural Network** | 提出 **ContrastNet**（部件对比）+ **ClusterNet**（聚类）两阶段 **无监督图卷积网络**，在 3D 对象数据上学习语义特征。 | 将每个点云切成两半构建 **part dataset**，通过对比学习迫使网络捕获高层语义；随后利用聚类标签细化特征。 | 在点云分类基准上取得与最先进无监督方法相当的性能。 |
| **Deferred Neural Rendering: Image Synthesis using Neural Textures** | 引入 **Neural Textures**（高维特征纹理）和 **Deferred Neural Renderer**，在 **不完美 3D 资产**（噪声几何）上实现 **真实感渲染**。 | 纹理映射在 3D 网格上，特征维度远高于传统纹理；渲染管线与传统光栅化解耦，可端到端学习。 | 在新视角合成、场景编辑、面部再现等任务上优于仅基于 2D 生成网络或传统图形管线的方法。 |
| **Measuring similarity between geo‑tagged videos using largest common view** | 定义 **Largest Common View (LCV)** 作为衡量 **视野相似** 的新度量，兼顾空间位置与相机视角，实现轨迹相似度聚类。 | 通过求解两条轨迹的视角交集来构造相似度矩阵；提出计算加速技巧降低复杂度。 | 在真实地理标记视频数据上显著优于仅依据空间位置的前置方法。 |

**共性**：均利用 **图结构或深度生成** 来捕捉 **时空一致性** 与 **几何约束**，并在 **无监督、半监督或弱监督** 环境中提升点云质量或特征表达。  
**差异**：  
- **时空图学习** 侧重 **噪声抑制**（[7]），使用显式 Mahalanobis 度量。  
- **RL‑GAN‑Net** 将 **强化学习** 与 **生成模型** 结合，实现 **形状补全**（[9]）。  
- **ContrastNet/ClusterNet** 采用 **对比+聚类** 的两阶段无监督学习，专注 **特征抽取**（[14]）。  
- **Deferred Neural Rendering** 把 **渲染** 与 **学习** 融合，解决 **不完整几何**（[13]）。  
- **LCV** 聚焦 **轨迹相似度**，为 **多媒体检索** 提供新度量（[19]）。

### 4. 跨模态迁移与域自适应

| 论文 | 核心贡献 | 方法特点 | 实验/数据 |
|------|----------|----------|-----------|
| **Translate‑to‑Recognize Networks for RGB‑D Scene Recognition (TRecgNet)** | 同时训练 **跨模态翻译（RGB↔Depth）** 与 **单模态识别**，共享编码器并引入 **层级语义损失**，可利用大量未标注 RGB‑D 数据提升识别能力。 | 翻译任务使用解码器 + 语义层损失；识别任务使用线性分类器 + 交叉熵；两任务共享特征编码器，实现半监督学习。 | 在 **NYU Depth v2** 与 **SUN RGB‑D** 上取得领先，尤其在仅使用单一模态时优势明显。 |
| **Domain Agnostic Learning with Disentangled Representations (DADA)** | 提出 **Domain‑Agnostic Learning (DAL)**：在目标域标签未知的情况下，从源域迁移到任意未标记目标域。 | **Deep Adversarial Disentangled Auto‑Encoder (DADA)** 将 **domain‑specific** 与 **class‑identity** 特征解耦；对抗训练确保 domain‑invariant 表征。 | 在多个图像分类基准中（未指明具体数据集），在无目标标签情况下实现 SOTA。 |

**共性**：均通过 **共享或解耦的特征空间** 将 **跨模态/跨域信息** 融入主任务，提高**鲁棒性**与**泛化**。  
**亮点**：TRecgNet 通过 **翻译监督** 利用未标注数据；DADA 则在 **完全未知目标域** 情境下仍能获得高精度。

### 5. 模型压缩、轻量化与在线学习

| 论文 | 核心贡献 | 方法特点 | 实验/数据 |
|------|----------|----------|-----------|
| **Towards Efficient Model Compression via Learned Global Ranking (LeGR)** | 通过学习 **全局过滤器排序**，一次训练即可得到 **一系列不同 FLOPs/精度的子网络**，显著加速剪枝过程。 | 只需一次排序即可一次性裁剪不同数量的底排滤波器，实现 **多尺度模型**；在 CIFAR‑100、ImageNet、Bird‑200 上均验证效果。 | 与已有剪枝方法相比，搜索时间提升 2‑3 倍，精度/速度折中更优。 |
| **Supervised Online Hashing via Hadamard Codebook Learning (HCOH)** | 提出 **Hadamard 编码 + LSH** 的在线哈希框架，能够在 **流式数据** 中持续学习并不受类别数限制。 | 为每类随机生成高维 Hadamard 码，随后使用 LSH 将其压缩到目标位数；在线 SGD 训练哈希函数。 | 在三大检索基准上显著超越现有在线哈希
