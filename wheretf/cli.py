from typing import Optional, TYPE_CHECKING

import os
from aioconsole import ainput, aprint
import asyncio
import datetime

if TYPE_CHECKING:
    from wheretf.bot import WhereTF

class CLI:
    def __init__(self, bot):
        self.user_id: Optional[int] = None
        self.bot: WhereTF = bot
        os.system("reset")
        
    async def render(self, lines: list[str]):
        # Clear screen + move cursor to top-left
        await aprint("\033[2J\033[H", end="")
        for line in lines:
            await aprint(line)


    async def input_loop(self):
    
        while True:
            raw = await ainput("\nEnter user ID (or q): ")
    
            if raw.lower() == "q":
                raise asyncio.CancelledError
    
            try:
                self.user_id = int(raw)
            except ValueError:
                await aprint("Invalid ID")
    
    async def render_loop(self):
        while True:
            await asyncio.sleep(2)
    
            lines = [
                "wheretf",
                "──────────────",
            ]
            if len(self.bot.logged_users) == 0:
                lines.append("No users logged")
            else:
                lines.extend([
                    f"Last User: {list(self.bot.logged_users.keys())[-1]} "
                ])
            if self.user_id is None:
                lines.append("No user selected")
                await self.render(lines)
                continue
    
            user = self.bot.find_user(self.user_id)
            if not user:
                lines.append(f"No data for {self.user_id}")
                await self.render(lines)
                continue
    
            now = datetime.datetime.now(datetime.timezone.utc)
            last_seen_seconds = int((now - user.when).total_seconds())
            if hasattr(user.location, "guild"):
                lines.extend([
                    f"User ID: {user.user.id}",
                    f"Last Guild: {user.location.guild.name}",
                    f"Last Channel: {user.location.name}",
                    f"Last seen: {last_seen_seconds}s ago",
                ])
            elif hasattr(user.location, "name"):
                lines.extend([
                    f"User ID: {user.user.id}",
                    f"Last Channel: {user.location.name}",
                    f"Last seen: {last_seen_seconds}s ago",
                ])
            elif hasattr(user.location, "recipient"):
                lines.extend([
                    f"User ID: {user.user.id}",
                    f"Last DM: {user.location.recipient.name}",
                    f"Last seen: {last_seen_seconds}s ago",
                ])
    
            await self.render(lines)

