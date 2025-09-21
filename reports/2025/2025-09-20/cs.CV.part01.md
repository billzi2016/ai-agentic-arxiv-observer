# 2025-09-20 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑20 cs.CV 研究动态报告  

## 一、热点概览  

| 热点方向 | 主要研究动机 | 关键技术突破 | 代表性论文（篇号） |
|----------|--------------|--------------|-------------------|
| **（1）视觉‑语言模型（VLM）效率与鲁棒性** | 大模型在移动端、实时交互场景（AR/VR、自动驾驶、机器人）受限于算力和显存；同时模型易出现选项偏置、Hallucination 等可靠性问题。 | • 人眼凝视作为天然稀疏信号（**GazeVLM**）<br>• 通过查询‑驱动稀疏感知（**SQS**）提升 BEV/3D 任务效率<br>• 轻量化稀疏注意力 **FG‑Attn**、KV‑Cache 压缩 **KV‑Efficient VLA**<br>• 选择偏置对策 **Selection‑Bias‑of‑LVLMs**<br>• 基于 Next‑Token‑Probabilities 的 Hallucination 检测 **NTP‑Hallucination** | 1, 2, 20, 58, 59, 53 |
| **（2）扩散模型在视频/图像生成中的高效化** | 传统扩散需要数十步采样、显存占用大，难以满足实时或大分辨率需求。 | • 一步扩散实现 **OS‑DiffVSR**（视频超分）<br>• 细粒度稀疏注意 **FG‑Attn** 将计算压缩至 1.5×<br>• 通过 **Rectified Flow** 单步采样 **RFfusion**（图像融合）<br>• 结合人体凝视点与连贯帧的 **Follow‑Your‑Emoji‑Faster**（人像动画）<br>• 基于实例‑组装注意力的 **InstanceAssemble** 解决 Layout‑to‑Image 精细布局问题 | 7, 10, 14, 27, 42 |
| **（3）3D 语义场景生成与补全** | 机器人导航、AR/VR 需要同时完成场景完备、扩展与生成，且需跨室内/室外、跨 LiDAR 与 RGB 等域。 | • **Octree Latent Semantic Diffusion**：双 Octree 表示 + 两阶段结构/语义扩散，实现一次模型对 indoor 与 outdoor 场景的 **completion / extension / generation**（零样本外推）<br>• **SlowFast‑SCI**：慢‑快双阶段深度展开，实现 70% 参数/FLOPs 降低且对 OOD 相机自适应 5.79 dB PSNR 提升<br>• **ST‑GS**：空间‑时间 Gaussian Splatting + 双模注意力，显著提升 3D 语义占用预测的时空一致性 | 4, 8, 15 |
| **（4）跨模态医疗影像与诊断** | 医学影像标注昂贵、隐私受限；生成式模型易出现记忆泄漏、假象。 | • **MedCutMix**：病灶感知的跨模态 CutMix，提升四大放射学下游任务<br>• **3DPain**：3D 可控合成疼痛面孔，提供 82.5k 条带 AU、PSPI、热图的标注<br>• **DeepSSIM**：自监督记忆检测指标，F1 提升 52%<br>• **VC‑Inspector**：参考‑自由视频字幕事实评估，基于可控错误语料库实现高人类相关性<br>• **Phrase‑grounded Fact‑checking**：对自动生成的胸片报告进行定位‑级事实核查 | 34, 46, 19, 13, 60 |
| **（5）自动驾驶与稀疏感知** | 需要高效的 BEV/3D 感知，同时覆盖多视角、稀疏激光与相机融合，且保证对道路拓扑的语言理解。 | • **SQS**：查询‑驱动的 3D Gaussian 预训练，实现占用预测 + 3D 检测性能显著提升<br>• **ST‑GS**（同上）直接用于占用预测<br>• **Are VLMs Ready for Lane Topology Awareness?**：系统化评估 VLM 对道路拓扑的理解，发现仍是瓶颈<br>• **KV‑Efficient VLA**：针对长序列视觉‑语言‑动作模型的 KV‑Cache 压缩，降低 24% FLOPs | 20, 15, 33, 59 |
| **（6）行为监测与健康评估** | 老年跌倒、神经退化疾病、手部交互等场景对实时、隐私友好、无穿戴式感知有强需求。 | • **Thermal‑based Fall Detection**（BiConvLSTM+多重注意力），在 TSF 数据集上 ROC‑AUC 99.7%<br>• **Handwriting Assessment via Time‑Series‑to‑Image**：时间序列 + 图像双模 ResNet50，PD 检测 F1 达 98%<br>• **Lattice Boltzmann Model (LBM)**：像素动态建模用于点追踪，实时在线适配 TAP‑Vid、RoboTAP<br>• **I2S (Interact2Sign)**：3D 手姿 + 手势特征实现 97.5% F1 的用户鉴别，模型 <4 MB、推理 0.1 s | 3, 1, 12, 16 |
| **（7）数据集/基准建设** | 细分任务缺少大规模、跨语言/跨场景、结构化标注的公开数据，限制模型泛化。 | • **CommonForms**：55k 文档、450k 页面的大规模表单字段检测数据集 <br>• **Seeing Culture Benchmark**：东南亚 7 国 138 类文化 artefacts 的 VLM 文化推理/定位基准 <br>• **PM25Vision**：11k 街景图 + 11 年 3 k 站点 PM2.5，提升空气质量视觉估计标注粒度 <br>• **AT‑USTC**：403k 多时段、多服装、RGB+IR 的 Anytime ReID 数据集<br>• **CAMBench‑QR**：结构化 QR‑code 解释基准，提供细粒度 CAM 结构评价 | 6, 9, 11, 30, 48 |
| **（8）可解释/安全/鲁棒学习** | 生成式模型、检测模型在真实系统中的可信度仍不足。 | • **FakeChain**：多步/混合 Deepfake 基准，揭示检测模型只依赖最终步骤特征的局限 <br>• **ADVEDM**：细粒度扰动只改动关键目标物体，实现更具隐蔽性的 VLM 对抗 <br>• **Mirror‑CFE**：在分类器特征空间直接生成对称镜像式反例，提供更忠实的决策边界解释 <br>• **ProtoVQA**：原型‑驱动 VQA，兼顾答案与可视化证据 <br>• **CSL**：基于置信分布的伪标签选择，使半监督分割避免过度自信 | 21, 32, 55, 38, 44 |
| **（9）高效跨模态对齐（非自然图像）** | 高光谱、医学、城市场景等非 RGB 场景的视觉‑语言对齐仍是空白。 | • **Learning Hyperspectral Images with Curated Text Prompts**：CLIP‑style 对齐，只微调 0.07% 参数即在 Indian Pines、Pavia‑U 上实现 +0.9% OA 及 Kappa 增益 <br>• **CIDNet**：彩色度‑强度分解 + 双‑Transformer 在 CASSI 重建中实现光照不变的光谱恢复 <br>• **MedGS**：基于 3D Gaussian Splatting 与光线模型的内镜 3D 重建，可实现真实光照下的组织编辑 | 61, 41, 54 |

