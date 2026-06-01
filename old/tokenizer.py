"""
Token 计数模块，使用 tiktoken cl100k_base 本地估算。
本地 CPU 运行，不加载模型，无网络调用，速度极快。
现代 LLM 基本都是 BPE 系，误差在 10% 以内，
加上 60% safety factor 完全够用。
"""

import tiktoken

# cl100k_base：GPT-4 / 大多数现代 BPE 模型的编码方式
_ENC = tiktoken.get_encoding("cl100k_base")

# ── 上下文预算配置 ──────────────────────────────────────────────────────────
MAX_CONTEXT       = 256_000
SAFETY_FACTOR     = 0.6          # 预留 40% 给 thinking 链和模板 overhead
USABLE            = int(MAX_CONTEXT * SAFETY_FACTOR)  # 153_600
PART_OUT_RESERVE  = 4_000        # Part 报告输出预留
MERGE_OUT_RESERVE = 8_000        # Merge 摘要输出预留
PART_INPUT_LIMIT  = USABLE - PART_OUT_RESERVE         # 149_600
MERGE_INPUT_LIMIT = USABLE - MERGE_OUT_RESERVE        # 145_600
PROMPT_OVERHEAD   = 500          # system prompt + user prompt 模板的固定 token 开销


def count_tokens(text: str, model: str = "") -> int:
    """本地估算 token 数，model 参数保留以兼容调用方签名。"""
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

    策略：二分查找最优切分点，最小化计数次数。
    边界情况：单篇论文超出 limit 时，单独成块（不丢弃）。
    """
    if not papers:
        return []

    # 快速路径：全部论文一次装得下
    if count_tokens(_fmt_papers(papers)) <= limit:
        return [papers]

    chunks: list[list[dict]] = []
    remaining = papers

    while remaining:
        lo, hi = 1, len(remaining)

        # 二分查找：找到最大的前缀使其 token 数 ≤ limit
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if count_tokens(_fmt_papers(remaining[:mid])) <= limit:
                lo = mid
            else:
                hi = mid - 1

        # lo == 1 且单篇超限时，仍然加入（避免无限循环）
        chunks.append(remaining[:lo])
        remaining = remaining[lo:]

    return chunks


if __name__ == "__main__":
    import sys

    text = sys.argv[1] if len(sys.argv) > 1 else "Hello, world!"
    n = count_tokens(text)
    print(f"Token 数          : {n}")
    print(f"PART_INPUT_LIMIT  : {PART_INPUT_LIMIT}")
    print(f"MERGE_INPUT_LIMIT : {MERGE_INPUT_LIMIT}")
