# Анализ заказов клиентов PostgreSQL

## Описание задания
Подключение к базе данных PostgreSQL, выполнение SQL-запросов, обработка данных в Python с помощью pandas и сохранение результатов в CSV.

### База данных
Таблицы:
- `customers` — customer_id, name, age, city
- `orders` — order_id, customer_id, product, amount, order_date

## Выполненные SQL-запросы и результаты
1. **Все клиенты из New York** — `customers_ny.csv`  
2. **Количество заказов по каждому клиенту** — `orders_count.csv`  
3. **Клиент с максимальной суммой заказов** — `max_customer.csv`  
4. **Общая сумма заказов по месяцам** — `orders_by_month.csv`  
5. **Общая сумма заказов по городам** — `orders_by_city.csv`  
6. **Полные таблицы клиентов и заказов** — `customers.csv`, `orders.csv`  

## Анализ в pandas
- Столбец `order_month` (из `order_date`) добавлен прямо в `orders.csv`.  
- Построена сводная таблица: сумма заказов по каждому городу и месяцу (`pivot_table.csv`).  
- Сводная таблица сортирована по городам, месяцы представлены в формате `YYYY-MM`.

## Запуск скрипта
1. Установить зависимости:
bash:
    python -m venv .venv
    source .venv/bin/activate
    pip install -r req.txt 

2. Настроить подключение БД в main.py
engine = create_engine("postgresql+psycopg2://username:password@yourhost:5432/your_db")
Заполнить свои данные для подключения

3. Запустить сам скрипт 
bash:
    python main.py


## Структура репозитория
project_name/
├─ csv/                  ← CSV с результатами
├─ main.py               ← скрипт с SQL и обработкой данных
├─ README.md             ← описание работы
└─ screenshots/          ← скриншоты подключения и результатов

### Подключение к БД и результат запроса, DataFrame
![ссылка](screenshots/connection_and_query.png)