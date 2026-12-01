# 1.类

类对象支持两种操作：属性引用和实例化。类定义语法：

```python
class ClassName:
    # 类属性
    class_attr = value

    # 构造方法
    def __init__(self, param1, param2):
        self.param1 = param1
        self.param2 = param2

    # 实例方法,第一个参数约定必须是self，表示实例对象本身
    def instance_method(self):
        pass

    # 类方法，第一个参数约定必须是cls，表示类本身
    @classmethod
    def class_method(cls):
        pass

    # 静态方法
    @staticmethod
    def static_method():
        pass
```

# 2. 类的实例化

创建类的新实例时，类的构造方法`__init__`会被调用。实例化语法：

```python
# 实例化类
obj = ClassName(param1, param2)
```

# 3. 类的属性和方法

类的属性和方法可以通过实例对象访问。访问语法：

```python
# 访问实例属性
value = obj.param1
# 调用实例方法
obj.instance_method()
```

# 4. 类和实例变量

类变量是属于类的属性，所有实例共享同一个类变量。实例变量是属于实例的属性，每个实例有自己的实例变量。示例：

```python
class MyClass:
    class_var = 0  # 类变量

    def __init__(self, instance_var):
        self.instance_var = instance_var  # 实例变量
```

# 5. 类的继承

类可以通过继承来复用代码。子类可以继承父类的属性和方法，并且可以重写父类的方法。示例：

```python
class ParentClass:
    def parent_method(self):
        print("This is a parent method.")

class ChildClass(ParentClass):
    def child_method(self):
        print("This is a child method.")
```