from datetime import datetime, time
from typing import Dict, Any, Optional

try:
    from zoneinfo import ZoneInfo
except ImportError:
    from backports.zoneinfo import ZoneInfo


class SessionFilter:
    def __init__(self, sessions_config: Dict[str, Any]) -> None:
        self.sessions_config = sessions_config
        self.market_tz = ZoneInfo(sessions_config["market_reference_timezone"])
        self.rules = sessions_config["rules"]
        self.sessions = sessions_config["sessions"]

    @staticmethod
    def _parse_time(value: str) -> time:
        hour, minute = map(int, value.split(":"))
        return time(hour=hour, minute=minute)

    def classify_session(self, dt: Optional[datetime] = None) -> str:
        if dt is None:
            dt = datetime.now(self.market_tz)
        else:
            dt = dt.astimezone(self.market_tz)

        # Monday=0 ... Sunday=6
        if dt.weekday() >= 5:
            return "closed"

        current_time = dt.time()

        for session_name, session_data in self.sessions.items():
            start_t = self._parse_time(session_data["start"])
            end_t = self._parse_time(session_data["end"])

            if start_t <= current_time < end_t:
                return session_name

        return "closed"

    def is_trading_allowed(self, session_name: str) -> bool:
        if session_name == "xetra_core":
            return True
        if session_name == "retail_early":
            return self.rules.get("allow_full_execution_in_retail_early", False)
        if session_name == "post_core":
            return self.rules.get("allow_post_core_trading", False)
        return False