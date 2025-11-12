#!/usr/bin/env python
# -*- coding: utf-8 -*-
#
# Simple Bot to download Telegram messages and images
# This program is dedicated to the public domain under the CC0 license.

"""
This Bot uses the Updater class to handle the bot.
First, a few handler functions are defined. Then, those functions are passed to
the Dispatcher and registered at their respective places.
Then, the bot is started and runs until we press Ctrl-C on the command line.
Usage:
Basic Echobot example, repeats messages.
Press Ctrl-C on the command line or send a signal to the process to stop the
bot.
"""

import os
import logging
from decouple import config
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# Get API token from environment variable
APITOKEN = config('TELEGRAM_BOT_TOKEN')

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO)

logger = logging.getLogger(__name__)

#help_text = urllib.quote_plus("/random - Random pic \n /randomvideo - Random video")
help_text = "/random - Random pic\n/randomvideo - Random video\n/caso - comando senza senso"


# Define a few command handlers. These usually take the two arguments update and
# context. Error handlers also receive the raised TelegramError object in context.error.
def start(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text='Ciao, questo è il bot di Case in festa')


def help(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text=help_text)


def randomvideo(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text='Maiale')


def random(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text='Maiale piccolo')


def caso(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text='Non comando')


def echo(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text=update.message.text)


def error(update, context):
    logger.warning('Update "%s" caused error "%s"' % (update, context.error))


def main():
    # Create the EventHandler and pass it your bot's token.
    updater = Updater(APITOKEN, use_context=True)

    # Get the dispatcher to register handlers
    dp = updater.dispatcher

    # on different commands - answer in Telegram
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("help", help))
    dp.add_handler(CommandHandler("randomvideo", randomvideo))
    dp.add_handler(CommandHandler("random", random))
    dp.add_handler(CommandHandler("caso", caso))

    # on noncommand i.e message - echo the message on Telegram
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))

    # log all errors
    dp.add_error_handler(error)

    # Start the Bot
    updater.start_polling()

    # Run the bot until the you presses Ctrl-C or the process receives SIGINT,
    # SIGTERM or SIGABRT. This should be used most of the time, since
    # start_polling() is non-blocking and will stop the bot gracefully.
    updater.idle()

if __name__ == '__main__':
    main()