from aiogram import Router, types, F
from pyexpat.errors import messages

from Telegram_Bot_JR_HW_1_modul.services.chat_gpt import ChatGptService
from Telegram_Bot_JR_HW_1_modul.config import promt_anjelina, promt_bred

router = Router()

# # эхобот, попробовать усовершенствовать
# @router.message(F.text)
# async def echo(message: types.Message, chat_gpt_service: ChatGptService):
#     # print(message.text)
#     # print(type(message.text))
#     if message.text == '/stop':
#         await message.answer('Останавливаемся')
#     else:
#         role_text = """Ты эксперт HR и потошник в телеграм боте. Если есть вопрос по вакансии объчсняй подробнее для новичков."""
#         answer = await chat_gpt_service.ask(
#             user_text=message.text,
#             role_text=role_text
#         )
#         await message.answer(f'Получи ответ - {answer}')


# эхобот, чат со звездой переписать на всех кнопках АНжелина

@router.message(F.text)
async def echo_with_star(message: types.Message, chat_gpt_service: ChatGptService):
    # print(message.text)
    # print(type(message.text))

    if message.text == 'Бред Пит':
        role_text = promt_bred
        answer = await chat_gpt_service.ask(
            user_text=message.text,
            role_text=role_text
        )
        await message.answer(f'Бред несет бред - {answer}')
    if message.text == 'Анжелина Джоли':
        role_text = promt_anjelina
        answer = await chat_gpt_service.ask(
            user_text=message.text,
            role_text=role_text
        )
        await message.answer(f'Ответ Анжелины - {answer}')