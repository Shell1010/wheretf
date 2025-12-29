import asyncio
from discord.ext import commands
import os
import discord
from typing import Optional
from .tracked_user import TrackedUser
from .cli import CLI

class WhereTF(commands.Bot):
    def __init__(self, token: str, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.token = token
        self.logged_users: dict[str, TrackedUser] = {}

    async def on_ready(self):
        print(f'Started WhereTF, logged in as {self.user}')
        
    def find_user(self, user: discord.User | int) -> Optional[TrackedUser]:
        if isinstance(user, discord.User):
            user = user.id
            
        return self.logged_users.get(str(user))
        
    async def print_logs(self):
        while True:
            print(f"Logged users: {len(self.logged_users)}")
            await asyncio.sleep(5)

    async def load_all_cogs(self):
        print("Loading cogs...")
        for file in os.listdir("./wheretf/cogs"):
            if file.endswith(".py") and "__init__" not in file:
                try:
                    await self.load_extension(f"wheretf.cogs.{file[:-3]}")
                except Exception as e:
                    print(f"Failed to load cog\n{e}")
        
        print("Cogs loaded.")
    
        
        
    async def start_bot(self):
        cli = CLI(self)
        
        asyncio.create_task(cli.input_loop())
        asyncio.create_task(cli.render_loop())
        

        await self.start(self.token)
        

    async def setup_hook(self):
        await self.load_all_cogs()
        return await super().setup_hook()
