# 2023-04-10 · cs.DS · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑04‑10 cs.DS 研究动态报告  

---  

## 一、当日热点方向概览  

| 方向 | 主要研究问题 | 代表性技术 | 关联应用/场景 |
|------|--------------|-----------|---------------|
| **大规模模型的稀疏化与加速** | 何以在特征维度远大于序列长度时，仍能保持注意力矩阵的质量？ | 随机化/确定性稀疏化算法、对称 Logit 矩阵假设、近似保持 \(\exp(XX^\top)\) | 大语言模型（LLM）推理、内存/算力受限的部署环境 |
| **图算法的近似数据结构** | 在保持查询精度的前提下，如何压缩距离/路径信息的存储？ | 路径报告距离预言机（PRDO）新构造、近似距离保持子图、稀疏化技巧 | 网络路由、图查询服务、分布式系统的局部搜索 |
| **一阶信息下的凸优化** | 只使用梯度（而非 Hessian）能否实现与二阶方法同等的迭代效率？ | 基于 quasi‑Newton 的内部点法、预条件器的相对离心度度量、渐进自协变量 (self‑concordant) 障碍函数 | 大规模线性规划、半定义规划（SDP）求解、机器学习模型训练 |
| **组合结构的计数与枚举** | 给定长度、字母表和子序列要求，如何高效计数、排序、枚举通用词？ | 动态规划 + 线性时间递推、延迟 \(O(n\sigma)\) 的枚举 | 编码理论、序列设计、密码学中的抗碰撞构造 |
| **细粒度复杂性（Fine‑grained Complexity）** | All‑Pairs Max‑Flow 的真正时间下界是多少？ | Las‑Vegas 随机组合算法、对比 SETH/​NSETH 的不可约性框架 | 网络流分析、容量规划、理论计算复杂性 |
| **少子图（Minor‑Free）网络的分布式计算** | 在 CONGEST 模型下如何实现低直径分解和路由的确定性算法？ | 多轮局部聚合 + 指数路由、在去除固定 Minor 的图中利用高导度点 | 大规模分布式系统、图计算平台、无线/传感网络 |
| **公平子模优化** | 在满足群体公平约束的前提下，如何最大化单调子模函数？ | 随机化解的分布式近似、上下阈值约束、常数大小的基集 \(b\) | 数据摘要（summarization）、推荐系统、社会计算中的公平性 |

> **总体趋势**：  
> 1. **从二阶到一阶**：第 3 篇工作展示了仅靠梯度即可实现高效内部点法，表明在大规模凸优化中，二阶信息的获取成本正在被一阶近似所取代。  
> 2. **稀疏化成为通用技术手段**：无论是 LLM 注意力（第 1 篇）还是图距离数据结构（第 2 篇），研究者均通过选取少量“代表”特征/边来压缩原始对象，保持误差在可接受范围内。  
> 3. **确定性分布式算法的复兴**：第 6 篇在 CONGEST 中提供了 **全确定性** 的低直径分解，突破了过去只能依赖随机或近似的局限。  
> 4. **公平约束下的随机化**：第 7 篇首次在子模最大化中系统化地使用 **随机化解的分布** 来满足长期公平需求，开启了公平优化的概率视角。  
> 5. **细粒度复杂性与算法上限的对话**：第 5 篇通过构造接近最优的随机算法并结合 NSETH，说明在很多 All‑Pairs Max‑Flow 变种上，传统的 SETH 下界并不足以阻止 \(O(n^{4-\varepsilon})\) 级别的突破。  

---  

## 二、代表性工作与核心贡献  

### 1. **Randomized and Deterministic Attention Sparsification Algorithms for Over‑parameterized Feature Dimension**  

- **研究背景**：在 LLM 中，注意力矩阵的计算复杂度是 \(O(n^2d)\)，其中 \(d\)（嵌入维度）常常远大于句子长度 \(n\)。  
- **技术假设**：令 \(\|XX^\top\|_{\infty}<r\)（\(r\in(0,0.1)\)），且 Logit 矩阵对称。目标是找一个维度更低的矩阵 \(Y\in\mathbb{R}^{n\times m}\)（\(m\ll d\)），使  
  \[
  \bigl\| D(Y)^{-1}\exp(YY^\top) - D(X)^{-1}\exp(XX^\top) \bigr\|_{\infty}\le O(r).
  \]  
