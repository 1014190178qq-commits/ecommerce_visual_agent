import os
import yaml
from agents.trend_analyser import TrendAnalyser
from agents.prompt_synthesizer import PromptSynthesizer
from agents.comfy_executor import ComfyExecutor

def main():
    print(">>> 启动跨境电商视觉 Agent 工作流...")
    
    # 初始化组件
    with open("config/config.yaml", "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    
    analyser = TrendAnalyser(config)
    synthesizer = PromptSynthesizer(config)
    executor = ComfyExecutor(config)
    
    # 模拟流程
    product = {"name": "奢侈品皮革手袋", "features": ["真皮", "金扣"]}
    print(f"1. 正在分析市场趋势，产品：{product['name']}...")
    report = analyser.run_analysis(product)
    
    print("2. 正在生成 ComfyUI 提示词节点...")
    workflow = synthesizer.generate_workflow(product, report)
    
    print("3. 正在调度 ComfyUI 生成引擎...")
    result = executor.dispatch(workflow)
    
    print(f"--- 工作流执行完毕。结果状态: {result['status']} ---")

if __name__ == "__main__":
    main()
