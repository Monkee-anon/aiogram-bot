from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.state import StatesGroup
from aiogram.types import (
    CallbackQuery,
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from forms.user import Form
from aiogram.fsm.context import FSMContext
from aiogram import Bot
from aiogram.types import FSInputFile

router = Router()

@router.message(Command('start'))
async def start(message: Message, state: FSMContext):
    await message.answer('Давайте начнем заполнять анкету\nСперва введите ваше имя:')
    await state.set_state(Form.name)

@router.message(Command('cancel'))
async def cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer('Canceled') 

@router.message(Form.name, F.text)
async def process_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer('Ок\nТеперь ввведите ваш возраст:')
    await state.set_state(Form.age)

@router.message(Form.age, F.text)
async def process_age(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer('Возраст должен быть числом')
        return
    if int(message.text) < 1 or int(message.text) > 100:
        await message.answer('Ошибка')
        return
    await state.update_data(age=int(message.text))
    await message.answer('Ок\nТеперь ввведите ваш email:')
    await state.set_state(Form.email)

@router.message(Form.email, F.text)
async def process_email(message: Message, state: FSMContext):
    await state.update_data(email=message.text)
    email_text = message.text
    if '@' not in email_text or '.' not in email_text:
        await message.answer('Некорректный email')
        return
    await state.update_data(email=email_text)

    data = await state.get_data()
    name = data['name']
    age = data['age']
    email = data['email']

    await message.answer(f'ОК.\nName: {name}\nAge: {age}\nEmail: {email}')
    await state.clear()

@router.message(F.photo)
async def process_photo(message: Message):
    photo = message.photo[-1]
    file_id = photo.file_id

    await message.answer(f'Вы отправили фото\nPhoto ID: <code>{file_id}</code>',
                         parse_mode='HTML'
                         )
    await message.answer_photo(file_id, caption='Here\'s your photo')

@router.message(F.video)
async def process_video(message: Message):
    video = message.video
    file_id = video.file_id
    duraton = video.duration

    await message.answer(f'Вы отправили видео\nVideo ID: <code>{file_id}</code>\nДлительность: <code>{duraton}</code>',
                         parse_mode='HTML'
                         )
    await message.answer_video(file_id, caption='Here\'s your video')

@router.message(F.animation)
async def process_animation(message: Message):
    animation = message.animation

    await message.answer(f'Вы отправили animation\nAnimation ID: <code>{animation.file_id}</code>',
                         parse_mode='HTML'
                         )
    await message.answer_animation(animation.file_id, caption='Here\'s your animation')

@router.message(F.document)
async def process_document(message: Message, bot: Bot):
    document = message.document
    file_id = document.file_id
    file = await bot.get_file(file_id)
    file_path = file.file_path

    local_path = f'downloads/{document.file_name}'

    await bot.download_file(file_path=file_path, destination=local_path)

    await message.answer('Файл сохранен')

@router.message(Command('file'))
async def send_file(message: Message):
    file = FSInputFile('files/example.txt')

    await message.answer_document(file)
