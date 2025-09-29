import logging
import asyncio
from app import create_app

async def main():
    try:
        bot_app = create_app()
        await bot_app.start()
    except KeyboardInterrupt:
        logging.info('Работа остановлена')
    except Exception as e:
        logging.error("Error: %s", e)


if __name__ == '__main__':
    asyncio.start(main())

