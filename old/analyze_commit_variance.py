#!/usr/bin/env python3
"""统计 obs: 报告提交在日历上的分布情况。"""

from __future__ import annotations

import math
import re
import subprocess
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
OBS_SUBJECT_RE = re.compile(r"^obs: (\d{4}-\d{2}-\d{2}) (cs\.[^ ]+) reports \((\d+) parts\)$")


def git_lines() -> list[str]:
    """读取当前仓库里的 git log 原始行。"""
    output = subprocess.check_output(
        [
            "git",
            "-C",
            str(REPO_DIR),
            "log",
            "--date=short",
            "--pretty=format:%ad\t%s",
        ],
        text=True,
    )
    return output.splitlines()


def parse_commit_days(lines: list[str]) -> tuple[list[date], list[tuple[str, str]]]:
    """提取 obs 提交对应的 commit 日期，并记录不匹配样本。"""
    commit_days: list[date] = []
    ignored: list[tuple[str, str]] = []

    for line in lines:
        if "\t" not in line:
            continue
        day_str, subject = line.split("\t", 1)
        if not subject.startswith("obs: "):
            continue
        match = OBS_SUBJECT_RE.match(subject)
        if not match:
            ignored.append((day_str, subject))
            continue
        commit_days.append(datetime.strptime(day_str, "%Y-%m-%d").date())

    return commit_days, ignored


def mean(values: list[int]) -> float:
    return sum(values) / len(values) if values else 0.0


def variance(values: list[int]) -> float:
    if not values:
        return 0.0
    avg = mean(values)
    return sum((value - avg) ** 2 for value in values) / len(values)


def build_calendar_counts(commit_days: list[date]) -> tuple[list[date], list[int]]:
    """按完整日历范围补零，得到 GitHub 格子口径的每日提交数。"""
    if not commit_days:
        return [], []

    counts = Counter(commit_days)
    start = min(commit_days)
    end = max(commit_days)
    current = start
    days: list[date] = []
    values: list[int] = []

    while current <= end:
        days.append(current)
        values.append(counts[current])
        current += timedelta(days=1)

    return days, values


def main() -> None:
    lines = git_lines()
    commit_days, ignored = parse_commit_days(lines)

    if not commit_days:
        print("没有找到 obs: 报告提交。")
        return

    commit_counter = Counter(commit_days)
    active_counts = [commit_counter[day] for day in sorted(commit_counter)]
    calendar_days, calendar_counts = build_calendar_counts(commit_days)

    active_mean = mean(active_counts)
    active_var = variance(active_counts)
    active_std = math.sqrt(active_var)

    calendar_mean = mean(calendar_counts)
    calendar_var = variance(calendar_counts)
    calendar_std = math.sqrt(calendar_var)

    busiest = sorted(commit_counter.items(), key=lambda item: (-item[1], item[0]))[:10]

    print("obs 提交分布统计")
    print(f"仓库: {REPO_DIR}")
    print(f"obs 提交总数: {len(commit_days)}")
    print(f"有提交的日期数: {len(active_counts)}")
    print(f"完整日历天数: {len(calendar_counts)}")
    print(f"起始 commit 日期: {calendar_days[0]}")
    print(f"结束 commit 日期: {calendar_days[-1]}")
    print()
    print("只看有提交的日期")
    print(f"均值: {active_mean:.4f}")
    print(f"方差: {active_var:.4f}")
    print(f"标准差: {active_std:.4f}")
    print(f"最小值: {min(active_counts)}")
    print(f"最大值: {max(active_counts)}")
    print()
    print("按完整日历补零后的 GitHub 格子口径")
    print(f"均值: {calendar_mean:.4f}")
    print(f"方差: {calendar_var:.4f}")
    print(f"标准差: {calendar_std:.4f}")
    print(f"最小值: {min(calendar_counts)}")
    print(f"最大值: {max(calendar_counts)}")
    print()
    print("提交最多的前 10 天")
    for day, count in busiest:
        print(f"{day}: {count}")

    if ignored:
        print()
        print(f"未纳入统计的 obs 提交: {len(ignored)}")
        for day_str, subject in ignored[:10]:
            print(f"{day_str}\t{subject}")


if __name__ == "__main__":
    main()
