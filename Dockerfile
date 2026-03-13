# Basis-Image: Schlankes Python 3.12-slim
FROM python:3.12-slim

# Arbeitsverzeichnis festlegen
WORKDIR /app

# System-Abhängigkeiten (für einige Python-Libs nötig)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Grunddateien kopieren
COPY requirements.txt .

# Abhängigkeiten installieren
RUN pip install --no-cache-dir -r requirements.txt

# Den gesamten Code kopieren
COPY . .

# Port-Variable von Railway nutzen (Default 8000)
ENV PORT=8000

# Start-Befehl: uvicorn mit dynamischem Port
CMD ["sh", "-c", "uvicorn src.main:app --host 0.0.0.0 --port ${PORT}"]
