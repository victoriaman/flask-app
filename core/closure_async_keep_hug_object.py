import asyncio

def make_handler():
    big_data = [0] * 10_000_000

    async def handler():
        await asyncio.sleep(5)
        return big_data[0]
    
    return handler

async def main():
    h = make_handler()
    await h()

asyncio.run(main())