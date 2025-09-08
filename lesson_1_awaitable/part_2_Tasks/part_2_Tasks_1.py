"""
Создайте три корутины, которые после окончания своей работы будут выводить следующие сообщения:

Coroutine 1 is done
Coroutine 2 is done
Coroutine 3 is done
В качестве имитации длительной I/O-bound операции в корутине используйте:
await asyncio.sleep(1 / i)


где i — номер корутины.

Используя библиотеку asyncio, создайте три задачи для ранее созданных корутин.

Запустите все задачи любым известным вам способом и дождитесь их выполнения.

Запуск цикла событий произведите используя asyncio.run().
"""


import asyncio



async def couratine_1():
    await asyncio.sleep(1)
    print('Coroutine 1 is done')

async def couratine_2():
    await asyncio.sleep(1 / 2)
    print('Coroutine 2 is done')

async def couratine_3():
    await asyncio.sleep(1 / 3)
    print('Coroutine 3 is done')

async def main():
    lst = []
    lst.append(asyncio.create_task(couratine_1()))
    lst.append(asyncio.create_task(couratine_2()))
    lst.append(asyncio.create_task(couratine_3()))
    await asyncio.gather(*lst)

asyncio.run(main())
