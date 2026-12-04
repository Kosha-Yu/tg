from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from src.keyboards import reply_kb, docs_kb

router_main = Router()


@router_main.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("Бот работает :)\nВыбери язык программирования:", reply_markup=reply_kb)


@router_main.message(Command("about"))
async def about_handler(message: Message):
    await message.answer("Все что умеет бот — приветствовать и прощаться (")


@router_main.message(Command("docs"))
async def docs_handler(message: Message):
    await message.answer("Выбери язык, чтобы перейти к официальной документации:", reply_markup=docs_kb)


@router_main.message(F.text == "Python")
async def python_handler(message: Message):
    await message.answer(
        "Python — простой и читаемый язык общего назначения. "
        "Используется в веб-разработке, анализе данных, ИИ и автоматизации."
    )


@router_main.message(F.text == "Java")
async def java_handler(message: Message):
    await message.answer(
        "Java — строго типизированный объектно-ориентированный язык. "
        "Работает на JVM, широко применяется в backend и Android-разработке."
    )


@router_main.message(F.text == "JavaScript")
async def js_handler(message: Message):
    await message.answer(
        "JavaScript — язык веба. Делает сайты интерактивными, "
        "а с Node.js используется и на сервере."
    )


@router_main.message(F.text == "Привет")
async def hello_handler(message: Message):
    await message.answer("Здравствуй )")


@router_main.message(F.text == "Пока")
async def bye_handler(message: Message):
    await message.answer("До свидания (")
