# Masterplan: Crypto Momentum API (RapidAPI) 🦞💰

## 🚨 Blockers
*Keine aktuell.*

## Phase 1: Backend (Stunde 0–4)
- [x] Verzeichnisstruktur & Grunddateien finalisieren (`.env`, `requirements.txt`)
- [x] CoinGecko Client Implementierung (Free API Integration mit Rate-Limit Handling)
- [x] Momentum-Berechnungs-Logik (Algorithmische Validierung der Preisdaten)
- [x] FastAPI Server-Setup (Lokale Endpunkte `GET /momentum` & `GET /health`)
- [x] Einzelabruf-Endpunkt `GET /coins/{id}/momentum` implementiert
- [x] Integrationstest: Lokale API liefert valide Momentum-Scores
- [x] Phase 1 Dokumentation & Changelog Update

## Phase 2: Hosting-Vorbereitung (Stunde 4–24)
- [x] `Dockerfile` oder `Procfile` (je nach Provider) erstellen
- [x] `runtime.txt` & Produktions-Abhängigkeiten prüfen
- [x] Deployment-Konfiguration für Vercel/Railway vorbereiten

## Phase 3: Listing-Vorbereitung (Stunde 24–48)
- [x] Markt-Recherche: Pricing & Konkurrenz auf RapidAPI
- [x] OpenAPI 3.0 (Swagger) Spezifikation erstellen
- [x] SEO-Texte & Code-Beispiele (Python, JS, PHP) schreiben

## Phase 4: Launch & Überwachung (Stunde 48–96)
- [ ] Go-Live auf RapidAPI
- [ ] Erste Live-Tests & Monitoring der Latenz
