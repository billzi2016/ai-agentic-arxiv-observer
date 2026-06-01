#!/usr/bin/env bash
set -euo pipefail

# 在项目目录内创建用户态虚拟环境，并把所有常见缓存都固定到 vllm/cache。
ROOT_DIR="/data0/projects/fang_lab/agentic-arxiv-observer/vllm"
VENV_DIR="$ROOT_DIR/.venv"
CACHE_DIR="$ROOT_DIR/cache"

export XDG_CACHE_HOME="$CACHE_DIR"
export PIP_CACHE_DIR="$CACHE_DIR/pip"
export HF_HOME="$CACHE_DIR/huggingface"
export HF_HUB_CACHE="$CACHE_DIR/huggingface/hub"
export TORCH_HOME="$CACHE_DIR/torch"
export TRITON_CACHE_DIR="$CACHE_DIR/triton"
export TIKTOKEN_ENCODINGS_BASE="$CACHE_DIR/tiktoken_encodings"

mkdir -p \
  "$ROOT_DIR/models" \
  "$ROOT_DIR/logs" \
  "$ROOT_DIR/reports" \
  "$CACHE_DIR/pip" \
  "$CACHE_DIR/huggingface" \
  "$CACHE_DIR/torch" \
  "$CACHE_DIR/triton" \
  "$CACHE_DIR/tiktoken_encodings"

if [ ! -d "$VENV_DIR" ]; then
  python3 -m venv "$VENV_DIR"
fi

# 激活虚拟环境后安装 vLLM 与 HuggingFace CLI。
# 所有 pip 下载缓存都会进入 vllm/cache/pip，而不是 ~/.cache/pip。
source "$VENV_DIR/bin/activate"
pip install --upgrade pip
pip install "vllm" "huggingface_hub[cli]"

echo "install complete: $VENV_DIR"
echo "cache root: $CACHE_DIR"
