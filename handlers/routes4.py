from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile
import asyncio

router = Router()

subscribers = set()

async def notifier(bot: Bot):
    while True:
        if subscribers:
            for user_id in list(subscribers):
                try:
                    photo = FSInputFile('1310.jpg')
                    await bot.send_photo(user_id, photo)
                except Exception:
                    pass
        await asyncio.sleep(10)


@router.message(Command('start'))
async def start(message: Message):
    await message.answer(
        'Привет!\n'
        'Список команд:\n'
        '/subscribe - подписаться на рассылку\n'
        '/unsubscribe - отписаться\n'
        '/subscribers - список подписчиков'
    )

@router.message(Command('subscribe'))
async def subscribe(message: Message):
    user_id = message.from_user.id

    subscribers.add(user_id)

    await message.answer('Вы подписались!')

@router.message(Command('unsubscribe'))
async def unsubscribe(message: Message):
    user_id = message.from_user.id

    subscribers.discard(user_id)

    await message.answer('Вы отписались!')

@router.message(Command('subscribers'))
async def subscribers_cmd(message: Message):
    if not subscribers:
        await message.answer('There is no subscribers yet.')
        return

    text = 'Подписчики\n'
    for uid in subscribers:
        text += f'{uid}\n'
    await message.answer(text)