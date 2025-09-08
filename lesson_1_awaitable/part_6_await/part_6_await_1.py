"""очините await #1
Вы - начинающий Python-разработчик, и вам было поручено ускорить работу одной из сложных конкурентных систем вашей компании.

Описание задачи:

Расставьте ключевое слово await там, где это необходимо, чтобы код заработал;
"""

import asyncio

async def task1():
    await asyncio.sleep(1)
    print("Привет из корутины task1")

async def task2():
    await asyncio.sleep(1)
    print("Привет из корутины task2")

async def main():
    await asyncio.create_task(task1())
    await asyncio.create_task(task2())

asyncio.run(main())