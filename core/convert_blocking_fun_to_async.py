import time
import asyncio
import threading

def blocking_work(input: str) -> str:
    print(f"Thread: {threading.current_thread().name}, time: {time.time()}",)
    time.sleep(1)
    return input

async def convert_blocking_to_async():
    result = await asyncio.to_thread(blocking_work, "Done")
    print(result)

async def main():
    tasks = [convert_blocking_to_async() for _ in range(1000)]
    await asyncio.gather(*tasks)
    print("Completed")

asyncio.run(main())