import time
from datetime import datetime

from data.market_feed import get_market_data
from agents.research_agent import ResearchAgent
from agents.strategy_agent import StrategyAgent
from agents.risk_agent import RiskAgent
from agents.execution_agent import ExecutionAgent
from agents.review_agent import ReviewAgent
from utils.config_loader import load_json


def run_cycle() -> None:
    market_data = get_market_data()

    research_agent = ResearchAgent()
    strategy_agent = StrategyAgent()
    risk_agent = RiskAgent()
    execution_agent = ExecutionAgent()
    review_agent = ReviewAgent()

    research_result = research_agent.analyze(market_data)
    strategy_result = strategy_agent.evaluate(market_data, research_result)
    risk_result = risk_agent.validate(market_data, strategy_result)

    if risk_result["approved"]:
        execution_result = execution_agent.execute(
            market_data=market_data,
            strategy_result=strategy_result,
            risk_result=risk_result
        )
    else:
        execution_result = {
            "status": "blocked",
            "reason": risk_result["reason"]
        }

    review = review_agent.review(
        market_data=market_data,
        research_result=research_result,
        strategy_result=strategy_result,
        risk_result=risk_result,
        execution_result=execution_result
    )

    print("\n" + "=" * 60)
    print("BOT CYCLE:", datetime.utcnow().isoformat())
    print("=== RESEARCH ===")
    print(research_result)
    print("=== STRATEGY ===")
    print(strategy_result)
    print("=== RISK ===")
    print(risk_result)
    print("=== EXECUTION ===")
    print(execution_result)
    print("=== REVIEW ===")
    print(review)
    print("=" * 60 + "\n")


def main() -> None:
    risk_limits = load_json("risk_limits.json")

    if not risk_limits.get("auto_trading_enabled", False):
        print("Auto trading is disabled in risk_limits.json")
        run_cycle()
        return

    loop_seconds = int(risk_limits.get("loop_seconds", 60))
    print("Auto trading bot started...")
    print("Loop interval:", loop_seconds, "seconds")

    while True:
        try:
            run_cycle()
        except KeyboardInterrupt:
            print("Bot stopped by user.")
            break
        except Exception as e:
            print("Runtime error:", str(e))

        time.sleep(loop_seconds)


if __name__ == "__main__":
    main()