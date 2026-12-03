# pydantic

先把它记成一句话：
Pydantic 是一个 Python 库：你先描述数据应该是什么样，它再帮你检查收到的数据，并把合适的数据变成 Python 对象。
它不是 Python 自带功能，也不是一种特殊的数据库。数据模型是你写下来的“数据规格”；Pydantic 是负责按规格检查数据的工具。
比如，程序从网页或 API 收到一份用户数据：
```python
data = {"name": "小明", "age": "18"}
```
普通字典只存数据，不会保证它正确：age 可能是字符串、负数，甚至缺失。你可以用 Pydantic 描述“用户应该有哪些数据”：
```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

user = User.model_validate(data)

print(user.name)       # 小明
print(user.age)        # 18，已经是整数
print(type(user.age))  # <class 'int'>
```
这段代码可以这样读：
- class User(BaseModel)：定义一个 Pydantic 数据模型，叫 User。
- name: str、age: int：说明这份数据需要有名字和年龄，类型分别是字符串和整数。
- User.model_validate(data)：把收到的数据交给 Pydantic 检查、解析，成功后得到 user 对象。

如果传入的数据不符合规格：
User.model_validate({"name": "小明", "age": "很多"})
Pydantic 会报错，告诉你 age 无法解析成整数。缺少 name 或 age 也会报错。
可以把它想成餐厅入口的验票员：数据是来访者，模型是入场规则，Pydantic 负责检查是否符合规则。通过后，程序就能更放心地使用数据。
所以实际流程通常是：
```
收到外部数据 → Pydantic 检查并解析 → 程序使用 User 对象
```
先理解这一点就够了：普通字典只是装数据；Pydantic 模型还定义了数据规则，并能帮你检查数据。