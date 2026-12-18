from discord.ext import commands
import logging

class Incident(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def report(self, ctx, *, description: str):
        """Logs a new security incident report"""
        # Professional SOC touch: unique incident ID simulation
        incident_id = f"INC-{ctx.message.id % 10000}"
        
        logging.info(f"INCIDENT REPORTED: {incident_id} | By: {ctx.author} | Desc: {description}")
        
        response = (
            f"✅ **Incident {incident_id} Logged**\n"
            f"**Reporter:** {ctx.author.mention}\n"
            f"**Description:** {description}\n"
            f"*An analyst will review this shortly.*"
        )
        await ctx.send(response)

async def setup(bot):
    await bot.add_cog(Incident(bot))
