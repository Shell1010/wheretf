from threading import Lock
from tkinter import E
from wheretf import WhereTF
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()

async def main():
    token = os.getenv("TOKEN")
    print(token)
    try:
        bot = WhereTF(token, command_prefix="!", help_command=None, self_bot=True)
    except Exception as e:
        raise Exception(e)
        
    await bot.start_bot()

    
if __name__ == "__main__":
    asyncio.run(main())
    

