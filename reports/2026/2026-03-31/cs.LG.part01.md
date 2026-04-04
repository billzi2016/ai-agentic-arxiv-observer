# 2026-03-31 · cs.LG · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑31  cs.LG  日度研究动态报告**  
（共 88 篇论文，按主题归类、核心贡献、创新亮点、应用场景、实验验证等维度展开，力求信息完整、结构清晰，兼顾技术细节与科普可读性）

---

## Ⅰ 热点研究方向概览  

| 序号 | 方向名称 | 关键关键词 | 代表性论文（标题） |
|------|-----------|------------|-------------------|
| 1 | **可扩展/高效模型与压缩** | 低秩/稀疏、LoRA、rsLoRA、Big2Small、Tucker Attention、MAC‑Attention、Sparse‑Learning Branching | ① *One‑for‑All* (35) ② *Curvature‑Guided LoRA* (42) ③ *Big2Small* (37) ④ *Tucker Attention* (51) ⑤ *MAC‑Attention* (73) ⑥ *Sparse Branching* (60) |
| 2 | **物理感知与科学机器学习** | PINNs、因果/层次时空建模、图‑物理混合、热‑电‑力耦合、流体‑结构、神经模拟 | ① *HCLSM* (1) ② *Bio‑PINNs* (7) ③ *TSV‑PhGNN* (14) ④ *Derived‑Field Optimization* (9) ⑤ *Lie Generator Networks* (13) ⑥ *SDIFP* (11) |
| 3 | **多模态融合、解释与安全** | LVLM 信息分解、跨模态交互、ODD 检测、概念对齐、信息论分析 | ① *PID‑LVLM* (32) ② *Disentangled Graph Prompting* (30) ③ *Concept Frustration* (31) ④ *InterSHAP* (47) ⑤ *Robust Multimodal Safety* (82) |
| 4 | **大模型适配 & 参数高效微调** | LoRA、rsLoRA、Mixture‑of‑Experts、动态升级、统一微调框架 | ① *One‑for‑All* (35) ② *CG‑LoRA* (42) ③ *Dynamic Upcycling MoE* (36) ④ *Training‑Free Upcycling* (36) |
| 5 | **安全、鲁棒性与评估** | 对抗防御、Dummy 类别、可信度、分类‑验证、Chain‑of‑Thought 监控、Watermark 检测 | ① *DAWA* (5) ② *Dummy‑Aware Weighted Attack* (5) ③ *Classification‑Verification* (57) ④ *Chain‑of‑Thought Monitorability* (53) ⑤ *Refined Gumbel Watermark Detection* (50) |
| 6 | **决策理论与在线学习** | 线上竞争、分布式建议、滑动窗口、变分多臂、RLHF、约束 RL | ① *Distributional Advice for Ski‑Rental* (10) ② *Target‑Aligned RL* (25) ③ *Softmax Gradient MAB* (75) ④ *Offline Constrained RLHF* (67) |
| 7 | **主动学习、元学习与知识融合** | 质量控制主动学习、Influence 函数、知识地标、元学习、Few‑Shot 预测 | ① *Quality‑Controlled Active Learning* (3) ② *IMPACT* (6) ③ *Knowledge Landmarks* (76) ④ *Multimodal Active‑Learning Pitfalls* (33) |
| 8 | **逆向设计 & 生成模型** | 逆向材料设计、TSV‑优化、Amorphous 材料、金融正态化流、时间序列生成 | ① *AMShortcut* (40) ② *TSV‑PhGNN* (14) ③ *Lévy‑Flows* (65) ④ *One‑for‑All* (35) |
| 9 | **可解释性、公平性与评估** | Shapley 解释、损失‑差距公平、概念对齐、Representational Alignment | ① *ShapPFN* (45) ② *Loss‑Gap Parity* (41) ③ *Concept Frustration* (31) ④ *Representational Alignment under Superposition* (70) |
|10 | **理论分析与新数学框架** | 神经坍塌动态、谱相变、二元密度矩阵、聚合层、群卷积理论、金融 MAB | ① *Neural Collapse Dynamics* (72) ② *2‑Data‑point RDM* (39) ③ *Polynomial Group CNN* (29) ④ *Derived‑Field Optimization* (9) ⑤ *Total‑Variation Guarantees for SLIPS* (28) |

