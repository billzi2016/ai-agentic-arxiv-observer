# 2026-03-28 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑28 cs.CV 每日研究动态报告**  
（共 59 篇论文，全部基于标题+摘要，未进行任何推断或增补）

---

## Ⅰ. 当日热点概览  

| 热点方向 | 代表性论文（数量） | 关键技术趋势 |
|----------|-------------------|----------------|
| **1️⃣ Vision‑Language 多模态模型的可解释性、鲁棒性与安全** | 4、14、20、24、26、33、36、49、55、58 | ‑ 通过神经拓扑图 (graph‑probing) 理解 VLM 内部结构；<br>‑ 以几何曲率与特征对齐 (GRACE) 同时提升 ID/​OOD/​对抗鲁棒性；<br>‑ 仅凭图像级标签即可实现像素级异常定位 (ReAL)；<br>‑ 统一的标注一致性度量 (KαLOS) 为基准评估提供统计保障；<br>‑ 发现并抑制 MCoT 推理中的 “发散思考” 幻觉；<br>‑ 通过因果发现 + 双模安全子空间 (CARE) 主动“修复”不安全通道；<br>‑ VLM   zero‑shot 重排 (pairwise) 在跨视角定位 (CVGL) 中提升 Top‑1；<br>‑ 推理时注入结构化图 (Inference‑time Structural Reasoning) 有效提升 Winoground 组合推理；<br>‑ 通过自监督几何约束让 3D 感知在 MLLM 中“自然出现”(3D‑IDE)。 |
| **2️⃣ 单目 3D 检测 / 立体深度估计的相机内参适应与尺度通用** | 1、10、14、17、23、45、54 | ‑ 将相机内参抽象为语义嵌入 (MonoIA)；<br>‑ 通过相对深度 + 空间可变尺度分支实现 **跨相机** 深度 (UniDAC)；<br>‑ 利用参数空间曲率与特征对齐实现统一鲁棒微调 (GRACE)；<br>‑ 引入 **冲突锚点自监督** 进行事故提前预测 (RiskProp)；<br>‑ 统一强化学习微调框架 (MotionRFT) 将多表征奖励映射到统一语义空间；<br>‑ 融合轻量姿态估计与 LVEF 评估的心脏超声多任务网络 (Follow‑Your‑Heart)；<br>‑ 通过显式形变建模提升农业果实 **6D** 姿态估计 (SEED)。 |
| **3️⃣ 视频生成、时序建模与运动感知的高效扩展** | 2、5、7、40、51、57、58 | ‑ 端到端统一的 **RVOS** 框架 (VIRST) 融合时空特征和动态 anchor；<br>‑ **训练‑free** 的光照轨迹注入实现视频光照可控 (LightCtrl)；<br>‑ 减少注意力与采样步数的 **EFlow** 通过 Solution‑Flow + Gated Local‑Global Attention 使视频 Diffusion 从零训练更快；<br>‑ 通过点轨迹驱动的运动感知遮罩提升 Masked Video Modeling (TrackMAE)；<br>‑ 历史运动先验驱动的 Diffusion 预测模型 (HMPDM) 在 Cityscapes/KITTI 上提升 28% FVD；<br>‑ 结合动作、手‑物交互的 **LOME** 为第一人称交互提供高真实感视频生成；<br>‑ 通过几何自监督实现 3D 知识在 MLLM 中的 **Emergent**（3D‑IDE）。 |
| **4️⃣ 大规模数据集、基准与评测框架的建设** | 3、12、21、30、32、43、54、55 | ‑ 1.5 M 条高质量图表数据 (ChartNet) 为视觉‑语言图表推理提供 **百万级** 监督；<br>‑ 轨道式视觉认知 VQA 体系 (RailVQA‑bench + RailVQA‑CoM) 针对高速铁路场景；<br>‑ 对话式空间协同基准 (COSMIC) 检验 MLLM 在多视角对齐中的局限；<br>‑ 跨语言多模态公务员考试集合 (EuraGovExam) 评测真实世界高难度 VLM；<br>‑ 面向自动驾驶的 **3D Panoptic Occupancy** 基准 (ADMesh + CarlaOcc)；<br>‑ 完整 4D 重建与点云追踪基准 (Complet4R)；<br>‑ 农业果实形变感知基准 (PEAR)；<br>‑ 通过层级视觉‑几何‑语言堆叠提升 3D 推理 (SpatialStack)。 |
| **5️⃣ 医疗影像、健康监测与临床解释** | 15、16、19、41、45、48、59 | ‑ 多任务心脏超声姿态评分网络 (Follow‑Your‑Heart) 可在无外部追踪的情况下提供姿态提示；<br>‑ 旋转不变弱凸岭正则化 (WCRR) 在非笛卡尔 MRI 重建中兼具稳健与效率；<br>‑ **MEDIC‑AD** 通过异常令牌与时序差异令牌实现医学 VLM 的检测、追踪与解释；<br>‑ 人体关键点＋部位标注的 CSAI 数据集 (BKPD) 与两种联合检测‑姿态模型；<br>‑ 基于 YOLOv11 的 **多任务创伤评估** 系统，兼顾分割与五类伤口分类；<br>‑ **TerraSeg** 在 12 种 LiDAR 传感器上自监督学习地面分割，零标注即可达 SOTA；<br>‑ XAttnRes 跨层注意残差提升医用分割网络的泛化。 |
| **6️⃣ 高效训练/推理技巧、参数压缩与激活调控** | 11、18、25、33、44、47、53、56 | ‑ MotiMem 通过运动感知与混合稀疏编码将高分辨率感知的内存开销降低 43%；<br>‑ MultiLoc 将多视角参考一次性并行融合，实现 **实时** 视觉重定位；<br>‑ **Frequency‑Aware Dropout** (FAD) 通过共现分析提升 LoRA‑triggered 文本‑图像概念控制；<br>‑ CARE 通过因果介导 + 双模安全子空间投影实现安全激活调节；<br>‑ 双路径频率结构解耦 + 跨频重组实现低光超分辨率 (DTP) 最高 1.6 dB PSNR 增益；<br>‑ **EVA** 用硬注意力模拟人类视纹转移，在保持分类性能的同时显著提升扫描路径人类相似度；<br>‑ **CRISP** 统一参数重组、压缩与高效微调，实现 4‑5% 组合优势；<br>‑ 对比 SAM2 与轻量 YOLOv8 在电子废弃物组件分割上的实验表明，大模型仍需针对工业任务细调。 |

