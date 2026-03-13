import asyncio
from dotenv import load_dotenv
import os
import re

import logging

from telethon import TelegramClient

import pandas as pd



class TelegramChannelsParser:
    def __init__(self, mode, result_excel_filename = 'result.xlsx', channels_filename = 'channels.txt'):
        load_dotenv()

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(message)s"
        )
        self.logger = logging.getLogger(__name__)

        if mode not in ['links','messages']:
            raise ValueError("mode must be 'links' or 'messages'")

        self.result_excel_filename = result_excel_filename
        self.mode = mode

        api_id = int(os.getenv('APP_ID')) # format: *******
        api_hash = os.getenv('APP_HASH') # format: ********************************
        self.phone_number = os.getenv('PHONE_NUMBER') # format: +************

        self.tg_client = TelegramClient('userbot_session', api_id, api_hash)

        with open(channels_filename, encoding="utf-8") as file:
            channels = file.read().strip()

        if not channels:
            raise ValueError("channels.txt is empty or invalid")

        self.channels = [c.strip() for c in channels.splitlines()]

        self.link_pattern = re.compile(r"(https?://\S+|www\.\S+|t\.me/\S+|@\w+|\b[a-zA-Z0-9-]+\.[a-zA-Z]{2,}\b)")


    async def run(self, message_limit):
        async with self.tg_client:
            await self.tg_client.start(self.phone_number)

            name, ext = os.path.splitext(self.result_excel_filename)

            for i, channel in enumerate(self.channels):
                self.logger.info(f"Parsing {channel}")

                data = await self.parse_channel(channel, message_limit)
                print(ext)
                excel_filename = f"{name}_{i}{ext}"

                df = pd.DataFrame(data, columns=['Link' if self.mode == 'links' else 'Message', 'Sender', 'Date'])
                df.to_excel(excel_filename, index=False)

                self.logger.info(f"Saved → {excel_filename}")


    async def parse_channel(self, channel, message_limit):
        data = []

        async for message in self.tg_client.iter_messages(channel, limit = message_limit):
            try:
                text = message.message

                if not text:
                    continue

                sender = message.sender_id
                date = message.date.date()

                if self.mode == 'links':
                    links = self.link_pattern.findall(text)

                    for link in links:
                        link = link.rstrip('.,!?:;)')

                        data.append((link, sender, date))
                        self.logger.info(f"Link found in {channel}: {link}")

                else:
                    data.append((text, sender, date))
                    self.logger.info(f"Message found in {channel}: {text}")

            except Exception as e:
                self.logger.exception(e)

        return data



if __name__ == '__main__':
    message_limit = 4000

    app = TelegramChannelsParser(
        mode = 'messages', #messages or links
        result_excel_filename = 'result.xlsx',
        channels_filename = 'channels.txt'
    )
    
    asyncio.run(app.run(message_limit = 4000))
