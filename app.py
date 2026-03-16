import datetime
import mysql.connector

from flask import Flask, render_template, request

app = Flask(__name__)

# Настройки подключения к БД
DB_CONFIG = {
    'host': 'YOUR_HOST',
    'user': 'YOUR_USER',          # Ваш пользователь MySQL
    'password': 'YOUR_PASS',          # Ваш пароль
    'database': 'YOUR_NAME_DB',      # Название вашей базы данных
    'charset': 'utf8mb4'
}

#Функция для подключения к базе данных
def get_db_connection():
    conn = mysql.connector.connect(**DB_CONFIG)
    return conn

@app.route('/', methods=['GET', 'POST'])
def index():
    current_date = datetime.datetime.now().strftime("%d.%m.%Y")
    
    # Получаем номер страницы из URL (для пагинации)
    page = request.args.get('page', 1, type=int)
    per_page = 5
    
    # Подключаемся к БД
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Обработка POST запроса (отправка формы)
    if request.method == 'POST':
        user_name = request.form['author']
        user_text = request.form['text']
        user_rating = request.form['rating']
        
        # Сохраняем отзыв
        cursor.execute('''
            INSERT INTO guestbook (author, text, rating) VALUES (%s, %s, %s)
        ''', (user_name, user_text, user_rating))
        conn.commit()
        
        return render_template('thankyou.html')
    
    offset = (page - 1) * per_page
    
    # Получаем отзывы для текущей страницы
    cursor.execute("""
        SELECT * FROM guestbook 
        ORDER BY created_at DESC 
        LIMIT %s OFFSET %s
    """, (per_page, offset))
    reviews = cursor.fetchall()
    
    # Получаем общее количество отзывов для пагинации
    cursor.execute("SELECT COUNT(*) as count FROM guestbook")
    total = cursor.fetchone()['count']
    total_pages = (total + per_page - 1) // per_page  # Округление вверх
    
    cursor.close()
    conn.close()
    
    return render_template('index.html', current_date=current_date, reviews=reviews, page=page, total_pages=total_pages)

if __name__ == '__main__':
    app.run(debug=True)