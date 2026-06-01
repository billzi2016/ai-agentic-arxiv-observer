"""
Token 计数模块。

这里仍然使用 tiktoken 的 cl100k_base 做本地快速估算：
- 纯 CPU 运行
- 不加载大模型权重
- 不走网络
- 速度足够快，适合大量分块前预估

注意：
本项目现在已经切到 vLLM 服务端，服务端最大上下文按 128k（131072）处理，
所以这里的预算也要同步缩小，避免客户端分块过大后把服务端撑爆。
"""

import tiktoken

# cl100k_base 对现代 BPE 模型有较好的近似效果。
# 这里不追求和服务端 tokenizer 逐 token 完全一致，
# 而是追求“足够保守、足够快”的分块预算。
_ENC = tiktoken.get_encoding("cl100k_base")

# ── 上下文预算配置 ──────────────────────────────────────────────────────────

# vLLM 当前实际服务窗口是 131072，而不是旧版 Ollama 方案里的 256k。
MAX_CONTEXT = 131_072

# 继续保留一个保守的 safety factor，给：
# - system/user prompt 模板
# - 模型内部思考/推理开销
# - tokenizer 估算误差
# 预留出额外空间，避免客户端送进去的文本太满。
SAFETY_FACTOR = 0.6
USABLE = int(MAX_CONTEXT * SAFETY_FACTOR)

# Part / Merge 的输出预留。
PART_OUT_RESERVE = 4_000
MERGE_OUT_RESERVE = 8_000

# 实际可用输入预算。
PART_INPUT_LIMIT = USABLE - PART_OUT_RESERVE
MERGE_INPUT_LIMIT = USABLE - MERGE_OUT_RESERVE

# 预留给固定 prompt 模板的开销。
PROMPT_OVERHEAD = 500


def count_tokens(text: str, model: str = "") -> int:
    """
    本地估算 token 数。

    model 参数保留不删，主要是为了兼容旧调用签名，
    这样上层代码从 Ollama 切到 vLLM 时不需要顺手大改函数接口。
    """
    return len(_ENC.encode(text))


def _fmt_papers(papers: list[dict]) -> str:
    """将论文列表格式化为发送给 LLM 的文本块。"""
    return "\n\n".join(
        f"[{i+1}] Title: {p['title']}\n    Abstract: {p['abstract']}"
        for i, p in enumerate(papers)
    )


def chunk_papers(
    papers: list[dict],
    model: str = "",
    limit: int = PART_INPUT_LIMIT - PROMPT_OVERHEAD,
) -> list[list[dict]]:
    """
    将论文列表切分为若干块，每块格式化后不超过 limit tokens。

    策略：
    - 先走一个快速路径，看看全部论文能不能一次装下
    - 如果装不下，就对剩余论文做二分查找
    - 每次取“当前还能塞进去的最大前缀”

    这样做的好处是：
    - token 计数次数比线性试探少很多
    - 在大批量论文场景下更省 CPU

    边界情况：
    - 如果单篇论文本身就超过 limit，也不会丢弃
    - 这种情况下仍然单独成块，避免死循环
    """
    if not papers:
        return []

    # 快速路径：全部论文一次装得下。
    if count_tokens(_fmt_papers(papers)) <= limit:
        return [papers]

    chunks: list[list[dict]] = []
    remaining = papers

    while remaining:
        lo, hi = 1, len(remaining)

        # 二分查找：找到最大的前缀使其 token 数 <= limit。
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if count_tokens(_fmt_papers(remaining[:mid])) <= limit:
                lo = mid
            else:
                hi = mid - 1

        # lo == 1 且单篇超限时，仍然加入，避免无限循环。
        chunks.append(remaining[:lo])
        remaining = remaining[lo:]

    return chunks


if __name__ == "__main__":
    import sys

    text = sys.argv[1] if len(sys.argv) > 1 else "Hello, world!"
    n = count_tokens(text)
    print(f"Token 数          : {n}")
    print(f"MAX_CONTEXT       : {MAX_CONTEXT}")
    print(f"PART_INPUT_LIMIT  : {PART_INPUT_LIMIT}")
    print(f"MERGE_INPUT_LIMIT : {MERGE_INPUT_LIMIT}")
