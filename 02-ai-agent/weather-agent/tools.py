def get_Weather(city: str, date: str):
    """
    获取指定城市和日期的天气信息
    :param city: 城市名称
    :param date: 日期，格式为YYYY-MM-DD
    :return: 天气信息字符串
    """
    # 这里可以调用实际的天气API来获取天气信息
    # 例如使用requests库发送HTTP请求获取数据
    # 下面是一个示例返回值，实际应根据API返回的数据进行处理
    return f"{city}在{date}的天气是晴天，温度25°C。"
