from dataclasses import dataclass
import datetime
import discord

@dataclass
class TrackedUser:
    user: discord.User | discord.Member
    location: discord.abc.Messageable
    when: datetime.datetime