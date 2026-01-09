import asyncio

count = 0
lock = asyncio.Lock()

async def inc():
    async with lock:
        global count
        tmp = count
        await asyncio.sleep(0)
        count = tmp + 1

async def main():
    await asyncio.gather(inc(), inc())

asyncio.run(main())
print(count)