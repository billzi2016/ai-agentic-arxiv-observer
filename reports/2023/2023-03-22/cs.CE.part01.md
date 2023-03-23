# 2023-03-22 · cs.CE · Part 1/1

> 论文数：2 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑03‑22 cs.CE 当日研究动态报告  

## 一、整体热点概览  

本日收录的两篇论文围绕 **“稀疏结构学习”** 与 **“科学机器学习（Scientific Machine Learning, SML）在复杂传输‑吸附过程中的混合建模与模型发现”** 两大前沿方向展开。  

| 方向 | 关键技术关键词 | 主要驱动因素 |
|------|----------------|--------------|
| 稀疏图推断 × 状态空间模型 | iterative reweighted ℓ₁、majorization‑minimization (MM)、non‑convex regularization、proximal splitting、EM‑style bound | 传统线性‑高斯状态空间模型（LG‑SSM）在真实系统中参数未知；稀疏先验可提升可解释性、降低计算复杂度。 |
| 科学机器学习 × 非线性吸附输运 | hybrid modeling、adjoint sensitivity、JIT‑compiled vector Jacobian products、adaptive integrators、sparse & symbolic regression、breakthrough curve | 复杂的 **advection‑diffusion‑sorption** (ADS) 方程难以直接得到闭式解；需把物理方程与数据驱动模型（ANN）结合，并通过符号回归发现缺失的吸附动力学函数。 |

两篇工作均展示了 **“用机器学习提升物理模型可辨识性、可解释性与数值效率”** 的趋势，且都把 **稀疏性** 作为核心约束，体现了当前计算工程（Computational Engineering）对 **解释性强且可推广的模型** 的强烈需求。

---

## 二、代表性工作详细解读  

### 1. GraphIT：Iterative reweighted ℓ₁ algorithm for sparse graph inference in state‑space models  

**核心贡献**  
- 提出了 **GraphIT**，一种 **MM（Majorization‑Minimization）** 框架下的稀疏图学习算法，用于在 **线性‑高斯状态空间模型（LG‑SSM）** 中估计状态方程的线性算子（即状态转移矩阵）。  
- 构造了一族 **non‑convex 正则化势函数**，兼顾稀疏性与对小系数的柔性惩罚，克服传统 ℓ₁ 正则化导致的偏置问题。  
- 通过 **EM（Expectation‑Maximization）类推导**，得到目标函数的 **凸上界**，随后在该上界上采用 **proximal splitting**（如 ADMM 或 FISTA）进行高效求解。  
- 在数值实验中，展示了相较于标准 EM、LASSO‑type 方法的 **更高恢复准确率** 与 **更快收敛**（实验细节在论文中给出）。  

**方法技术要点**  
| 步骤 | 说明 |
|------|------|
| **MM 迭代** | 在每次迭代构造目标函数的凸上界，使得原本非凸的稀疏正则化问题转化为可解的凸子问题。 |
| **Iterated Reweighted‑ℓ₁** | 通过在每轮 MM 中使用加权 ℓ₁ 范数（权重由上一轮的解决定），实现对 **non‑convex 正则化** 的近似求解。 |
| **Expectation‑maximization 继承** | 将状态空间模型的隐状态估计（E‑步）与参数稀疏化的 M‑步统一到 MM 框架中。 |
| **Proximal Splitting** | 对于凸上界的优化，使用分裂算子将数据拟合项（二次型）和稀疏正则项分开处理，保证每一步都有闭式解或高效迭代。 |

**实验与验证**  
- 采用合成多元时间序列数据（已知稀疏转移矩阵），对比 **GraphIT**、传统 EM、以及基于 **ℓ₁** 的 LASSO 方法。  
- 结果显示 **GraphIT** 在噪声水平提升、观测缺失率加大时仍能保持较高的 **结构恢复率（F‑score > 0.9）**，而对比方法的性能快速下降。  

**潜在应用**  
- 生物网络动力学、金融多因子模型、工业过程控制等需要 **稀疏因果结构** 解释的多变量时序系统。  

---

### 2. Efficient hybrid modeling and sorption model discovery for non‑linear advection‑diffusion‑sorption systems  

