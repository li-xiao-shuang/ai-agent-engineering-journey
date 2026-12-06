# 常量
MAX_TURNS = 5


class LlmConfig:

    def __init__(self, base_url: str, model_name: str):
        self.base_url = base_url
        self.model_name = model_name
