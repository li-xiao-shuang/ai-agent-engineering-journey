from openai.types.chat import ChatCompletionMessageFunctionToolCall
import json


def build_context(message: str) -> list[dict[str, str]]:
    """
    构建对话上下文，包含系统角色、用户消息和助手消息
    """
    context = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": message},
    ]
    return context


def dispatch(
    tool_calls: list[ChatCompletionMessageFunctionToolCall],
    tools: dict,
) -> dict[str, str]:
    """
    调度工具调用
    :param tool_calls: 工具调用列表
    :param tools: 可用工具字典
    :return: 按工具调用 ID 索引的执行结果
    """
    results = {}
    for tc in tool_calls:
        args = json.loads(tc.function.arguments)
        tool = tools.get(tc.function.name)
        if tool is None:
            result = f"未知工具: {tc.function.name}"
        else:
            result = tool(**args)
        print(f"调用工具 {tc.function.name}({args}) -> {result}")
        results[tc.id] = str(result)
    return results


def constrain(
    tool_calls: list[ChatCompletionMessageFunctionToolCall],
    tools: dict,
) -> bool:
    """
    对工具调用进行约束检查
    :param tool_calls: 工具调用列表
    :return: 是否通过约束检查
    """
    for tc in tool_calls:
        if tc.function.name not in tools:
            print(f"约束检查失败：不允许调用工具 {tc.function.name}")
            return False
    return True


def verify(
    tool_calls: list[ChatCompletionMessageFunctionToolCall],
    tools: dict,
) -> bool:
    """
    验证工具调用的参数是否符合工具定义的 schema
    :param tool_calls: 工具调用列表
    :param tools: 可用工具字典
    :return: 是否通过验证
    """
    for tc in tool_calls:
        tool = tools.get(tc.function.name)
        if tool is None:
            print(f"验证失败：未知工具 {tc.function.name}")
            return False
        try:
            args = json.loads(tc.function.arguments)
        except json.JSONDecodeError:
            print(f"验证失败：工具 {tc.function.name} 的参数不是有效 JSON")
            return False
        if not isinstance(args, dict):
            print(f"验证失败：工具 {tc.function.name} 的参数必须是 JSON 对象")
            return False

        schema = tool.parameters
        for param in schema.get("required", []):
            if param not in args:
                print(f"验证失败：工具 {tc.function.name} 缺少必填参数 {param}")
                return False
        properties = schema.get("properties", {})
        for param, value in args.items():
            definition = properties.get(param)
            if definition is None:
                if schema.get("additionalProperties") is False:
                    print(f"验证失败：工具 {tc.function.name} 不接受参数 {param}")
                    return False
                continue
            expected_type = definition.get("type")
            type_matches = {
                "string": lambda item: isinstance(item, str),
                "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
                "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
                "boolean": lambda item: isinstance(item, bool),
                "object": lambda item: isinstance(item, dict),
                "array": lambda item: isinstance(item, list),
            }.get(expected_type)
            if type_matches and not type_matches(value):
                print(
                    f"验证失败：工具 {tc.function.name} 的参数 {param} "
                    f"应为 {expected_type}"
                )
                return False
    return True


def correct(
    tool_calls: list[ChatCompletionMessageFunctionToolCall],
    tools: dict,
) -> dict[str, str]:
    """
    为模型提供参数错误反馈，避免猜测并填充无效的默认值
    :param tool_calls: 工具调用列表
    :param tools: 可用工具字典
    :return: 按工具调用 ID 索引的修正提示
    """
    corrections = {}
    for tc in tool_calls:
        tool = tools.get(tc.function.name)
        if tool is None:
            corrections[tc.id] = f"未知工具 {tc.function.name}，请使用已提供的工具。"
            continue
        try:
            args = json.loads(tc.function.arguments)
        except json.JSONDecodeError:
            corrections[tc.id] = "参数不是有效 JSON，请按工具 schema 修正后重试。"
            continue
        if not isinstance(args, dict):
            corrections[tc.id] = "参数必须是 JSON 对象，请按工具 schema 修正后重试。"
            continue

        errors = []
        for param in tool.parameters.get("required", []):
            if param not in args:
                errors.append(f"缺少必填参数 {param}")
        properties = tool.parameters.get("properties", {})
        for param, value in args.items():
            definition = properties.get(param)
            if definition is None:
                if tool.parameters.get("additionalProperties") is False:
                    errors.append(f"不接受参数 {param}")
                continue
            expected_type = definition.get("type")
            type_matches = {
                "string": lambda item: isinstance(item, str),
                "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
                "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
                "boolean": lambda item: isinstance(item, bool),
                "object": lambda item: isinstance(item, dict),
                "array": lambda item: isinstance(item, list),
            }.get(expected_type)
            if type_matches and not type_matches(value):
                errors.append(f"参数 {param} 应为 {expected_type}")
        corrections[tc.id] = (
            f"参数无效：{'；'.join(errors)}。请根据工具 schema 修正后重试。"
            if errors
            else "参数有效，但本轮因其他工具调用未通过验证而未执行。"
        )
    return corrections
