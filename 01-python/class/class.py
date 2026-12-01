class User:
    # 构造方法
    def __init__(self):
        self.age = 18
        self.name = "Alice"

    # 实例方法
    def run(self):
        print(f"{self.name} is running.")

    # 类方法
    @classmethod
    def class_method(cls):
        print("This is a class method.")

    # 静态方法
    @staticmethod
    def static_method():
        print("This is a static method.")

class Student(User):

    def grade(self):
        print(f"{self.name} is in grade 10.")

if __name__ == "__main__":
    user = User()
    user.run()
    print(user.age)
    print(user.name)

    User.class_method()
    user.class_method()

    User.static_method()
    user.static_method()

    student = Student()
    student.run()
    student.grade()