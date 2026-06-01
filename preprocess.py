"""
第一阶段：解析 JSONL → 构建 SQLite 索引
由 main.py 在启动时自动调用，无需手动运行。

过滤规则：
  - 跳过旧格式 ID（非 YYMM.NNNNN，如 acc-phys/9411001）
  - 跳过 abstract 或 title 为空的论文
  - 跳过 v1 日期早于 START_DATE 的论文
"""

import json
import re
import sqlite3
from email.utils import parsedate_to_datetime
from pathlib import Path

from tqdm import tqdm

JSONL_PATH  = Path("data/arxiv-metadata-oai-snapshot.json")
DB_PATH     = Path("data/arxiv.db")
START_DATE  = "2007-03-31"   # 新格式论文最早一天
TOTAL_LINES = 3_050_852      # 总行数，用于进度条

# 新格式 ID 正则：0704.0001、1706.03762 等
NEW_ID_RE = re.compile(r"^\d{4}\.\d+")


def build_db():
    if DB_PATH.exists():
        print(f"{DB_PATH} 已存在，若要重建请先删除该文件。")
        return

    conn = sqlite3.connect(DB_PATH)
    cur  = conn.cursor()

    # 建表 + 索引（按日期+类别查询是主要访问模式）
    cur.executescript("""
        CREATE TABLE papers (
            id               TEXT PRIMARY KEY,
            title            TEXT NOT NULL,
            abstract         TEXT NOT NULL,
            primary_category TEXT NOT NULL,
            v1_date          TEXT NOT NULL
        );
        CREATE INDEX idx_date_cat ON papers(v1_date, primary_category);
    """)
    conn.commit()

    inserted = skipped = 0
    BATCH = 5_000   # 每 5000 条提交一次，平衡速度与内存

    with open(JSONL_PATH, encoding="utf-8") as f:
        for line in tqdm(f, total=TOTAL_LINES, desc="解析 JSONL", unit="行"):
            line = line.strip()
            if not line:
                continue

            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                skipped += 1
                continue

            pid = d.get("id", "")

            # 跳过旧格式 ID（上古编码，如 hep-ph/9501001）
            if not NEW_ID_RE.match(pid):
                skipped += 1
                continue

            # 清洗 abstract 和 title（去除首尾空格，替换行内换行符）
            abstract = (d.get("abstract") or "").strip().replace("\n", " ")
            title    = (d.get("title")    or "").strip().replace("\n", " ")
            if not abstract or not title:
                skipped += 1
                continue

            # categories 是空格分隔的多值，取第一个作为主类
            categories = (d.get("categories") or "").split()
            if not categories:
                skipped += 1
                continue
            primary_category = categories[0]

            # 解析 v1 日期（RFC 2822 格式，如 "Mon, 2 Apr 2007 19:18:42 GMT"）
            versions = d.get("versions") or []
            if not versions:
                skipped += 1
                continue
            try:
                dt      = parsedate_to_datetime(versions[0]["created"])
                v1_date = dt.strftime("%Y-%m-%d")
            except Exception:
                skipped += 1
                continue

            # 只保留 START_DATE 之后的论文
            if v1_date < START_DATE:
                skipped += 1
                continue

            cur.execute(
                "INSERT OR IGNORE INTO papers VALUES (?,?,?,?,?)",
                (pid, title, abstract, primary_category, v1_date),
            )
            inserted += 1

            if inserted % BATCH == 0:
                conn.commit()

    conn.commit()
    conn.close()
    print(f"\n完成 — 写入：{inserted:,}  跳过：{skipped:,}")
    print(f"数据库路径：{DB_PATH.resolve()}")


if __name__ == "__main__":
    build_db()
