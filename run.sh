#!/usr/bin/env bash
# 在 tmux 中启动 main.py，支持后台长跑和断点续传
# 用法：bash run.sh [session_name]

SESSION="${1:-arxiv-observer}"

# 检查 tmux 是否存在
if ! command -v tmux &>/dev/null; then
    echo "错误：未找到 tmux，请先安装：brew install tmux"
    exit 1
fi

# 如果 session 已存在则直接 attach，避免重复启动
if tmux has-session -t "$SESSION" 2>/dev/null; then
    echo "Session '$SESSION' 已在运行，直接 attach..."
    tmux attach-session -t "$SESSION"
    exit 0
fi

# 新建 session，窗口名 observe，在后台启动 main.py
tmux new-session -d -s "$SESSION" -n "observe"

# 激活虚拟环境（如果存在）
tmux send-keys -t "$SESSION:observe" \
    'if [ -d .venv ]; then source .venv/bin/activate; fi' Enter

# 启动主程序
tmux send-keys -t "$SESSION:observe" "python main.py" Enter

echo "已在 tmux session '$SESSION' 中启动 main.py"
echo ""
echo "  查看进度：  tmux attach -t $SESSION"
echo "  后台挂起：  Ctrl-b d"
echo "  终止任务：  tmux kill-session -t $SESSION"