- **随机化算法**  
  - 运行时间 \(\widetilde O(\operatorname{nnz}(X)+n^{\omega})\)（\(\omega\approx2.373\) 为矩阵乘法指数）。  
  - 成功概率 \(1-\delta\)，输出维度 \(m = O\bigl(n\log (n/\delta)\bigr)\)。  
  - 通过 **随机采样列**（列抽样 + 重标定）并使用 **矩阵 Chernoff** 不等式控制误差。  
- **确定性算法**  
  - 运行时间 \(\widetilde O\bigl(\min\{\sum_i \operatorname{nnz}(X_i)^2,\; d n^{\omega-1}\}+ n^{\omega+1}\bigr)\)。  
  - 维度 \(m = O(n)\)。  
  - 使用 **列的分层分块 + 贪心抽取** 策略，实现了对每列稀疏度的显式控制。  
- **实际意义**：对任何超大特征维度的 LLM，特征可以压缩到与句子长度线性相关的规模，从而显著降低显存与计算时间。  

### 2. **Path‑Reporting Distance Oracles with Logarithmic Stretch and Size \(O(n\log\log n)\)**  

- **问题定义**：在无向加权图 \(G\) 上，给定查询点对 \((u,v)\)，返回一条 **近似最短路径**（stretch \(f(k)\)）以及路径本身。  
- **历史基线**：Thorup‑Zwick PRDO（\(S=O(k n^{1+1/k})\)，stretch \(2k-1\)，查询 \(O(\log k)\)）以及后续稀疏化工作，但均要付出更大的 stretch。  
- **新构造要点**  
  - **近似距离保持子图**（approximate distance preservers）: 对任意 \(\epsilon>0\)，构造只含 \(O\bigl(\gamma(\epsilon,k)\cdot p + n\log k + n^{1+1/k}\bigr)\) 条边的子图，使得任意 \(\mathcal P\) 中的 \(p\) 对距离均保持 \((1+\epsilon)\) 近似。  
  - \(\gamma(\epsilon,k) = (\frac{\log k}{\epsilon})^{O(\log k)}\) —— 该函数对 \(\epsilon\) 友好，使得总边数接近最优。  
- **两套 PRDO 参数**  
  1. **尺寸** \(S = O\!\bigl(\lceil\frac{k\log\log n}{\log n}\rceil \cdot n^{1+1/k}\bigr)\)，stretch \(O(k)\)，查询时间 \(O\bigl(\log\lceil\frac{k\log\log n}{\log n}\rceil\bigr)\)。  
  2. **更极端的尺寸** \(S = O(n^{1+1/k})\)，但 stretch 与 \(k\) 的乘积再乘以 \(\lceil\frac{k\log\log n}{\log n}\rceil\)。  
- **科学贡献**：在 **路径报告** 与 **存储规模** 之间首次突破了之前的 \(\Omega(n\log n)\) 下界，实现了几乎 **线性**（乘以对数因子）的空间，同时保持对数级的 stretch 与查询时间。  

### 3. **Interior Point Methods with a Gradient Oracle**  

- **核心目标**：在仅能调用 **梯度**（一阶）而无 Hessian 信息的前提下，实现类似传统内部点法的收敛速度。  
- **技术路线**  
  - 采用 **quasi‑Newton** 迭代：利用历史梯度构造 **低秩近似 Hessian** 并动态维护 **预条件器**。  
  - 通过 **Dunagan‑Harvey** 的预条件器维护框架，将 **相对离心度**（relative eccentricity）作为度量，保证所维护的矩阵始终在真实 Hessian 的常数因子范围内。  
  - 对 **强自共形障碍函数**（strongly self‑concordant barrier）进行抽象，只需调用其梯度 oracle；对 **慢变化 Hessian** 的函数额外提供收敛保障。  
- **复杂度结果**  
  - 线性规划：\(\widetilde O\bigl((\mathcal T + n^{2})\sqrt{n\nu}\,\log(1/\varepsilon)\bigr)\)。若 \(\mathcal T = O(n)\)，与切平面法的 \(\widetilde O(n^{3}\log(1/\varepsilon))\) 相匹配。  
  - 半定规划（SDP）\(m\ge n\) 矩阵：\(\widetilde O\bigl(mn^{4}+ m^{1.25}n^{3.5}\log(1/\varepsilon)\bigr)\)，在 \(m\) 足够大的 regime（\(m=\Omega(n^{3.5/(\omega-1.25)})\)）优于现有最优。  
- **意义**：首次把 **第一阶** 信息提升到 **近二阶** 的收敛效果，为大规模凸优化提供了 **更低的实现门槛**（不必显式计算或存储 Hessian）。  