---

## Ⅱ. 代表性工作细分与核心贡献  

### 1️⃣ 单目 3D 对象检测与尺度深度估计  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Towards Intrinsic‑Aware Monocular 3D Object Detection** | 首次把相机内参抽象为 **语言语义嵌入**，实现跨相机的统一 3D 检测。 | - 利用大语言模型 + 视觉‑语言模型生成 **Intrinsic Embedding**；<br>- **Intrinsic Adaptation Module** 在特征层级注入嵌入，实现特征自适应；<br>- 语义化而非数值化的内参建模。 | 在 KITTI、Waymo、nuScenes 上均刷新 SOTA，KITTI leaderboard +1.18%，多数据集训练提升 +4.46%（KITTI Val）。 |
| **[10] UniDAC: Universal Metric Depth Estimation for Any Camera** | 将 **相对深度 + 空间可变尺度** 分离，使单一模型兼容平面、鱼眼、360° 等多种投影。 | - 轻量 **Depth‑Guided Scale Estimation** 用相对深度指导局部尺度上采样；<br>- **RoPE‑φ** 为等矩形投影加入纬度感知的位置嵌入，纠正失真。 | 在所有跨相机基准（包括 fisheye、equirect）上均领先现有方法，验证了真正的 **“一模型全相机”** 能力。 |
| **[14] The Geometry of Robustness** | 统一 **参数曲率** 与 **特征对齐** 以三路兼顾 ID、OOD、对抗鲁棒。 | - 基于 **Robust PAC‑Bayes** 的自适应权重扰动实现 **flatter minima**；<br>- **Gram‑aligned** 特征对齐损失保持干净/对抗/OOD 特征一致性。 | 在 CLIP‑ImageNet 微调上 ID ↑10.8%，对抗 ↑13.5%，保持 OOD 57.0%（接近零-shot 57.4%）。 |
| **[17] RiskProp** | 用 **collision‑anchored 自监督** 替代人为标注的“异常起点”，实现更平滑的风险曲线。 | - **Future‑frame regularization** 让后帧预测作为软目标反向传播风险；<br>- **Adaptive monotonic constraint** 强制风险随时间非下降。 | 在 CAP 与 Nexar 数据集上刷新 SOTA，风险曲线更连续、可解释性提升。 |
| **[23] MotionRFT** | 将 **多维奖励模型 (MotionReward)** 与 **高效细粒度微调 (EasyTune)** 结合，实现文本到动作的强化微调。 | - 通过 **异构表征 → 统一语义空间** 进行多奖励学习；<br>- **递归梯度依赖** 优化成 **step‑wise** 细粒度更新，显著降低显存。 | FID 0.132（比 MLD 低 22.9%）且显存 22.10 GB，兼顾 ACMDM、HY Motion 多种动作表示。 |
| **[54] Mind the Shape Gap** | 首个提供 **农业果实变形感知 6D Pose** 基准 (PEAR) 与 **显式形变预测** 框架 SEED。 | - 通过 **UV‑level 纹理增广** 在纯合成数据上学习形变；<br>- **Lattice‑deformation** 输出可解释的几何变化。 | 在 8 类水果上 6/8 超越 MegaPose，证明形变建模对农业机器人至关重要。 |

---

### 2️⃣ 3D 场景重建、几何推理与跨视角感知  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[6] SceneExpander** | 在 **真实多视图捕获** 基础上，插入 **自由视角合成图** 并保留全局一致性。 | - **两路蒸馏**：Anchor (稳定原始几何) + Inserted‑view Self‑distillation；<br>- **Test‑time adaptation** 让 feed‑forward 重建模型适应视角错位。 | ETH‑Scenes 与线上数据集的扩展实验显示几何一致性提升，尤其在大视角错位场景。 |
| **[29] HD‑VGGT** | 解决 **高分辨率 3D 重建** 中 token 爆炸与不稳定特征问题。 | - **双分支**：低分辨率全局
