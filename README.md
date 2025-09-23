# Сервис размещения рекламы/объявлений (FastAPI)

Бэкенд‑приложение на FastAPI для публикации и управления рекламой/объявлениями (купля/продажа) с аутентификацией по токену, PostgreSQL и Docker Compose.

## Возможности
- **Реклама/Объявления**: создание, получение по ID, поиск по полям, обновление и удаление
- **Пользователи**: регистрация, получение, обновление и удаление
- **Аутентификация**: логин с генерацией токена, TTL на токен
- **Хранилище**: PostgreSQL
- **Инструменты**: Docker/Docker Compose, PGAdmin (опционально), Uvicorn

## Стек
- FastAPI, Starlette
- SQLAlchemy 2.x (Async), asyncpg
- Pydantic 2
- bcrypt
- Uvicorn
- PostgreSQL, PGAdmin
- Docker, Docker Compose

## Структура проекта
```
app/
  auth.py            # хэширование/проверка паролей (bcrypt)
  config.py          # чтение .env, сборка ASYNC_DSN, TTL токена
  crud.py            # универсальные операции: get/add/delete
  custom_types.py    # типы (ROLE)
  dependency.py      # зависимости FastAPI: Session, Token из заголовка x-token
  lifespan.py        # init/close ORM при старте/остановке
  models.py          # SQLAlchemy модели и init_orm/close_orm
  schema.py          # Pydantic-схемы запросов/ответов
  server.py          # маршруты FastAPI
client.py            # пример последовательности вызовов API
Dockerfile
docker-compose.yml
pyproject.toml / requirements.txt
```

## Переменные окружения (.env)
Создайте файл `.env` в корне проекта со значениями (пример):
```
POSTGRES_DB=advertisements
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=postgres
POSTGRES_PORT=5432

# PGAdmin (опционально)
PGADMIN_PORT=5050
PGADMIN_DEFAULT_EMAIL=admin@example.com
PGADMIN_DEFAULT_PASSWORD=admin
```
Примечания:
- `config.py` ожидает `.env` на уровень выше папки `app` (т.е. в корне репозитория).
- Для локального запуска без Docker можно указать `POSTGRES_HOST=localhost` и соответствующий порт.

## Запуск через Docker Compose (рекомендуется)
Требования: Docker, Docker Compose.
1) Создайте `.env` как выше.
2) Запустите:
```bash
docker compose up --build
```
3) Сервисы:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- PGAdmin (если включен): http://localhost:5050 (логин/пароль из `.env`)

PostgreSQL доступен внутри сети compose как `postgres:5432`. Тома: `postgres_data`.

Остановка:
```bash
docker compose down
```
(добавьте `-v` для удаления томов при необходимости).

## Локальный запуск (без Docker)
Требования: Python 3.13+, PostgreSQL.
1) Установите зависимости (любой вариант):
```bash
# через uv
pip install uv && uv pip install --system -r requirements.txt
# либо стандартно
pip install -r requirements.txt
```
2) Создайте `.env` (см. раздел выше). Для локальной БД используйте:
```
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```
3) Применение схем (ORM создаст таблицы автоматически при старте — `init_orm`).
4) Запустите сервер:
```bash
uvicorn app.server:app --host 0.0.0.0 --port 8000
```
Откройте `http://localhost:8000/docs`.

## API
Базовый URL: `http://localhost:8000`

- GET `/` — приветствие

- POST `/v1/user` — создать пользователя
  - body: `{ "name": string, "password": string }`
  - 201: `{ "id": number }`

- GET `/v1/user/{user_id}` — получить пользователя
  - 200: `{ "id": number, "name": string, "password": string, "role": number }`

- PATCH `/v1/user/{user_id}` — обновить пользователя (требует `x-token` владельца или admin)
  - body: `{ "name"?: string, "password"?: string }`
  - 200: `{ "id": number }`

- DELETE `/v1/user/{user_id}` — удалить пользователя (требует `x-token` владельца или admin)
  - 200: `{ "id": number }`

- POST `/v1/login` — логин пользователя
  - body: `{ "name": string, "password": string }`
  - 200: `{ "token": string }`

- POST `/v1/advertisement` — создать объявление (требует заголовок `x-token`)
  - body: `{ "title": string, "description": string, "price": number, "owner": string }`
  - 201: `{ "id": number }`

- GET `/v1/advertisement/{id}` — получить объявление
  - 200: `{ "id": number, "title": string, "description": string, "price": number, "owner": string, "created_at": string }`

- GET `/v1/advertisement` — поиск по полям (query: `title`, `description`, `price`, `owner`)
  - 200: `{ "advertisements": number[] }`

- PATCH `/v1/advertisement/{id}` — обновить объявление (требует `x-token` владельца или admin)
  - body: частичные поля `title`, `description`, `price`, `owner`
  - 200: `{ "id": number }`

- DELETE `/v1/advertisement/{id}` — удалить объявление (требует `x-token` владельца или admin)
  - 200: `{ "id": number }`

Коды ошибок: `401` (неверные креденшелы/токен), `403` (нет прав), `404` (не найдено), `409` (конфликт уникальности), `422` (валидация).

## Пример использования (client.py)
В файле `client.py` показана последовательность:
1) Создание пользователя
2) Логин и получение `token`
3) Создание объявления с заголовком `x-token: <token>`
4) Поиск и получение объявления по ID

Запуск примера (при работающем API):
```bash
python client.py
```

## Примечания по безопасности
- Пароли хранятся в виде bcrypt‑хэшей
- Токены имеют TTL `TOKEN_TTL_SEC` (см. `app/config.py`)
- Защищённые операции требуют заголовок `x-token`


