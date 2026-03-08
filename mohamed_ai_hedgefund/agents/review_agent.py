from typing import Dict, Any


class ReviewAgent:
    def review(
        self,
        market_data: Dict[str, Any],
        research_result: Dict[str, Any],
        strategy_result: Dict[str, Any],
        risk_result: Dict[str, Any],
        execution_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        return {
            "summary": "Initial system cycle completed",
            "session": market_data["session"],
            "close": market_data["close"],
            "vwap": round(market_data["vwap"], 2),
            "ema_9": round(market_data["ema_9"], 2),
            "ema_21": round(market_data["ema_21"], 2),
            "atr": round(market_data["atr"], 2),
            "market_regime": research_result["market_regime"],
            "bias": research_result["bias"],
            "strategy_action": strategy_result["action"],
            "risk_approved": risk_result["approved"],
            "execution_status": execution_result["status"]
        }