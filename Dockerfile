# imagine de bază
FROM python:3.11-slim

# setăm directorul de lucru
WORKDIR /app

# copiem dependențele și instalăm
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copiem codul aplicației
COPY app ./app

# variabile de mediu utile în cloud
ENV APP_NAME="Cloud Lab 3"
ENV ENV_NAME="docker"

# port expus
EXPOSE 5001

# comandă de start
CMD ["python", "-m", "app.app"]
