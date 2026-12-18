from discord.ext import commands
import logging
from datetime import datetime

class ThreatIntel(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        # Moving your blacklist inside the class
        self.known_malicious_ips = ["8.8.8.8", "192.168.1.100", "45.33.32.156"]

    @commands.command()
    async def threatintel(self, ctx, indicator: str):
        """Lookup threat intelligence for an indicator (IP, domain, or hash)"""
        result = self.lookup_indicator(indicator)

        response = (
            f"🧠 **Threat Intelligence Report**\n"
            f"**Indicator:** `{indicator}`\n"
            f"**Reputation:** {result['reputation']}\n"
            f"**Confidence:** {result['confidence']}\n"
            f"**Category:** {result['category']}\n"
            f"**Source:** {result['source']}"
        )

        await ctx.send(response)
        logging.info(f"THREAT LOOKUP: {indicator} by {ctx.author}")

    @commands.command()
    async def check_ip(self, ctx, ip: str):
        """Checks an IP against the local high-risk blacklist"""
        logging.info(f"BLACKLIST CHECK: {ctx.author} checked {ip}")
        
        if ip in self.known_malicious_ips:
            await ctx.send(f"🚨 **ALARM:** `{ip}` is a known malicious actor!")
            logging.warning(f"BLACKLIST HIT: {ip} flagged by {ctx.author}")
        else:
            await ctx.send(f"✅ `{ip}` is not in the local blacklist.")

    def lookup_indicator(self, indicator):
        # Your simulation logic is perfect here
        if "192.168" in indicator:
            return {"reputation": "Internal", "confidence": "Low", "category": "Private", "source": "Local"}
        elif "malware" in indicator.lower():
            return {"reputation": "Malicious", "confidence": "High", "category": "Known Malware", "source": "Simulation"}
        return {"reputation": "Unknown", "confidence": "Medium", "category": "Unclassified", "source": "Heuristics"}

async def setup(bot):
    await bot.add_cog(ThreatIntel(bot))
