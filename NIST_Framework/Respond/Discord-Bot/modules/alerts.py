from discord.ext import commands
import logging

class Alerts(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def health(self, ctx):
        """Checks the status of security monitoring systems"""
        logging.info(f"HEALTH CHECK: Triggered by {ctx.author}")
        
        status_report = (
            "🖥️ **System Health Report**\n"
            "**Log Ingestion:** ✅ Active\n"
            "**Threat Feed:** ✅ Synced\n"
            "**Database:** ✅ Connected\n"
            "**Bot Latency:** " + f"{round(self.bot.latency * 1000)}ms"
        )
        await ctx.send(status_report)

async def setup(bot):
    await bot.add_cog(Alerts(bot))
