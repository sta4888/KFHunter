FROM mcr.microsoft.com/playwright/python:v1.49.0-noble

WORKDIR /app

# Копируем список зависимостей и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем остальной код проекта
COPY . .

# Запуск вашего приложения
CMD ["python", "main.py"]