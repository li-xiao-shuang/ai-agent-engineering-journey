from agent_config import LlmConfig
from agent_config import MAX_TURNS
import os
from openai import OpenAI


class WeatherAgent:

    def __init__(self, llm_config: LlmConfig):
        self.llm_config = llm_config
        self.turns = MAX_TURNS

    client = OpenAI(
        # This is the default and can be omitted
        api_key=os.environ.get("OPENAI_API_KEY"),
    )

    def send_message(self, message: str):
        turn_count = 1
        while turn_count < self.turns:
            response = self.client.chat.completions.create(
                model=self.llm_config.model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful assistant."},
                    {"role": "user", "content": message},
                ],
            )
            print(f"Turn {turn_count}: {response.choices[0].message.content}")
            turn_count += 1

