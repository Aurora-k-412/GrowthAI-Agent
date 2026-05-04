from agents.data_insight_agent import DataInsightAgent
from agents.strategy_agent import StrategyAgent
from agents.creative_agent import CreativeAgent
from agents.optimization_agent import OptimizationAgent
from tools.analytics_tool import analyze_user_data
from tools.content_tool import generate_ab_test_content
import json
from datetime import datetime


def run_growth_campaign(user_data: str = None, market_trends: str = ""):
    print("=" * 60)
    print(f"🚀 GrowthAI-Agent 多Agent智能营销系统 启动 - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60 + "\n")

    # 初始化所有 Agent
    insight_agent = DataInsightAgent()
    strategy_agent = StrategyAgent()
    creative_agent = CreativeAgent()
    opt_agent = OptimizationAgent()

    # ==================== 1. 数据洞察阶段 ====================
    print("📊 【阶段1】数据洞察Agent 运行中...")
    if not user_data:
        user_data = analyze_user_data("default")

    insights = insight_agent.analyze(user_data, market_trends)
    print("✅ 数据洞察完成\n")

    # ==================== 2. 策略制定阶段 ====================
    print("🎯 【阶段2】策略Agent 运行中...")
    strategy = strategy_agent.create_strategy(insights)
    print("✅ 营销策略制定完成\n")

    # ==================== 3. 创意生成阶段 ====================
    print("✍️  【阶段3】创意Agent 运行中...")
    contents = creative_agent.generate_content(strategy, count=3)
    print("✅ 营销内容生成完成\n")

    # ==================== 4. 优化迭代阶段 ====================
    print("📈 【阶段4】优化Agent 运行中...")
    optimization = opt_agent.optimize(contents)
    print("✅ 优化建议完成\n")

    # ==================== 最终结果 ====================
    print("=" * 60)
    print("🎉 完整多Agent闭环执行成功！")
    print("=" * 60)

    result = {
        "status": "success",
        "insights": insights,
        "strategy": strategy,
        "contents": contents,
        "optimization": optimization,
        "timestamp": datetime.now().isoformat()
    }

    # 保存结果到文件
    with open("campaign_result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print("📁 结果已保存到 campaign_result.json")
    return result


# ==================== 测试运行 ====================
if __name__ == "__main__":
    print("开始测试 GrowthAI-Agent 系统...\n")

    sample_user_data = """
    日活用户约32万人，近7天转化率3.8%，支付环节流失率较高。
    核心用户群体为25-35岁女性，偏好美妆、生活方式、优惠券内容。
    近期小红书和抖音流量增长明显。
    """

    run_growth_campaign(user_data=sample_user_data)