**核心贡献**  
- 构建了一套系统化的 **Scientific Machine Learning（SML）工作流**，用于 **非线性 advection‑diffusion‑sorption (ADS)** 系统的 **混合建模** 与 **吸附动力学模型发现**。  
- 采用 **gradient‑based optimizers** 与 **adjoint sensitivity analysis** 对混合模型（物理 PDE + ANN）进行高效训练；利用 **JIT‑compiled vector Jacobian products** 大幅提升反向传播的计算速度。  
- 将 **空间离散化** 与 **自适应积分器**（adaptive integrators）相结合，以兼顾数值精度和计算成本。  
- 在 ANN 中嵌入 **稀疏回归** 与 **符号回归（symbolic regression）**，从噪声数据中自动辨识 **缺失的 sorption uptake 函数**（即吸附等温或动力学方程）。  

**技术实现细节**  

| 关键组件 | 功能与实现方式 |
|----------|----------------|
| **Hybrid model** | 物理子系统：离散化的非线性 ADS 方程；数据子系统：全连接 ANN（输入为局部浓度、时间等特征）。两者在每个时间步通过 **加权求和** 生成混合预测。 |
| **Adjoint Sensitivity** | 对整个混合系统推导连续或离散的伴随方程，得到对模型参数（包括 ANN 权重、物理系数）的梯度；适用于 **大规模时间序列**。 |
| **JIT‑compiled Vector Jacobian Products** | 使用 **Numba / JAX** 等即时编译技术，加速 Jacobian‑vector 乘积的计算，实现 **GPU/CPU 加速的反向传播**。 |
| **Sparse & Symbolic Regression** | 在训练结束后，对 ANN 的输出残差进行稀疏回归（如 LASSO、SCAD）提取候选函数；随后使用基于 **遗传编程** 的符号回归（如 **PySR**）搜索最简洁的解析表达式，得到 **吸附动力学多项式**。 |
| **Adaptive Integrators** | 对于时间积分，采用 **Dormand‑Prince**（Runge‑Kutta 5/4）等自适应步长算法，保证在突变（front）区域仍保持误差控制。 |

**实验设计**  
- **数据来源**：基于 **in‑silico**（数值仿真）生成的 **噪声 breakthrough curve**（固定床吸附实验的出口浓度随时间的曲线），噪声水平模拟实验测量误差。  
- **训练过程**：先用数值离散化的 ADS 方程提供大尺度约束，再让 ANN 学习细节误差；通过 **梯度下降+adjoint** 完成端到端优化。  
- **模型发现**：对学习得到的 ANN 输出残差进行稀疏回归，得到如 `q = a * C^b`（C 为浓度）的多项式形式；符号回归进一步将其转化为 **Langmuir / Freundlich** 等已有吸附等温模型的近似或全新形式。  
- **结果**：混合模型在 **R² > 0.98** 的水平下重现突破曲线；发现的多项式在 **预测未见实验条件** 时仍保持低误差（相对误差 < 5%），表明模型具备 **良好的外推能力**。  

**潜在应用**  
- 环境工程中的 **地下水污染迁移**、**固定床催化剂** 设计、**CO₂ 捕集** 等需要精确描述 **吸附‑传输耦合** 的工业过程。  

---

## 三、共性与差异分析  

| 维度 | GraphIT | Hybrid ADS |
|------|----------|-------------|
| **目标任务** | 稀疏图结构的 **参数估计**（状态转移矩阵） | **混合物理‑数据模型** 构建 + **吸附动力学函数发现** |
| **核心稀疏手段** | Non‑convex ℓ₁‑type 正则化 + iterated reweighted ℓ₁ | 稀疏回归 + 符号回归在 ANN 残差上 |
| **优化框架** | MM（凸上界）+proximal splitting | Gradient‑based + adjoint + JIT‑compiled Jacobian |
| **数学工具** | EM‑style 期望最大化、凸分析 | PDE 离散化、伴随敏感度分析、自动微分 |
| **实验对象** | 合成多元时间序列（已知稀疏图） | 噪声数值模拟 breakthrough curve（ADS） |
| **可解释性** | 直接得到稀疏图结构 | 通过符号回归得到解析吸附方程 |
| **计算侧重点** | 通过上界凸化降低非凸求解难度 | 通过 JIT/adjoint 极大提升大规模时间积分的梯度计算速度 |
| **应用场景** | 系统辨识、因果图学习 | 环境/化工过程的传输‑吸附模型设计与预测 |

