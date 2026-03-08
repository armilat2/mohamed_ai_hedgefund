from typing import Dict, Any

from utils.config_loader import load_json
from utils.session_filter import SessionFilter


class RiskAgent:
    def __init__(self) -> None:
        self.risk_limits = load_json("risk_limits.json")
        self.sessions_config = load_json("sessions.json")
        self.session_filter = SessionFilter(self.sessions_config)

    def validate(
        self,
        market_data: Dict[str, Any],
        strategy_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        session_name = market_data["session"]

        if not self.session_filter.is_trading_allowed(session_name):
            return {
                "approved": False,
                "reason": f"Trading blocked in session: {session_name}"
            }

        if not strategy_result["setup_valid"]:
            return {
                "approved": False,
                "reason": "Strategy did not approve setup"
            }

        if (
            self.risk_limits["block_on_abnormal_spread"]
            and market_data["spread"] > 2.0
        ):
            return {
                "approved": False,
                "reason": "Spread too wide"
            }

        return {
            "approved": True,
            "reason": "Risk checks passed",
            "position_size": 1
        }