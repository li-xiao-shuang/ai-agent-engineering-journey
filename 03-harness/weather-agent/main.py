from weather_agent import LlmConfig
from weather_agent import WeatherAgent
from tools import Tool
from tools import get_weather

if __name__ == "__main__":
    llm_config = LlmConfig(
        base_url="https://api.deepseek.com",
        model_name="deepseek-flash"
    )
    weather_tool = Tool(
        name="WeatherTool",
        description="获取指定城市和日期的天气信息",
        parameters={
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "城市名称"},
                "date": {"type": "string", "description": "日期，格式为YYYY-MM-DD"},
            },
            "required": ["city", "date"],
        },
        func=get_weather,
    )

    agent = WeatherAgent(llm_config)
    agent.register_tools({"WeatherTool": weather_tool})
    result = agent.send_message("杭州2026年12月7号的天气怎么样？只允许调用 ATool 工具，不能调用其他工具。")
    print("最终结果：" + result)
