# 1.函数
定义函数使用def关键字，函数名后跟圆括号和冒号，函数体缩进编写。函数可以有参数和返回值。
```python
# 无参数和返回值的函数
def greet():
    print("Hello, World!")
    
# 有参数的函数
def add(a, b):
    return a + b

# 有默认参数的函数
def greet(name="World"):
    print(f"Hello, {name}!")

# 有可变参数的函数
def sum_all(*args):
    return sum(args)

# 有关键字参数的函数
def greet_person(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
```
# 2. Lambda函数
Lambda函数是一种匿名函数，使用lambda关键字定义，语法为`lambda 参数: 表达式`，可以用于简化函数定义，常用于高阶函数中。
```python
# 普通函数
def square(x):
    return x * x    

# Lambda函数
square_lambda = lambda x: x * x
```

# 3 函数带有类型
# 函数注解可以用于为函数的参数和返回值指定类型，语法为`参数: 类型`和`-> 返回值类型`。
```python
def add(a: int, b: int) -> int:
    return a + b
```