> **小结**：本日 61 篇论文聚焦在 **模型效率、跨模态对齐、生成式可控性、三维语义理解、行为健康监测** 四大核心方向，并伴随 **大规模数据集建设** 与 **可解释/安全评价基准** 的快速推进，形成了多条相互交叉的技术路线。

---

## 二、方向细分与代表性工作  

### 1. 视觉‑语言模型（VLM）效率与鲁棒性  

#### 共性进展  
- **稀疏感知**：将计算重点转向少数关键视觉区域（人眼凝视、查询点、稀疏 KV），在保持或提升答案质量的前提下显著降低 FLOPs 与显存。  
- **模块化、Plug‑and‑Play**：大多数方法不改动原有模型内部结构，仅在前后端加入轻量模块（如 Gaze‑ROI、KV‑Chunk、稀疏注意），实现“一键加速”。  
- **鲁棒性评估**：新基准（FakeChain、Selection‑Bias‑of‑LVLMs、V‑CECE）系统性揭示了模型对 **多步伪造、选项偏置、概念误导** 的脆弱性。

#### 关键论文  
| 论文 | 任务/场景 | 方法亮点 | 实验/结果 |
|------|-----------|----------|------------|
| **[2] GazeVLM** | VLM 视觉问答（VOILA‑COCO） | 人眼凝视提取 ROI + 低分辨率全局视野 → 类似人类“中心‑周边”感知；无需模型改动 | Token 数下降 93.1%，FLOPs ↓50%，GPT‑4o 评估的答案质量高于全分辨率基线 |
| **[20] SQS** | 稀疏感知 BEV/3D 预测 | 预训练阶段预测 3D Gaussian Query，利用自监督重建多视图图像+深度；Fine‑tune 时通过 Query Interaction 融合 | Occupancy mIoU ↑1.3，3D 检测 NDS ↑1.0，训练/推理均保持轻量 |
| **[58] NTP‑Hallucination** | VLM 幻觉检测 | 仅使用 Next‑Token‑Probability（NTP）特征训练轻量机器学习模型，结合语言 NTP 进一步提升 | 与强 V
