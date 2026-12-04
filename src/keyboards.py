from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

# ---------- Reply-кнопки (под полем ввода) ----------
reply_kb = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Python"),
            KeyboardButton(text="Java"),
            KeyboardButton(text="JavaScript"),
        ]
    ],
    resize_keyboard=True,
)

# ---------- Inline-кнопки-ссылки (под сообщением) ----------
docs_kb = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Документация Python", url="https://docs.python.org/3/")],
        [InlineKeyboardButton(text="Документация JS", url="https://developer.mozilla.org/ru/docs/Web/JavaScript")],
        [InlineKeyboardButton(text="Документация Java", url="https://docs.oracle.com/en/java/")],
    ]
)