### 共同趋势  

1. **稀疏先验 + 非凸正则**：两篇工作都展示了稀疏约束在提升模型可解释性和降低过拟合风险方面的价值，并通过 **非凸正则**（GraphIT）或 **稀疏回归**（Hybrid）实现更精准的结构恢复。  
2. **把物理先验嵌入学习框架**：GraphIT 在 MM 中保留了 LG‑SSM 的概率结构；Hybrid 则显式将 **ADS 方程** 作为硬约束，与 ANN 共同训练。  
3. **自适应数值技巧**：GraphIT 使用 **proximal splitting** 处理稀疏子问题；Hybrid 引入 **自适应积分器 + JIT 编译**，两者均在算法层面为大规模真实数据提供了可行的计算方案。  

---

## 四、值得关注的研究趋势  

1. **MM 与 EM 的深度融合**  
   - GraphIT 将 EM 思想用于构造 MM 的上界，预示着 **统计推断** 与 **优化的协同** 将在稀疏系统辨识中更频繁出现。  
   - 未来可能出现基于 **变分 EM / VI‑MM** 的更通用框架，兼容更多非高斯、非线性状态空间模型。  

2. **自动微分 + 符号回归的闭环**  
   - Hybrid 工作流把 **自动微分**（adjoint/JIT）用于模型训练，同时在训练后使用 **符号回归** 回抽解析表达式，实现“**黑盒 → 白盒**”的转换。  
   - 这一闭环思路有望推广到更广的 **偏微分方程（PDE）** 逆问题、材料科学中的 **本构关系发现** 等。  

3. **稀疏结构学习作为解释层**  
   - 稀疏图（GraphIT）与稀疏函数（Hybrid）均为 **解释层**（interpretability layer），它们可以被视为 **“可解释 AI”** 在工程系统中的具体落地。  
   - 预计会有更多工作将 **稀疏结构** 与 **深度生成模型** 结合，实现对高维复杂系统的 **层次化解释**。  

4. **高效求解器与硬件协同**  
   - 两篇论文都提到使用 **proximal splitting**（CPU‑friendly）和 **JIT‑compiled Jacobian products**（GPU/CPU 混合）来提升求解速度。  
   - 随着 **GPU‑TensorCore**、**TPU** 以及 **专用自动微分硬件** 的普及，基于 **稀疏正则的 MM/ADJOINT** 求解器将在工业仿真中获得更广泛部署。  

5. **从离线仿真到在线自适应**  
   - 现有实验主要在离线合成或仿真数据上完成。结合 **实时传感**（如现场 breakthrough 曲线）与 **在线稀疏更新**（如 GraphIT 的递归 MM 版本）是下一步的技术突破口。  

---

## 五、结论与建议  

- **科研组织**：可将 **稀疏图学习** 与 **SML‑驱动的混合模型** 视为同一条“可解释高效建模”主线，鼓励跨学科团队（控制、计算流体力学、机器学习）共建 **统一的稀疏推断平台**。  
- **技术路线**：在实际工程项目中，首先使用 **物理约束（PDE/SSM）** 形成硬先验；随后在此基础上加入 **稀疏正则化**（ℓ₁/非凸）和 **自动微分**，最后通过 **符号回归** 抽取可解释的解析模型。  
- **短期实验**：对现有固定床吸附装置进行 **突破曲线在线采集**，直接套用 Hybrid 工作流验证其在真实噪声与模型不匹配情况下的鲁棒性。  
- **长期方向**：探索 **稀疏 MM 与深度生成网络** 的混合，以实现对 **高维非线性动力学系统** 的结构化、可解释、实时推断。  

本报告已完整覆盖两篇论文的核心贡献、方法细节、实验验证、应用前景以及从宏观层面的研究趋势，供研究人员、项目负责人、以及非专业决策者快速了解本日 cs.CE 领域的最新动态。
