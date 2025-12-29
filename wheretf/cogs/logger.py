from typing import Union, TYPE_CHECKING
from ..tracked_user import TrackedUser
import discord
from discord.ext import commands
import datetime

if TYPE_CHECKING:
    from ..bot import WhereTF

class Logger(commands.Cog):
    def __init__(self, bot):
        self.bot: WhereTF = bot

    @commands.Cog.listener()
    async def on_typing(self, channel: discord.abc.Messageable, user: Union[discord.User,discord.Member], when: datetime.datetime):
        self.bot.logged_users[str(user.id)] = TrackedUser(user=user, location=channel, when=when)
            
    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        self.bot.logged_users[str(message.author.id)] = TrackedUser(user=message.author, location=message.channel, when=message.created_at)
            
    @commands.Cog.listener()
    async def on_message_delete(self, message: discord.Message):
        self.bot.logged_users[str(message.author.id)] = TrackedUser(user=message.author, location=message.channel, when=message.created_at)
            
    @commands.Cog.listener()
    async def on_message_edit(self, before: discord.Message, after: discord.Message):
        self.bot.logged_users[str(before.author.id)] = TrackedUser(user=before.author, location=before.channel, when=before.created_at)
            
    @commands.Cog.listener()
    async def on_reaction_add(self, reaction: discord.Reaction, user: Union[discord.User,discord.Member]):
        self.bot.logged_users[str(user.id)] = TrackedUser(user=user, location=reaction.message.channel, when=datetime.datetime.now(datetime.timezone.utc))
            
    @commands.Cog.listener()
    async def on_reaction_remove(self, reaction: discord.Reaction, user: Union[discord.User,discord.Member]):
        self.bot.logged_users[str(user.id)] = TrackedUser(user=user, location=reaction.message.channel, when=datetime.datetime.now(datetime.timezone.utc))
    
    
async def setup(bot):
    await bot.add_cog(Logger(bot))