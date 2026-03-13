from src.momentum_calculator import MomentumCalculator
from src.coingecko_client import CoinGeckoClient
import asyncio
import pydantic
from typing import List, Dict

# Pydantic Schema für die Validierung des Response
class MetricSchema(pydantic.BaseModel):
    roc_1h: float
    roc_24h: float
    roc_7d: float
    rsi_24h_estimate: float | None

class CoinMomentumSchema(pydantic.BaseModel):
    id: str
    symbol: str
    name: str
    current_price: float
    momentum_score: float
    metrics: MetricSchema
    market_cap_rank: int | None

async def run_integration_test():
    calc = MomentumCalculator()
    client = CoinGeckoClient()
    
    print("🧪 Starte Integrationstest...")

    # Test 1: Bulk-Daten Validierung (Top 10)
    print("\n[Test 1] Bulk-Datenabruf & Validierung (Top 10)...")
    raw_data = await client.get_top_coins(limit=10)
    if raw_data:
        processed = calc.process_momentum(raw_data)
        try:
            for item in processed:
                CoinMomentumSchema(**item)
            print(f"✅ {len(processed)} Coins erfolgreich validiert.")
            
            # Check negative Scores
            negatives = [c for c in processed if c['momentum_score'] < 0]
            print(f"ℹ️  Gefundene negative Scores (Short-Signale): {len(negatives)}")
            if negatives:
                print(f"   Beispiel: {negatives[0]['symbol']} ({negatives[0]['momentum_score']})")
        except Exception as e:
            print(f"❌ Validierungsfehler: {e}")
    else:
        print("⚠️  Keine Daten von CoinGecko erhalten.")

    # Test 2: Leere Liste abfangen
    print("\n[Test 2] Leere Response-Liste abfangen...")
    empty_result = calc.process_momentum([])
    if empty_result == []:
        print("✅ Leere Liste wurde korrekt als [] zurückgegeben.")
    else:
        print(f"❌ Fehler bei leerer Liste: {empty_result}")

    # Test 3: RSI Stabilität bei fehlenden Daten
    print("\n[Test 3] RSI Stabilität bei minimalen Datenpunkten...")
    minimal_data = [{
        "id": "testcoin", "symbol": "test", "name": "Test Coin", 
        "current_price": 1.0, "market_cap_rank": 99,
        "price_change_percentage_1h_in_currency": None, # Fehlende Daten
        "price_change_percentage_24h_in_currency": 0,
        "price_change_percentage_7d_in_currency": 0
    }]
    try:
        processed_min = calc.process_momentum(minimal_data)
        rsi = processed_min[0]['metrics']['rsi_24h_estimate']
        print(f"✅ RSI bei minimalen Daten (None): {rsi}")
    except Exception as e:
        print(f"❌ Crash bei minimalen Daten: {e}")

    await client.close()
    print("\n🏁 Integrationstest abgeschlossen.")

if __name__ == "__main__":
    asyncio.run(run_integration_test())
