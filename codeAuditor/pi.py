from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from aiogram.filters.command import CommandStart
import keyboards as keybs

user = Router()


@user.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Приветствую тебя в моем боте!',
                         reply_markup=keybs.menu)


@user.message(F.text == 'Каталог')
async def cmd_hello(message: Message):
    await message.answer('Выберите категорию товара',
                         reply_markup=keybs.catalog)


@user.message(F.data == 'nike')
async def check_brand(callback: CallbackQuery):
    await callback.answer('Вы выбрали Nike!!!')
    await callback.message.answer('Вы выбрали Nike!')


@user.message()
async def echo(message: Message):
    await message.send_copy(chat_id=message.from_user.id)
