from typing import Callable, Optional


class Tool:
    def __init__(self, name: str, description: str, parameters: dict,
                 func: Optional[Callable] = None):
        self.name = name
        self.description = description
        self.parameters = parameters
        self.func = func

    def schema(self) -> dict:
        # 返回 OpenAI function calling 要求的 JSON Schema 格式
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }

    def __call__(self, **kwargs):
        if self.func is None:
            raise ValueError(f"工具 {self.name} 未绑定实现函数")
        return self.func(**kwargs)


def get_weather(city: str, date: str) -> str:
    # 这里可以调用实际的天气API获取天气信息
    # 目前返回一个模拟的天气信息
    print(f"调用工具 get_weather for {city} on {date}...")
    return f"{city}在{date}的天气是晴天，温度25°C。"
