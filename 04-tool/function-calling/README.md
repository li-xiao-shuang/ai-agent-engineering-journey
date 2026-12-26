# Function Calling

Function Calling 是 OpenAI 提供的一种功能，能让模型与外部系统交互。允许模型识别何时调用函数，并以结构化的方式从传递函数所需参数。

# 工具调用流程

1. 将工具定义为函数，和用户的输入一起传递给模型。
2. 模型识别何时调用函数，并接收来自模型的工具调用。
3. 模型将函数调用的参数传递给工具。执行工具调用。
4. 工具将结果返回给模型，模型将结果整合到响应中。
5. 模型将响应返回给用户。

为工具设置最大函数调用次数，为了防止模型无限调用函数，导致循环调用。

# 定义函数

函数定义有以下属性：

- type : 这应该事实上是一个函数的类型，通常是 "function"。
- name : 函数的名称。
- description : 函数的描述。
- parameters : 函数的参数，通常是一个 JSON Schema 对象。
  - type : 参数的类型，通常是 "object"。
  - properties : 参数的属性，通常是一个对象，其中每个键是参数的名称，每个值是参数的定义。
    - type : 参数的类型，例如 "string"、"number"、"boolean"、"array" 或 "object"。
    - description : 参数的描述。
    - enum : 一个数组，列出参数的可能值。
    - default : 参数的默认值。
  - required : 一个数组，列出所有必需的参数名称。
- strict : 一个布尔值，指示是否严格遵循参数定义。如果为 true，模型必须严格遵循参数定义；如果为 false，模型可以在一定程度上偏离参数定义。


# 函数调用
```
from openai import OpenAI

client = OpenAI()

tools = [
    {
        "type": "function",
        "name": "get_weather",
        "strict": True,
        "description": "Get current temperature for a given location.",
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "City and country e.g. Bogotá, Colombia",
                }
            },
            "required": ["location"],
            "additionalProperties": False,
        },
    }
]

stream = client.responses.create(
    model="gpt-6.3-astra",
    input=[{"role": "user", "content": "What's the weather like in Paris today?"}],
    tools=tools,
    stream=True,
)

for event in stream:
    print(event)
```
