from aiogram import types, F, Router
from aiogram.filters.command import Command
from aiogram.fsm.context import  FSMContext
from aiogram.fsm.state import  State,StatesGroup
from Telegram_Bot_JR_HW_1_modul.keyboards.prof_keybords import make_row_keyboard
from Telegram_Bot_JR_HW_1_modul.services.chat_gpt import ask

router = Router()

available_talk_with_star = [
    'Бред Пит',
    'Анжелина Джоли'
]

available_question = [
    'Хочешь задать?',
    'Хочешь сделать комплимент?',
    'Хочешь попрощаться'

]

class StarChoice(StatesGroup):
    job = State()
    grade = State()


@router.message(Command('talk'))
async def command_talk(message: types.Message, state: FSMContext):

    await message.answer('Выбери с кем хочешь поговорить и задай вопрос',
                        reply_markup=make_row_keyboard(available_talk_with_star))
    await state.set_state(StarChoice.job)


# @router.message(StarChoice.job, F.text.in_(available_talk_with_star))
#
# async def star_chosen(message: types.Message, state: FSMContext):
#
#     await  state.update_data(star=message.text)
#     await message.answer(f'выбери вариант',
#                          reply_markup=make_row_keyboard(available_question))
#     await state.set_state(StarChoice.grade)
# ____________
@router.message(StarChoice.grade, F.text.in_(available_question))
async def grade_chosen(message: types.Message, state: FSMContext):
    user_q = await message.answer('Задай вопрос')

    user_data = await  state.get_data()

    await ask(user_q, user_data.get('star'))
    await state.clear()
