import asyncio

# async def worker(i: int):
#     await asyncio.sleep(1)
#     print(i)

async def main():
    tasks = []
    for i in range(3):
        async def task(i: int = i):
            await asyncio.sleep(1)
            print(i)
        tasks.append(asyncio.create_task(task()))

    await asyncio.gather(*tasks)

asyncio.run(main())