# 2026-02-13 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑13 cs.CV 每日研究动态报告**  
（共 67 篇论文，按研究热点划分，详述核心贡献、技术要点、实验设置与结果，兼顾科普性说明）

---

## 一、热点概览

| 热点领域 | 主要趋势 | 代表性工作（篇号） |
|----------|----------|-------------------|
| **医用影像与临床语言互联** | • 细粒度解剖/病理定位<br>• 语言否定（negation）处理<br>• 区域化脑龄预测与报告生成 | 1、2、18、22、28、63 |
| **跨模态感知 & 多模态大模型（MLLM）** | • 检索增强生成 / RAG 结构化记忆<br>• 视觉 token 压缩、轻量化<br>• 评价体系（RADAR、RTWI）<br>• 零样本/少样本适配 | 11、19、30、33、34、41、42、46 |
| **高效扩散模型 & 采样加速** | • 一步/少步生成 + 检索增强<br>• 训练‑free/调参‑free 加速框架<br>• 稀疏注意力与量化 | 12、25、48、59、67 |
| **鲁棒感知与天气/外观迁移** | • 外观‑不变感知接口（DINOv3）<br>• 迁移学习针对云、雨、光照等 OOD 场景<br>• LiDAR‑辅助自监督提升 2D 编码器鲁棒性 | 3、4、8、14、31、38 |
| **3D 重建、几何更新与点云处理** | • 共享模态转换（SAR↔光学）<br>• 3D 高速 Gaussian Splatting 与几何约束<br>• 时间反向采样与运动先验蒸馏<br>• 端到端视觉–语言 2D/3D 融合 | 5、27、36、40、53、55 |
| **弱监督/自监督新范式** | • 基于伪标签的 CAD 程序合成<br>• 自监督姿态不变 rigging<br>• 颜色/形状自监督对齐（事件、LiDAR）<br>• 伪标签驱动的树冠分割 | 7、20、21、24、44、45 |
| **评价、基准与安全驱动** | • 层级因果解释用于针对性微调（NAST）<br>• 事件流 Visual Place Recognition（EPRBench）<br>• 在线无参考评估（Flowchart‑2‑Code）<br>• 目标跟踪失效检测的序列假设检验 | 2、34、39、61、66 |

> **科普提示**：  
> - *Negation*（否定）在医学报告中常出现（如 “未见肺炎”），但视觉‑语言模型容易把 “未见” 当作 “见”。本日一篇工作（2）用因果解释定位模型层对否定的贡献，随后按层加权微调，实现了显著的正负判别提升。  
> - *共享模态*（3）指把光学图像与 SAR（雷达）图像映射到同一通道数的表示，便可直接使用已有的普通图像匹配网络（如 RoMa）而不必重新训练。

---

## 二、细分方向与代表性工作

### 1. 医学影像 & 临床语言互联
| 论文 | 核心贡献 | 方法亮点 | 任务/数据 | 关键实验 |
|------|----------|----------|-----------|----------|
| **1. Insertion Network for Image Sequence Correspondence** | 将切片序列对应建模为“插入”过程，提升 3D CT 切片定位精度（误差 ↓ 8.4 mm → 5.4 mm）。 | 使用 slice‑to‑slice attention，对每个切片生成上下文编码，再预测最佳插入位置。 | CT 全身切片定位（body part regression 对标）。 | 在公开标注切片上对比，误差降低 35%。 |
| **2. Layer‑Specific Fine‑Tuning for Improved Negation Handling in Medical VLMs** | 提出医学否定基准，展示现有 VLM 在否定上表现差；用因果追踪效应（CTE）对每层梯度加权（NAST），显著提升“否定‑判别”。 | 先构造带属性层级的否定数据（位置、严重程度），再用 CTE 计算每层对否定的因果贡献，对梯度进行比例缩放。 | Radiology 报告‑图像对齐任务；代码已公开。 | 在新建 negation‑benchmark 中，AP 提升约 12%。 |
| **18. ReBA‑Pred‑Net: Weakly‑Supervised Regional Brain Age Prediction** | “Region‑wise 脑龄”预测框架（Teacher‑Student），并引入两种间接评估指标 HCS 与 NDC，验证地区性老化模式。 | Teacher 产生软标签，引导 Student 同时满足临床一致性约束（同功能区变化相近）。 | 多中心 MRI（多种 backbone）。 | 在 4 种 backbone 上均显著提升 HCS 与 NDC，表明跨站点泛化。 |
| **22. MMRad‑22K** | 首个结构化多模态证据库，将局部文字观察、解剖坐标、图像证据与完整报告配对，提升报告生成质量。 | 将 evidence 按区域组织，直接喂给统一 LVLM（如 LLaVA）进行多任务微调。 | Chest X‑ray（22 k 报告），每例提供标注区域坐标。 | 基于 LLM‑backbone，报告 BLEU、Clinical AUC 均超 5% 以上。 |
| **63. Handling Supervision Scarcity in Chest X‑ray Classification** | 通过不均衡多标签学习 + 零样本 OOD 预测，实现长尾 + OOD 双任务首位。 | 长尾使用类别平衡 loss；零样本通过 CLIP‑style 语义映射无监督预测。 | PadChest‑derived 36 类 CXR，30 类训练 / 6 类零样本评估。 | mAP (macro) 在公开榜单上第一，尤其在 OOD 类别上保持 >0.6 的 AP。 |
| **28. MMRad‑22K**（同上） | 与 22 同属结构化证据方向，着重展示证据的多模态组织对报告质量的提升。 |

