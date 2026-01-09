import asyncio
import time

async def bad_task():
    print("bad start")
    time.sleep(2) # ❌ BLOCK event loop
    print("bad end")

async def good_task():
    print("good start")
    await asyncio.sleep(1)
    print("good end")

async def main():
    start = time.time()
    await asyncio.gather(bad_task(), good_task())

    print(f"Total: {time.time() - start}")

asyncio.run(main())
