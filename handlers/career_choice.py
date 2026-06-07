from aiogram import types, F, Router
from aiogram.filters.command import Command
from aiogram.fsm.context import  FSMContext
from aiogram.fsm.state import  State,StatesGroup
from Telegram_Bot_JR_HW_1_modul.keyboards.prof_keybords import make_row_keyboard

router = Router()

available_jobs = [
    'Программист',
    'Менеджер',
    'Дизайнер',
    'Маркетолог'
]

available_grades = [
    'Junior',
    'Middle',
    'Senior'
]

class CareerChoice(StatesGroup):
    job = State()
    grade = State()


@router.message(Command('prof'))
async def command_prof(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer('Выбери профессию',
                        reply_markup=make_row_keyboard(available_jobs))
    await state.set_state(CareerChoice.job)


@router.message(CareerChoice.job, F.text.in_(available_jobs))
# @router.message(CareerChoice.job)
async def prof_chosen(message: types.Message, state: FSMContext):

    await  state.update_data(proffesion=message.text)
    await message.answer('Выбери уровень',
                        reply_markup=make_row_keyboard(available_grades))
    await state.set_state(CareerChoice.grade)

@router.message(CareerChoice.job)
async def prof_incorrect(message: types.Message):
    await message.answer('Опять прошу: Выбери профессию',
                         reply_markup=make_row_keyboard(available_jobs))


# @router.message(CareerChoice.grade)
@router.message(CareerChoice.grade, F.text.in_(available_grades))
async def grade_chosen(message: types.Message, state: FSMContext):

    user_data = await  state.get_data()
    await message.answer(f"Професия {user_data.get('proffesion')} уровень: {message.text}",
                         reply_markup=types.ReplyKeyboardRemove()
                         )
    await state.clear()

@router.message(CareerChoice.grade)
async def grede_incorrect(message: types.Message):
    await message.answer('Опять прошу: Выбери уровень',
                         reply_markup=make_row_keyboard(available_grades))





