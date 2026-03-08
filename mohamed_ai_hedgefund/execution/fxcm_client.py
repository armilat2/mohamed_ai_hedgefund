from utils.config_loader import load_json


class FXCMClient:
    def __init__(self) -> None:
        self.config = load_json("fxcm_config.json")
        self.fx = None
        self.connected = False

    def connect(self) -> None:
        try:
            from forexconnect import ForexConnect
        except ImportError as exc:
            raise ImportError(
                "forexconnect package is not installed in this environment."
            ) from exc

        self.fx = ForexConnect()

        self.fx.login(
            self.config["username"],
            self.config["password"],
            self.config["url"],
            self.config["connection"],
            self.config.get("session_id", ""),
            self.config.get("pin", "")
        )

        self.connected = True

    def disconnect(self) -> None:
        if self.fx is not None and self.connected:
            try:
                self.fx.logout()
            finally:
                self.connected = False

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        self.disconnect()