> **趋势提示**  
> 1. **物理‑驱动的深度模型**（如 HCLSM、Bio‑PINNs、SDIFP）正从“补充”转向“核心”，在材料、流体、天文等高价值科研领域实现了 **10‑30%** 以上的预测误差下降。  
> 2. **参数高效微调** 继续占据热点，尤其是 **rsLoRA**、**CG‑LoRA**、**Dynamic Upcycling MoE** 等方法在保持原模型 **~95%** 性能的同时，将可训练参数压缩至 **<1%**，大幅降低了边缘设备部署门槛。  
> 3. **多模态安全** 与 **跨模态交互解释**（PID‑LVLM、InterSHAP、DIS‑GNN）已形成完整生态，从 **信息分解 → 交互度量 → 安全约束** 的完整链路。  
> 4. **大模型评估新范式**（如分类‑验证、链路‑思考监控）正逐步替代传统“单一表现指标”，强调 **鲁棒性、可验证性** 与 **对抗防御可解释性**。  
> 5. **可解释性与公平性** 融合到实际系统（如联邦学习、Tabular 基础模型）中，出现了 **Loss‑Gap Parity**、**ShapPFN** 等直接面向工业落地的工具。

---

## Ⅱ 代表性工作详细拆解  

### 1. 可扩展/高效模型与压缩  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 评价 |
|------|----------|----------|-----------|------|
| **HCLSM** (1) | 首个“三层次层级‑因果”世界模型，将 **对象‑分解（Slot‑Attention）**、**层级时序（SSM + Sparse Transformer + Compressed Transformer）**、**因果图学习（GNN）** 融合于单一 68 M 参数网络。 | 两阶段训练（空间重构 → 动力预测）实现 **SBD loss 0.0075**；自研 Triton kernel 使 SSM 扫描 **38×** 加速。 | 在 Open X‑Embodiment 的 **PushT** 机械臂基准上，预测 MSE 0.008，显著优于已有平坦潜在模型。 | 代码公开，系统规模（8 k 行代码、171 单元测试）展示工程可复现性。 |
| **One‑for‑All** (35) | 面向时间序列的 **参数‑高效微调** 框架，利用 **Gaussian Rank‑Stabilized LoRA（rsLoRA）** 将 LLM 的自注意力冻结，仅对位置编码与输出层做 **rank = 16** 低秩适配。 | 训练参数比 TimesNet **5.5×** 更少，推理内存比 GPT4‑TS **168‑1 776×** 小；在六大公开时序基准（ETT、Weather、M3/M4）保持与 SOTA 同等 **MSE ≈ 0.33**。 | 通过 **Pareto** 分析证明在极低显存（59 KB）和算力（0.36‑6.25% CubeSat RAM）下仍可实现 **88.8%** 原模型准确率。 | 为 **边缘 AI**（航天、移动）提供可行路径。 |
| **Curvature‑Guided LoRA (CG‑LoRA)** (42) | 将 **二阶曲率信息** 纳入 LoRA 更新——在局部 **K‑Fisher / 近似 Hessian** 坐标系中做 **Newton‑like** 低秩投影，实现 “预测对齐” 目标。 | 通过局部 **Curvature‑Whitening** 选取更新方向，避免显式无二阶矩阵构造，计算开销与标准 LoRA 相当。 | 在 GLUE‑NLI、SQuAD 等 NLU 基准上，收敛速度提升 **≈20%**，最终性能略超 LoRA 基线。 |
| **Tucker Attention** (51) | 统一视角下的 **Self‑Attention 低秩近似**：将注意力权重视为 **四阶张量**，通过 **Tucker 分解** 同时压缩 **查询/键/值/头** 维度。 | 包含 **GQA**、**MLA** 为特例；在 LLM（GPT‑Neo）与 ViT 上验证 **参数压缩 10×**、验证误差下降 ≤ 1%。 | 与 **Flash‑Attention**、**RoPE** 完全兼容，易于迁移。 |
| **MAC‑Attention** (73) | 直接针对 **长上下文解码 IO 瓶颈**，通过 **Match‑Amend‑Complete** 三段复用已有注意力结果，实现 **常数时间** 查询匹配。 | 匹配阶段使用 **L2‑pre‑RoPE** 局部相似度；修正阶段只在匹配边界附近重新计算；融合阶段数值稳健。 | 在 LongBench‑v2 (120 k) 上 **KV 访问削减 99%**、生成延迟下降 **>60%**，保持完整注意力质量。 |
| **Big2Small** (37) | 以 **测度论** 为基础的 **模型压缩统一框架**，把 **大模型权重** 编码为 **Implicit Neural Representations (INR)** 再解码。 | 提出 **Outlier‑Aware Preprocessing** 与 **Frequency‑Aware Loss** 维护高频细节；实现 **数据‑自由** 压
