from typing import Dict, Any
from pathlib import Path
from datetime import datetime
import csv

from utils.config_loader import load_json


class ExecutionAgent:
    def __init__(self) -> None:
        self.risk_limits = load_json("risk_limits.json")
        self.log_file = Path("logs") / "trades.csv"
        self.log_file.parent.mkdir(parents=True, exist_ok=True)

        if not self.log_file.exists():
            with open(self.log_file, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow([
                    "timestamp",
                    "mode",
                    "symbol",
                    "direction",
                    "entry",
                    "stop_loss",
                    "take_profit",
                    "position_size",
                    "status"
                ])

    def execute(
        self,
        market_data: Dict[str, Any],
        strategy_result: Dict[str, Any],
        risk_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        paper_mode = self.risk_limits.get("paper_trading", True)

        result = {
            "status": "simulated" if paper_mode else "live_not_implemented",
            "mode": "paper" if paper_mode else "live",
            "symbol": market_data["symbol"],
            "direction": strategy_result["direction"],
            "entry": strategy_result["entry"],
            "stop_loss": strategy_result["stop_loss"],
            "take_profit": strategy_result["take_profit"],
            "position_size": risk_result["position_size"]
        }

        self._log_trade(result)
        return result

    def _log_trade(self, execution_result: Dict[str, Any]) -> None:
        with open(self.log_file, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.utcnow().isoformat(),
                execution_result["mode"],
                execution_result["symbol"],
                execution_result["direction"],
                execution_result["entry"],
                execution_result["stop_loss"],
                execution_result["take_profit"],
                execution_result["position_size"],
                execution_result["status"]
            ])