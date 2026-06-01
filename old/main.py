"""
主入口：启动后自动检测索引是否就绪，按需建库，然后开始生成报告。
直接 bash run.sh 即可，无需手动运行 preprocess.py。
"""

import os
import random
import sqlite3
import subprocess
from pathlib import Path

from tqdm import tqdm

from llm import MODEL, process_category
from preprocess import build_db, DB_PATH, JSONL_PATH

REPORTS_DIR = Path("reports")
START_DATE  = "2007-03-31"


# ── Git 工具 ─────────────────────────────────────────────────────────────────

def git_setup():
    """若项目尚未初始化 git，则执行 git init。"""
    if not Path(".git").exists():
        subprocess.run(["git", "init"], check=True)
        print("已初始化 git 仓库。")


def _random_date_str(date: str) -> str:
    """在 date 当天生成一个随机时刻（UTC），用于 commit 时间戳。"""
    h = random.randint(0, 23)
    m = random.randint(0, 59)
    s = random.randint(0, 59)
    return f"{date}T{h:02d}:{m:02d}:{s:02d}+0000"


def git_commit_file(path: Path, date: str, msg: str):
    """将单个文件单独 commit，时间戳为 date 当天的随机时刻。"""
    subprocess.run(["git", "add", str(path)], check=True)
    date_str = _random_date_str(date)
    result = subprocess.run(
        ["git", "commit", "-m", msg],
        capture_output=True, text=True,
        env={**os.environ,
             "GIT_AUTHOR_DATE":    date_str,
             "GIT_COMMITTER_DATE": date_str},
    )
    if result.returncode != 0 and "nothing to commit" not in result.stdout:
        print(f"  [git 错误] {result.stderr.strip()}")


# ── SQLite 查询 ───────────────────────────────────────────────────────────────

def get_dates(conn: sqlite3.Connection) -> list[str]:
    """获取 START_DATE 之后所有有论文的日期，升序排列。"""
    rows = conn.execute(
        "SELECT DISTINCT v1_date FROM papers WHERE v1_date >= ? ORDER BY v1_date",
        (START_DATE,),
    ).fetchall()
    return [r[0] for r in rows]


def get_categories(conn: sqlite3.Connection, date: str) -> list[str]:
    """获取某天所有主类别，升序排列。"""
    rows = conn.execute(
        "SELECT DISTINCT primary_category FROM papers WHERE v1_date = ? ORDER BY primary_category",
        (date,),
    ).fetchall()
    return [r[0] for r in rows]


def get_papers(conn: sqlite3.Connection, date: str, category: str) -> list[dict]:
    """获取某天某类别的全部论文。"""
    rows = conn.execute(
        "SELECT title, abstract FROM papers WHERE v1_date = ? AND primary_category = ?",
        (date, category),
    ).fetchall()
    return [{"title": r[0], "abstract": r[1]} for r in rows]



# ── 文件写入 ──────────────────────────────────────────────────────────────────

def save_results(
    date: str,
    category: str,
    chunks_and_reports: list[tuple[list[dict], str]],
    summary: str,
):
    """每个 Part 和 Summary 单独写文件、单独 commit，时间戳为当天随机时刻。"""
    year    = date[:4]
    out_dir = REPORTS_DIR / year / date / category
    out_dir.mkdir(parents=True, exist_ok=True)

    total = len(chunks_and_reports)

    for i, (chunk, content) in enumerate(chunks_and_reports, 1):
        path = out_dir / f"part_{i:02d}.md"
        path.write_text(
            f"# {date} · {category} · Part {i}/{total}\n\n"
            f"> 论文数：{len(chunk)} | 模型：{MODEL}\n\n"
            f"{content}\n",
            encoding="utf-8",
        )
        git_commit_file(path, date, f"obs: {date} {category} part {i}/{total}")

    # 只有多 part 才生成并 commit summary
    if total > 1:
        summary_path = out_dir / "summary.md"
        summary_path.write_text(
            f"# {date} · {category} · Daily Summary\n\n"
            f"> 总论文数：{sum(len(c) for c, _ in chunks_and_reports)} "
            f"| Parts：{total} | 模型：{MODEL}\n\n"
            f"{summary}\n",
            encoding="utf-8",
        )
        git_commit_file(summary_path, date, f"obs: {date} {category} summary")


# ── 索引就绪检测 ──────────────────────────────────────────────────────────────

def ensure_db():
    """
    检查 SQLite 索引是否已就绪：
      - DB 文件不存在 → 全量建库
      - DB 存在但表为空（建库中断）→ 删除后重建
      - DB 存在且有数据 → 直接跳过
    """
    if not JSONL_PATH.exists():
        raise FileNotFoundError(
            f"原始数据不存在：{JSONL_PATH}\n"
            "请先运行 python download_arxiv.py"
        )

    if DB_PATH.exists():
        try:
            conn = sqlite3.connect(DB_PATH)
            count = conn.execute("SELECT COUNT(*) FROM papers").fetchone()[0]
            conn.close()
            if count > 0:
                print(f"索引已就绪（{count:,} 条），跳过预处理。")
                return
            # 表存在但为空，说明上次建库被中断
            print("检测到索引不完整，重新建库...")
            DB_PATH.unlink()
        except sqlite3.OperationalError:
            # 表不存在，文件损坏
            print("索引文件损坏，重新建库...")
            DB_PATH.unlink()

    print("首次运行，开始建立 SQLite 索引（约 10–20 分钟）...")
    build_db()


# ── 主循环 ────────────────────────────────────────────────────────────────────

def main():
    ensure_db()
    git_setup()

    conn  = sqlite3.connect(DB_PATH)
    dates = get_dates(conn)
    print(f"待处理天数：{len(dates):,}  ({dates[0]} → {dates[-1]})")

    for date in tqdm(dates, desc="Days", unit="day"):
        categories = get_categories(conn, date)

        for category in tqdm(categories, desc=date, leave=False, unit="cat"):
            # 断点续传：part_01.md 已存在则说明该 (date, category) 已处理完
            year         = date[:4]
            part_01_path = REPORTS_DIR / year / date / category / "part_01.md"
            if part_01_path.exists():
                continue

            papers = get_papers(conn, date, category)
            chunks_and_reports, summary = process_category(date, category, papers)
            save_results(date, category, chunks_and_reports, summary)

    conn.close()
    print("全部完成。")


if __name__ == "__main__":
    main()
