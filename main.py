#!./venv/bin/python
import argparse
import asyncio
from telegram import Bot

parser = argparse.ArgumentParser(description="Send messages to a telegram group with a bot",
                                 formatter_class=argparse.ArgumentDefaultsHelpFormatter)

parser.add_argument("-m", "--message", required=True, help="The meesage to be send to the group chat")
parser.add_argument("-c", "--chat_id", required=True, help="ID of the group chat")
parser.add_argument("-t", "--token", required=True, help="token for the bot in the group chat to relay the message")

args = vars(parser.parse_args())



async def main(args):
    message = args["message"]
    chat_id = args["chat_id"]
    token = args["token"]

    #Create bot object
    bot = Bot(token=token)
    async with bot:
        await bot.send_message(text=message, chat_id=chat_id)


if __name__ == "__main__":
    asyncio.run(main(args))


