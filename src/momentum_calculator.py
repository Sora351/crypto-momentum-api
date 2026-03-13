import pandas as pd
from typing import List, Dict, Optional

class MomentumCalculator:
    """
    Berechnet Momentum-Scores (ROC) und RSI basierend auf CoinGecko-Marktdaten.
    """
    
    @staticmethod
    def calculate_roc(current_price: float, old_price: float) -> float:
        """Rate of Change (ROC) in Prozent."""
        if old_price == 0:
            return 0.0
        return ((current_price - old_price) / old_price) * 100

    def process_momentum(self, coin_data: List[Dict]) -> List[Dict]:
        """
        Verarbeitet rohe CoinGecko-Daten und berechnet Momentum-Metriken.
        """
        processed_list = []
        
        for coin in coin_data:
            current_price = coin.get("current_price", 0)
            
            # ROC-Berechnungen (1h, 24h, 7d)
            # CoinGecko liefert direkt Prozentänderungen, wir validieren und runden diese.
            roc_1h = round(coin.get("price_change_percentage_1h_in_currency", 0) or 0, 2)
            roc_24h = round(coin.get("price_change_percentage_24h_in_currency", 0) or 0, 2)
            roc_7d = round(coin.get("price_change_percentage_7d_in_currency", 0) or 0, 2)
            
            # Momentum Score (Gewichteter Durchschnitt: 50% 7d, 30% 24h, 20% 1h)
            momentum_score = round((roc_7d * 0.5) + (roc_24h * 0.3) + (roc_1h * 0.2), 2)
            
            # RSI Simulation (Optionales Feld)
            # Da CoinGecko /markets keine vollständige Historie für echtes RSI liefert,
            # nutzen wir die 24h/7d Ratio als Proxy oder lassen es als Platzhalter (null),
            # falls keine historischen Kerzen geladen werden.
            # Für die RapidAPI ist ein konsistentes Feld wichtig.
            rsi_proxy = self._estimate_rsi(roc_24h, roc_7d)
            
            processed_list.append({
                "id": coin.get("id"),
                "symbol": (coin.get("symbol") or "").upper(),
                "name": coin.get("name"),
                "current_price": current_price,
                "momentum_score": momentum_score,
                "metrics": {
                    "roc_1h": roc_1h,
                    "roc_24h": roc_24h,
                    "roc_7d": roc_7d,
                    "rsi_24h_estimate": rsi_proxy
                },
                "market_cap_rank": coin.get("market_cap_rank")
            })
            
        # Sortieren nach Momentum Score (Absteigend)
        return sorted(processed_list, key=lambda x: x["momentum_score"], reverse=True)

    def _estimate_rsi(self, roc_24h: float, roc_7d: float) -> Optional[float]:
        """
        Schätzt den RSI basierend auf kurz- und mittelfristigem Trend.
        Wird in Phase 1 als Indikator geliefert, in Phase 2 durch echte Kerzen ersetzt.
        """
        # Sehr simple Heuristik: Starke Steigerung -> hoher RSI (>70), Starker Fall -> niedriger RSI (<30)
        base_rsi = 50.0
        adjustment = (roc_24h * 1.5) + (roc_7d * 0.5)
        rsi = max(0, min(100, base_rsi + adjustment))
        return round(rsi, 2)

# Test-Block für DoD
if __name__ == "__main__":
    # Mock-Daten (ähnlich CoinGecko Response)
    mock_data = [
        {
            "id": "bitcoin", "symbol": "btc", "name": "Bitcoin", "current_price": 70000,
            "market_cap_rank": 1,
            "price_change_percentage_1h_in_currency": 0.5,
            "price_change_percentage_24h_in_currency": 2.0,
            "price_change_percentage_7d_in_currency": 10.0
        },
        {
            "id": "ethereum", "symbol": "eth", "name": "Ethereum", "current_price": 2000,
            "market_cap_rank": 2,
            "price_change_percentage_1h_in_currency": -1.0,
            "price_change_percentage_24h_in_currency": -5.0,
            "price_change_percentage_7d_in_currency": -2.0
        }
    ]
    
    calc = MomentumCalculator()
    results = calc.process_momentum(mock_data)
    
    print("📊 Test Momentum-Berechnung:")
    for res in results:
        print(f"🚀 {res['name']} ({res['symbol']}): Score {res['momentum_score']} | RSI Est. {res['metrics']['rsi_24h_estimate']}")
