from typing import List

from discord.ext import commands
from discord import app_commands
import discord

class DeleteMyEmoji(discord.ui.View):
    def __init__(self, allow_users: List[str], emoji: discord.Emoji):
        super().__init__(timeout=None)

        self.allow_users = allow_users
        self.emoji = emoji

    @discord.ui.button(label="削除", style=discord.ButtonStyle.red)
    async def emoji_delete(self, interaction: discord.Interaction, button: discord.ui.Button):
        if str(interaction.user.id) not in self.allow_users:
            await interaction.response.send_message(ephemeral=True, content="権限がありません。")
            return

        try:
            await interaction.response.send_message(ephemeral=True, content="削除をリクエストしました。")

            await self.emoji.delete(reason=f"{interaction.user.name}により削除")

            await interaction.message.edit(view=None, content=f"この絵文字は{interaction.user.mention}により削除されました。", embeds=[])
        except discord.NotFound:
            await interaction.followup.send(ephemeral=True, content=f"すでに削除されているため削除できませんでした。")
        except discord.Forbidden:
            await interaction.followup.send(ephemeral=True, content=f"権限がないため削除できませんでした。")

class EmojisCog(commands.Cog):
    def __init__(self, bot: commands.Bot):
        super().__init__()
        self.bot = bot

    emojis = app_commands.Group(
        name="emojis",
        description="絵文字に関するコマンド",
        allowed_installs=app_commands.AppInstallationType(user=False, guild=True),
    )

    @emojis.command(
        name="avatar",
        description="ユーザーのアバターの絵文字を作成します。"
    )
    @app_commands.describe(user="discordのユーザーを入力")
    @app_commands.checks.has_permissions(create_expressions=True)
    @app_commands.allowed_installs(guilds=True, users=False)
    async def avatar_emoji_command(
        self,
        interaction: discord.Interaction,
        user: discord.User = None
    ):
        await interaction.response.defer()

        user = user or interaction.user
        avatar = await user.display_avatar.read()

        try:
            emoji = await interaction.guild.create_custom_emoji(
                name=str(user.id) + "_emoji",
                image=avatar,
                reason=f"{interaction.user.name}により作成"
            )
        except Exception as e:
            await interaction.followup.send(
                embed=discord.Embed(
                    title="予期しないエラーが発生しました。",
                    description=f"```{e}```",
                    color=discord.Color.red()
                )
            )
            return

        await interaction.followup.send(
            embed=discord.Embed(
                description=f"{emoji} {user.mention}のアバター絵文字を作成しました。",
                color=discord.Color.blue()
            ),
            view=DeleteMyEmoji([str(interaction.user.id), str(user.id)], emoji)
        )


async def setup(bot: commands.Bot):
    await bot.add_cog(EmojisCog(bot))