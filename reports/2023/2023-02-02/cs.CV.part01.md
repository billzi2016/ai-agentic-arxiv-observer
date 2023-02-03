# 2023-02-02 · cs.CV · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2023‑02‑02 cs.CV 当日研究动态报告  
（共收录 50 篇论文，围绕 **逆向渲染/神经场、空间视觉、持续学习、跨模态感知、医学/安全应用、生成模型安全与编辑、以及大模型训练与加速** 等方向展开）

---

### 1. 热点方向概览  

| 序号 | 方向 | 论文数量 | 关键技术 | 主要应用场景 |
|------|------|----------|----------|--------------|
| 1 | **逆向渲染 & 神经辐射场（NeRF）** | 4（NDJIR、RobustNeRF、Factor Fields、GraphReg） | 体渲染、贝叶斯先验、鲁棒损失、几何分解、图信号处理 | 真实物体几何/材质复原、3D 重建、点云配准 |
| 2 | **空间/航天目标检测** | 1（SpaceYOLO） | YOLOv5 + 人类感知的形状/纹理融合网络 | 在轨航天器/碎片实时特征定位 |
| 3 | **持续学习 & 开放域适应** | 6（OCLKISP、LGA、Open‑Set Multi‑Source Multi‑Target DA、Multi‑scale Feature Alignment、Online Continual Learning via Knowledge Invariant, etc.） | 知识不变性、散布性质、图注意力、生成式特征回放、对抗记忆 | 自动驾驶、医药图像、跨客户端增量学习 |
| 4 | **跨模态感知（LiDAR/红外/多光谱）** | 5（AOP‑Net、Convex‑Hull Vehicle Pose, Visible‑Infrared Re‑ID, Multimodal Remote‑Sensing Registration, MoE‑Fusion） | 双任务骨干网、体素+MLP、凸包最小遮挡、光谱融合、门控混合专家 | 自动驾驶、安防、遥感配准、夜视增强 |
| 5 | **医学图像与安全** | 6（Paced‑Curriculum Distillation、STEPS、GANalyzer、VRA、License‑Plate Uncertainty, NIM‑AdvDef） | 不确定性驱动课程学习、自监督夜间增强+深度、潜在空间属性变换、噪声图像建模、防护对抗攻击 | 超声/手术场景分割、夜间自动驾驶感知、假面视频检测、车牌防伪 |
| 6 | **生成模型编辑与隐私** | 5（SceneScape、Dreamix、SceneDreamer、SecMI、GANalyzer） | 文本‑驱动视频/场景生成、在线测试时训练、分步误差比较、潜在空间变换 | 影视特效、VR 场景、隐私攻击防护 |
| 7 | **基于 Transformer 的新范式** | 5（ViT‑GZSL、LesionAid、Dual PatchNorm、Hyperbolic Contrastive Learning、Vision‑Transformer‑based Feature Extraction for GZSL） | Patch‑Attention、属性注意力、双层 LayerNorm、双曲空间对比学习 | 零样本学习、皮肤病诊断、通用特征提取 |
| 8 | **3D 人体/手势姿态** | 3（Get3DHuman、IKOL、HaMuCo） | Gauss‑Newton Diff、跨视图自监督、像素对齐重建先验 | 虚拟形象、AR/VR、手部交互 |
| 9 | **模型训练加速与结构创新** | 3（Scaling‑up via FFT、Factor Fields、Energy‑Inspired Self‑Supervised Pretraining） | FFT‑卷积、因子分解、能量‑基自监督 | 大模型高效训练、快速收敛 |
| 10| **其它应用** | 8（IC3、DirectMHP、KST‑Mixer、SHINE、SpaceYOLO、etc.） | 委员会共识字幕、全角度多人头姿估计、时空混合动力学、可访问停车管理） | 视觉问答、驾驶舱姿态、结肠导航、智慧交通 |

