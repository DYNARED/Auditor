from aiogram import Bot, Dispatcher, F
from pi import user

async def main():
    bot = Bot(token='8715888418:AAGgCdcpFGXGYrm_TUkJHTGLNY38ga890pQ')
    dp = Dispatcher()
    dp.include_router(user)
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        import asyncio
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
