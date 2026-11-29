# 1. 语法
## 1.1 变量
变量使用小写字母和下划线组成，变量可以重新赋值，类型也可以改变
```python
name = "Alice"
age = 30
age = "十八"
```

## 1.2 常量
常量使用大写字母和下划线组成，常量的值不应该改变
```python
PI = 3.14159
FIRST_NAME = "Alice"
```

## 1.3 if语句
可能有零个或者多个elif分支，else 是可选的,靠缩进表达代码块
```python
if age <= 18:
    print("未成年人")
elif 18 <= age < 60:
    print("成年人")
elif age >= 60:
    print("老年人")
else:
    print("未知")
```

## 1.4 while循环
while循环会在条件为True时重复执行循环体内的代码，直到条件为False时退出循环
```python
i = 0
while i<=5:
    print(i)
    i += 1
```

## 1.5 for循环
in关键字用于迭代一个序列（如列表、元组、字符串等），for循环会依次取出序列中的每个元素，并执行循环体内的代码
```python
words = ["hello", "world", "python"]
for w in words:
    print(w)
```

## 1.6 range函数
range函数用于生成一个整数序列，常用于for循环中，语法为`range(start, stop, step)`，其中start表示起始值，stop表示结束值（不包含），step表示步长，默认为1
```python
for i in range(5):
    print(i)  # 输出0, 1, 2, 3, 4
for i in range(1, 10, 2):
    print(i)  # 输出1,3,5,7,9
    
# 配合len函数和索引访问列表元素
fruits = ["apple", "banana", "cherry"]
for i in range(len(fruits)):
    print(fruits[i])  # 输出apple, banana, cherry
```

## 1.7 break和continue语句
break语句用于终止当前循环，跳出循环体，continue语句用于跳过当前循环的剩余代码，直接进入下一次循环
```python
for i in range(10):
    if i == 5:
        break  # 当i等于5时，终止循环
    print(i)  # 输出0, 1, 2, 3, 4

for i in range(10):
    if i % 2 == 0:
        continue  # 当i为偶数时，跳过本次循环
    print(i)  # 输出1, 3, 5, 7, 9
```

## 1.8 循环的 else语句
循环语句可以有一个可选的else子句，当循环正常结束（没有被break语句终止）时，会执行else子句中的代码
在for循环中，else子句在循环正常结束时执行；
在while循环中，else子句在条件为False时执行
```python
for i in range(5):
    print(i)
else:
    print("循环正常结束")
    
i = 0
while i < 5:
    print(i)
    i += 1
else:
    print("循环正常结束")
```

## 1.9 match 语句
match语句用于模式匹配，可以根据不同的模式执行不同的代码块，类似于其他语言中的switch语句，语法为`match value:`，其中value是要匹配的值，case语句用于定义不同的模式，语法为`case pattern:`，其中pattern是要匹配的模式，case语句可以有多个，最后可以有一个可选的default语句，用于处理没有匹配到任何模式的情况，
```python
def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:   
            return "Not found"
        case 418:
            return "I'm a teapot"
        case _:
            return "Something's wrong with the internet"
print(http_error(400))  # 输出: Bad request
print(http_error(404))  # 输出: Not found
print(http_error(418))  # 输出: I'm a teapot  
print(http_error(500))  # 输出: Something's wrong with the internet
```


