# 1. 数据结构

## 1.1 列表

列表是一种有序的可变集合，可以包含任意类型的元素。列表使用方括号 `[]` 定义，元素之间用逗号分隔。

示例：
```python
# 创建列表
fruits = ["apple", "banana", "cherry"]

# 访问列表元素
print(fruits[0])  # 输出: apple

# 修改列表元素
fruits[1] = "blueberry"

# 添加元素
fruits.append("date")

# 删除元素
fruits.remove("cherry")

# 列表长度
print(len(fruits))  # 输出: 3
```

## 1.2 元组

元组是一种有序的不可变集合，可以包含任意类型的元素。元组使用圆括号 `()` 定义，元素之间用逗号分隔。

示例：
```python
# 创建元组
fruits = ("apple", "banana", "cherry")

# 访问元组元素
print(fruits[0])  # 输出: apple

# 元组不可修改，因此以下操作会导致错误
# fruits[1] = "blueberry"

# 元组长度
print(len(fruits))  # 输出: 3
```

## 1.3 集合
集合是一种无序的可变集合，元素唯一且不可重复。集合使用花括号 `{}` 定义，元素之间用逗号分隔。

示例：
```python
# 创建集合
fruits = {"apple", "banana", "cherry"}

# 添加元素
fruits.add("date")

# 删除元素
fruits.remove("banana")

# 集合长度
print(len(fruits))  # 输出: 3
```

## 1.4 字典
字典是一种无序的可变集合，使用键值对存储数据。 字典使用花括号 `{}` 定义，键值之间用冒号 `:` 分隔，键值对之间用逗号分隔。

示例：
```python
# 创建字典
fruits = {"apple": 1, "banana": 2, "cherry": 3}

# 访问字典元素
print(fruits["apple"])  # 输出: 1

# 修改字典元素
fruits["banana"] = 4

# 添加元素
fruits["date"] = 5

# 删除元素
del fruits["cherry"]

# 字典长度
print(len(fruits))  # 输出: 3
```
循环技巧：
```python
# 遍历字典
for key, value in fruits.items():
    print(f"{key}: {value}")
```