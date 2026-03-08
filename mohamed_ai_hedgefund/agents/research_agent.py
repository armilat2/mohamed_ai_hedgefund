from typing import Dict, Any


class ResearchAgent:
    def analyze(self, market_data: Dict[str, Any]) -> Dict[str, Any]:
        close_price = market_data["close"]
        vwap = market_data["vwap"]
        ema_9 = market_data["ema_9"]
        ema_21 = market_data["ema_21"]
        session = market_data["session"]

        regime = "mixed"
        bias = "neutral"

        if close_price > vwap and ema_9 > ema_21:
            regime = "trend_up"
            bias = "bullish"

        elif close_price < vwap and ema_9 < ema_21:
            regime = "trend_down"
            bias = "bearish"

        elif close_price < vwap and ema_9 > ema_21:
            regime = "bullish_pullback"
            bias = "neutral"

        elif close_price > vwap and ema_9 < ema_21:
            regime = "bearish_pullback"
            bias = "neutral"

        tradable_environment = (
            regime in ["trend_up", "trend_down"]
            and session != "closed"
        )

        return {
            "market_regime": regime,
            "bias": bias,
            "session": session,
            "close_price": close_price,
            "vwap": vwap,
            "ema_9": ema_9,
            "ema_21": ema_21,
            "tradable_environment": tradable_environment
        }