# GPT-OSS-120B vLLM 部署 PRD

## 1. 目标

在 `/data0/projects/fang_lab/agentic-arxiv-observer/vllm/` 下，用普通用户权限部署一套可复现的 `gpt-oss-120b` 服务方案，约束如下：

- 模型：`openai/gpt-oss-120b`
- GPU：固定使用 `0,1,3,5`
- 张量并行：`TP=4`
- 上下文上限：`131072` tokens
- 服务进程：使用 `tmux` 托管
- 模型目录：固定放在 `vllm/models/`
- 并发目标：先保证官方最大上下文稳定，再用测试脚本找最大安全并发

## 2. 环境约束

当前环境是学校服务器，默认按无管理员权限处理，因此方案必须满足：

- 不依赖 `sudo`
- 不修改系统驱动和系统 CUDA
- 不要求 Docker
- 使用项目内虚拟环境
- 模型、缓存、日志、报告都落在 `vllm/` 目录内

## 3. 已确认条件

### 3.1 硬件

本机已确认有 `7 x H100 80GB`。

本方案只使用：

- `GPU 0`
- `GPU 1`
- `GPU 3`
- `GPU 5`

这 4 张卡之间互联正常，可用于 `TP=4`。

### 3.2 官方能力边界

按官方资料，`gpt-oss-120b` 的原生上下文窗口按 `131072` tokens 处理。

因此本 PRD 的硬边界是：

- `input_tokens + output_tokens <= 131072`

## 4. 目录结构

```text
vllm/
  PRD.md
  install.sh
  download_model.sh
  serve_tmux.sh
  run_concurrency_test.sh
  test_max_concurrency.py
  .venv/
  models/
    gpt-oss-120b/
  cache/
    tiktoken_encodings/
  logs/
  reports/
```

说明：

- `models/gpt-oss-120b/`：模型本地目录
- `logs/`：vLLM 服务日志
- `reports/`：并发测试结果 JSON
- `cache/tiktoken_encodings/`：可选的编码文件目录

## 5. 部署方案

### 5.1 安装脚本

`install.sh` 负责：

- 创建 `.venv`
- 安装 `vllm`
- 安装 `huggingface_hub[cli]`
- 创建模型、日志、报告目录

### 5.2 模型下载脚本

`download_model.sh` 负责：

- 激活虚拟环境
- 将 HuggingFace 下载目录固定到 `vllm/models/`
- 把 `openai/gpt-oss-120b` 下载到 `vllm/models/gpt-oss-120b/`

### 5.3 服务启动脚本

`serve_tmux.sh` 负责：

- 固定 `CUDA_VISIBLE_DEVICES=0,1,3,5`
- 激活虚拟环境
- 指向本地模型目录 `vllm/models/gpt-oss-120b`
- 用 `tmux` 启动 vLLM 服务
- 将日志写入 `vllm/logs/vllm_server.log`

停止服务不再单独写脚本，统一使用：

```bash
tmux kill-session -t vllm-gpt-oss-120b
```

### 5.4 并发测试脚本

并发测试不放到 `tmux` 中，直接前台运行。

`run_concurrency_test.sh` 负责调用：

- `test_max_concurrency.py`
- 默认用 `130816 in / 256 out`
- 逐级扫描 `1,2,4,8,12,16,24,32`

## 6. 服务基线配置

启动命令采用以下基线：

```bash
vllm serve /data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b \
  --host 0.0.0.0 \
  --port 8000 \
  --tensor-parallel-size 4 \
  --trust-remote-code \
  --gpu-memory-utilization 0.90 \
  --kv-cache-dtype fp8 \
  --max-model-len 131072 \
  --max-num-seqs 16 \
  --max-num-batched-tokens 8192 \
  --no-enable-prefix-caching
```

说明：

- `TP=4` 是固定约束
- `fp8` 只用于节省 KV cache 显存，提高并发空间
- `max-num-seqs=16` 只是初始值，不代表最大安全并发
- 真正可用并发必须通过测试脚本确认

## 7. 测试目标

并发测试目标不是追求一个理论数字，而是找出当前配置下的**最大安全并发**。

这里的“最大安全并发”定义为：

- `vllm bench serve` 退出码为 `0`
- `Successful requests == num_prompts`
- 压测结束后服务仍能响应 `/v1/models`
- 没有 worker 崩溃、没有服务进程退出

## 8. 运行步骤

### 8.1 安装环境

```bash
cd /data0/projects/fang_lab/agentic-arxiv-observer/vllm
bash install.sh
```

### 8.2 下载模型

```bash
cd /data0/projects/fang_lab/agentic-arxiv-observer/vllm
bash download_model.sh
```

### 8.3 启动服务

```bash
cd /data0/projects/fang_lab/agentic-arxiv-observer/vllm
bash serve_tmux.sh
```

查看服务日志：

```bash
tmux attach -t vllm-gpt-oss-120b
```

或：

```bash
tail -f /data0/projects/fang_lab/agentic-arxiv-observer/vllm/logs/vllm_server.log
```

### 8.4 停止服务

```bash
tmux kill-session -t vllm-gpt-oss-120b
```

### 8.5 运行并发测试

```bash
cd /data0/projects/fang_lab/agentic-arxiv-observer/vllm
bash run_concurrency_test.sh
```

## 9. 验收标准

满足以下条件，才算部署完成：

- `gpt-oss-120b` 已下载到 `vllm/models/gpt-oss-120b/`
- 服务能在 `GPU 0,1,3,5` 上启动
- `TP=4` 正常工作
- `131072` 总上下文请求可运行
- 并发测试脚本可输出 `max_safe_concurrency`
- 测试报告已写入 `vllm/reports/`

## 10. 风险与注意事项

- 学校服务器上的共享环境可能已有 Python 包冲突，因此必须优先使用 `vllm/.venv`
- 若 `tmux` 不存在，则需要先由管理员提供，或者改用前台运行
- 若 HuggingFace 下载失败，需要检查 `HF_TOKEN` 和网络策略
- 高并发能力会明显受请求长度分布影响，测试结果要结合 `input_len` 和 `output_len` 一起看

## 11. 最终结论

这个方案在当前机器上是可行的，落地顺序应固定为：

1. 安装用户态环境
2. 下载模型到 `vllm/models/gpt-oss-120b/`
3. 用 `tmux` 启动服务
4. 用前台测试脚本扫描最大安全并发
5. 只根据测试结果调整 `max-num-seqs`
