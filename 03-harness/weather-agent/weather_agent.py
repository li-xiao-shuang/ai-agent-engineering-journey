import json
import os
from openai import OpenAI
from dotenv import load_dotenv
from agent_config import LlmConfig
from agent_config import MAX_TURNS


class WeatherAgent:

    def __init__(self, llm_config: LlmConfig):
        self.tools = {}
        self.llm_config = llm_config
        self.turns = MAX_TURNS
        load_dotenv()

    def register_tools(self, tools: dict):
        self.tools = tools

    def send_message(self, message: str) -> str:
        client = OpenAI(
            # This is the default and can be omitted
            api_key=os.environ.get("OPENAI_API_KEY"),
            base_url=self.llm_config.base_url
        )

        # 关键：传给 API 的必须是 JSON 可序列化的 schema 列表，而不是 Tool 对象
        tool_schemas = [tool.schema() for tool in self.tools.values()]
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message},
        ]

        for _ in range(self.turns):
            response = client.chat.completions.create(
                model=self.llm_config.model_name,
                messages=messages,
                tools=tool_schemas
            )
            response_message = response.choices[0].message
            tool_calls = response_message.tool_calls
            print(f"Assistant: {response_message.content}")

            # 模型没有再调用工具 → 拿到最终答案
            if not tool_calls:
                return response_message.content or ""

            # 1) 把助手的 tool_calls 追加进历史
            messages.append({
                "role": "assistant",
                "content": response_message.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments,
                        },
                    }
                    for tc in tool_calls
                ],
            })

            # 2) 执行工具，结果以 role=tool 回传
            for tc in tool_calls:
                # 注意：arguments 是 JSON 字符串，需要先反序列化
                args = json.loads(tc.function.arguments)
                tool = self.tools.get(tc.function.name)
                if tool is None:
                    result = f"未知工具: {tc.function.name}"
                else:
                    result = tool(**args)
                print(f"调用工具 {tc.function.name}({args}) -> {result}")
                messages.append({
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": str(result),
                })

        return "已达到最大对话轮数（MAX_TURNS），未得到最终答案。"
