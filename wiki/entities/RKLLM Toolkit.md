---
title: RKLLM Toolkit
type: entity
category: 工具
tags: [瑞芯微, 模型转换, 量化, 推理运行时, NPU]
sources:
  - 抖音-RK3588本地部署千问3.5-2B（2026-12）
---

# RKLLM Toolkit

## 简介

瑞芯微官方的**大模型板端适配工具链**，负责把 HuggingFace 格式的 LLM 转成能在 RK3588/RK3576 的 NPU 上跑的 `.rkllm` 文件，并配一套板端 Runtime（`librkllmrt.so`）做推理。它只负责"语言模型"这一半；视觉编码器由 [[RKNN Toolkit]] 转到 `.rknn`。

## 关键事实

- **转换入口**是 `export_rkllm.py`，关键参数基本固定：

| 参数 | 典型值 | 含义 |
|---|---|---|
| `target_platform` | `RK3588` / `RK3576` | 目标芯片，选错直接跑不起来 |
| `quantized_dtype` | `w8a8` / `w4a16` / `w4a16_g128` 等 | 量化策略 |
| `quantized_algorithm` | `normal`（w8a8）/ `grq`（w4a16） | 量化算法 |
| `num_npu_core` | RK3588 用 3，RK3576 用 2 | 用几个 NPU 核 |
| `max_context` | 如 4096 | 上下文上限，直接吃掉内存 |

- **量化策略在变**：RKLLM 早期以 W8A8 为主；2026-03 的 RKNN3 SDK 对 LLM/VLM 改用 **W4A16 G32**，CNN 仍留 W8A8。照旧教程复现时，注意版本差异。
- **转换在 x86 侧做，不在板上做**：需要 GPU（或愿意等 CPU 慢慢跑），且对内存要求高——在 WSL 里转换容易因内存不足被 `Killed`，要调 `.wslconfig` 的 memory/swap。
- **板上只需要 Runtime**：把 `.rkllm` 与 runtime 库拷到板子，设好 `LD_LIBRARY_PATH`，用 C++ demo 或自己写的服务加载。官方 demo 形如 `llm_demo model.rkllm max_new_tokens max_context_len`。
- **常见坑**：chat template 现在由 `tokenizer_config.json` 自动解析，不必手动 `rkllm_set_chat_template`；运行时版本与驱动版本不匹配会表现为"加载失败"而非明确报错。

## 相关实体与概念

- [[RK3588]]、[[RKNN Toolkit]]
- [[端侧大模型部署]]、[[视觉编码器与语言模型分工]]

## 出现的来源

- [[抖音-RK3588本地部署千问3.5-2B（2026-12）]]
- [[RK3588端侧AI方案]]