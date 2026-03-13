# RapidAPI SEO Assets 🦞💰

## API Title
**Crypto Momentum & Alpha Signals API**

## Short Description (RapidAPI Headline)
High-performance momentum scores and alpha trading signals for the Top 250 Cryptocurrencies. Stop chasing price data; start trading the trend.

## Long Description (About)
### Trading Alpha for Bot Builders & Quant Traders
The **Crypto Momentum & Alpha Signals API** is engineered for developers who need actionable intelligence, not just raw price feeds. While other APIs provide delayed candles, we deliver real-time **Momentum Scores** based on weighted Rate of Change (ROC) and Relative Strength Index (RSI) proxies.

**Why choose this API for your Trading Bot?**
*   **Momentum Score (Alpha):** A proprietary, weighted metric (50% 7d, 30% 24h, 20% 1h) that filters out noise and highlights coins with true trend strength.
*   **Calculated Indicators:** Built-in ROC (1h, 24h, 7d) and RSI proxies let you skip the complex math on your backend.
*   **Low Latency:** Optimized endpoints for bulk analysis (Top 250 coins) or single-asset deep dives.
*   **Strategy Ready:** Perfectly suited for Trend-Following, Mean Reversion, and Relative Strength strategies.

**Supported Assets:**
Analyzes the Top 250 coins by Market Cap (including BTC, ETH, SOL, and trending Altcoins).

---

## Code Examples

### 1. Python (requests)
```python
import requests

url = "https://crypto-momentum-api.rapidapi.com/momentum"
params = {"limit": "50"}
headers = {
    "X-RapidAPI-Key": "YOUR_API_KEY",
    "X-RapidAPI-Host": "crypto-momentum-api.rapidapi.com"
}

response = requests.get(url, headers=headers, params=params)
data = response.json()

for coin in data['data']:
    print(f"{coin['symbol']}: Momentum Score {coin['momentum_score']}")
```

### 2. JavaScript (Axios)
```javascript
const axios = require('axios');

const options = {
  method: 'GET',
  url: 'https://crypto-momentum-api.rapidapi.com/coins/bitcoin/momentum',
  headers: {
    'X-RapidAPI-Key': 'YOUR_API_KEY',
    'X-RapidAPI-Host': 'crypto-momentum-api.rapidapi.com'
  }
};

axios.request(options).then(function (response) {
  console.log("BTC Alpha Score:", response.data.momentum_score);
}).catch(function (error) {
  console.error(error);
});
```

### 3. cURL
```bash
curl --request GET \
	--url 'https://crypto-momentum-api.rapidapi.com/momentum?limit=10' \
	--header 'X-RapidAPI-Host: crypto-momentum-api.rapidapi.com' \
	--header 'X-RapidAPI-Key: YOUR_API_KEY'
```
