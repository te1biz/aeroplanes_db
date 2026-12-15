# Aeroplanes DB (Мониторинг воздушного пространства)

Проект на Python для получения актуальных данных о самолетах в воздушном пространстве выбранных стран через публичные API и сохранения их в базу данных PostgreSQL с последующей аналитикой.

## Стек технологий
* **Python 3.11+**
* **PostgreSQL** (`psycopg2-binary`)
* **Requests** (работа с Nominatim API и OpenSky Network API)
* **Poetry** (управление зависимостями)
* **Flake8, Black, Isort, Mypy** (контроль качества и типизации кода)

## Структура проекта
```text
aeroplanes_db/
├── src/
│   ├── __init__.py
│   ├── api.py          # Классы NominatimAPI и OpenSkyAPI для сбора данных
│   ├── config.py       # Загрузка параметров подключения к БД из .env
│   ├── db_setup.py     # Создание, очистка и заполнение таблиц PostgreSQL
│   └── db_manager.py   # Класс DBManager с методами выборки данных из БД
├── main.py             # Точка входа для запуска сбора данных и демонстрации работы
├── .env.example        # Шаблон файла переменных окружения
├── .flake8             # Конфигурация линтера Flake8
├── pyproject.toml      # Зависимости и настройки Poetry, Black, Isort, Mypy
└── README.md
```

## Установка и запуск

1. **Клонируйте репозиторий и перейдите в папку проекта:**
   ```bash
   git clone <ссылка_на_ваш_репозиторий>
   cd aeroplanes_db
   ```

2. **Установите зависимости через Poetry:**
   ```bash
   poetry install
   ```

3. **Создайте базу данных в PostgreSQL:**
   Выполните в pgAdmin или `psql`:
   ```sql
   CREATE DATABASE opensky_db;
   ```

4. **Настройте переменные окружения:**
   Создайте файл `.env` в корне проекта на основе `.env.example` и укажите свой пароль от PostgreSQL:
   ```env
   DB_HOST=localhost
   DB_NAME=opensky_db
   DB_USER=postgres
   DB_PASSWORD=ваш_пароль
   DB_PORT=5432
   ```

5. **Запустите программу:**
   ```bash
   poetry run python main.py
   ```

## Реализованные методы `DBManager`
* `get_countries_and_aeroplanes_count()` — получает список всех стран и количество самолетов в их воздушных пространствах.
* `get_all_aeroplanes()` — получает список всех воздушных судов из базы данных.
* `get_avg_speed()` — вычисляет среднюю скорость по всем самолетам.
* `get_aeroplanes_with_higher_speed()` — возвращает список самолетов, скорость которых выше средней.
* `get_aeroplanes_with_keyword(keyword)` — ищет самолеты по части позывного (`callsign`).
