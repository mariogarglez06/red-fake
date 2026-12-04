FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# El modo (http/https) y el puerto se eligen con el comando en docker-compose.yml
ENTRYPOINT ["python", "app.py"]