**趋势**：从**切片级定位 → 结构化证据 → 区域化脑龄**，研究正逐步细化医学视觉‑语言的输入信息，以匹配临床阅读的“逐区审查”工作流；同时**因果解释 + 层级微调**为安全关键任务提供可解释的适配手段。

---

### 2. 跨模态感知 & 多模态大语言模型（MLLM）
| 论文 | 核心贡献 | 方法/数据 | 结果亮点 |
|------|----------|-----------|----------|
| **11. Vision Token Reduction via Attention‑Driven Self‑Compression (ADSC)** | 仅利用 LLM 自身注意力机制，在特定层统一下采样视觉 token，省去额外评分网络；在 LLaVA‑1.5 上实现 FLOPs ↓ 53.7%，KV‑cache ↓ 56.7%，性能仅损失 1.8%。 | 在 LLM 的 self‑attention 里直接截取 token，形成瓶颈层促使信息压缩。 | 多任务 benchmark（VQAv2、ScienceQA等）均优于传统 pruning。 |
| **19. VimRAG: Multimodal Memory Graph for Retrieval‑Augmented Generation** | 将检索证据组织为 DAG，依据拓扑位置分配 token 预算，实现视觉‑语言长上下文推理。 | Graph‑Modulated Visual Memory Encoding + Graph‑Guided Policy Optimization。 | 在 5 大 multimodal RAG 基准上均刷新 SOTA（+4%~8%）。 |
| **30. RADAR** | 提出 **Soft Discrimination Score** 及 15K+ 多模态混合基准，首个 0‑shot评估 MLLM 感知 vs 推理非对称发展。 | 通过大规模统计对比不同模型/规模/数据量的能力成长曲线。 | 揭示 7B‑12B 模型在推理上提升快于感知，指导后续 pre‑training 设计。 |
| **33. Reliable Thinking with Images (RTWI)** | 解决 TWI（图像‑链式思考）中“噪声思考”问题，统一评估视觉/文本线索可靠性并进行过滤投票。 | 文本‑中心的可靠性估计 + 多模型投票；在 7 个基准上降低错误率 12%~18%。 |
| **34. EPRBench** | 首个专注于 **Event‑stream Visual Place Recognition** 的 benchmark（10K 事件序列），并提供 LLM‑生成的场景描述作跨模态桥梁。 | 同时评测 15 种 VPR 方法；提出基于 LLM 的 “文本‑引导 token 选取”。 | 在复杂光照/高速运动下，LLM‑辅助方法提升 Recall@1 约 9%。 |
| **41. ASID‑1M & ASID‑Verify** | 1M 条结构化视听指令数据集 + 自动化质量验证管线，训练的 **ASID‑Captioner** 在 7 大音视频基准上达到或超越 Gemini‑3‑Pro。 | 多属性/多模态指令，交叉模态一致性检测；SFT + LoRA 微调。 | 生成质量提升 5%~9%（BLEU、CIDEr）。 |
| **42. TCMax** | 通过 **Total Correlation Neural Estimation** 最大化多模态特征与标签的总体互信息，有效缓解模态竞争。 | MINE‑based TCNE → 超参数‑free 损失 TCMax。 | 在多模态分类（Vision+Audio+Text）上，准确率提升 2%~4%。 |
| **46. Human‑Aligned MLLM Judges for Fine‑Grained Image Editing Evaluation** | 将 MLLM 细粒度拆解为 12 项评估因子，构建人类验证基准，证明 MLLM 评估与人类高度一致。 | 通过 factor‑wise 对齐与显式解释，提高评估可解释性。 | 传统指标（PSNR、SSIM）与人类评分相关性 < 0.4，而 MLLM‑Judge > 0.78。 |

