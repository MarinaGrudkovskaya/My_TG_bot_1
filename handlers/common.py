
from aiogram import Router, types
from aiogram.filters.command import Command
from Telegram_Bot_JR_HW_1_modul.keyboards.keybords import kb1
from Telegram_Bot_JR_HW_1_modul.keyboards.inline_keyboard import inline_keyboard
from Telegram_Bot_JR_HW_1_modul.utils.random_fox import fox
from Telegram_Bot_JR_HW_1_modul.services.chat_gpt import ask


router = Router()


# /start
@router.message(Command('start'))
async def command_start(message: types.Message):
    # print(message)
    await message.answer(f'Привет, {message.chat.first_name}', reply_markup=kb1)



# /info
@router.message(Command('info'))
async def command_info(message: types.Message):
    print(message)
    await message.answer('Это бот с подключением ChatGPT!')
    await message.answer(f'{message.chat.first_name}, что хочешь спросить?', reply_markup=kb1)


# /fox
@router.message(Command('fox'))
async def command_fox(message: types.Message):
    image_fox = fox()
    # print(image_fox)
    await message.answer('Нужно немного подождать, сейчас появится лиса ->')
    await message.answer_photo(image_fox)
    await message.answer('Понравилась лиса, Да или нет,')

# /stop
@router.message(Command('stop'))
async def command_stop(message: types.Message):
    # print(message)
    await message.answer(f'Пока!, {message.chat.first_name}')

# # /talk
# @router.message(Command('talk'))
# async def command_talk(message: types.Message):
#
#     await message.answer('Задай свой вопрос')
#     await message.answer(ask())
