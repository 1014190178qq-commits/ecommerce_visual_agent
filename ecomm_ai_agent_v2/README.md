# E-commerce Visual Content Factory (v2.0)

本项目是一个基于多 Agent 协作的跨境电商视觉自动化系统。该系统集成了市场趋势分析、提示词工程以及 ComfyUI 自动化调度，专为 TikTok 矩阵运营和独立站（ShopOEM）的高频视觉需求设计。

## 核心架构
- **TrendAnalyser Agent**: 采用 CoT (Chain of Thought) 推理，分析 TikTok 热门趋势。
- **PromptSynthesizer Agent**: 将趋势报告转化为精确的 ComfyUI JSON 节点配置。
- **ComfyExecutor Agent**: 负责与 ComfyUI API 通讯并监控生成状态。

## 目录说明
- `/src`: 核心逻辑代码
- `/config`: Agent 提示词模板及 ComfyUI 工作流配置文件
- `/data`: 模拟输入数据及运行日志

## 启动说明
1. 安装依赖：`pip install -r requirements.txt`
2. 运行模拟：`python src/main.py`
