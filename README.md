# Guestbook-Reviews

```markdown
# 📝 Гостевая книга / Отзывы

Веб-приложение на Flask с системой отзывов, оценками в виде звезд и пагинацией. Посетители могут оставлять отзывы с оценкой от 1 до 5, все отзывы сохраняются в базе данных MySQL и отображаются на главной странице с постраничной навигацией.

## ✨ Функциональность

- ✅ Форма добавления отзыва (имя, текст, оценка звездами)
- ✅ Визуально стилизованные звезды (CSS) с hover-эффектом
- ✅ Сохранение отзывов в MySQL с автоматической датой
- ✅ Лента всех отзывов на главной странице
- ✅ Пагинация (5 отзывов на странице)
- ✅ Адаптивный дизайн
- ✅ Поддержка кириллицы (UTF-8)

## 🛠 Технологии

- **Backend:** Python 3, Flask
- **Database:** MySQL
- **Frontend:** HTML, CSS
- **Дополнительно:** mysql-connector-python, Jinja2

## 📋 Требования

- Python 3.8+
- MySQL 5.7+
- Установленные зависимости (см. ниже)

## ⚙️ Установка и запуск

### 1. Клонирование репозитория
```bash
git clone https://github.com/your-username/guestbook-reviews.git
cd guestbook-reviews
```

### 2. Создание виртуального окружения (рекомендуется)
```bash
python -m venv venv
source venv/bin/activate  # для Linux/Mac
venv\Scripts\activate     # для Windows
```

### 3. Установка зависимостей
```bash
pip install flask mysql-connector-python
```

### 4. Настройка базы данных

Создайте базу данных в MySQL:
```sql
CREATE DATABASE guestbook CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE guestbook;
```

Создайте таблицу для отзывов:
```sql
CREATE TABLE guestbook (
    id INT AUTO_INCREMENT PRIMARY KEY,
    author VARCHAR(255) NOT NULL,
    text TEXT NOT NULL,
    rating INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 5. Настройка подключения к БД

В файле `app.py` измените параметры подключения к вашей базе данных:
```python
DB_CONFIG = {
    'host': 'YOUR_HOST',
    'user': 'YOUR_USER',        # Ваш пользователь MySQL
    'password': 'YOUR_PASS',   # Ваш пароль
    'database': 'YOUR_NAME_DB',
    'charset': 'utf8mb4'
}
```

### 6. Запуск приложения
```bash
python app.py
```

### 7. Открытие в браузере
Перейдите по адресу: http://127.0.0.1:5000

## 📁 Структура проекта

```
guestbook-reviews/
│
├── app.py                 # Основной файл приложения
├── requirements.txt       # Зависимости проекта
├── README.md              # Документация
│
├── templates/             # HTML шаблоны
│   ├── index.html         # Главная страница
│   └── thankyou.html      # Страница благодарности
│
└── static/                # Статические файлы
    └── style.css          # Стили
```

## 🎯 Использование

1. **Оставить отзыв:**
   - Заполните поле "Имя"
   - Напишите текст отзыва
   - Выберите оценку (нажмите на звезду)
   - Нажмите "Отправить"

2. **Просмотр отзывов:**
   - Все отзывы отображаются под формой
   - Используйте пагинацию (цифры внизу) для перехода между страницами
   - Отзывы сортируются от новых к старым

## 📦 Зависимости

```
Flask==2.3.3
mysql-connector-python==8.1.0
```

Установка одной командой:
```bash
pip install -r requirements.txt
```

⭐ Если проект помог или понравился, поставьте звезду на GitHub!
