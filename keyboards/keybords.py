from aiogram import types


button_1 = types.KeyboardButton(text='/start')
button_2 = types.KeyboardButton(text='/info')
button_3 = types.KeyboardButton(text='/fox')
button_4 = types.KeyboardButton(text='/prof')
button_5 = types.KeyboardButton(text='/talk')
button_6 = types.KeyboardButton(text='/stop')

keyword_1 = [
    [button_1, button_2, button_3],
    [button_4, button_5, button_6]
]

kb1 = types.ReplyKeyboardMarkup(keyboard=keyword_1, resize_keyboard=True)

