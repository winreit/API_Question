# Q&A API Service

API сервис для вопросов и ответов на FastAPI с PostgreSQL.

## Функциональность

- Создание, получение и удаление вопросов
- Добавление ответов к вопросам
- Получение и удаление ответов
- Валидация данных
- Логирование

## Запуск проекта

1. Клонируйте репозиторий:
```bash
git clone <repository-url](https://github.com/winreit/API_Question>
cd API_Question
```

2. Создайте виртуальное окружение и активируйте его:
  
   Для macOS/Linux
   ```bash
   python3 -m venv venv
   source venv/bin/activate 
   ```
   Для Windows
   ```bash
   python -m venv myenv
   myenv\Scripts\activate
   ```

3. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```


4. Запуск:
   ```bash
   docker-compose up --build
   ```

5. Запуск тестов:
   ```bash
   docker-compose run web pytest
   ```
