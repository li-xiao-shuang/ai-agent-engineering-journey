# 无参数无返回值
def println():
    print("Hello, World!")


# 有参数有返回值
def add(a, b):
    return a + b

# 默认参数
def hello(name="lee"):
    print(f"Hello, {name}!")

# 可变参数
def sum(*args):
    total = 0
    for num in args:
        total += num
    print(total)

# 关键字参数
def print_info(name, age):
    print(f"Name: {name}, Age: {age}")


def main():
    println()
    print("-------------------")

    result = add(3, 5)
    print(result)
    print("-------------------")

    hello("Alice")
    hello()
    print("-------------------")

    sum(1, 2, 3, 4, 5)
    print("-------------------")

    print_info(name="Alice", age=20)


if __name__ == "__main__":
    main()
