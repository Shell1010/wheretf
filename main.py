from threading import Lock
from tkinter import E
from wheretf import WhereTF
import os
from dotenv import load_dotenv

load_dotenv()

def main():
    token = os.getenv("TOKEN")
    try:
        bot = WhereTF(token)
    except Exception as e:
        raise Exception(e)
    bot.start_bot()
    

