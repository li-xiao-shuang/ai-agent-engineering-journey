PI = 3.14159


def main():
    # 常量、变量
    name = "Python"
    print(PI)
    print(name)
    print("-------------------")

    # if-else
    age = 20
    if age <= 18:
        print("未成年")
    elif 18 <= age < 60:
        print("成年人")
    else:
        print("老年人")
    print("-------------------")

    # for循环
    names = ["Alice", "Bob", "Charlie"]
    for name in names:
        print(name)
    print("-------------------")

    # range函数
    for i in range(5):
        print(i)
    print("-------------------")

    # while循环
    count = 0
    while count < 5:
        print(count)
        count += 1
    print("-------------------")

    # break和continue
    for i in range(5):
        if i == 4:
            break
        if i == 2:
            continue
        print(i)
    print("-------------------")

    # 循环的else语句
    for i in range(5):
        print(i)
    else:
        print("循环结束")

    i = 1
    while i <= 5:
        print(i)
        i += 1
    else:
        print("循环结束")
    print("-------------------")

    # match-case语句
    value = 2
    match value:
        case 1:
            print("值为1")
        case 2:
            print("值为2")
        case _:
            print("其他值")
    print("-------------------")


if __name__ == '__main__':
    main()
