import asyncio

async def fetch(name,delay):
    print(f"开始请求{name}")
    await asyncio.sleep(delay)
    print(f"完成请求{name}")
    return name

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    tasks = [
        fetch("A", 2),
        fetch("B", 1),
        fetch("C", 3)
    ]
    results = loop.run_until_complete(asyncio.gather(*tasks))
    print(f"所有请求完成，结果: {results}")
