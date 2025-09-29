import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config import TELEGRAM_TOKEN


class TranslatorBot:

    def __init__(self):
        self.bot =  None
        self.dispatcher = None

        self._configure_logging()
        self._initialize_bot()
        self._initialize_dispatcher()


    def _configure_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler()
            ]
        )
        logging.info("Логирование настроено")


    def _initialize_bot(self):
        self.bot = Bot(TELEGRAM_TOKEN,
                       default=DefaultBotProperties(parse_mode=ParseMode.HTML))
        logging.info("Бот инициализирован")


    def _initialize_dispatcher(self):
        self.dispatcher = Dispatcher()
        self._register_handlers()
        logging.info("Диспетчер инициализирован")


    def _register_handlers(self):
        return


    async def start(self):
        logging.info("Запуск бота...")
        try:
            await self.dispatcher.start_polling(
                bot = self.bot,
                skip_updates = True,
            )

        except Exception as e:
            logging.error(f"Ошибка{e}")

        finally:
            await self._cleanup()


    async def _cleanup(self):
        if self.bot:
            await self.bot.session.close()
        logging.info("Ресурсы очищены")

async def create_app()-> TranslatorBot:
    return TranslatorBot()