### 4. **Ranking and Unranking k‑subsequence Universal Words**  

- **定义回顾**：字母表 \(\Sigma=\{1,\dots,\sigma\}\)，长度为 \(n\) 的词 \(w\) 若包含所有长度为 \(k\) 的字串（作为子序列）则称为 **\(k\)‑子序列通用词**。  
- **算法贡献**（统一时间复杂度 \(O(nk\sigma)\)）  
  1. **计数**：利用递推公式 \(\mathcal{U}(i,j,\ell)\) 表示前 \(i\) 位、已覆盖子序列数目 \(j\)、当前字母上界 \(\ell\)，实现线性遍历计数。  
  2. **排序（Ranking）**：在计数结构的基础上，按字典序累加前缀的计数即可得到排名。  
  3. **反排序（Unranking）**：给定排名，逆向确定每一位的最小可行字母，同样只需查询计数表。  
  4. **枚举**：预处理后以 **\(O(n\sigma)\)** 的延迟输出所有通用词（即在每次输出后只需要遍历当前字母表一次）。  
- **应用前景**：对 **编码理论** 中的 **覆盖码**、**密码学** 的抗碰撞设计以及 **生物信息学** 中的 **序列覆盖实验** 都提供了高效工具。  

### 5. **(Almost) Ruling Out SETH Lower Bounds for All‑Pairs Max‑Flow**  

- **核心问题**：All‑Pairs Max‑Flow（APMF）在最坏情况下的时间复杂度到底能否突破 \(O(n^{4})\)？  
- **两大技术突破**  
  1. **不可约性（Non‑reducibility）**：在 **NSETH**（非确定性 SETH）假设下，展示对多数 APMF 变体不存在 **基于 SETH 的确定性** 下降界，可以排除所有形如 \(O(n^{4-\varepsilon})\) 的下限。  
  2. **新算法**：对 **无向单位节点容量** 情形，提供 **Las‑Vegas 随机组合算法**，时间 \(\displaystyle O\bigl(m^{2+o(1)}\bigr)\)。此复杂度匹配最近的 Monte‑Carlo 上界 \(\displaystyle O(m^{11/5+o(1)})\) 并进一步趋近于已知 \(\displaystyle m^{2-o(1)}\) 的下界（仅差子多项式因子）。  
- **意义解读**：该工作表明 **细粒度复杂性** 的下界证明需要更细致的假设（如 NSETH），并且在实际算法层面，已几乎达到 **\(O(m^{2})\)** 这一自然极限。  

### 6. **Efficient Distributed Decomposition and Routing Algorithms in Minor‑Free Networks and Their Applications**  

- **模型**：CONGEST（每轮每条边只能发送 \(O(\log n)\) 位），目标是 **低直径分解** 与 **高效路由**。  
- **关键观察**：在排除固定 Minor（如平面图）的网络中，总存在 **高阶点（high‑degree vertex）**，可利用 **expander routing** 将全局信息集中到该点。  
- **算法贡献**  
  - **确定性分解**：在 \(\operatorname{poly}(\log n, 1/\epsilon)\) 轮内完成低直径分解，且在 **有界度** 情形下实现 \(O(\epsilon^{-1}\log n) + \epsilon^{-O(1)}\) 轮。  
  - **路由**：基于分解结构实现 **\(O(\epsilon^{-1}\log^\ast n) + \epsilon^{-O(1)}\)** 轮的 \((1-\epsilon)\)‑近似最大独立集（MIS）求解，几乎匹配已知 \(\Omega(\epsilon^{-1}\log^\ast n)\) 的下界。  
  - **属性测试**：对任何 **加性 Minor‑Closed** 属性，只需 **\(O(\log n)\)**（常数 \(\epsilon\)）或 **\(O(\epsilon^{-1}\log n) + \epsilon^{-O(1)}\)**（常数度）轮即可完成，几乎达到理论下限 \(\Omega(\epsilon^{-1}\log n)\)。  
- **科学价值**：在以前多数 CONGEST 结果只能提供 **随机或近似** 方案的情形，此工作给出 **全确定性、近最优** 的分解+路由框架，拓宽了分布式图算法的可实现边界。  

### 7. **Achieving Long‑term Fairness in Submodular Maximization through Randomization**  

- **问题设定**：给定单调子模函数 \(f\)、基集上限 \(b\)（即任何 feasible set \(|S|\le b\)），以及 **群体公平约束**：对每个敏感属性组 \(g\)，期望选中元素数目必须落在 \([L_g, U_g]\) 区间内。  
- **创新思路**
