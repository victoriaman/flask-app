import asyncio
import time

async def task(i: int):
    await asyncio.sleep(1)
    print(f"result {i}")

async def main():
    start = time.time()
    tasks = []
    for i in range(1000):
        tasks.append(task(i))

    # tasks = [task(i) for i in range(1000)]
    
    result = await asyncio.gather(*tasks)

    print(f"Completed on {time.time() - start}")
    print(f"Result count: {len(result)}")

asyncio.run(main())