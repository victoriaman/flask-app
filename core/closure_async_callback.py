import asyncio

user_id = 1

async def save(id: int):
    await asyncio.sleep(3)
    print("Saving user: ", id)

async def main():
    global user_id
    # create_task sẽ tạo task và chạy ngay
    task = asyncio.create_task(save(user_id))

    # await asyncio.sleep(13)
    print("asyncio.sleep(13) done")

    user_id = 2 # đổi sau khi schedule
    await task

asyncio.run(main())
