import os
from openai import OpenAI
from dotenv import load_dotenv
from agent_config import LlmConfig
from agent_config import MAX_TURNS
from harness import build_context, constrain, correct, dispatch, verify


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
            base_url=self.llm_config.base_url,
        )

        tool_schemas = [tool.schema() for tool in self.tools.values()]
        messages = build_context(message)

        for _ in range(self.turns):
            response = client.chat.completions.create(
                model=self.llm_config.model_name,
                messages=messages,
                tools=tool_schemas,
            )
            response_message = response.choices[0].message
            tool_calls = response_message.tool_calls
            print(f"Assistant: {response_message.content}")

            if not tool_calls:
                return response_message.content or ""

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

            if not constrain(tool_calls, self.tools):
                results = {
                    tc.id: (
                        f"调用被 harness 拦截：不允许调用工具 {tc.function.name}"
                        if tc.function.name not in self.tools
                        else "调用被 harness 拦截：同一轮包含不允许的工具调用"
                    )
                    for tc in tool_calls
                }
            elif not verify(tool_calls, self.tools):
                results = correct(tool_calls, self.tools)
            else:
                results = dispatch(tool_calls, self.tools)

            for tc in tool_calls:
                messages.append({
                    "role": "tool",
                    "tool_call_id": tc.id,
                    "content": results[tc.id],
                })

        return "已达到最大对话轮数（MAX_TURNS），未得到最终答案。"
