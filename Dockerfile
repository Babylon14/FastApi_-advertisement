FROM python:3.13-slim

RUN pip install uv

RUN apt-get update && apt-get install -y libpq-dev gcc python3-dev --no-install-recommends

COPY requirements.txt .

RUN uv pip install --system --no-cache-dir -r requirements.txt

COPY ./app /app

WORKDIR /app

ENTRYPOINT ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]

