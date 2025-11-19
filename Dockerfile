# Базовый образ
FROM python:3.11-slim

# Не будем писать .pyc и будем выводить лог сразу
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Рабочая директория внутри контейнера
WORKDIR /app

# Устанавливаем системные зависимости (на всякий случай для Pillow и т.п.)
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Сначала копируем только зависимости
COPY requirements.txt /app/

RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Теперь копируем весь проект
COPY . /app/

# Собираем статику (использует STATIC_ROOT)
RUN python manage.py collectstatic --noinput

# Порт, на котором будет слушать gunicorn
EXPOSE 8000

# Команда по умолчанию (может быть переопределена в docker-compose)
CMD ["gunicorn", "kantselyarskiy_domik.wsgi:application", "--bind", "0.0.0.0:8000"]