> **总体趋势**：  
> 1. **物理可解释与端到端融合** 越来越受到青睐——如 NDJIR 直接求解渲染方程、RobustNeRF 用鲁棒统计去除临时目标、Factor Fields 通过因子化统一多种神经场。  
> 2. **持续学习与开放域适应** 成为大规模分布式感知系统的核心，出现了从“知识不变+散布”(OCLKISP) 到“图注意力跨多源/多目标”(DEGAA) 的全链路方案。  
> 3. **跨模态信息融合** 与 **自监督** 的结合愈发紧密，MoE‑Fusion、STEPS、Multi‑scale Feature Alignment 等均展示了在噪声、光照极端或数据匮乏环境下的鲁棒性。  
> 4. **生成模型的安全与可控** 成为新兴议题：SecMI 证明扩散模型同样会泄露训练数据；GANalyzer 与 VRA 则提供对潜在空间的细粒度操控与视觉真实度评估。  
> 5. **Transformer 与几何感知的深度耦合**（例如 Dual PatchNorm、ViT‑GZSL、Hyperbolic Contrastive Learning）正在驱动从 2D 视觉到 3D 场景、从零样本到层次结构的跨域迁移。

---

### 2. 代表性工作深度剖析  

#### 2.1 NDJIR：Neural Direct and Joint Inverse Rendering  
- **核心贡献**：首次在 **体渲染（volume rendering）** 框架下 **直接求解渲染方程积分**，并在同一网络中联合分解 **Signed Distance Function (SDF)**、**环境光 + 隐式光源**、以及 **Base Color、Roughness、Specular** 三类材质属性。  
- **方法亮点**：  
  1. **体渲染 + 体素网格特征**：通过 voxel grid 存储空间特征，提升对大规模真实对象的几何捕获。  
  2. **贝叶斯先验**：对材质参数加入先验分布，防止不确定性过度传播。  
  3. **完整的可导出 Mesh + Material**：分解结果可直接导入 DCC（Digital Content Creation）工具，支持后期材质转换。  
- **实验**：在多视角摄影测量设置下，对真实物体的几何、光照、材质三维分解效果显著优于传统基于光照近似的逆渲染系统。  

> **科普解释**：想象把一张复杂的照片拆成“形状”“光”“材质”三块拼图，NDJIR 能在一次网络前向传播里把这三块完整地拼好，从而把真实物体的 3D 模型和材质直接“打印”出来。

#### 2.2 RobustNeRF：Ignoring Distractors with Robust Losses  
- **核心贡献**：对 **NeRF** 训练过程引入 **鲁棒损失**（robust losses），把随拍摄出现的移动物体、光照漂移等“干扰项”视作 **outlier**，在优化时自动抑制其影响。  
- **技术要点**：  
  - 采用 **Huber / Tukey** 系列鲁棒函数，对每个像素的重投影误差进行加权，使得异常高误差的样本对梯度贡献被削弱。  
  - **无需预先标记** 干扰区域或构建专门的时变模型，完全在 **优化层面** 解决。  
- **实验**：在合成数据和真实室内/室外场景中，RobustNeRF 能显著降低 “浮光” 残影，PSNR 提升 0.5~1.2 dB。  

> **科普解释**：普通的 NeRF 像是把所有照片的光线都平均在一起，如果照片里有人走来走去，会把这些人也“烙印”进 3D 场景。RobustNeRF 用“容错的计分卡”把不正常的光线从分数中剔除，让最终的 3D 场景更干净。

#### 2.3 AOP‑Net：All‑in‑One Perception Network  
- **核心贡献**：首次在 **单一 LiDAR‑点云网络** 中实现 **3D 目标检测 + 全景分割（panoptic segmentation）** 的 **双任务共享骨干**。  
- **创新点**：  
  1. **双任务 3D Backbone**：在 BEV（Bird‑Eye View）特征提取阶段同步输出检测与全景分割特征。  
  2. **混合 2D Backbone**（MLP + Conv）提升检测分辨率。  
  3. **检测引导的特征恢复模块**：利用来自分割头的 **实例掩码** 把在下采样过程中丢失的细节补回检测头。  
- **业界影响**：在 **nuScenes** 基准上实现检测 mAP 与全景分割 PQ 均刷新 SOTA，且可直接迁移至任意基于 BEV 的检测器。  

> **科普解释**：在自动驾驶里，车子需要同一时间“看见”前方的行人/车辆（检测）并同时把道路、车道线、路面障碍等全部标记出来（全景分割）。AOP‑Net 把两项工作放进同一个大脑，省去重复算子，效率更高。

