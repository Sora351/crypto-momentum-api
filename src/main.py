from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from src.coingecko_client import CoinGeckoClient
from src.momentum_calculator import MomentumCalculator
import uvicorn

app = FastAPI(
    title="Crypto Momentum API 🦞💰",
    description="Echtzeit-Momentum (ROC/RSI) Analyse für die Top-Kryptowährungen.",
    version="1.0.0"
)

# Singleton-Instanzen
cg_client = CoinGeckoClient()
calculator = MomentumCalculator()

@app.on_event("shutdown")
async def shutdown_event():
    await cg_client.close()

@app.get("/health", tags=["System"])
async def health_check():
    """Prüft den Status der API."""
    return {"status": "healthy", "service": "Crypto Momentum API"}

@app.get("/momentum", tags=["Market"])
async def get_bulk_momentum(
    limit: int = Query(50, ge=1, le=250, description="Anzahl der Top Coins nach Marktkapitalisierung.")
):
    """
    Holt die Top X Coins und berechnet deren Momentum-Scores.
    Ideal für Dashboard-Übersichten.
    """
    raw_data = await cg_client.get_top_coins(limit=limit)
    if not raw_data:
        raise HTTPException(status_code=503, detail="CoinGecko API nicht erreichbar oder Rate Limit.")
    
    results = calculator.process_momentum(raw_data)
    return {
        "count": len(results),
        "data": results
    }

@app.get("/coins/{coin_id}/momentum", tags=["Single Asset"])
async def get_single_coin_momentum(coin_id: str):
    """
    Berechnet das Momentum für einen spezifischen Coin (z.B. 'bitcoin').
    """
    # Wir nutzen coins/markets mit der ids-Filterung für maximale Effizienz
    endpoint = "/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": coin_id,
        "sparkline": "true",
        "price_change_percentage": "1h,24h,7d"
    }
    
    raw_data = await cg_client._request(endpoint, params=params, retries=3)
    
    if not raw_data or len(raw_data) == 0:
        raise HTTPException(status_code=404, detail=f"Coin '{coin_id}' nicht gefunden.")
    
    # process_momentum erwartet eine Liste, liefert eine Liste
    processed = calculator.process_momentum(raw_data)
    return processed[0]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
