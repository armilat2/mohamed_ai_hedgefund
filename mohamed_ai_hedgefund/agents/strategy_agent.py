from typing import Dict, Any


class StrategyAgent:
    def evaluate(
        self,
        market_data: Dict[str, Any],
        research_result: Dict[str, Any]
    ) -> Dict[str, Any]:
        regime = research_result["market_regime"]
        close_price = market_data["close"]
        atr = market_data["atr"]
        vwap = market_data["vwap"]

        if regime == "trend_up":
            return {
                "action": "EXECUTE",
                "setup_valid": True,
                "direction": "LONG",
                "entry": close_price,
                "stop_loss": round(close_price - atr, 2),
                "take_profit": round(close_price + (atr * 2), 2),
                "reason": "Bullish trend confirmed by price above VWAP and EMA9 above EMA21"
            }

        if regime == "trend_down":
            return {
                "action": "EXECUTE",
                "setup_valid": True,
                "direction": "SHORT",
                "entry": close_price,
                "stop_loss": round(close_price + atr, 2),
                "take_profit": round(close_price - (atr * 2), 2),
                "reason": "Bearish trend confirmed by price below VWAP and EMA9 below EMA21"
            }

        if regime == "bullish_pullback":
            return {
                "action": "WAIT",
                "setup_valid": False,
                "direction": "LONG",
                "entry": None,
                "stop_loss": None,
                "take_profit": None,
                "reason": "Bullish pullback detected. Wait for price to reclaim VWAP before long entry.",
                "trigger_level": round(vwap, 2)
            }

        if regime == "bearish_pullback":
            return {
                "action": "WAIT",
                "setup_valid": False,
                "direction": "SHORT",
                "entry": None,
                "stop_loss": None,
                "take_profit": None,
                "reason": "Bearish pullback detected. Wait for price to lose VWAP again before short entry.",
                "trigger_level": round(vwap, 2)
            }

        return {
            "action": "WAIT",
            "setup_valid": False,
            "direction": None,
            "entry": None,
            "stop_loss": None,
            "take_profit": None,
            "reason": "Market conditions are mixed. No valid setup."
        }