**趋势**：  
1. **Token‑级压缩**（ADSC）在保持语言模型表现的同时大幅降低计算成本，适配真实部署（尤其移动/边缘）。  
2. **结构化记忆/图谱**（VimRAG、RADAR）实现了长上下文、跨模态检索的高效组织，解决了 RAG 在视觉长序列上的瓶颈。  
3. **评估体系**（RTWI、RADAR、MLLM‑Judge）正从单一准确率转向**可靠性、可解释性**，为安全关键应用奠基。

---

### 3. 高效扩散模型 & 采样加速
| 论文 | 关键创新 | 评估设置 | 主要收益 |
|------|----------|----------|----------|
| **12. ImageRAGTurbo** | 检索增强“一步”扩散；在 UNet 的 **𝓗‑space** 引入检索‑adapted adapter，利用检索例子降低 denoising 步数。 | 与 DreamBooth、Stable Diffusion 1‑step 对比；Fidelity（FID）≈0.98×，Latency ↓ 60%。 |
| **25. PixelRush** | 训练‑free “patch‑based一次性”生成；无需多轮 inversion，提出噪声注入 + 无缝 blending 消除拼接伪影。 | 4K 图像生成时间 20 s（10‑35× 速率提升），FID 与原始 512×512 模型相近。 |
| **48. Curriculum‑DPO++** | 将 **Curriculum‑DPO** 的数据难度排序与 **模型容量层级**（逐层解锁、LoRA‑rank 递增）相结合，提升文本‑图像偏好学习效率。 | 在 9 项常用文本‑图像基准上，文本对齐 score ↑ 3‑5%，美学评分 ↑ 2‑4%。 |
| **59. AdaCorrection** | 在 Diffusion Transformer 采样时动态估计缓存有效性，插值混合旧缓存与新激活，保持 FID 接近原始且提升 1.3‑2× 推理速度。 | 在 ImageNet‑1000、VideoDiffusion 上验证。 |
| **67. SpargeAttention2** | 训练可稀疏注意力：Hybrid Top‑k+Top‑p 掩码 + 蒸馏目标；实现 95% 注意力稀疏度，生成质量不变。 | 视频扩散模型上 16.2× 注意力加速，Fidelity (FID) 只微升 0.2%。 |

**趋势**：  
- **检索增强**（ImageRAGTurbo）与 **一次性高分辨率**（PixelRush）正打通“数据‑先验‑模型”三者的协同，显著削减采样步数。  
- **训练‑free / 低成本微调**（Curriculum‑DPO++、AdaCorrection）让大模型在资源受限环境仍能快速适配用户偏好。  
- **稀疏注意力** 与 **量化**（QuEPT、SpargeAttention2）成为降低 Transformer 计算量的主流手段。

---

### 4. 鲁棒感知与天气/外观转移
| 论文 | 主要贡献 | 实验场景 | 关键结论 |
|------|----------|----------|----------|
| **3. Matching of SAR and optical images** | 通过 **共享模态转换**（同通道数、相似度最大化）把 SAR 与光学图像映射到统一空间，使用 RoMa/DeDoDe 直接匹配。 | MultiSenGE 数据集（SAR+光学），对比图像‑翻译 + 传统特征。 | 匹配准确率提升 12%~18%，且无需为 SAR 重新训练匹配网络。 |
| **4. LiDAR‑Anchored Collaborative Distillation** | 让 2D 图像编码器在 **LiDAR‑自监督** 下学习，提升噪声/恶劣天气下的视觉鲁棒性。 | 多种天气（雨、雪、雾）下的检测/分割任务。 | 在雨天检测 AP ↑ 7.4%，整体鲁棒性提升 15% 以上。 |
| **8. The Constant Eye (navdream benchmark)** | 使用像素对齐的风格迁移生成极端外观 OOD 场景，评估现有规划器的外观鲁棒性；提出 **Frozen DINOv3** 视觉特征作为统一感知接口，实现零调优跨规划器稳态。 | 10+ 规划模型（回归、扩散、评分）在 navdream OOD 条件下平均性能下降 < 2%（对比原始 > 30%）。 | 证明外观‑不变特征是提升自动驾驶 OOD 稳健性的关键。 |
| **14. CBEN – Cloud‑Robust Remote Sensing** | 新数据集 **CBEN** 包含云遮挡光学 + 雷达配对，用于训练云‑鲁棒遥感模型。 | Multi‑spectral/雷达组合；在 Cloudy 测试集上，基线 AP 降 23‑33%；使用 CBEN 训练后恢复 ↑ 17‑28
