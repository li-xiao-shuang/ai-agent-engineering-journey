def main():
    # 列表
    age = [18, 20, 22, 24]
    print(age[2])

    age.append(30)
    print(age)

    age[1] = 19
    print(age[1])

    age.remove(24)
    print(age)
    print("-------------------")

    # 元组
    names = ("Alice", "Bob", "Charlie")
    print(names[1])
    print(names)
    print("-------------------")

    # 集合
    first_names = {"Alice", "Bob", "Charlie"}
    print(first_names)

    first_names.add("David")
    print(first_names)

    first_names.remove("David")
    print(first_names)
    print("-------------------")

    # 字典
    users = {"name": "Alice", "age": 20, "gender": "female"}
    print(users["age"])

    users["name"] = "Bob"
    print(users)

    users["email"] = "lixiaoshuang@example.com"
    print(users)

    del users["age"]
    print(users)


if __name__ == "__main__":
    main()
