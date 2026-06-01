# ── 基础镜像 ──────────────────────────────────────────────────────────────────
FROM python:3.11-slim

# 避免交互式安装提示
ENV DEBIAN_FRONTEND=noninteractive

WORKDIR /app

# ── 安装依赖 ──────────────────────────────────────────────────────────────────
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── 拷贝项目代码 ──────────────────────────────────────────────────────────────
COPY . .

# ── 挂载点说明 ────────────────────────────────────────────────────────────────
# /app/data    — 挂载宿主机 data/ 目录（含 arxiv-metadata-oai-snapshot.json）
# /app/reports — 挂载宿主机 reports/ 目录（生成结果落盘）
# /app/.env    — 挂载宿主机 .env（含 KAGGLE_API_TOKEN）
# Ollama 需在宿主机运行并通过 host.docker.internal:11434 访问
VOLUME ["/app/data", "/app/reports"]

# 默认运行主循环；也可传入 preprocess 先建索引
# docker run --env-file .env ... python preprocess.py
# docker run --env-file .env ... python main.py
CMD ["python", "main.py"]
