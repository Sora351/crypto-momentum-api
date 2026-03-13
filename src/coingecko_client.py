import os
import asyncio
import httpx
from dotenv import load_dotenv

load_dotenv()

class CoinGeckoClient:
    """
    Client für die CoinGecko API (Free Tier).
    Strikte Einhaltung von 30 Calls/Minute (1 Call pro 2 Sekunden Sicherheitsmarge).
    """
    def __init__(self):
        self.api_key = os.getenv("COINGECKO_API_KEY")
        if self.api_key:
            self.base_url = "https://pro-api.coingecko.com/api/v3"
            self.headers = {"x-cg-pro-api-key": self.api_key}
        else:
            self.base_url = "https://api.coingecko.com/api/v3"
            self.headers = {}
        
        self.client = httpx.AsyncClient(base_url=self.base_url, headers=self.headers, timeout=10.0)
        self._last_call_time = 0
        self._rate_limit_delay = 2.5 # Konservative 2.5s Pause für Free Tier (24 Calls/Min)

    async def _request(self, endpoint: str, params: dict = None, retries: int = 3):
        # Einfaches Rate-Limiting
        await asyncio.sleep(self._rate_limit_delay)
        
        try:
            response = await self.client.get(endpoint, params=params)
            
            if response.status_code == 429:
                if retries > 0:
                    wait_time = 60 / (4 - retries) # Exponentielles Warten (20s, 30s, 60s)
                    print(f"🚨 Rate Limit (429)! Retries übrig: {retries}. Warte {wait_time}s...")
                    await asyncio.sleep(wait_time)
                    return await self._request(endpoint, params, retries - 1)
                else:
                    print("❌ 429 Rate Limit: Alle Retries aufgebraucht.")
                    return None
                
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as e:
            print(f"❌ HTTP Fehler: {e.response.status_code} - {e.response.text}")
            return None
        except Exception as e:
            print(f"❌ Unerwarteter Fehler: {e}")
            return None

    async def get_top_coins(self, limit: int = 50):
        """Holt die Top X Coins nach Marktkapitalisierung."""
        endpoint = "/coins/markets"
        params = {
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": limit,
            "page": 1,
            "sparkline": "true",
            "price_change_percentage": "1h,24h,7d"
        }
        return await self._request(endpoint, params, retries=3)

    async def close(self):
        await self.client.aclose()

# Test-Block für die DoD (Definition of Done)
if __name__ == "__main__":
    async def test():
        client = CoinGeckoClient()
        print("🔍 Teste CoinGecko Client (Top 3 Coins)...")
        data = await client.get_top_coins(limit=3)
        if data:
            for coin in data:
                print(f"✅ {coin['name']} ({coin['symbol'].upper()}): ${coin['current_price']}")
        await client.close()
    
    asyncio.run(test())
