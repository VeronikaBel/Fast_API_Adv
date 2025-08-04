FROM python:3.11.8-slim-bookworm

RUN apt update && apt-get install -y libpq-dev gcc python3-dev --no-install-recommends

WORKDIR /app

COPY requirements.txt ./requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "server:app"]