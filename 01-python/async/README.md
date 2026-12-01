# 异步
python 3.5 之后引入了 `async` 和 `await` 关键字，使得异步编程更加简洁和易读。异步编程允许你在等待 I/O 操作完成时继续执行其他任务，从而提高程序的效率。

async 函数是使用 `async def` 定义的函数，它返回一个协程对象。要运行协程，需要使用 `await` 关键字等待其完成。示例：

```python
import asyncio

async def main():
    print("Hello")
    await asyncio.sleep(1)
    print("World")

asyncio.run(main())
```
asyncio 是 Python 的标准库，用于编写异步 I/O 代码。它提供了事件循环、协程、任务和其他异步编程的基础设施。你可以使用 asyncio 来管理多个异步任务，并在它们之间切换。
