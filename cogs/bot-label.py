from discord.ext import commands
from discord import app_commands
import discord


class BotLabelCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        super().__init__()
        self.bot = bot

    @app_commands.command(
        name="bot-label",
        description="Botにカテゴリ名を追加してわかりやすくします"
    )
    @app_commands.describe(bot="discordのbotを入力", category_name="botのカテゴリ名を入力")
    @app_commands.checks.has_permissions(manage_guild=True)
    @app_commands.allowed_installs(guilds=True, users=False)
    async def avatar_emoji_command(
        self,
        interaction: discord.Interaction,
        bot: discord.User,
        category_name: str 
    ):
        await interaction.response.defer()

        member = await interaction.guild.fetch_member(bot.id)
        await member.edit(nick=f"[{category_name}] {bot.display_name}")

        await interaction.followup.send(content=f"{bot.mention}のカテゴリを、「{category_name}」にしました。", allowed_mentions=discord.AllowedMentions.none())

async def setup(bot: commands.Bot):
    await bot.add_cog(BotLabelCog(bot))