#### 2.4 LGA：No One Left Behind – Real‑World Federated Class‑Incremental Learning  
- **核心贡献**：在 **联邦学习** 场景下解决 **类增量**（Class‑Incremental）导致的 **全局与本地灾难性遗忘**，首次提出 **Local‑Global Anti‑forgetting (LGA)** 框架。  
- **关键技术**：  
  - **Category‑Balanced Gradient‑Adaptive Compensation Loss**：对本地任务中难忘与易忘类别的梯度进行动态平衡。  
  - **Category Gradient‑Induced Semantic Distillation Loss**：利用梯度信息在不同任务之间保持语义一致性。  
  - **Proxy Server + Self‑Supervised Prototype Augmentation**：在全局层面通过增强伪原型图像缓解 Non‑IID 类别不平衡。  
- **实验**：在 CIFAR‑100、SVHN、CUB‑200、Tiny‑ImageNet 上均显著优于 FedAvg、FedAvg‑EWC 等基线，尤其在 **连续加入新客户端** 时保持旧类准确率 > 70%。  

> **科普解释**：想象多台手机各自收集新出现的动物照片，联邦学习要把每台手机的模型合并成一个“全局模型”。LGA 能让每台手机在学习新动物时不忘记已经学会的老动物，同时全局模型也能保持对旧动物的记忆。

#### 2.5 Vision‑Transformer‑based Feature Extraction for Generalized Zero‑Shot Learning (GZSL)  
- **核心贡献**：利用 **Vision Transformer (ViT)** 的 **全分辨率 patch 表征** 设计 **属性注意力模块 (Attribute Attention Module, AAM)**，显著提升 **属性相关特征** 的捕获能力，从而在 **未见类别** 上实现更高准确率。  
- **技术要点**：  
  - **Patch + CLS 双流**：CLS token 捕获全局信息，patch token 负责局部细节，二者在 AAM 中按 **合成属性向量的相似度** 加权。  
  - **属性相关性权重**：通过点乘得到每个 patch 与目标属性的相关度，形成自适应注意力图。  
- **实验**：在 AWA2、CUB、SUN 等 GZSL 基准上，成功突破 **Harmonic Mean** 30%+ 提升，尤其在细粒度属性（如鸟类羽毛颜色）上表现突出。  

> **科普解释**：零样本学习就是让模型只看“描述词”（属性）来识别它从未见过的动物。ViT 能把图片切成很多小块，AAM 能让模型挑出最能体现属性的块，这样即使是全新动物，模型也能凭“描述词”说出它是什么。

#### 2.6 SceneScape：Text‑Driven Consistent Scene Generation  
- **核心贡献**：首次实现 **文本驱动的长时序“永久视图”生成**，通过 **在线测试时训练 (test‑time training)** 把 **预训练的文本‑to‑image 扩散模型** 与 **单目深度预测模型** 的几何约束同步。  
- **创新点**：  
  1. **Depth‑Consistency 约束**：在生成每帧时，将当前帧的深度图与已生成的 **统一 mesh** 对齐，保证跨帧的 **3D 几何一致性**。  
  2. **渐进式 Mesh 构建**：每生成一帧即更新 mesh，避免后期再造。  
  3. **多场景适用**：能够生成太空舱、洞穴、冰城等跨域 3D 场景。  
- **实验**：在自建的 “文本‑视频对齐” 数据集上，SceneScape 的 **Temporal Consistency (TC) Score** 超过现有方法 45%。  

> **科普解释**：想象只给电脑一句话“在冰雪城堡里漫步”，SceneScape 能把这句话变成完整的漫游视频，而且每一帧之间的空间结构都完美衔接，不像以前的短片会出现“漂浮的城墙”。  

#### 2.7 GANalyzer 与 VRA（Visual Realism Assessment）  
- **GANalyzer**：提供 **潜在空间变换函数集合**，实现对 **表情、年龄、性别、种族** 等属性的 **可控编辑**；并通过 **属性解耦度量** 评估潜在空间的可分离性。  
- **VRA**：建立 **视觉真实感评估基准**（1400 条面部换脸视频，标注 MOS），比较 **手工特征、Deepfake 检测特征、深度学习特征** 在预测人类主观真实感方面的表现。实验表明 **Deepfake 检测特征** 仍是 VRA 任务的强效指示器。  

> **科普解释**：GANalyzer 像是给“换脸机器”装上了调色板，让使用者能精准调节生成的表情和身份；VRA 则是“打分员”，帮助我们客观量化一段换脸视频到底有多逼真。

#### 2.8 Factor Fields：统一神经场框架  
- **核心思想
